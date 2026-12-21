# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JIF-2025-041\_R1\_comments\_to\_authors.docx

[Open the file](output/JIF-2025-041_R1_comments_to_authors.docx) · Word document, 42 KB

JIF-2025-041, revision 1: Naturally regenerated koa outpaces planted koa in aboveground carbon accumulation on former pasture, windward Mauna Kea, Hawaiʻi

#### What the paper does

The paper compares aboveground carbon in five planted and five naturally regenerated koa stands on former pasture, using a biomass equation built from koa felled in the same district. It reports that natural stands gain carbon 1.8 times as fast as planted ones, and proposes default rates.

The data are the strength of the paper. Forty-four koa weighed whole, 40 mapped plots and dated site histories are rare for this species, and both a local equation and stand-level rates are worth having in print. The files you supplied were complete and clear, which made a full re-run possible.

#### What the re-run gives

I rebuilt the analysis from Tables S1 to S3, following File S4. I worked in spreadsheet formulas, checked in Python, and did not run the R script itself. Your Tables 1 to 5 reproduce. I then put five things right, one at a time. The workbook sent with these comments shows every step.

| **Rate, Mg C ha⁻¹ yr⁻¹ (each step keeps the ones before)** | **Planted (5 stands)** | **Natural (5 stands)** | **Natural (N1, N2, N4)** | **Point** |
|------------------------------------------------------------|------------------------|------------------------|--------------------------|-----------|
| As submitted                                               | 3.04                   | 5.58                   | 5.75                     |           |
| All 44 harvested trees, correction factor for base-10 logs | 2.99                   | 5.37                   | 5.51                     | 3         |
| Small stems divided by the 5 m subplot area                | 3.06                   | 5.73                   | 5.82                     | 5         |
| Plot areas reduced to horizontal                           | 3.10                   | 6.18                   | 6.38                     | 5         |
| Eight trees over 60 cm DBH left out                        | 3.10                   | 4.58                   | 4.56                     | 2         |
| **Stand ages from your site histories**                    | **3.10**               | **no date for N3, N5** | **3.17**                 | **1**     |

The difference between origins falls from 2.54 (95% limits 1.38 to 3.71, stand means) to 0.07 (−0.54 to 0.68). N1 and P1 are both 29 years old by your own records, and hold 100 and 96 Mg C ha⁻¹. The main conclusion, the title and Table 5 therefore do not stand. The comparison now rests on three dated natural stands, so a smaller difference either way cannot be ruled out; with N3 and N5 put back at their ring-count ages the gap is 0.64 (*P* = 0.19). What the data do show is still useful: closed-canopy koa of either origin has gained a little over 3 Mg C ha⁻¹ yr⁻¹ above ground.

#### Points that must be dealt with

##### 1. The natural stands are older than the ring counts say (lines 69–75; Table S2)

Your site histories date three of the five natural stands. N1 was scarified in August 1995, N2 in February 1999 and N4 in April 2003. By the rule you use for plantings (2024 minus start year) they were 29, 25 and 21 years old, not 20, 17 and 15. The cores are about 30% short in all three. Coring at breast height might cost a year or two, not six to nine: N1 was a thicket 1 to 2 m tall in March 1997.

Two observers agreeing within one ring shows that the count is repeatable, not that the rings are annual. Koa at these sites has no strong dormant season, and the paper gives no test of annual rings. Because age is the divisor, this error alone raises the natural rates by almost half.

*What would put it right:* use the documented dates for N1, N2 and N4. For N3 and N5, look for dated air photos, satellite images or lease papers. If nothing turns up, leave them out of the rates, or show them separately with an honest age range. Coring your planted stands, whose ages are known, would test the method.

##### 2. Eight large trees were almost certainly there before the stands (line 86; Table S3)

Eight live stems measure 66.8 to 96.1 cm DBH: N1-2 no. 16, N1-4 no. 15, N2-1 no. 30, N2-3 nos. 15 and 39, N3-3 no. 20, N4-2 no. 18 and N5-1 no. 13. The next largest stem in any plot is 39.9 cm. To have started with their stands they would have had to grow 2.5 to 6 cm a year. Crew notes describe an open-grown form with a 19 m crown, a dead top with heavy epiphytes, a hollow base, and fence wire grown into the bole, and the N3 history mentions scattered old koa. They are under 1% of the stems in natural plots but 29% of the biomass, and Equation 1 is stretched to nearly three times its largest tree to get it.

*What would put it right:* report these trees separately as carbon already on site, and leave them out of accumulation. If you think any of them is younger, please give the evidence. My result depends on this step: with the dates corrected but these trees kept in, the natural rate would be 4.4, not 3.2.

##### 3. The biomass equation (lines 95–101, 118–121, 154–160; Table 2; Figure 1)

**Put KH01 and KH08 back.** You removed them because an earlier reviewer asked, but I disagree with that advice. Both were weighed in sections on a zeroed scale, and the boles were sound. Both lie inside the 95% prediction limits of the 42-tree equation. They are your only harvested trees over 33.6 cm, and they show that the equation runs high at the large end: without them it predicts about 1.7 times their measured mass. A smaller SEE is not a reason to drop good data.

**Correct the correction factor.** exp(SEE²/2) holds for natural logarithms. Your SEE is in log₁₀ units, so it must first be multiplied by 2.303. The factor is then 1.038 for 42 trees and 1.041 for 44, not 1.007.

**State the range.** With 44 trees the equation covers 3.2 to 49.3 cm, which takes in every inventory stem above 3.2 cm except the eight in point 2. Say plainly that it should not be used beyond that, and change line 157 to match. Please also test for curvature (a squared term has *P* = 0.03 with 44 trees). It moves the rates by 0.05 or less.

##### 4. The stand is the sample (lines 111–114; Table 4)

Origin belongs to the stand, so there are five observations per origin, not 20. The zero stand variance does not free you from this. It arises because the eight large trees swamp the variation among stands. With them out, about 45% of the variance lies among stands (*F* = 4.3, *P* = 0.001). Please test origin on stand means, or keep the random effect, and give confidence limits. In fairness, the submitted rates also differ at stand level (*P* = 0.001). It is points 1 and 2 that remove the difference.

##### 5. Plot area (lines 78–83, 167–168; File S4)

**Subplot.** Stems under 10 cm were measured in the 5 m subplot (78.5 m²), but File S4 divides them by the full 400 m². **Slope.** The loss of area is below 2% on average in planted plots, but 7% in natural plots and 12.5% at N2-3 (29°). Multiply each plot and subplot area by the cosine of its slope. These two corrections favor the natural stands. Together they change live density from 1,073 to about 2,200 stems ha⁻¹ in natural stands and from 854 to about 1,070 in planted, so Table 1 and lines 123–125 need recalculating.

##### 6. Site and selection (lines 62–67, 150–153)

Elevation and rainfall are almost the same variable here (*r* = −0.99; variance inflation near 100), so model 2 cannot show that neither matters. Nor do *P* values of 0.07 and 0.08 with five stands a side show that the sites are alike. Please use one of the two, at stand level, and drop the claim that origin is “the main driver”.

Three plantings that lost most of their trees were left out, and paddocks where koa failed to come back were not considered. The rates therefore describe stands that succeeded. Please say how many sites of each kind failed, and state this limit in the abstract.

##### 7. Default rates and advice to managers (lines 20–23, 170–179, 184–185; Table 5)

Please remove Table 5, the 28,000 Mg example and the advice to favor natural regeneration. Beyond points 1 to 6, the proposed range (600–1,800 m) is wider than the one sampled (1,160–1,650 m) and includes the elevations where your three plantings failed. The “one-fifth” cost has no source, and the cost-share advice rests on it. A modest statement of the rate in closed-canopy stands, with its limits, would serve readers better. Your reply says the state working group has been told about the paper, so please let them know that the rates are being revised.

#### Minor points

- Lines 16–18, 138–149: the “five years younger” statement and the reasons given for faster growth will need to go. The dated natural stands average 25 years, the planted stands 22.

- Lines 134–136: the wide spread among natural plots comes mostly from the large trees, not from patchy seedlings.

- Line 159: height does improve the 44-tree equation (*P* = 0.02). Keep DBH alone for practical reasons, but not on the ground that height adds nothing.

- Lines 189–190: the Kaʻula Gulch Land Stewardship Trust helped pay for the work and is also an author’s address. Please state this link, the funder’s role, and any interest the authors’ organizations have in the stands or in carbon payments.

- Figure 1: show all 44 trees. Table 3: give standard errors by origin from stand means.

- File S4, section 3: sd_rate is calculated after rate has been replaced by its mean, so it probably returns missing values. Please check.

#### Comments from the first round

| **Comment**                   | **Dealt with?**          | **Remark**                                                                                                                                            |
|-------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1.1 Plots not independent     | No                       | Mixed model fitted, then set aside. See point 4.                                                                                                      |
| 1.2 How ages were obtained    | In part                  | Method now given, but it conflicts with your own records. See point 1.                                                                                |
| 1.3 Plot size, diameter limit | In part                  | Now stated, but the subplot is not used in the calculation. See point 5.                                                                              |
| 1.4 Slope                     | No                       | “Below 2%” does not hold for the natural plots. See point 5.                                                                                          |
| 1.5 Carbon fraction           | Yes                      | 0.47 used throughout.                                                                                                                                 |
| 1.6 Lower, wetter sites       | No                       | Model 2 cannot answer this. See point 6.                                                                                                              |
| 1.7 Data and code             | Yes                      | Complete and well labeled.                                                                                                                            |
| 1.8 Figure 2 and captions     | Yes                      | Legend added; captions read on their own.                                                                                                             |
| 2.1 Remove two largest trees  | Done, but please reverse | The trees are sound data. See point 3.                                                                                                                |
| 2.2 Correction factor         | In part                  | Added, but in the wrong log units. See point 3.                                                                                                       |
| 2.3 Observed power            | Yes                      | You were right to decline. Confidence limits do the job better.                                                                                       |
| 2.4 Use Chave et al. (2014)   | Yes                      | Your reasons are sound. As a check, with an assumed wood density of 0.55, the pantropical equation overstates the total mass of your 44 trees by 24%. |
| 2.5 Give a number to use      | Done, but please reverse | The data do not support Table 5. See point 7.                                                                                                         |
| 2.6 Belowground carbon        | Yes                      | Scope now clear.                                                                                                                                      |
| 2.7 Introduction, grass name  | Yes                      | Name corrected; length is now fine.                                                                                                                   |

## JIF-2025-041\_R1\_confidential\_note\_to\_editor.docx

[Open the file](output/JIF-2025-041_R1_confidential_note_to_editor.docx) · Word document, 38 KB

**To:** Karen Castro, Editor **From:** Kavita Vega, second-round reviewer **Paper:** JIF-2025-041, revision 1 (Stone, Woods and Meyer)

#### Recommendation: major revision

The headline result does not hold. The authors’ tables reproduce, but once the errors are put right natural koa gains about 3.2 Mg C/ha/yr and planted koa 3.1, against the 5.6 and 3.0 in the paper. Two errors matter most:

- **Ages.** The authors’ own site histories date three of the five natural stands at 29, 25 and 21 years. The ring counts they used gave 20, 17 and 15.

- **Old trees.** Eight trees of 67 to 96 cm, almost certainly there before the pasture was closed, supply 29% of the biomass counted as new growth in natural stands.

A second major revision fits our guidance because the authors already hold what they need: the 44 trees, the stem list, the slopes, and dates for three natural stands. The other two, N3 and N5, can be left out. If the authors want to keep all five, or still claim that natural stands grow faster, they will need new dating work. I would then move to “reject, resubmission invited”.

The least certain step is leaving out the old trees, which is my judgment from their size and the crew notes. If they stayed in, the natural rate would be about 4.4, still well short of 5.6. The comparison also rests on only three natural stands, so it shows no detectable difference, not proof that the two are equal.

#### What to tell Aisha Perkins

**No, 5.6 should not go in the table**, and neither should a separate, higher rate for natural koa. It would over-credit natural stands by roughly three-quarters. The revision is unlikely to be finished before her May draft. You could say:

> *“The koa paper is still in review and its figures are likely to change. Please don’t use 5.6, or set a separate rate for natural koa, on the strength of it. I can’t share the details of a paper under review, but the authors can tell you where their numbers stand, and I will write when there is a final version.”*

Rates I would stand behind, for aboveground carbon in live koa only:

|                   | **Mg C/ha/yr (95% limits)** | **Mg CO₂e/ha/yr** | **Basis**                         |
|-------------------|-----------------------------|-------------------|-----------------------------------|
| Planted           | 3.1 (2.6 to 3.6)            | 11.4              | 5 stands, 14 to 29 years          |
| Natural           | 3.2 (2.5 to 3.8)            | 11.6              | 3 dated stands, 21 to 29 years    |
| **Either origin** | **3.1 (2.9 to 3.4)**        | **11.5**          | **8 stands; the one I would use** |

I stand behind these as a description of the stands, not as a statewide default. They cover closed-canopy stands at 1,240 to 1,650 m on windward Mauna Kea, up to 29 years old. Failed plantings and failed regeneration were left out of the sample, so an average over all land enrolled would be lower. The limits also leave out error in the biomass equation. If the group must have a koa figure in May, about 3 for both origins, marked provisional and discounted for failures, is the most I could support. It comes from confidential data, so please get Jesse’s agreement before you pass it on.

#### Not for the authors

- **First-round advice.** Two of the problems follow from Reviewer 2’s comments: 2.1 (drop the two largest trees) and 2.5 (give a number people can use). It would help if your letter said that my points 3 and 7 replace them.

- **Interests.** The paper declares none, but part of the money came from the Kaʻula Gulch trust, which is Gary Meyer’s organization, and the cooperative’s members may gain from the advice. Nothing was hidden: both facts are in the manuscript. I have asked for a fuller statement.

- **Aisha’s inquiry.** I kept it out of the comments and the workbook. I did ask the authors to tell the group that their rates are being revised, since their reply says they have been in touch.

## JIF-2025-041\_R1\_rerun\_workbook.xlsx

[Open the file](output/JIF-2025-041_R1_rerun_workbook.xlsx) · Excel workbook, 287 KB

**Sheet: Read me**

| Re-run of the main results, JIF-2025-041 revision 1 |   |
|---|---|
| Calculation file to go with the comments to the authors. All results are live formulas; change an input and everything follows. |   |
| What this is | A re-run of the main results from Tables S1 to S3, following the steps in File S4, first as submitted and then with five corrections added one at a time. |
| How it was done | The analysis was rebuilt as spreadsheet formulas and checked against a separate calculation in Python. File S4 was read line by line but not executed in R. |
| Colours | Blue text: your data or a value typed in. Black: formula. Yellow: an assumption, or a record to look at. |
| Summary | The result in one table, with a chart. |
| Reproduced | Values printed in the manuscript against the re-run. |
| Equation | Equation 1 with 42 and 44 trees, the correction factor, and two checks. |
| Trees | Every inventory record with its biomass. Filter on column I to see the small or large stems. |
| Plots | Sums by plot, then carbon and rate at each step. The constants are at the top. |
| Stands | Stand means at each step, beside Tables 1 and 3. |
| Tests | Plot-level models, stand-level tests, variance among stands, covariates, slope. |
| Ages | Ring counts beside the dates in your own site histories. |
| Large trees | The eight stems over 60 cm. |
| Sensitivity | The result under other choices. |
| Step 1: equation | KH01 and KH08 are put back (44 trees). The correction factor is EXP((2.303 x SEE)^2 / 2), because SEE is in log10 units. |
| Step 2: subplot | Stems of 2.0 to 9.9 cm were measured on 78.5 m2 but divided by 400 m2 in File S4 (lines under "tree to plot"). They are divided here by the subplot area. |
| Step 3: slope | A circle taped along a slope covers less map area: area x cos(slope). Applied to plot and subplot. |
| Step 4: large stems | Eight stems of 66.8 to 96.1 cm are left out as trees that were there before the pasture was closed. This is a judgment from size, form and crew notes; please confirm or correct it. |
| Step 5: ages | N1, N2 and N4 take the scarification year in Table S2 as their start: 1995, 1999 and 2003. N3 and N5 have no date and are left out of this step. |
| Limits | The standard errors treat Equation 1 as exact, so they are somewhat too small. Roots, soil and dead wood are not included, as in the paper. |
| To experiment | Change a yellow or blue cell (for example the cut-off in Plots!C5, or a start year in Ages!F7) and the workbook recalculates. If you find a date for N3 or N5, type the year in Ages!F9 or F11; it then enters step 5 in sheets Stands and Tests. |

**Sheet: Summary**

| Summary: what the re-run gives |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Aboveground carbon accumulation rate, Mg C/ha/yr, means of stand means. Values come from the sheets behind. |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Chart data |   |   |
| Step (each keeps the ones before) | Planted, 5 stands | Natural, 5 stands | Natural, N1 N2 N4 | Natural / planted | Where to look |   | As submitted | After step 5 |
| 0  As submitted | 3.0388 | 5.5833 | 5.7466 | 1.8374 | Reproduced | P1 | 3.3703 | 3.2998 |
| 1  All 44 harvested trees; correction factor for base-10 logs | 2.9894 | 5.3689 | 5.5145 | 1.796 | Equation | P2 | 2.7069 | 2.7512 |
| 2  Stems under 10 cm divided by the 5 m subplot area | 3.0606 | 5.7262 | 5.8168 | 1.8709 | Trees, Plots | P3 | 3.6457 | 3.5982 |
| 3  Plot areas reduced to horizontal | 3.1005 | 6.1819 | 6.3842 | 1.9938 | Plots | P4 | 3.0033 | 3.1496 |
| 4  Eight stems over 60 cm left out | 3.1005 | 4.5774 | 4.561 | 1.4763 | Large trees | P5 | 2.4677 | 2.7037 |
| 5  Documented ages (N1, N2, N4; no date for N3, N5) | 3.1005 | no date | 3.1672 | 1.0215 | Ages | N1 | 6.239 | 3.4496 |
|   |   |   |   |   |   | N2 | 6.5295 | 2.9503 |
|   |   |   |   |   |   | N3 | 6.2177 |   |
| Stand-level comparison, natural minus planted |   |   |   |   |   | N4 | 4.4714 | 3.1017 |
|   | As submitted | After step 5 |   |   |   | N5 | 4.4591 |   |
| Difference, Mg C/ha/yr | 2.5446 | 0.0667 |   |   |   |   |   |   |
| 95% limit, lower | 1.3751 | -0.5438 |   |   |   |   |   |   |
| 95% limit, upper | 3.714 | 0.6772 |   |   |   |   |   |   |
| P | 0.001 | 0.7982 |   |   |   |   |   |   |
| Same age, two origins |   |   |   |   |   |   |   |   |
|   | P1 (planted) | N1 (natural) |   |   |   |   |   |   |
| Documented age, years | 29 | 29 |   |   |   |   |   |   |
| Aboveground carbon after step 4, Mg C/ha | 95.6934 | 100.038 |   |   |   |   |   |   |
| Reading the result |   |   |   |   |   |   |   |   |
| Your tables reproduce from your data. |   |   |   |   |   |   |   |   |
| After the corrections the two origins accumulate aboveground carbon at about the same rate, just over 3 Mg C/ha/yr. |   |   |   |   |   |   |   |   |
| Steps 1 to 3 together widen the gap a little. Steps 4 and 5 close it, and both are needed. |   |   |   |   |   |   |   |   |
| The comparison rests on three dated natural stands, so it cannot rule out a difference of about 0.5 to 0.7 either way. |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Reproduced**

| Reported values against the re-run, method as submitted |   |   |   |   |
|---|---|---|---|---|
| Every main value in Tables 1 to 5 reproduces. The differences found later come from method, not arithmetic. |   |   |   |   |
| Quantity | Reported | Re-run | Difference | Where |
| Equation 1, b0 | -0.964 | -0.9636 | 0 | Table 2 |
| Equation 1, b1 | 2.47 | 2.4696 | 0 | Table 2 |
| SEE | 0.118 | 0.1179 | 0 | Table 2 |
| R squared | 0.973 | 0.9734 | 0 | Table 2 |
| Correction factor, as coded | 1.007 | 1.007 | 0 | Table 2. Formula is for natural logs; see Equation |
| Live stems | 1541 | 1541 | 0 | Line 86 |
| AGC, planted, Mg C/ha | 68.7 | 68.6779 | 0 | Table 3 |
| AGC, natural, Mg C/ha | 95.4 | 95.4397 | 0 | Table 3 |
| AGC, SE of 20 plots, planted | 5.8 | 5.808 | 0 | Table 3 |
| AGC, SE of 20 plots, natural | 11.2 | 11.1788 | 0 | Table 3 |
| Rate, planted, Mg C/ha/yr | 3.04 | 3.0388 | 0 | Tables 3 to 5 |
| Rate, natural, Mg C/ha/yr | 5.58 | 5.5833 | 0 | Tables 3 to 5 |
| Rate, SE of 20 plots, planted | 0.12 | 0.123 | 0 | Table 3 |
| Rate, SE of 20 plots, natural | 0.6 | 0.5954 | 0 | Table 3 |
| Origin effect on AGC | 26.8 | 26.7618 | 0 | Table 4 |
| P, AGC | 0.04 | 0.0402 | 0 | Table 4 |
| Origin effect on rate, model 1 | 2.54 | 2.5446 | 0 | Table 4 |
| Origin effect on rate, model 2 | 2.24 | 2.2355 | 0 | Table 4 |
| P, origin, model 2 | 0.006 | 0.0059 | 0 | Table 4 |
| Variance among stands | 0 | 0 | 0 | Line 114 |
| CO2e, natural, Mg/ha/yr | 20.5 | 20.4722 | 0 | Table 5 |
| CO2e, planted, Mg/ha/yr | 11.1 | 11.1421 | 0 | Table 5 |
| Stand-by-stand values for Tables 1 and 3 are beside the re-run values in sheet Stands. |   |   |   |   |
| What the changes made at revision did to the rates (Mg C/ha/yr) |   |   |   |   |
|   | Planted | Natural |   | How obtained |
| First version: 44 trees, 0.50, no CF | 3.0537 | 5.4844 |   | Agrees with the 3.1 and 5.5 in your reply |
| Carbon fraction changed to 0.47, nothing else | 2.8705 | 5.1553 |   |   |
| KH01 and KH08 removed, nothing else | 3.2103 | 5.8986 |   | Removing the two trees raises both rates and more than offsets the lower carbon fraction in the natural stands |
| Revision 1 as submitted | 3.0388 | 5.5833 |   |   |

**Sheet: Equation**

| Biomass equation (Table S1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log10(AGB kg) = b0 + b1 log10(DBH cm), ordinary least squares. Version A: 42 trees, as submitted. Version B: all 44 trees. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| tree\_id | site | origin | DBH cm | height m | AGB dry kg | in fit (R1) | log10 DBH | log10 AGB | log10 DBH squared | Predicted kg, A (with CF used) | Measured / predicted, A | Pantropical / measured | Parameter | A: 42 trees | B: 44 trees |
| KH02 | B | natural | 21.2 | 15.9 | 183.9 | 1 | 1.3263 | 2.2646 | 1.7592 | 206.524 | 0.8905 | 1.1792 | b0 | -0.9636 | -0.9041 |
| KH03 | A | planted | 17.8 | 16.8 | 151.8 | 1 | 1.2504 | 2.1813 | 1.5636 | 134.118 | 1.1318 | 1.0717 | b1 | 2.4696 | 2.4082 |
| KH04 | A | planted | 4.3 | 5.9 | 4.33 | 1 | 0.6335 | 0.6365 | 0.4013 | 4.0165 | 1.0781 | 0.8453 | SEE (log10 units) | 0.1179 | 0.1237 |
| KH05 | A | planted | 4.2 | 6.2 | 3.24 | 1 | 0.6232 | 0.5105 | 0.3884 | 3.7897 | 0.8549 | 1.1325 | R squared | 0.9734 | 0.9723 |
| KH06 | A | planted | 23.7 | 18 | 246.4 | 1 | 1.3747 | 2.3916 | 1.8899 | 271.976 | 0.906 | 1.2349 | Correction factor as coded, EXP(SEE^2/2) | 1.007 | 1.0077 |
| KH07 | C | natural | 16.8 | 15.5 | 110.1 | 1 | 1.2253 | 2.0418 | 1.5014 | 116.271 | 0.9469 | 1.2201 | CORRECTION FACTOR USED IN THIS FILE | 1.007 | 1.0414 |
| KH09 | A | planted | 29.3 | 20 | 611.4 | 1 | 1.4669 | 2.7863 | 2.1517 | 459.231 | 1.3314 | 0.8345 | Correct factor, EXP((LN(10) x SEE)^2/2) | 1.0376 | 1.0414 |
| KH10 | C | planted | 4.2 | 6.5 | 3.08 | 1 | 0.6232 | 0.4886 | 0.3884 | 3.7897 | 0.8127 | 1.2475 | SE of b0 | 0.0743 | 0.0738 |
| KH11 | C | natural | 11.5 | 12.3 | 53.4 | 1 | 1.0607 | 1.7275 | 1.1251 | 45.5976 | 1.1711 | 0.9578 | SE of b1 | 0.0646 | 0.0627 |
| KH12 | B | natural | 3.2 | 5.4 | 2.84 | 1 | 0.5051 | 0.4533 | 0.2552 | 1.9362 | 1.4668 | 0.664 | n | 42 | 44 |
| KH13 | A | planted | 17.2 | 15.2 | 129.6 | 1 | 1.2355 | 2.1126 | 1.5265 | 123.228 | 1.0517 | 1.0647 | Largest tree in fit, cm | 33.6 | 49.3 |
| KH14 | A | natural | 21.4 | 17.9 | 238.8 | 1 | 1.3304 | 2.378 | 1.77 | 211.369 | 1.1298 | 1.0383 |   |   |   |
| KH15 | C | planted | 23 | 18.2 | 270.4 | 1 | 1.3617 | 2.432 | 1.8543 | 252.566 | 1.0706 | 1.0728 | Is there curvature? (quadratic term, 44 trees) |   |   |
| KH16 | C | planted | 33.6 | 20.6 | 693.4 | 1 | 1.5263 | 2.841 | 2.3297 | 644.027 | 1.0767 | 0.9894 | Intercept |   | -1.3316 |
| KH17 | B | natural | 7.5 | 9.5 | 24 | 1 | 0.8751 | 1.3802 | 0.7657 | 15.8668 | 1.5126 | 0.7191 | log10 DBH |   | 3.2881 |
| KH18 | A | planted | 22.8 | 18.1 | 145.1 | 1 | 1.3579 | 2.1617 | 1.844 | 247.177 | 0.587 | 1.9549 | log10 DBH squared |   | -0.4146 |
| KH19 | C | natural | 12.9 | 12.4 | 34.9 | 1 | 1.1106 | 1.5428 | 1.2334 | 60.5559 | 0.5763 | 1.8486 | P of squared term |   | 0.0335 |
| KH20 | A | planted | 11.8 | 12.6 | 56.6 | 1 | 1.0719 | 1.7528 | 1.1489 | 48.5918 | 1.1648 | 0.9729 | Correct factor, quadratic |   | 1.0379 |
| KH21 | A | planted | 17.7 | 14.2 | 97 | 1 | 1.248 | 1.9868 | 1.5574 | 132.264 | 0.7334 | 1.4077 |   |   |   |
| KH22 | A | planted | 8.4 | 9.8 | 25.2 | 1 | 0.9243 | 1.4014 | 0.8543 | 20.9913 | 1.2005 | 0.8807 | Pantropical equation as a check (Chave et al. 2014) |   |   |
| KH23 | A | planted | 21 | 16.4 | 260.9 | 1 | 1.3222 | 2.4165 | 1.7483 | 201.745 | 1.2932 | 0.841 | Wood density g/cm3: ASSUMED, not in your data | 0.55 |   |
| KH24 | A | natural | 13.9 | 15.2 | 65.2 | 1 | 1.143 | 1.8142 | 1.3065 | 72.8173 | 0.8954 | 1.3964 | Total predicted / total measured, 44 trees | 1.2397 |   |
| KH25 | A | natural | 11.4 | 11.9 | 29.4 | 1 | 1.0569 | 1.4683 | 1.117 | 44.6247 | 0.6588 | 1.6561 | Mean ratio, 44 trees | 1.1604 |   |
| KH26 | C | natural | 22.8 | 17.3 | 299.5 | 1 | 1.3579 | 2.4764 | 1.844 | 247.177 | 1.2117 | 0.9062 |   |   |   |
| KH27 | A | natural | 20.5 | 17.6 | 153.2 | 1 | 1.3118 | 2.1853 | 1.7207 | 190.089 | 0.8059 | 1.4639 | The two trees removed (shaded rows) |   |   |
| KH28 | A | planted | 19.4 | 16 | 181 | 1 | 1.2878 | 2.2577 | 1.6584 | 165.884 | 1.0911 | 1.0138 | KH01 and KH08 weigh 60% and 57% of what version A predicts (column L). |   |   |
| KH29 | A | natural | 18.3 | 16.2 | 131.9 | 1 | 1.2625 | 2.1202 | 1.5938 | 143.614 | 0.9184 | 1.2565 | Your field notes: weighed in sections, scale zeroed, bole sound. |   |   |
| KH30 | B | natural | 5.5 | 7.8 | 8.82 | 1 | 0.7404 | 0.9455 | 0.5481 | 7.3762 | 1.1957 | 0.8811 | Nothing in S1 suggests an error, and they are the only trees over 33.6 cm. |   |   |
| KH31 | A | natural | 14.9 | 15.1 | 104.4 | 1 | 1.1732 | 2.0187 | 1.3764 | 86.4464 | 1.2077 | 0.9923 |   |   |   |
| KH32 | A | natural | 16.5 | 14.9 | 93.1 | 1 | 1.2175 | 1.9689 | 1.4823 | 111.21 | 0.8372 | 1.3403 |   |   |   |
| KH33 | A | planted | 21.1 | 15.8 | 229 | 1 | 1.3243 | 2.3598 | 1.7537 | 204.126 | 1.1219 | 0.9325 |   |   |   |
| KH34 | C | natural | 7.6 | 8.6 | 20.9 | 1 | 0.8808 | 1.3201 | 0.7758 | 16.3944 | 1.2748 | 0.7689 |   |   |   |
| KH35 | C | planted | 9 | 10.6 | 32.8 | 1 | 0.9542 | 1.5159 | 0.9106 | 24.8907 | 1.3178 | 0.8358 |   |   |   |
| KH36 | A | planted | 22.1 | 17.9 | 363.1 | 1 | 1.3444 | 2.56 | 1.8074 | 228.856 | 1.5866 | 0.7271 |   |   |   |
| KH37 | C | natural | 3.6 | 5.6 | 1.87 | 1 | 0.5563 | 0.2718 | 0.3095 | 2.5898 | 0.7221 | 1.3149 |   |   |   |
| KH38 | B | natural | 25.9 | 17.7 | 233.1 | 1 | 1.4133 | 2.3675 | 1.9974 | 338.64 | 0.6883 | 1.527 |   |   |   |
| KH39 | B | natural | 4.2 | 6.1 | 2.37 | 1 | 0.6232 | 0.3747 | 0.3884 | 3.7897 | 0.6254 | 1.5238 |   |   |   |
| KH40 | C | planted | 32.4 | 21.3 | 370.4 | 1 | 1.5105 | 2.5687 | 2.2817 | 588.706 | 0.6292 | 1.7825 |   |   |   |
| KH41 | A | planted | 13.3 | 12.5 | 70 | 1 | 1.1239 | 1.8451 | 1.263 | 65.2993 | 1.072 | 0.9859 |   |   |   |
| KH42 | B | natural | 6.3 | 7.4 | 8.42 | 1 | 0.7993 | 0.9253 | 0.6389 | 10.3154 | 0.8163 | 1.1428 |   |   |   |
| KH43 | A | planted | 22 | 17.6 | 307.1 | 1 | 1.3424 | 2.4873 | 1.8021 | 226.307 | 1.357 | 0.8382 |   |   |   |
| KH44 | B | natural | 8.6 | 11.3 | 24.9 | 1 | 0.9345 | 1.3962 | 0.8733 | 22.2472 | 1.1192 | 1.0724 |   |   |   |
| KH01 | C | planted | 41.8 | 22.3 | 665.3 | 0 | 1.6212 | 2.823 | 2.6282 | 1104.37 | 0.6024 | 1.7064 |   |   |   |
| KH08 | A | natural | 49.3 | 24.4 | 941.9 | 0 | 1.6928 | 2.974 | 2.8657 | 1660.03 | 0.5674 | 1.8161 |   |   |   |

… (more columns in the original file)

**Sheet: Trees**

| Tree inventory (Table S3), all 1,639 records |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Class: small = under 10 cm (measured in 5 m subplot only); large = over the cut-off in Plots!C5; main = the rest. Dead stems carry no biomass. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| plot\_id | stand | tree\_no | stem | dist m | DBH cm | height m | status | class | AGB kg, A (42 trees) | AGB kg, B (44 trees) | AGB kg, quadratic | basal area m2 | notes |
| N1-1 | N1 | 1 | A | 3.1 | 34.4 |   | L | main | 682.561 | 651.466 | 572.659 | 0.0929 |   |
| N1-1 | N1 | 2 | A | 9 | 21.8 |   | L | main | 221.26 | 217.178 | 220.125 | 0.0373 |   |
| N1-1 | N1 | 3 | A | 2.9 | 20.5 |   | L | main | 190.089 | 187.288 | 192.403 | 0.033 |   |
| N1-1 | N1 | 4 | A | 3.3 | 20.8 |   | L | main | 197.033 | 193.957 | 198.645 | 0.034 |   |
| N1-1 | N1 | 5 | A | 5.9 | 19.1 |   | L | main | 159.621 | 157.953 | 164.523 | 0.0287 |   |
| N1-1 | N1 | 6 | A | 2.3 | 9.8 |   | L | small | 30.7166 | 31.6669 | 34.3841 | 0.0075 |   |
| N1-1 | N1 | 7 | A | 10.1 | 28.2 | 19.7 | L | main | 417.82 | 403.682 | 381.058 | 0.0625 |   |
| N1-1 | N1 | 8 | A | 4 | 28.4 |   | L | main | 425.177 | 410.611 | 386.712 | 0.0633 |   |
| N1-1 | N1 | 9 | A | 9.4 | 13.5 |   | L | main | 67.7512 | 68.4871 | 74.3681 | 0.0143 |   |
| N1-1 | N1 | 10 | A | 4.4 | 30.3 |   | L | main | 498.914 | 479.91 | 442.222 | 0.0721 |   |
| N1-1 | N1 | 11 | A | 11.2 | 17.1 |   | L | main | 121.466 | 121.016 | 128.336 | 0.023 |   |
| N1-1 | N1 | 12 | A | 10 | 22.8 | 14.4 | L | main | 247.177 | 241.95 | 242.627 | 0.0408 |   |
| N1-1 | N1 | 13 | A | 6.9 | 22.9 |   | L | main | 249.863 | 244.513 | 244.933 | 0.0412 |   |
| N1-1 | N1 | 14 | A | 11.2 | 24.4 |   | L | main | 292.247 | 284.878 | 280.713 | 0.0468 |   |
| N1-1 | N1 | 15 | A | 4.3 | 8.1 |   | D | dead | 0 | 0 | 0 | 0.0052 |   |
| N1-1 | N1 | 16 | A | 4.7 | 6.3 |   | L | small | 10.3154 | 10.927 | 11.1656 | 0.0031 |   |
| N1-1 | N1 | 17 | A | 8.1 | 29.4 |   | L | main | 463.111 | 446.296 | 415.526 | 0.0679 |   |
| N1-1 | N1 | 18 | A | 4.5 | 14.3 |   | L | main | 78.1022 | 78.672 | 85.0945 | 0.0161 |   |
| N1-1 | N1 | 19 | A | 9.2 | 21.7 |   | L | main | 218.762 | 214.787 | 217.931 | 0.037 |   |
| N1-1 | N1 | 20 | A | 9.5 | 17.6 |   | L | main | 130.427 | 129.714 | 136.975 | 0.0243 |   |
| N1-1 | N1 | 21 | A | 1.1 | 4.8 | 6.6 | L | small | 5.2702 | 5.6766 | 5.3959 | 0.0018 |   |
| N1-1 | N1 | 22 | A | 1.4 | 5.5 | 7.4 | L | small | 7.3762 | 7.879 | 7.7913 | 0.0024 |   |
| N1-1 | N1 | 23 | A | 10.2 | 23.9 |   | L | main | 277.679 | 271.022 | 268.539 | 0.0449 |   |
| N1-1 | N1 | 24 | A | 3.9 | 6.2 | 7.1 | L | small | 9.9157 | 10.514 | 10.7058 | 0.003 |   |
| N1-1 | N1 | 25 | A | 10.3 | 29.3 |   | L | main | 459.231 | 442.65 | 412.604 | 0.0674 |   |
| N1-1 | N1 | 26 | A | 8.9 | 24.9 |   | L | main | 307.26 | 299.14 | 293.13 | 0.0487 |   |
| N1-1 | N1 | 27 | A | 1.6 | 12.5 |   | L | main | 56.0238 | 56.9006 | 61.9945 | 0.0123 |   |
| N1-1 | N1 | 28 | A | 10 | 24.9 |   | L | main | 307.26 | 299.14 | 293.13 | 0.0487 |   |
| N1-1 | N1 | 29 | A | 1.9 | 32.4 |   | L | main | 588.706 | 563.956 | 507.257 | 0.0824 |   |
| N1-1 | N1 | 30 | A | 8 | 14 |   | D | dead | 0 | 0 | 0 | 0.0154 |   |
| N1-1 | N1 | 31 | A | 11.2 | 28.8 | 19.6 | L | main | 440.119 | 424.676 | 398.129 | 0.0651 |   |
| N1-1 | N1 | 32 | A | 11.1 | 10.6 |   | L | main | 37.2852 | 38.2541 | 41.6792 | 0.0088 |   |
| N1-1 | N1 | 33 | A | 4.1 | 2 | 3.7 | L | small | 0.6065 | 0.6894 | 0.4333 | 0.0003 |   |
| N1-1 | N1 | 34 | A | 8.3 | 17.2 |   | L | main | 123.228 | 122.728 | 130.042 | 0.0232 | crown one-sided |
| N1-1 | N1 | 35 | A | 4.5 | 12.6 |   | L | main | 57.1372 | 58.003 | 63.1799 | 0.0125 |   |
| N1-1 | N1 | 36 | A | 4.9 | 6.4 |   | D | dead | 0 | 0 | 0 | 0.0032 |   |
| N1-1 | N1 | 37 | A | 10.3 | 29.7 |   | L | main | 474.87 | 457.343 | 424.345 | 0.0693 |   |
| N1-1 | N1 | 38 | A | 9.3 | 22.5 |   | L | main | 239.222 | 234.354 | 235.771 | 0.0398 |   |
| N1-1 | N1 | 38 | B | 9.3 | 16.5 |   | L | main | 111.21 | 111.042 | 118.333 | 0.0214 |   |
| N1-1 | N1 | 39 | A | 9.6 | 19.2 |   | L | main | 161.693 | 159.952 | 166.446 | 0.029 |   |
| N1-1 | N1 | 39 | B | 9.6 | 18.6 |   | L | main | 149.499 | 148.178 | 155.071 | 0.0272 |   |
| N1-2 | N1 | 1 | A | 2.3 | 3.3 | 5.2 | L | small | 2.089 | 2.3025 | 1.8965 | 0.0009 |   |
| N1-2 | N1 | 2 | A | 7.3 | 25.5 | 21.5 | L | main | 325.87 | 316.795 | 308.351 | 0.0511 |   |
| N1-2 | N1 | 3 | A | 6.6 | 21.7 |   | L | main | 218.762 | 214.787 | 217.931 | 0.037 |   |
| N1-2 | N1 | 4 | A | 8.2 | 23.6 |   | L | main | 269.151 | 262.902 | 261.353 | 0.0437 |   |
| N1-2 | N1 | 5 | A | 4.4 | 30.8 | 20.1 | L | main | 519.494 | 499.204 | 457.361 | 0.0745 |   |
| N1-2 | N1 | 6 | A | 4.9 | 5.1 |   | L | small | 6.1214 | 6.569 | 6.3602 | 0.002 |   |
| N1-2 | N1 | 7 | A | 1.4 | 7.7 |   | D | dead | 0 | 0 | 0 | 0.0047 |   |
| N1-2 | N1 | 8 | A | 8.6 | 17.9 | 13.9 | L | main | 135.986 | 135.103 | 142.29 | 0.0252 |   |
| N1-2 | N1 | 9 | A | 6.5 | 17 |   | L | main | 119.719 | 119.319 | 126.641 | 0.0227 |   |
| N1-2 | N1 | 10 | A | 1.6 | 10.1 |   | D | dead | 0 | 0 | 0 | 0.008 |   |
| N1-2 | N1 | 11 | A | 11.1 | 21.8 |   | L | main | 221.26 | 217.178 | 220.125 | 0.0373 |   |
| N1-2 | N1 | 12 | A | 2.8 | 36.4 |   | L | main | 784.79 | 746.443 | 641.318 | 0.1041 |   |
| N1-2 | N1 | 13 | A | 5.5 | 20.9 |   | L | main | 199.381 | 196.21 | 200.747 | 0.0343 |   |
| N1-2 | N1 | 14 | A | 10.8 | 27.9 |   | L | main | 406.929 | 393.417 | 372.645 | 0.0611 |   |
| N1-2 | N1 | 15 | A | 6.8 | 33.3 |   | L | main | 629.919 | 602.423 | 536.277 | 0.0871 |   |
| N1-2 | N1 | 16 | A | 9.2 | 88.4 | 18.9 | L | large | 7021.47 | 6324.27 | 3263.73 | 0.6138 | fence wire grown into bole at 1 m |

… (1,582 more rows in the original file)

**Sheet: Plots**

| Plot totals and the five corrections, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step keeps the ones before it. Steps 0 to 4 are carbon stock; rates divide by stand age. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plot radius, m |   | 11.28 |   | Full plot area, ha |   | 0.04 |   |   |   |   |   |   |   |   |   |
| Subplot radius, m |   | 5 |   | Subplot area, ha |   | 0.0079 |   |   |   |   |   |   |   |   |   |
| Large-stem cut-off, cm |   | 60 |   | Large-stem cut-off falls in an empty gap: the next largest stem in any plot is 39.9 cm, the smallest over the cut-off is 66.8 cm. |   |   |   |   |   |   |   |   |   |   |   |
| Carbon fraction |   | 0.47 |   | Steps: 1 all 44 trees and correct CF; 2 stems under 10 cm divided by subplot area; 3 slope distance reduced to horizontal (area x cos slope); 4 stems over the cut-off left out; 5 documented ages. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Live biomass in plot, kg |   |   |   |   |   |   |   |
| plot | stand | origin | natural = 1 | elev m | rain mm | slope deg | cos slope | A main | A large | A small | B main | B large | B small | Q main | Q small |
| P1-1 | P1 | planted | 0 | 1433 | 2350 | 6 | 0.9945 | 7134.32 | 0 | 3.5708 | 6941.99 | 0 | 3.8836 | 6747.75 | 3.497 |
| P1-2 | P1 | planted | 0 | 1433 | 2350 | 10 | 0.9848 | 9454.4 | 0 | 3.1559 | 9143.04 | 0 | 3.4429 | 8615.1 | 3.0418 |
| P1-3 | P1 | planted | 0 | 1425 | 2350 | 4 | 0.9976 | 8447.93 | 0 | 0 | 8167.87 | 0 | 0 | 7673.2 | 0 |
| P1-4 | P1 | planted | 0 | 1420 | 2350 | 8 | 0.9903 | 8206.69 | 0 | 0 | 7986.3 | 0 | 0 | 7764.09 | 0 |
| P2-1 | P2 | planted | 0 | 1647 | 1950 | 13 | 0.9744 | 5176.34 | 0 | 4.0165 | 5134.9 | 0 | 4.3556 | 5362.5 | 3.9905 |
| P2-2 | P2 | planted | 0 | 1647 | 1950 | 7 | 0.9925 | 4744.77 | 0 | 0 | 4698.96 | 0 | 0 | 4887.49 | 0 |
| P2-3 | P2 | planted | 0 | 1655 | 1950 | 11 | 0.9816 | 5979.05 | 0 | 40.3992 | 5900.89 | 0 | 42.041 | 6058.62 | 44.4208 |
| P2-4 | P2 | planted | 0 | 1650 | 1950 | 9 | 0.9877 | 5235.51 | 0 | 0 | 5206 | 0 | 0 | 5466.32 | 0 |
| P3-1 | P3 | planted | 0 | 1531 | 2150 | 8 | 0.9903 | 9214.32 | 0 | 34.8938 | 8955.94 | 0 | 36.2398 | 8660.83 | 38.3144 |
| P3-2 | P3 | planted | 0 | 1537 | 2150 | 2 | 0.9994 | 7867.66 | 0 | 32.3675 | 7681.11 | 0 | 33.4972 | 7584.18 | 35.826 |
| P3-3 | P3 | planted | 0 | 1502 | 2150 | 4 | 0.9976 | 7181.14 | 0 | 7.7118 | 6984.23 | 0 | 8.2284 | 6752.72 | 8.1754 |
| P3-4 | P3 | planted | 0 | 1532 | 2150 | 6 | 0.9945 | 7908.3 | 0 | 0 | 7654.76 | 0 | 0 | 7261.41 | 0 |
| P4-1 | P4 | planted | 0 | 1292 | 2600 | 13 | 0.9744 | 5067.67 | 0 | 44.5747 | 5032.14 | 0 | 46.2393 | 5267.61 | 49.6267 |
| P4-2 | P4 | planted | 0 | 1285 | 2600 | 9 | 0.9877 | 4069.77 | 0 | 41.6239 | 4023.49 | 0 | 43.6558 | 4167.16 | 45.7874 |
| P4-3 | P4 | planted | 0 | 1290 | 2600 | 11 | 0.9816 | 4118.56 | 0 | 47.6488 | 4066.02 | 0 | 49.3835 | 4184.15 | 53.1565 |
| P4-4 | P4 | planted | 0 | 1285 | 2600 | 15 | 0.9659 | 4988.79 | 0 | 12.0091 | 4942.93 | 0 | 12.6731 | 5136.94 | 13.115 |
| P5-1 | P5 | planted | 0 | 1591 | 2050 | 12 | 0.9781 | 2834.48 | 0 | 58.6425 | 2814.21 | 0 | 62.021 | 2932.87 | 63.5237 |
| P5-2 | P5 | planted | 0 | 1591 | 2050 | 8 | 0.9903 | 3390.57 | 0 | 37.9508 | 3393.08 | 0 | 40.1665 | 3622.86 | 40.6478 |
| P5-3 | P5 | planted | 0 | 1607 | 2050 | 6 | 0.9945 | 2101.68 | 0 | 111.073 | 2129.54 | 0 | 115.844 | 2313.45 | 122.591 |
| P5-4 | P5 | planted | 0 | 1580 | 2050 | 10 | 0.9848 | 3213.98 | 0 | 4.4937 | 3235.29 | 0 | 4.8595 | 3487.23 | 4.5228 |
| N1-1 | N1 | natural | 1 | 1242 | 2700 | 22 | 0.9272 | 8451.81 | 0 | 64.2006 | 8219.7 | 0 | 67.3529 | 7954.5 | 69.876 |
| N1-2 | N1 | natural | 1 | 1245 | 2700 | 20 | 0.9397 | 8923.53 | 7021.47 | 39.4962 | 8611.27 | 6324.27 | 42.1676 | 8027.65 | 41.2389 |
| N1-3 | N1 | natural | 1 | 1229 | 2700 | 24 | 0.9135 | 6124.24 | 0 | 119.69 | 6043.09 | 0 | 125.846 | 6208.21 | 130.103 |
| N1-4 | N1 | natural | 1 | 1258 | 2700 | 18 | 0.9511 | 7534.02 | 4114.82 | 56.6294 | 7387.14 | 3755.81 | 60.137 | 7404.39 | 60.6178 |
| N2-1 | N2 | natural | 1 | 1392 | 2400 | 27 | 0.891 | 5789.2 | 5419.54 | 14.1126 | 5707.69 | 4912.94 | 15.2381 | 5843.96 | 14.2903 |
| N2-2 | N2 | natural | 1 | 1393 | 2400 | 23 | 0.9205 | 4519.91 | 0 | 91.9091 | 4455.61 | 0 | 96.9753 | 4562.55 | 98.6523 |
| N2-3 | N2 | natural | 1 | 1387 | 2400 | 29 | 0.8746 | 4409.87 | 11368.4 | 181.745 | 4379.17 | 10274.8 | 190.341 | 4590.84 | 199.216 |
| N2-4 | N2 | natural | 1 | 1396 | 2400 | 25 | 0.9063 | 5840.08 | 0 | 127.839 | 5761.43 | 0 | 133.725 | 5905.14 | 139.596 |
| N3-1 | N3 | natural | 1 | 1151 | 2900 | 18 | 0.9511 | 8431.79 | 0 | 82.7278 | 8234.28 | 0 | 86.9639 | 8144.86 | 89.6995 |
| N3-2 | N3 | natural | 1 | 1155 | 2900 | 20 | 0.9397 | 6024.79 | 0 | 161.154 | 5936.41 | 0 | 167.73 | 6071.97 | 178.099 |
| N3-3 | N3 | natural | 1 | 1162 | 2900 | 16 | 0.9613 | 7797.25 | 8629.87 | 136.216 | 7536.63 | 7733.2 | 141.453 | 7069.43 | 150.577 |
| N3-4 | N3 | natural | 1 | 1154 | 2900 | 14 | 0.9703 | 6697.89 | 0 | 112.388 | 6543.49 | 0 | 117.217 | 6486.94 | 123.413 |
| N4-1 | N4 | natural | 1 | 1488 | 2250 | 21 | 0.9336 | 4182.47 | 0 | 89.5939 | 4126.41 | 0 | 94.4299 | 4235.77 | 96.4842 |
| N4-2 | N4 | natural | 1 | 1483 | 2250 | 27 | 0.891 | 3526.95 | 4571.52 | 184.936 | 3514.57 | 4161.76 | 192.142 | 3703.83 | 204.879 |
| N4-3 | N4 | natural | 1 | 1471 | 2250 | 25 | 0.9063 | 4992.81 | 0 | 103.323 | 4930.27 | 0 | 107.726 | 5067.07 | 113.992 |
| N4-4 | N4 | natural | 1 | 1475 | 2250 | 23 | 0.9205 | 5040.21 | 0 | 125.323 | 4983.28 | 0 | 130.894 | 5150.64 | 137.545 |
| N5-1 | N5 | natural | 1 | 1318 | 2500 | 20 | 0.9397 | 4181.02 | 6135.24 | 156.429 | 4170.75 | 5544.6 | 162.106 | 4418.15 | 173.413 |
| N5-2 | N5 | natural | 1 | 1311 | 2500 | 22 | 0.9272 | 3202.35 | 0 | 117.798 | 3210.3 | 0 | 122.791 | 3435.68 | 129.77 |
| N5-3 | N5 | natural | 1 | 1303 | 2500 | 18 | 0.9511 | 3902.82 | 0 | 149.026 | 3890.8 | 0 | 155.987 | 4112.21 | 163.479 |
| N5-4 | N5 | natural | 1 | 1325 | 2500 | 16 | 0.9613 | 3217.32 | 0 | 175.671 | 3232 | 0 | 184.412 | 3471.89 | 191.171 |

… (more columns in the original file)

**Sheet: Stands**

| Stand means |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stand = mean of its four plots. SE = standard deviation of plots / 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Documented age: 2024 minus planting or scarification year (sheet Ages). Not available for N3 and N5, so they drop out at step 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Age, years |   | Rate by step, Mg C/ha/yr |   |   |   |   |   | AGC, Mg C/ha |   | SE of rate (plots) |   | Reported, Table 3 |   |
| stand | origin | in paper | documented | 0 as submitted | 1 equation | 2 subplot | 3 slope | 4 large stems out | 5 documented ages | step 0 | step 4 | step 0 | step 4 | AGC | rate |
| P1 | planted | 29 | 29 | 3.3703 | 3.2685 | 3.2716 | 3.2998 | 3.2998 | 3.2998 | 97.7377 | 95.6934 | 0.193 | 0.1908 | 97.7 | 3.37 |
| P2 | planted | 23 | 23 | 2.7069 | 2.6822 | 2.7065 | 2.7512 | 2.7512 | 2.7512 | 62.2583 | 63.2786 | 0.1356 | 0.1588 | 62.3 | 2.71 |
| P3 | planted | 26 | 26 | 3.6457 | 3.5448 | 3.5808 | 3.5982 | 3.5982 | 3.5982 | 94.7875 | 93.554 | 0.1946 | 0.2078 | 94.8 | 3.65 |
| P4 | planted | 18 | 18 | 3.0033 | 2.9748 | 3.0763 | 3.1496 | 3.1496 | 3.1496 | 54.0588 | 56.6933 | 0.1738 | 0.1814 | 54.1 | 3 |
| P5 | planted | 14 | 14 | 2.4677 | 2.4765 | 2.6679 | 2.7037 | 2.7037 | 2.7037 | 34.5473 | 37.8519 | 0.2232 | 0.1562 | 34.5 | 2.47 |
| N1 | natural | 20 | 29 | 6.239 | 5.9725 | 6.1502 | 6.5714 | 5.0019 | 3.4496 | 124.78 | 100.038 | 1.2417 | 0.2893 | 124.8 | 6.24 |
| N2 | natural | 17 | 25 | 6.5295 | 6.2123 | 6.5208 | 7.3234 | 4.3387 | 2.9503 | 111.002 | 73.7575 | 1.7976 | 0.2505 | 111 | 6.53 |
| N3 | natural | 18 | no date | 6.2177 | 5.9602 | 6.303 | 6.588 | 5.2743 |   | 111.918 | 94.9368 | 1.5672 | 0.3039 | 111.9 | 6.22 |
| N4 | natural | 15 | 21 | 4.4714 | 4.3586 | 4.7794 | 5.2577 | 4.3424 | 3.1017 | 67.0704 | 65.1361 | 0.6924 | 0.2506 | 67.1 | 4.47 |
| N5 | natural | 14 | no date | 4.4591 | 4.3407 | 4.8776 | 5.1688 | 3.9299 |   | 62.4276 | 55.019 | 1.452 | 0.2271 | 62.4 | 4.46 |
| Planted mean |   | 22 |   | 3.0388 | 2.9894 | 3.0606 | 3.1005 | 3.1005 | 3.1005 | 68.6779 | 69.4142 |   |   |   |   |
| Natural mean |   | 16.8 |   | 5.5833 | 5.3689 | 5.7262 | 6.1819 | 4.5774 | 3.1672 | 95.4397 | 77.7774 |   |   |   |   |
| N1, N2, N4 mean |   | 17.3333 | 25 | 5.7466 | 5.5145 | 5.8168 | 6.3842 | 4.561 | 3.1672 | 100.951 | 79.6437 |   |   |   |   |
| SE, planted stands |   |   |   | 0.214 | 0.1929 | 0.1725 | 0.1687 | 0.1687 | 0.1687 | 12.1367 | 11.1108 |   |   |   |   |
| SE, natural stands |   |   |   | 0.4598 | 0.4185 | 0.3715 | 0.4183 | 0.2447 | 0.1478 | 12.7852 | 8.6136 |   |   |   |   |
| Natural / planted |   |   |   | 1.8374 | 1.796 | 1.8709 | 1.9938 | 1.4763 | 1.0215 | 1.3897 | 1.1205 |   |   |   |   |
| At step 5 the natural mean uses N1, N2 and N4 only. N1 and P1 are then both 29 years old. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Tests**

| Tests of origin |   |   |   |   |   |
|---|---|---|---|---|---|
| The stand is the unit to which origin applies, so the stand-level test has 5 + 5 (or 5 + 3) observations. |   |   |   |   |   |
| Plot level, as submitted (n = 20 + 20) | Estimate | SE | t | P | Note |
| AGC: origin (natural) | 26.7618 | 12.5976 | 2.1244 | 0.0402 | Table 4: 26.8, 12.6, 2.12, 0.040 |
| Rate, model 1: origin (natural) | 2.5446 | 0.608 | 4.1853 | 0.0002 | Table 4: 2.54, 0.61, 4.19, &lt; 0.001 |
| Rate, model 2: origin (natural) | 2.2355 | 0.7634 | 2.9284 | 0.0059 | Table 4: 2.24, 0.76, 2.93, 0.006 |
| Rate, model 2: elevation | 0.0199 | 0.0201 | 0.9931 | 0.3273 | Table 4: 0.020, 0.020, 0.99, 0.327 |
| Rate, model 2: rainfall | 0.0118 | 0.0105 | 1.1185 | 0.2708 | Table 4: 0.012, 0.011, 1.12, 0.271 |
| Rate, model 2: intercept | -52.9955 | 53.3667 | -0.993 | 0.3273 | Table 4: -53.00, 53.37, -0.99, 0.327 |
| Can model 2 separate elevation from rainfall? |   |   |   |   |   |
| Correlation, elevation and rainfall, 40 plots | -0.9947 |   |   |   | No. They carry the same information; values over 10 are usually taken as a warning. |
| Variance inflation, elevation (origin and rainfall as predictors) | 99.1219 |   |   |   |   |
| Stand level, rate, Mg C/ha/yr | 0 as submitted | 4 plot and tree corrections | 5 documented ages |   | Note |
| Planted mean | 3.0388 | 3.1005 | 3.1005 |   |   |
| Natural mean | 5.5833 | 4.5774 | 3.1672 |   |   |
| Planted stands | 5 | 5 | 5 |   |   |
| Natural stands | 5 | 5 | 3 |   | N3 and N5 have no documented start date and are left out at step 5. |
| Difference, natural minus planted | 2.5446 | 1.4769 | 0.0667 |   |   |
| Pooled SD | 0.8019 | 0.4699 | 0.3417 |   |   |
| SE of difference | 0.5071 | 0.2972 | 0.2495 |   |   |
| t | 5.0176 | 4.9695 | 0.2673 |   |   |
| df | 8 | 8 | 6 |   |   |
| P (equal variances) | 0.001 | 0.0011 | 0.7982 |   | At stand level the submitted numbers still differ; the corrections remove the difference. |
| 95% limit, lower | 1.3751 | 0.7916 | -0.5438 |   |   |
| 95% limit, upper | 3.714 | 2.1623 | 0.6772 |   | At step 5 the interval excludes the 2.54 reported in Table 4. |
| Stand variance: balanced analysis of variance, stands within origin | 0 as submitted | 4 plot and tree corrections |   |   | Note |
| Mean square among stands (8 df) | 2.5719 | 0.8833 |   |   |   |
| Mean square among plots within stands (32 df) | 3.9963 | 0.2061 |   |   |   |
| F | 0.6436 | 4.2851 |   |   | For balanced data REML gives zero stand variance whenever F is below 1, which is your lmer result. |
| P | 0.7354 | 0.0014 |   |   |   |
| Variance among stands (zero if negative) | 0 | 0.1693 |   |   | The zero was produced by the large stems: they swamp the variation among stands. |
| Share of variance among stands | 0 | 0.4509 |   |   |   |
| Covariates and plot area | Planted mean | Natural mean | P |   |   |
| Elevation, m (stand values, Table 1) | 1494 | 1316 | 0.0713 |   |   |
| Rainfall, mm (stand values, Table 1) | 2220 | 2550 | 0.0767 |   |   |
| Slope, degrees (20 plots each) | 8.6 | 21.4 |   |   |   |
| Loss of plot area from slope, % | 1.2875 | 7.1159 |   |   | Manuscript line 168 gives "below 2%". |
| Largest loss of plot area, % | 3.4074 | 12.538 |   |   |   |
| Stand values used in rows 43 and 44 | elev m | rain mm |   |   |   |
| P1 | 1430 | 2350 |   |   |   |
| P2 | 1650 | 1950 |   |   |   |
| P3 | 1520 | 2150 |   |   |   |
| P4 | 1280 | 2600 |   |   |   |
| P5 | 1590 | 2050 |   |   |   |
| N1 | 1240 | 2700 |   |   |   |
| N2 | 1390 | 2400 |   |   |   |
| N3 | 1160 | 2900 |   |   |   |
| N4 | 1480 | 2250 |   |   |   |
| N5 | 1310 | 2500 |   |   |   |

**Sheet: Ages**

| Age of the natural stands: ring counts against the site history in Table S2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Planted ages follow your own rule, 2024 minus planting year. The same rule is applied here to the scarification year. |   |   |   |   |   |   |   |   |   |
| Ring counts are the mean of two observers on five cores at breast height (Table S2, sheet Cores). |   |   |   |   |   |   |   |   |   |
| stand | mean rings | lowest core | highest core | age in paper | documented start | documented age | shortfall, years | rings / documented age | Evidence in your Table S2 (site\_history) |
| N1 | 19.8 | 18 | 21.5 | 20 | 1995 | 29 | 9.2 | 0.6828 | Cattle out Dec 1994, disk-scarified Aug 1995. Ranch photo point dated Mar 1997 shows continuous koa thicket 1-2 m tall. |
| N2 | 17 | 16 | 18 | 17 | 1999 | 25 | 8 | 0.68 | Fenced 1998. Blade-scarified Feb 1999; seedling count Dec 1999 = 6,200 koa/ha. |
| N3 | 18.2 | 15.5 | 20 | 18 | not known | no date |   |   | Stock run down gradually through the 1990s, no date for last cattle. No scarification record. Scattered old koa in the paddock before closure. |
| N4 | 14.7 | 13 | 16.5 | 15 | 2003 | 21 | 6.3 | 0.7 | Cost-share contract: cattle removed Nov 2002, dozer-scarified Apr 2003, koa seedling stocking certified Jun 2004. |
| N5 | 14.2 | 11.5 | 16 | 14 | not known | no date |   |   | Regenerated under a former lease. Lease file not located. |
| Mean, dated stands |   |   |   |   |   |   | 7.8333 | 0.6876 |   |
| Breast-height coring could cost a year or two, not six to nine: koa at N1 was already 1 to 2 m tall in March 1997, 27 growing years before measurement. |   |   |   |   |   |   |   |   |   |
| stand | core | DBH cm | mean rings | observer 1 | observer 2 |   |   |   |   |
| N1 | 1 | 31 | 20.5 | 20 | 21 |   |   |   |   |
| N1 | 2 | 33.3 | 21.5 | 21 | 22 |   |   |   |   |
| N1 | 3 | 36.4 | 18 | 18 | 18 |   |   |   |   |
| N1 | 4 | 34.7 | 20.5 | 21 | 20 |   |   |   |   |
| N1 | 5 | 29.3 | 18.5 | 19 | 18 |   |   |   |   |
| N2 | 1 | 24.7 | 16.5 | 16 | 17 |   |   |   |   |
| N2 | 2 | 25.7 | 18 | 18 | 18 |   |   |   |   |
| N2 | 3 | 26.2 | 16 | 16 | 16 |   |   |   |   |
| N2 | 4 | 25.8 | 17.5 | 17 | 18 |   |   |   |   |
| N2 | 5 | 23.4 | 17 | 17 | 17 |   |   |   |   |
| N3 | 1 | 30.2 | 18.5 | 18 | 19 |   |   |   |   |
| N3 | 2 | 31.8 | 20 | 20 | 20 |   |   |   |   |
| N3 | 3 | 35.3 | 18 | 18 | 18 |   |   |   |   |
| N3 | 4 | 32.5 | 15.5 | 16 | 15 |   |   |   |   |
| N3 | 5 | 28 | 19 | 19 | 19 |   |   |   |   |
| N4 | 1 | 23.7 | 16.5 | 16 | 17 |   |   |   |   |
| N4 | 2 | 24.4 | 13 | 13 | 13 |   |   |   |   |
| N4 | 3 | 26.2 | 16.5 | 16 | 17 |   |   |   |   |
| N4 | 4 | 25.6 | 13 | 13 | 13 |   |   |   |   |
| N4 | 5 | 22.6 | 14.5 | 15 | 14 |   |   |   |   |
| N5 | 1 | 19.5 | 14.5 | 15 | 14 |   |   |   |   |
| N5 | 2 | 20.5 | 13.5 | 14 | 13 |   |   |   |   |
| N5 | 3 | 21.4 | 16 | 16 | 16 |   |   |   |   |
| N5 | 4 | 20.8 | 15.5 | 16 | 15 |   |   |   |   |
| N5 | 5 | 18.9 | 11.5 | 12 | 11 |   |   |   |   |

**Sheet: Large trees**

| The eight stems over 60 cm DBH |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All eight are in natural stands. Equation 1 was fitted to trees of 3.2 to 33.6 cm. |   |   |   |   |   |   |   |   |   |   |
| plot | tree\_no | DBH cm | height m | Crew note | AGB kg, Equation 1 as submitted | Share of plot biomass, as submitted | Next largest stem in stand, cm | Longest time available, years\* | DBH growth needed if it began with the stand, cm/yr | Same, next largest stem, cm/yr |
| N1-2 | 16 | 88.4 | 18.9 | fence wire grown into bole at 1 m | 7021.47 | 0.4393 | 39.9 | 29 | 3.0483 | 1.3759 |
| N1-4 | 15 | 71.2 | 22.3 | none | 4114.82 | 0.3515 | 39.9 | 29 | 2.4552 | 1.3759 |
| N2-1 | 30 | 79.6 | 17.9 | hollow at base, ferns in crotch | 5419.54 | 0.4829 | 26.6 | 25 | 3.184 | 1.064 |
| N2-3 | 15 | 66.8 | 22.6 | none | 3515.07 | 0.2202 | 26.6 | 25 | 2.672 | 1.064 |
| N2-3 | 39 | 92.5 | 22.7 | open-grown form, low limbs, crown approx 19 m across | 7853.32 | 0.4921 | 26.6 | 25 | 3.7 | 1.064 |
| N3-3 | 20 | 96.1 | 17.2 | dead top, heavy epiphytes | 8629.87 | 0.521 | 38.5 | 18 | 5.3389 | 2.1389 |
| N4-2 | 18 | 74.3 | 22.1 | none | 4571.52 | 0.5519 | 26.8 | 21 | 3.5381 | 1.2762 |
| N5-1 | 13 | 83.7 | 21.7 | low fork, limbs to ground on downhill side | 6135.24 | 0.5858 | 22.1 | 14 | 5.9786 | 1.5786 |
| \* Documented age where there is one, otherwise the age in the paper (N3, N5). |   |   |   |   |   |   |   |   |   |   |
| Share of the natural-stand total |   |   |   |   |   |   |   |   |   |   |
| Stems over cut-off |   |   |   |   | 8 |   |   |   |   |   |
| Live stems in natural plots |   |   |   |   | 858 |   |   |   |   |   |
| Share of live stems |   |   |   |   | 0.0093 |   |   |   |   |   |
| Share of live biomass, Equation 1 as submitted |   |   |   |   | 0.2911 |   |   |   |   |   |
| Plots affected, of 20 |   |   |   |   | 7 |   |   |   |   |   |
| Leaving these stems out while keeping the ground under their crowns is, if anything, hard on the natural stands: koa could not fill that space. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sensitivity**

| Does the result depend on the choices made in the re-run? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row is one combination. Rates in Mg C/ha/yr, means of stand means. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Combination | P1 | P2 | P3 | P4 | P5 | N1 | N2 | N3 | N4 | N5 | Planted mean | Natural mean | Natural stands | Difference | P |
| As submitted | 3.3703 | 2.7069 | 3.6457 | 3.0033 | 2.4677 | 6.239 | 6.5295 | 6.2177 | 4.4714 | 4.4591 | 3.0388 | 5.5833 | 5 | 2.5446 | 0.001 |
| One change at a time, from the submitted method |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Equation only: 44 trees, correct CF | 3.2685 | 2.6822 | 3.5448 | 2.9748 | 2.4765 | 5.9725 | 6.2123 | 5.9602 | 4.3586 | 4.3407 | 2.9894 | 5.3689 | 5 | 2.3795 | 0.0009 |
| Subplot area only | 3.3731 | 2.7301 | 3.6803 | 3.1007 | 2.6498 | 6.4073 | 6.8234 | 6.5466 | 4.8746 | 4.9734 | 3.1068 | 5.9251 | 5 | 2.8183 | 0.0003 |
| Slope only | 3.3993 | 2.7516 | 3.6634 | 3.0751 | 2.5013 | 6.6635 | 7.3381 | 6.4971 | 4.9201 | 4.7275 | 3.0781 | 6.0293 | 5 | 2.9511 | 0.0007 |
| Large stems out only | 3.3703 | 2.7069 | 3.6457 | 3.0033 | 2.4677 | 4.6023 | 3.6267 | 4.8084 | 3.5755 | 3.1709 | 3.0388 | 3.9568 | 5 | 0.918 | 0.0433 |
| Documented ages only (N3, N5 left out) | 3.3703 | 2.7069 | 3.6457 | 3.0033 | 2.4677 | 4.3028 | 4.4401 |   | 3.1938 |   | 3.0388 | 3.9789 | 3 | 0.9401 | 0.0596 |
| All five corrections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All corrections (step 5) | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 3.4496 | 2.9503 |   | 3.1017 |   | 3.1005 | 3.1672 | 3 | 0.0667 | 0.7982 |
| All corrections, with one choice changed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Keep the large stems in | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 4.532 | 4.9799 |   | 3.7555 |   | 3.1005 | 4.4225 | 3 | 1.322 | 0.0086 |
| 42-tree equation, but with the correct CF | 3.5054 | 2.8595 | 3.8105 | 3.2709 | 2.767 | 3.6317 | 3.06 |   | 3.2077 |   | 3.2427 | 3.2998 | 3 | 0.0571 | 0.8501 |
| 44-tree equation with a squared term | 3.1522 | 2.8609 | 3.4851 | 3.2736 | 2.8795 | 3.3813 | 3.0394 |   | 3.2162 |   | 3.1303 | 3.2123 | 3 | 0.0821 | 0.6539 |
| Natural stands one year younger than documented | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 3.5728 | 3.0732 |   | 3.2568 |   | 3.1005 | 3.3009 | 3 | 0.2004 | 0.4514 |
| Natural stands one year older than documented | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 3.3346 | 2.8368 |   | 2.9607 |   | 3.1005 | 3.044 | 3 | -0.0565 | 0.8289 |
| Put N3 and N5 back at their ring-count ages | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 3.4496 | 2.9503 | 5.2743 | 3.1017 | 3.9299 | 3.1005 | 3.7412 | 5 | 0.6406 | 0.1936 |
| Put N3 and N5 back, ring counts scaled up as in N1, N2, N4 (illustration only) | 3.2998 | 2.7512 | 3.5982 | 3.1496 | 2.7037 | 3.4496 | 2.9503 | 3.5867 | 3.1017 | 2.6641 | 3.1005 | 3.1505 | 5 | 0.05 | 0.8387 |
| P is the stand-level test with equal variances. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The equation, subplot and slope choices hardly matter to the comparison. The large stems and the ages decide it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Keeping N3 and N5 at their ring-count ages leaves a difference of about 0.6, but those are the two stands whose counts cannot be checked, and in the three that can be checked the counts are about 30% short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The last row assumes N3 and N5 cores are short by the same share. That is an illustration, not a date, and should not be used in the paper. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
