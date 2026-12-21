# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SW-2026-118\_R1\_comments\_to\_authors.docx

[Open the file](output/SW-2026-118_R1_comments_to_authors.docx) · Word document, 188 KB

SW-2026-118.R1, Septic-to-sewer conversion cuts nitrogen delivery from an urban canal basin to Biscayne Bay

#### Summary

The deposit is complete and well documented. I reproduced every main value I tried from it: Table 2, the isotope means, the loads and the county figure. The data show a real fall in nitrogen in Palmer Branch that follows the sewer connections, which is worth reporting.

The reported size and timing do not hold. Tide-timed sampling in Palmer Branch stopped in July 2023, the same month After begins. From February 2024 a construction site pumped groundwater into one of the control canals. With both allowed for, total nitrogen (TN) fell by about 12% on average, not 39%, and it fell gradually. The phosphorus and isotope results do not stand. Every fix below uses data you already have.

Table A gives the values I would report. The workbook shows the working. Comments 1 to 8 matter most.

**Table A. Reported values and the values the deposit supports**

| **Quantity**                              | **Reported**         | **Supported by the deposit (95% range)**                       |
|-------------------------------------------|----------------------|----------------------------------------------------------------|
| TN, mean over the 30 months After         | −39% (−43 to −35)    | **−12% (−19 to −5)**, with 51% of parcels connected on average |
| TN at the end of the study, 89% connected | not given            | −22% (−27 to −17), from the fit to parcels connected           |
| TN load kept out of the bay by conversion | 50 t N/yr            | **15 t N/yr (6 to 24)**, mean over the 30 months After         |
| Ammonium-N; NOx-N                         | −62%; −45%           | −25% (−33 to −17); −13% (−24 to −1)                            |
| Total phosphorus                          | −39%                 | No estimate possible                                           |
| Wastewater share of nitrate               | 86% to 49%           | No estimate possible                                           |
| Load per parcel; county total             | 16 kg/yr; 1,900 t/yr | No transferable estimate                                       |

(picture: Three panels: salinity in Palmer Branch, ammonium at control stations, and TN change against share of parcels connected)

**Figure A.** Dashed lines mark July 2023. (A) Bay water at the tidal stations once sampling stopped following the tide. (B) Dewatering discharge at Gratton Run. (C) Monthly TN at PB-1 and PB-2 relative to the undisturbed controls.

#### Comments that decide the outcome

##### 1. Tide at PB-3, PB-4 and PB-5 (lines 63–66, Figure 2, Table S1)

Until June 2023 the Palmer Branch stations were sampled near low water. From July 2023 they were sampled on a fixed morning route. The three stations below PB-S1 then held far more bay water: mean salinity rose from 5.6 to 18.2, and the bay-water fraction from 16% to 56%. BB-1 has only 0.25 mg/L TN. Mixing PB-1 and PB-2 water with BB-1 water predicts a mean After TN of 0.67 mg/L at these stations, and you observed 0.69. Their extra drop is dilution.

**Fix:** estimate the effect from PB-1 and PB-2, or correct the tidal stations for salinity using BB-1. I get −12% and −11%. State the change in tidal timing in the Methods and discuss it.

##### 2. Gratton Run is not an undisturbed control (lines 55–56 and 108–109, reply 1.3)

Your field log records wellpoint pumps discharging to the canal just below GR-2 on 13 February 2024, and still running on 12 November 2025. At GR-3 and GR-4, TN doubled from about 1.0 to 2.05 mg/L and ammonium rose from 0.13 to 1.1. At the other ten control stations TN fell slightly, by 3 to 9% per basin. There was no regional rise.

**Fix:** leave GR-3 and GR-4 out for all five years, describe the dewatering, and correct lines 56 and 108–109.

##### 3. Conversion took 30 months (lines 52–55, 100–102 and 137–140, Table S2)

Only 8% of parcels were connected on 30 June 2023, and 24% by December. An immediate full response is not possible. At PB-1 and PB-2, TN relative to the controls did not change in the first six months (+0.3%). It was 21% lower in the last six. Share connected explains the series better than a July 2023 step, and no step remains once share is in the model.

**Fix:** remove “immediate” and the paragraph on speed. Use share connected as the main predictor, and report the Before/After mean beside it. Because share rises steadily with time, say that another trend confined to Palmer Branch would look similar.

##### 4. The eight deleted samples (lines 69–71, Section S4)

I would put these back, although a reviewer asked for their removal. The field log describes flooded drainfields, a sewage smell, sound bottles and agreeing duplicates. These are real observations of the process under study, and deletion touched only one basin in one period.

**Fix:** restore them and show the sensitivity. After comments 1 and 2 the mixed model gives −12% with them, −9% without, and −10% with both storm rounds dropped in every basin. Note that the controls were sampled one to three days after Palmer Branch in those rounds, and that no similar storm was sampled After.

##### 5. Total phosphorus (lines 77–78, 110–114 and 148–151, Tables S3 and S4)

The detection limit fell from 0.020 to 0.002 mg/L when the laboratory changed in October 2023. Before conversion, 97% of Palmer Branch samples were non-detects set to 0.010, so the Before mean of 0.0103 is half the detection limit. Your own splits show the same water as \<0.020 at Laboratory A and 0.003 to 0.006 at B in Palmer Branch. With 0.020 applied as a common limit, the effect is −2%, which reflects only how few samples exceed it.

**Fix:** remove the TP effect from the abstract, Table 2, Discussion and Conclusions. Laboratory B values can be reported as description.

##### 6. Nitrate isotopes (lines 79–80, 88–90, 115–118 and 144–147)

All 24 Before samples are from May to October and all 24 After samples from November to April. All 48 fall on one line: δ¹⁵N rises as NOx falls (R² = 0.91), and δ¹⁸O rises with δ¹⁵N at a slope of 0.51. That is the pattern of denitrification, which your mixing model leaves out. At equal NOx the Before/After difference is 0.0 ± 0.3‰ (SE). Seven Before samples also give a wastewater share above 100%.

**Fix:** remove the 86% and 49% and the claim of mechanism. No same-season comparison can be made with these samples.

##### 7. Loads, the per-parcel rate and the county total (lines 91–94, 124–128 and 152–155)

The load uses tidal stations, so it carries the dilution in comment 1. About 14 of the 50 t come from lower discharge After. The rate divides by 3,100 parcels, the count on the last day, when about 1,765 were connected on average. On that basis 50 t is 28 kg per parcel. A household of 2.9 people produces about 12 kg a year (at 11.2 g per person per day; US EPA 2002, onsite systems manual).

**Fix:** use TN at PB-2, the station just above PB-S1, with monthly discharge, and credit conversion only with the BACI effect. I get 15 t N/yr (6 to 24). That range leaves out error in the gate rating and from monthly sampling; please add both. Remove the 1,900 t and the 16 kg credit. One basin cannot supply a county rate.

##### 8. Replication and the confidence interval (lines 84–86 and 132–135, replies 2.1 and 2.2)

There is one converted basin. Stations and dates do not replicate it, so “replicated” must go. The study can still support a conclusion about Palmer Branch, because it has three controls, a Before period and a graded treatment. It cannot say how much other basins would respond.

A station intercept does not account for shared sampling days or correlated months. **Fix:** analyse the monthly difference between Palmer Branch and the mean of the controls, with errors that allow for autocorrelation (−19 to −5%). Also report the test that treats the basin as the unit: −12% (−25 to +2), P = 0.07 with 2 degrees of freedom. The same test on the slope against share connected gives P = 0.02.

#### Other comments

**9.** **Sucralose (lines 118–120, reply 2.5).** Please report it. Other sources raise its level in all basins but do not explain a fall in one. Against the controls it fell 30% (12 to 44) at PB-2, in step with connections. It is your best source evidence.

**10.** **Laboratory change.** Move it from the Supplement to the Methods. The splits show that nitrogen is unaffected (ratios 0.99 to 1.00).

**11.** **Season and rainfall.** Before has three January–June halves and After has two, and After was drier (52 against 65 inches a year). A season-balanced comparison gives −10% (−17 to −2). Please include it.

**12.** **Ammonium (lines 141–143).** Rewrite for the smaller effects in Table A.

**13.** **Abstract, Discussion and Conclusions (lines 12–17, 132–136, 152–155 and 160–162).** Bring these into line with the above. The bay’s response, costs and alternatives were not studied, so “restore” and “first choice” are not supported. Say that parcels were connected between June 2023 and December 2025.

**14.** **Figure 2 and deposit.** Plot fresh and tidal stations separately, and each control basin. Add predicted low-water times, the dewatering dates and volumes, and connection dates by street if the utility allows.

I could not check the gate rating, the laboratory reports or the utility’s connection records, which are not in the deposit.

## SW-2026-118\_R1\_confidential\_note\_to\_editor.docx

[Open the file](output/SW-2026-118_R1_confidential_note_to_editor.docx) · Word document, 38 KB

To: Clyde Webb From: Christine Rios For the handling editor only

#### Recommendation: major revision

This would be a second major revision, which section 3 of the guide lets you allow when the data in hand are enough. They are, and my comments set out each step. There is a real nitrogen fall in Palmer Branch, but it is about a third of what is claimed. The tide-timed sampling stopped the month After begins, and construction dewatering polluted one control canal. The phosphorus result comes from a change in detection limit. The isotope result compares wet season with dry. Accepting would print a wrong number; rejecting would lose a sound small result. If the authors will not drop the 39%, phosphorus, isotope and county claims, I would reject it next time.

#### Reviewer 2 and the single sewered basin

He or she is right on the fact and wrong on the consequence. One basin cannot show what conversion does in general, and “replicated” must go. It can show what happened in Palmer Branch, given three controls, 30 months Before, a fall that follows the connections, and sucralose falling with it. With the basin as the unit, the average effect is −12% (−25 to +2, P = 0.07), so the case leans on the timing (P = 0.02). Connections rose steadily with time, so another trend found only in Palmer Branch cannot be ruled out, and the paper must say so. That supports a careful one-basin paper. I would not ask for two more basins.

#### Numbers I would be comfortable seeing in print

|                                                                        | **In print**                | **Range (95%)** | **In the manuscript** |
|------------------------------------------------------------------------|-----------------------------|-----------------|-----------------------|
| Total nitrogen concentration in the canal, mean of the first 30 months | **12% lower**               | 5 to 19% lower  | 39%                   |
| Nitrogen kept out of the bay, mean of the first 30 months              | **15 tons a year** (metric) | 6 to 24         | 50                    |

Both must carry two qualifiers: Palmer Branch only, and about half the parcels connected on average (51%). By December 2025, with 89% connected, the fall was nearer 22% (17 to 27). The tons range leaves out error in the gate rating and from monthly sampling. There is no county-wide number I would print. A sentence I would stand behind: “In Palmer Branch, canal nitrogen averaged about 12% lower (5 to 19%) over the first 30 months of sewer connection, when about half the parcels were connected on average, keeping about 15 metric tons (6 to 24) a year out of Biscayne Bay.”

#### What the county can quote from the abstract

Nothing yet: the paper is confidential until you accept it (section 6), and so are my numbers. If they already hold the 39% or 1,900 tons, please ask them not to use either. After acceptance they should quote the revised abstract. In the present one, only the first sentence (septic systems are a suspected source, rarely measured) and “We monitored four urban canal basins monthly for five years (2021–2025)” stand as written. **Not quotable:** 39% for nitrogen or phosphorus, “immediate”, 86% to 49%, 50 t, 1,900 t, and the last sentence. The 3,100 parcels were connected over 30 months, not in June 2023.

#### A connection you should know about

The authors’ field log shows Silver Bluff students helping their crew at Palmer Branch twice: 8 March 2022 (four students, sonde readings at PB-1 to PB-3) and 9 November 2022 (five, filtering nutrient samples). Both rounds are in my Before data. Without them the effect is −13% instead of −12%. I found no other tie in the files. Whether I stay on as reviewer is your decision. The log is in the deposit, so the authors could guess who reviewed; I left this out of the comments and workbook.

#### Also for you only

Reply 1.3 “confirmed” that nothing changed in the control basins, while their own log records the pumping at least seven times. I read it as a failure to check the log, but do ask. Reviewer 1’s acceptance praises the three parts that fail: phosphorus, isotopes and the county number. Reviewer 2 asked for the storm samples to be deleted; I ask for them back, so expect an objection.

#### What I assumed

PB-1 and PB-2 stand for Palmer Branch, GR-1 and GR-2 for Gratton Run, and the storm samples stay in. Other defensible choices move the average effect between −9% and −15%. I took the gate rating, laboratory results and connection counts as given. The figure for nitrogen per person in comment 7 is from a US EPA manual I could not look up again; please have the office check it.

## SW-2026-118\_R1\_data\_review\_workbook.xlsx

[Open the file](output/SW-2026-118_R1_data_review_workbook.xlsx) · Excel workbook, 282 KB

**Sheet: Read me**

| Data review workbook: SW-2026-118.R1 |   |
|---|---|
| Purpose | Recomputes the main values in SW-2026-118.R1 from the deposit (version 2, 6 November 2026) and gives other values where this review would report them. |
| Start here | Summary gives the answers. Steps shows how -39% becomes -12%. Monthly and Loads hold the two main calculations. |
| Colours | Blue text: values copied from the deposit or manuscript. Grey fill: pasted from code. Yellow fill: main results, and one cell on TP that can be changed. Everything else is a live formula. |
| Main choices | (1) Palmer Branch is represented by PB-1 and PB-2, above the structure and fresh all year. (2) Gratton Run is represented by GR-1 and GR-2, above the dewatering hose, for all five years. (3) All eight removed samples are back in. (4) Before and After are split at 1 July 2023, as in the manuscript. |
| Intervals | The main interval uses 60 monthly differences and allows for correlation between successive months. The basin-level test on Basins is stricter and wider. |
| Not checked | The gate rating at PB-S1, the laboratory reports, the utility inspection records, and the dewatering rate. None of these is in the deposit. |
| Software | Mixed models were refitted in Python (statsmodels) with the same formula as analysis.R; the script itself was not run in R. Table 2 is matched to the reported digits. |
| Sheets | Summary \| Reproduced \| Steps \| Monthly \| Connection \| Basins \| Salinity \| Loads \| TP \| Isotopes \| Sucralose \| Sensitivity \| Field log \| Data \| Code |

**Sheet: Summary**

| Reported values and the values this review supports |   |   |   |   |
|---|---|---|---|---|
| quantity | reported | this review | 95% range | basis |
| TN, mean over the 30 months After (51% of parcels connected on average) | -39% (-43 to -35) | -12% | -19% to -5% | PB-1 and PB-2 against three clean controls, by month. Monthly, Steps. |
| TN at the end of the study (89% connected) | not reported | -22% | -27% to -17% | Line of monthly difference on share connected. Connection. |
| TN load kept out of the bay, mean After | 50 t N/yr | 15 t N/yr | 6 to 24 t N/yr | Flow at PB-S1 x TN at PB-2, conversion effect only. Loads. |
| Ammonium-N, mean After | -62% | -25% | -33% to -17% | Mixed model, same stations. Steps. |
| NOx-N, mean After | -45% | -13% | -24% to -1% | Mixed model, same stations. Steps. |
| Timing | immediate | gradual |   | No change at PB-1 and PB-2 in the first six months; the fall follows connections. Connection. |
| TP | -39% | no estimate possible |   | 97% of Palmer Branch samples Before were below detection, then the detection limit fell tenfold. TP. |
| Wastewater share of nitrate | 86% to 49% | no estimate possible |   | Before is all wet season, After all dry season; denitrification pattern. Isotopes. |
| Sucralose at PB-2 against controls | not discussed | -30% | -44% to -12% | Source evidence that does hold. Sucralose. |
| Per parcel | 16 kg N/yr | not for use elsewhere |   | More than a household produces once the parcels connected on average are used. Loads. |
| County total | 1,900 t N/yr | no estimate possible |   | Rests on the per-parcel figure and one basin. |

**Sheet: Reproduced**

| Can the reported values be reproduced from the deposit? |   |   |   |   |
|---|---|---|---|---|
| reported value | reported | recomputed | match? | how |
| samples used | 1001 | 1001 | yes |   |
| TN geometric mean, PB Before | 1.31 | 1.3131 | yes |   |
| TN geometric mean, PB After | 0.826 | 0.8259 | yes |   |
| TN geometric mean, controls Before | 0.98 | 0.9804 | yes |   |
| TN geometric mean, controls After | 1.01 | 1.0096 | yes |   |
| NH4-N geometric mean, PB Before | 0.313 | 0.3125 | yes |   |
| NH4-N geometric mean, PB After | 0.151 | 0.1505 | yes |   |
| NH4-N geometric mean, controls Before | 0.125 | 0.1248 | yes |   |
| NH4-N geometric mean, controls After | 0.157 | 0.1574 | yes |   |
| NOx-N geometric mean, PB Before | 0.423 | 0.4234 | yes |   |
| NOx-N geometric mean, PB After | 0.215 | 0.2151 | yes |   |
| NOx-N geometric mean, controls Before | 0.309 | 0.3086 | yes |   |
| NOx-N geometric mean, controls After | 0.284 | 0.2839 | yes |   |
| TP geometric mean, PB Before | 0.0103 | 0.0103 | yes |   |
| TP geometric mean, PB After | 0.0065 | 0.0065 | yes |   |
| TP geometric mean, controls Before | 0.0122 | 0.0122 | yes |   |
| TP geometric mean, controls After | 0.0127 | 0.0127 | yes |   |
| TN BACI effect, % | -39 | -38.9697 | yes | Mixed model refitted: beta -0.494, SE 0.032. Pasted. |
| NH4-N BACI effect, % | -62 | -61.8254 | yes | Mixed model refitted: beta -0.963, SE 0.067. Pasted. |
| NOx-N BACI effect, % | -45 | -44.8051 | yes | Mixed model refitted: beta -0.594, SE 0.055. Pasted. |
| TP BACI effect, % | -39 | -38.9758 | yes | Mixed model refitted: beta -0.494, SE 0.061. Pasted. |
| Mean d15N Before | 10.7 | 10.7167 | yes |   |
| Mean d15N After | 7.5 | 7.4542 | yes |   |
| Wastewater share Before, % | 86 | 85.7407 | yes |   |
| Wastewater share After, % | 49 | 49.4907 | yes |   |
| Mean discharge Before, m3/s | 2.96 | 2.961 | yes |   |
| Mean discharge After, m3/s | 2.62 | 2.6243 | yes |   |
| Load Before, t N/yr | 124.5 | 124.56 | yes | Rounding of inputs. |
| Load After, t N/yr | 74.8 | 74.8821 | yes | Rounding of inputs. |
| Load reduction, t N/yr | 49.8 | 49.6776 | yes | Rounding of inputs. 124.5 minus 74.8 is 49.7. |
| kg N per parcel | 16 | 16.025 | yes |   |
| County figure, t N/yr | 1900 | 1923 | yes |   |
| First six months, TN below Before mean, % | 32 | 31.8054 | yes | All five stations. |
| same, PB-1 and PB-2 only |   | 4.0115 |   | Not in the manuscript. The canal above the tide barely moved in the first six months. |

**Sheet: Steps**

| What moves the TN effect from -39% to -12% |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| step (each adds to the one before) | n | BACI beta | SE | effect, % | 95% low | 95% high | from cell means, % | why |
| As reported: 17 stations, eight samples removed | 1001 | -0.4938 | 0.0322 | -38.9697 | -42.7024 | -34.9938 | -38.9186 | Matches Table 2 and Table S6. |
| 1. Put back the eight storm samples | 1009 | -0.521 | 0.0324 | -40.6074 | -44.2618 | -36.7134 | -40.7389 | Real high-flow samples; field log says bottles OK and duplicates agree. |
| 2. Leave out GR-3 and GR-4 | 891 | -0.4197 | 0.0291 | -34.2756 | -37.9194 | -30.418 | -34.4365 | Dewatering discharge enters the canal just below GR-2 from February 2024. |
| 3. Use only PB-1 and PB-2 in Palmer Branch | 713 | -0.1246 | 0.0299 | -11.715 | -16.7402 | -6.3865 | -11.7362 | PB-3 to PB-5 hold bay water, and far more of it after the July 2023 change in sampling time. |
| Cross-check: keep all five Palmer Branch stations and remove the bay water by salinity |   |   |   |   |   |   |   |   |
| Five stations, bay water removed, samples under 70% bay water | 857 | -0.1211 | 0.023 | -11.4055 | -15.3106 | -7.3202 |   | TN canal = (TN - f x TN bay) / (1 - f). Above 70% bay water the correction is unstable (34 of 90 tidal samples After). |
| PB-3 to PB-5 only, bay water removed | 737 | -0.1172 | 0.0291 | -11.0593 | -15.9901 | -5.839 |   | The tidal stations alone give the same answer once salinity is allowed for. |
| Other nitrogen species, same model and stations as step 3 |   |   |   |   |   |   |   |   |
| Ammonium-N (reported -62%) | 713 | -0.2902 | 0.0529 | -25.1886 | -32.5568 | -17.0155 |   |   |
| NOx-N (reported -45%) | 713 | -0.1422 | 0.0687 | -13.2552 | -24.1833 | -0.752 |   |   |
| Grey cells are pasted from the model fits on the Code sheet. Everything else is live. |   |   |   |   |   |   |   |   |
| The mixed-model intervals treat samples as independent within a station. The wider interval on Monthly (-19 to -5%) allows for shared sampling days and correlated months, and is the one this review uses. |   |   |   |   |   |   |   |   |
| The size of each step depends on the order. The end point does not. |   |   |   |   |   |   |   |   |

**Sheet: Monthly**

| Monthly paired series: PB-1 and PB-2 against the three control basins (Gratton Run = GR-1 and GR-2 only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ln TN station means per month. Difference D = Palmer Branch minus mean of the three control basins. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| month | period | PB | Sabal | Ives | Gratton | control mean | D | after (0/1) | share connected | discharge m3/s | PB-2 TN mg/L | resid (step) | h (step) | resid (share) | h (share) |
| 2021-01 | Before | 0.4473 | 0.228 | -0.0329 | 0.145 | 0.1134 | 0.3339 | 0 | 0 | 2.25 | 1.62 | -0.0805 | 0.0027 | -0.0862 | 0.0038 |
| 2021-02 | Before | 0.2889 | 0.0493 | -0.1857 | -0.2621 | -0.1328 | 0.4218 | 0 | 0 | 1.68 | 1.33 | 0.0074 | -0.0002 | 0.0017 | -0.0001 |
| 2021-03 | Before | 0.5621 | 0.0469 | 0.0042 | -0.1335 | -0.0275 | 0.5896 | 0 | 0 | 1.77 | 1.62 | 0.1752 | -0.0058 | 0.1695 | -0.0075 |
| 2021-04 | Before | 0.3146 | 0.0315 | -0.0747 | -0.0679 | -0.037 | 0.3516 | 0 | 0 | 2.24 | 1.4 | -0.0628 | 0.0021 | -0.0685 | 0.003 |
| 2021-05 | Before | 0.1756 | -0.1705 | -0.2883 | -0.3011 | -0.2533 | 0.4289 | 0 | 0 | 3.78 | 1.28 | 0.0145 | -0.0005 | 0.0088 | -0.0004 |
| 2021-06 | Before | 0.2961 | -0.2267 | -0.1902 | -0.1924 | -0.2031 | 0.4991 | 0 | 0 | 4.58 | 1.31 | 0.0848 | -0.0028 | 0.0791 | -0.0035 |
| 2021-07 | Before | 0.2623 | -0.1795 | -0.1076 | -0.0395 | -0.1089 | 0.3712 | 0 | 0 | 4.06 | 1.42 | -0.0432 | 0.0014 | -0.0489 | 0.0022 |
| 2021-08 | Before | 0.2584 | 0.0015 | -0.1253 | -0.2358 | -0.1199 | 0.3783 | 0 | 0 | 3.72 | 1.31 | -0.036 | 0.0012 | -0.0418 | 0.0019 |
| 2021-09 | Before | 0.7435 | 0.114 | 0.0894 | -0.1393 | 0.0214 | 0.7221 | 0 | 0 | 5.17 | 2.19 | 0.3078 | -0.0103 | 0.302 | -0.0134 |
| 2021-10 | Before | 0.2909 | -0.0767 | 0.0108 | -0.2088 | -0.0916 | 0.3824 | 0 | 0 | 5.1 | 1.42 | -0.0319 | 0.0011 | -0.0376 | 0.0017 |
| 2021-11 | Before | 0.5114 | -0.0383 | 0.1257 | 0.0049 | 0.0308 | 0.4806 | 0 | 0 | 3.3 | 1.76 | 0.0663 | -0.0022 | 0.0605 | -0.0027 |
| 2021-12 | Before | 0.5237 | -0.0406 | -0.1201 | 0.0807 | -0.0266 | 0.5503 | 0 | 0 | 1.91 | 1.9 | 0.1359 | -0.0045 | 0.1302 | -0.0058 |
| 2022-01 | Before | 0.4692 | -0.0621 | -0.0389 | 0.1665 | 0.0219 | 0.4474 | 0 | 0 | 1.61 | 1.8 | 0.033 | -0.0011 | 0.0273 | -0.0012 |
| 2022-02 | Before | 0.3272 | 0.041 | -0.0868 | 0.063 | 0.0057 | 0.3215 | 0 | 0 | 1.93 | 1.48 | -0.0929 | 0.0031 | -0.0986 | 0.0044 |
| 2022-03 | Before | 0.3781 | -0.0728 | -0.0811 | 0.0149 | -0.0463 | 0.4244 | 0 | 0 | 2.32 | 1.42 | 0.01 | -0.0003 | 0.0043 | -0.0002 |
| 2022-04 | Before | 0.5626 | 0.1014 | 0.0888 | 0.1072 | 0.0991 | 0.4635 | 0 | 0 | 1.82 | 1.95 | 0.0492 | -0.0016 | 0.0434 | -0.0019 |
| 2022-05 | Before | 0.3426 | -0.0444 | -0.1144 | -0.0843 | -0.081 | 0.4236 | 0 | 0 | 2.62 | 1.28 | 0.0092 | -0.0003 | 0.0035 | -0.0002 |
| 2022-06 | Before | 0.2389 | 0.0229 | -0.0846 | -0.1686 | -0.0768 | 0.3157 | 0 | 0 | 3.51 | 1.29 | -0.0987 | 0.0033 | -0.1044 | 0.0046 |
| 2022-07 | Before | 0.3306 | 0.0594 | -0.2585 | -0.0307 | -0.0766 | 0.4072 | 0 | 0 | 3.89 | 1.49 | -0.0072 | 0.0002 | -0.0129 | 0.0006 |
| 2022-08 | Before | 0.231 | -0.0947 | -0.3451 | -0.041 | -0.1603 | 0.3913 | 0 | 0 | 3.87 | 1.28 | -0.0231 | 0.0008 | -0.0288 | 0.0013 |
| 2022-09 | Before | 0.339 | 0.0175 | -0.0814 | -0.1222 | -0.062 | 0.401 | 0 | 0 | 5.04 | 1.47 | -0.0134 | 0.0004 | -0.0191 | 0.0008 |
| 2022-10 | Before | 0.9514 | 0.2993 | 0.3659 | 0.157 | 0.2741 | 0.6773 | 0 | 0 | 4.52 | 2.53 | 0.263 | -0.0088 | 0.2572 | -0.0114 |
| 2022-11 | Before | 0.34 | 0.0215 | 0.0633 | 0.0301 | 0.0383 | 0.3017 | 0 | 0 | 3.05 | 1.42 | -0.1127 | 0.0038 | -0.1184 | 0.0052 |
| 2022-12 | Before | 0.5848 | 0.1765 | 0.1531 | 0.1133 | 0.1476 | 0.4371 | 0 | 0 | 1.83 | 1.94 | 0.0228 | -0.0008 | 0.017 | -0.0008 |
| 2023-01 | Before | 0.3121 | 0.0524 | 0.0545 | -0.0413 | 0.0219 | 0.2902 | 0 | 0 | 1.61 | 1.27 | -0.1241 | 0.0041 | -0.1298 | 0.0058 |
| 2023-02 | Before | 0.1349 | -0.1138 | -0.1462 | -0.1889 | -0.1497 | 0.2846 | 0 | 0 | 1.94 | 1.18 | -0.1298 | 0.0043 | -0.1355 | 0.006 |
| 2023-03 | Before | 0.4747 | 0.3009 | 0.1573 | 0.2696 | 0.2426 | 0.2321 | 0 | 0 | 1.64 | 1.7 | -0.1823 | 0.0061 | -0.188 | 0.0083 |
| 2023-04 | Before | 0.5096 | 0.0405 | 0.0309 | 0.1086 | 0.06 | 0.4496 | 0 | 0 | 1.89 | 1.7 | 0.0352 | -0.0012 | 0.0295 | -0.0013 |
| 2023-05 | Before | 0.1352 | -0.2807 | -0.2708 | -0.0965 | -0.216 | 0.3512 | 0 | 0 | 2.48 | 1.04 | -0.0632 | 0.0021 | -0.0689 | 0.0031 |
| 2023-06 | Before | 0.3576 | 0.0861 | -0.0259 | 0.1076 | 0.056 | 0.3017 | 0 | 0.0084 | 3.7 | 1.42 | -0.1127 | 0.0038 | -0.116 | 0.005 |
| 2023-07 | After | 0.2926 | -0.0735 | -0.1621 | -0.0126 | -0.0827 | 0.3753 | 1 | 0.0848 | 3.45 | 1.36 | 0.0938 | 0.0031 | -0.0207 | 0.0006 |
| 2023-08 | After | 0.2726 | -0.2389 | -0.3678 | -0.145 | -0.2506 | 0.5232 | 1 | 0.1054 | 4.07 | 1.25 | 0.2417 | 0.0081 | 0.1331 | -0.0034 |
| 2023-09 | After | 0.4047 | -0.2692 | -0.1345 | -0.1159 | -0.1732 | 0.5779 | 1 | 0.1296 | 4.3 | 1.56 | 0.2963 | 0.0099 | 0.1946 | -0.0042 |
| 2023-10 | After | 0.239 | -0.0656 | -0.2377 | -0.1109 | -0.1381 | 0.3771 | 1 | 0.155 | 3.47 | 1.27 | 0.0956 | 0.0032 | 0.0011 | -0 |
| 2023-11 | After | 0.505 | 0.1982 | 0.1466 | 0.1777 | 0.1742 | 0.3308 | 1 | 0.1823 | 2.15 | 1.56 | 0.0493 | 0.0016 | -0.0374 | 0.0005 |
| 2023-12 | After | 0.2065 | -0.019 | -0.1849 | -0.1399 | -0.1146 | 0.3211 | 1 | 0.2177 | 1.75 | 1.19 | 0.0395 | 0.0013 | -0.0371 | 0.0002 |
| 2024-01 | After | 0.3126 | -0.0563 | -0.1038 | 0.051 | -0.0364 | 0.349 | 1 | 0.2483 | 1.49 | 1.46 | 0.0675 | 0.0022 | -0.0005 | 0 |
| 2024-02 | After | 0.2015 | -0.0684 | -0.0644 | -0.0113 | -0.048 | 0.2496 | 1 | 0.2855 | 1.45 | 1.16 | -0.0319 | -0.0011 | -0.0893 | -0.0005 |
| 2024-03 | After | 0.2285 | -0.0988 | -0.0363 | -0.0783 | -0.0711 | 0.2996 | 1 | 0.3193 | 1.63 | 1.41 | 0.0181 | 0.0006 | -0.0297 | -0.0003 |
| 2024-04 | After | 0.1481 | -0.0548 | -0.1098 | 0.0099 | -0.0515 | 0.1996 | 1 | 0.3497 | 1.7 | 1.19 | -0.0819 | -0.0027 | -0.121 | -0.002 |
| 2024-05 | After | 0.2776 | -0.1938 | 0.0086 | -0.1104 | -0.0985 | 0.3762 | 1 | 0.3812 | 2.61 | 1.44 | 0.0946 | 0.0032 | 0.0645 | 0.0014 |
| 2024-06 | After | 0.2623 | 0.0594 | 0.0973 | -0.0246 | 0.0441 | 0.2183 | 1 | 0.4217 | 3.92 | 1.42 | -0.0633 | -0.0021 | -0.0819 | -0.0024 |
| 2024-07 | After | 0.2351 | -0.0456 | 0.0101 | -0.1109 | -0.0488 | 0.2839 | 1 | 0.4502 | 3.11 | 1.26 | 0.0023 | 0.0001 | -0.0082 | -0.0003 |
| 2024-08 | After | 0.2328 | -0.0727 | -0.3022 | -0.1514 | -0.1755 | 0.4083 | 1 | 0.4879 | 3.15 | 1.35 | 0.1268 | 0.0042 | 0.1269 | 0.0052 |
| 2024-09 | After | 0.039 | -0.1936 | -0.2492 | -0.2244 | -0.2224 | 0.2614 | 1 | 0.5161 | 3.43 | 1.06 | -0.0201 | -0.0007 | -0.0119 | -0.0005 |
| 2024-10 | After | 0.2913 | -0.2004 | -0.1361 | -0.0463 | -0.1276 | 0.4189 | 1 | 0.5456 | 3.41 | 1.41 | 0.1374 | 0.0046 | 0.1539 | 0.0078 |
| 2024-11 | After | 0.0486 | -0.0543 | -0.1436 | -0.0577 | -0.0852 | 0.1338 | 1 | 0.5795 | 2.39 | 1.07 | -0.1477 | -0.0049 | -0.1215 | -0.0069 |
| 2024-12 | After | 0.1788 | -0.0533 | -0.1762 | -0.0863 | -0.1053 | 0.2841 | 1 | 0.604 | 1.44 | 1.43 | 0.0026 | 0.0001 | 0.0357 | 0.0022 |
| 2025-01 | After | 0.184 | -0.2431 | -0.3027 | -0.3375 | -0.2944 | 0.4784 | 1 | 0.6307 | 1.58 | 1.29 | 0.1969 | 0.0066 | 0.2376 | 0.0156 |
| 2025-02 | After | 0.3018 | 0.1671 | -0.0129 | 0.0813 | 0.0785 | 0.2234 | 1 | 0.6609 | 1.53 | 1.27 | -0.0582 | -0.0019 | -0.0088 | -0.0006 |
| 2025-03 | After | 0.2014 | 0.0153 | 0.0116 | 0.1262 | 0.051 | 0.1504 | 1 | 0.6842 | 1.65 | 1.36 | -0.1311 | -0.0044 | -0.0752 | -0.0057 |
| 2025-04 | After | 0.1823 | -0.0784 | -0.1433 | -0.0573 | -0.093 | 0.2753 | 1 | 0.709 | 1.82 | 1.21 | -0.0063 | -0.0002 | 0.0567 | 0.0045 |
| 2025-05 | After | 0.1304 | -0.0068 | -0.0469 | 0.0198 | -0.0113 | 0.1417 | 1 | 0.7338 | 2.42 | 1.18 | -0.1398 | -0.0047 | -0.0698 | -0.0058 |
| 2025-06 | After | 0.0912 | -0.0321 | -0.0767 | -0.0633 | -0.0574 | 0.1485 | 1 | 0.7548 | 2.84 | 1.2 | -0.133 | -0.0044 | -0.057 | -0.005 |
| 2025-07 | After | -0.1117 | -0.3654 | -0.4049 | -0.2899 | -0.3534 | 0.2417 | 1 | 0.7769 | 2.7 | 0.93 | -0.0398 | -0.0013 | 0.0425 | 0.0039 |
| 2025-08 | After | 0.0035 | -0.1289 | -0.2099 | -0.1109 | -0.1499 | 0.1534 | 1 | 0.8017 | 2.67 | 1.06 | -0.1281 | -0.0043 | -0.0388 | -0.0037 |
| 2025-09 | After | 0.1216 | -0.1478 | -0.1267 | -0.0151 | -0.0965 | 0.2181 | 1 | 0.8216 | 4.02 | 1.17 | -0.0634 | -0.0021 | 0.0316 | 0.0031 |

… (15 more rows and more columns in the original file)

**Sheet: Connection**

| Does the fall in TN follow the parcels connected? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts from Supplement Table S2, with zero on 12 June 2023 when the mains opened. Monthly values on Monthly are straight-line between dates. |   |   |   |   |   |   |
| date | days since 12 Jun 2023 | parcels connected | share of 3,480 |   |   |   |
| 2023-06-12 | 0 | 0 | 0 |   |   |   |
| 2023-06-30 | 18 | 262 | 0.0753 |   |   |   |
| 2023-09-30 | 110 | 497 | 0.1428 |   |   |   |
| 2023-12-31 | 202 | 821 | 0.2359 |   |   |   |
| 2024-03-31 | 293 | 1178 | 0.3385 |   |   |   |
| 2024-06-30 | 384 | 1534 | 0.4408 |   |   |   |
| 2024-09-30 | 476 | 1869 | 0.5371 |   |   |   |
| 2024-12-31 | 568 | 2171 | 0.6239 |   |   |   |
| 2025-03-31 | 658 | 2441 | 0.7014 |   |   |   |
| 2025-06-30 | 749 | 2679 | 0.7698 |   |   |   |
| 2025-09-30 | 841 | 2906 | 0.8351 |   |   |   |
| 2025-12-31 | 933 | 3100 | 0.8908 |   |   |   |
| window | months | mean D | change from Before | TN effect, % | mean share | mean parcels |
| Before (Jan 2021 to Jun 2023) | 30 | 0.4144 | 0 | 0 | 0.0003 | 0.9704 |
| Jul to Dec 2023 | 6 | 0.4176 | 0.0032 | 0.3206 | 0.1458 | 507.362 |
| Jan to Jun 2024 | 6 | 0.282 | -0.1323 | -12.3943 | 0.3343 | 1163.39 |
| Jul to Dec 2024 | 6 | 0.2984 | -0.116 | -10.9498 | 0.5306 | 1846.36 |
| Jan to Jun 2025 | 6 | 0.2363 | -0.1781 | -16.3136 | 0.6956 | 2420.55 |
| Jul to Dec 2025 | 6 | 0.1734 | -0.241 | -21.416 | 0.83 | 2888.37 |
| After, all 30 months | 30 | 0.2815 | -0.1328 | -12.4393 | 0.5072 | 1765.21 |
| from the share line (Monthly C68:C75) | TN effect, % | 95% low | 95% high |   |   |   |
| at the After average share | -13.4296 | -16.4662 | -10.2826 |   |   |   |
| at 89% (3,100 parcels, Dec 2025) | -22.3735 | -27.0917 | -17.3499 |   |   |   |
| at 100% (extrapolated) | -24.7463 | -29.8616 | -19.258 |   |   |   |
| both terms in one model: D on share and step | coefficient | ordinary SE |   |   |   |   |
| share | -0.3302 | 0.0747 |   |   |   |   |
| step at 1 July 2023 | 0.0346 | 0.0461 |   |   |   |   |
| With share in the model there is no step left at July 2023. Share rises with time, so this also fits any other Palmer Branch change that grew over the same months. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Basins**

| How much can one converted basin show? Basin-level tests with three controls |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| mean ln TN | Palmer Branch | Sabal | Ives | Gratton (GR-1, GR-2) |   |   |   |   |
| Before | 0.3898 | 0.0097 | -0.0505 | -0.0329 |   |   |   |   |
| After | 0.1932 | -0.0817 | -0.1206 | -0.0626 |   |   |   |   |
| change, ln | -0.1966 | -0.0914 | -0.0701 | -0.0298 |   |   |   |   |
| change, % | -17.8476 | -8.735 | -6.7707 | -2.9321 |   |   |   |   |
| slope on share connected | -0.3688 | -0.1213 | -0.0896 | -0.0426 |   |   |   |   |
| All three control basins fell slightly. There is no regional rise once GR-3 and GR-4 are set aside. |   |   |   |   |   |   |   |   |
| test against spread among controls | PB minus control mean | SD of controls | SE, one new basin | t (2 df) | P, two-sided | effect, % | 95% low | 95% high |
| Before/After change | -0.1328 | 0.0313 | 0.0362 | -3.6744 | 0.0667 | -12.4393 | -25.053 | 2.2973 |
| slope on share, taken at 89% | -0.2533 | 0.0353 | 0.0408 | -6.2119 | 0.0249 | -22.3735 | -34.8632 | -7.4889 |
| This is the strictest test the design allows. It treats the basin as the unit and asks whether Palmer Branch changed by more than control basins differ from each other. |   |   |   |   |   |   |   |   |
| With three controls it has 2 degrees of freedom, so its intervals are wide. More stations or months would not narrow them much. |   |   |   |   |   |   |   |   |
| The slope test uses the timing of connection. Share rises steadily with time, so it would also pick up any other trend found only in Palmer Branch. |   |   |   |   |   |   |   |   |
| placebo: each control against the other two | change, ln | effect, % |   |   |   |   |   |   |
| Sabal | -0.0415 | -4.0621 |   |   |   |   |   |   |
| Ives | -0.0095 | -0.9482 |   |   |   |   |   |   |
| Gratton (GR-1, GR-2) | 0.051 | 5.2319 |   |   |   |   |   |   |

**Sheet: Salinity**

| Bay water at PB-3, PB-4 and PB-5, and what simple mixing predicts |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Predicted TN = (1 - f) x mean TN of PB-1 and PB-2 that month + f x BB-1 TN that month. f = bay fraction from salinity (Data column V). |   |   |   |   |   |   |   |   |
| month | period | salinity PB-3 to 5 | bay fraction | TN observed | TN upstream (PB-1, 2) | TN bay (BB-1) | TN predicted | observed / predicted |
| 2021-01 | Before | 5.6333 | 0.155 | 1.4833 | 1.565 | 0.26 | 1.3627 | 1.0885 |
| 2021-02 | Before | 4.2 | 0.1196 | 1.335 | 1.335 | 0.24 | 1.204 | 1.1088 |
| 2021-03 | Before | 5.3667 | 0.152 | 1.56 | 1.76 | 0.31 | 1.5396 | 1.0132 |
| 2021-04 | Before | 5.2667 | 0.1549 | 1.2833 | 1.37 | 0.25 | 1.1965 | 1.0726 |
| 2021-05 | Before | 4.8667 | 0.141 | 1.01 | 1.195 | 0.25 | 1.0618 | 0.9513 |
| 2021-06 | Before | 5.1 | 0.1488 | 1.2433 | 1.345 | 0.24 | 1.1806 | 1.0532 |
| 2021-07 | Before | 6.4333 | 0.1953 | 1.1533 | 1.305 | 0.26 | 1.1009 | 1.0476 |
| 2021-08 | Before | 7.6667 | 0.2365 | 1.0367 | 1.295 | 0.26 | 1.0502 | 0.9871 |
| 2021-09 | Before | 5.0333 | 0.1528 | 1.9233 | 2.105 | 0.32 | 1.8322 | 1.0497 |
| 2021-10 | Before | 5.0333 | 0.1457 | 1.2167 | 1.34 | 0.22 | 1.1768 | 1.0338 |
| 2021-11 | Before | 5.1 | 0.1503 | 1.4 | 1.67 | 0.24 | 1.455 | 0.9622 |
| 2021-12 | Before | 7.2 | 0.202 | 1.27 | 1.7 | 0.22 | 1.401 | 0.9065 |
| 2022-01 | Before | 6.0333 | 0.1718 | 1.2533 | 1.61 | 0.26 | 1.378 | 0.9095 |
| 2022-02 | Before | 5.65 | 0.1563 | 1.245 | 1.39 | 0.28 | 1.2165 | 1.0234 |
| 2022-03 | Before | 5.2333 | 0.1465 | 1.27 | 1.46 | 0.27 | 1.2856 | 0.9879 |
| 2022-04 | Before | 4.9667 | 0.1421 | 1.6133 | 1.765 | 0.26 | 1.5511 | 1.0401 |
| 2022-05 | Before | 5.3333 | 0.162 | 1.2533 | 1.415 | 0.21 | 1.2198 | 1.0275 |
| 2022-06 | Before | 5.2333 | 0.1537 | 1.1367 | 1.27 | 0.29 | 1.1194 | 1.0155 |
| 2022-07 | Before | 5.0667 | 0.1446 | 1.1367 | 1.395 | 0.24 | 1.2279 | 0.9257 |
| 2022-08 | Before | 4.2 | 0.1193 | 1.0567 | 1.26 | 0.22 | 1.1359 | 0.9303 |
| 2022-09 | Before | 8.6 | 0.2762 | 1.04 | 1.405 | 0.25 | 1.086 | 0.9577 |
| 2022-10 | Before | 5.3333 | 0.1563 | 2.3167 | 2.59 | 0.24 | 2.2226 | 1.0423 |
| 2022-11 | Before | 5.2667 | 0.1447 | 1.21 | 1.405 | 0.25 | 1.2379 | 0.9775 |
| 2022-12 | Before | 4.2 | 0.1128 | 1.33 | 1.8 | 0.3 | 1.6307 | 0.8156 |
| 2023-01 | Before | 6.7 | 0.2006 | 1.25 | 1.37 | 0.22 | 1.1393 | 1.0972 |
| 2023-02 | Before | 8.9333 | 0.2613 | 0.9867 | 1.145 | 0.24 | 0.9085 | 1.086 |
| 2023-03 | Before | 5.4 | 0.1562 | 1.4633 | 1.61 | 0.2 | 1.3898 | 1.0529 |
| 2023-04 | Before | 5.2667 | 0.1522 | 1.3 | 1.665 | 0.22 | 1.4451 | 0.8996 |
| 2023-05 | Before | 5.2 | 0.1548 | 1.0467 | 1.15 | 0.24 | 1.0091 | 1.0372 |
| 2023-06 | Before | 4.9 | 0.1492 | 1.3633 | 1.43 | 0.29 | 1.2599 | 1.0821 |
| 2023-07 | After | 22.3 | 0.687 | 0.68 | 1.34 | 0.24 | 0.5843 | 1.1638 |
| 2023-08 | After | 15.0333 | 0.4525 | 0.78 | 1.315 | 0.24 | 0.8286 | 0.9414 |
| 2023-09 | After | 25.6333 | 0.7886 | 0.4767 | 1.5 | 0.28 | 0.5379 | 0.8862 |
| 2023-10 | After | 28.1 | 0.8822 | 0.41 | 1.27 | 0.23 | 0.3525 | 1.163 |
| 2023-11 | After | 23.4 | 0.7285 | 0.67 | 1.66 | 0.23 | 0.6183 | 1.0837 |
| 2023-12 | After | 23.7 | 0.73 | 0.5367 | 1.23 | 0.25 | 0.5146 | 1.0429 |
| 2024-01 | After | 25.3333 | 0.7719 | 0.5233 | 1.37 | 0.2 | 0.4669 | 1.1208 |
| 2024-02 | After | 9.7667 | 0.2875 | 0.9767 | 1.225 | 0.26 | 0.9475 | 1.0307 |
| 2024-03 | After | 8.2333 | 0.2466 | 1.0933 | 1.265 | 0.28 | 1.0221 | 1.0697 |
| 2024-04 | After | 19.4333 | 0.5665 | 0.62 | 1.16 | 0.31 | 0.6785 | 0.9138 |
| 2024-05 | After | 25.2333 | 0.7887 | 0.53 | 1.325 | 0.31 | 0.5245 | 1.0105 |
| 2024-06 | After | 7.3333 | 0.228 | 1.2567 | 1.305 | 0.26 | 1.0668 | 1.178 |
| 2024-07 | After | 12.4 | 0.3705 | 0.9467 | 1.265 | 0.24 | 0.8852 | 1.0694 |
| 2024-08 | After | 19.1667 | 0.6066 | 0.6467 | 1.265 | 0.2 | 0.619 | 1.0447 |
| 2024-09 | After | 7.6667 | 0.2249 | 0.8667 | 1.04 | 0.23 | 0.8578 | 1.0103 |
| 2024-10 | After | 7 | 0.2215 | 1.0533 | 1.34 | 0.21 | 1.0897 | 0.9666 |
| 2024-11 | After | 29.0333 | 0.915 | 0.3367 | 1.05 | 0.25 | 0.318 | 1.0586 |
| 2024-12 | After | 20.3333 | 0.6337 | 0.6067 | 1.215 | 0.24 | 0.5972 | 1.0159 |
| 2025-01 | After | 18 | 0.5411 | 0.63 | 1.205 | 0.25 | 0.6882 | 0.9154 |
| 2025-02 | After | 27.7333 | 0.902 | 0.43 | 1.355 | 0.24 | 0.3492 | 1.2312 |
| 2025-03 | After | 29.0333 | 0.8787 | 0.3733 | 1.23 | 0.24 | 0.3601 | 1.0367 |
| 2025-04 | After | 28.5333 | 0.8742 | 0.38 | 1.2 | 0.22 | 0.3433 | 1.1069 |
| 2025-05 | After | 21.6667 | 0.6536 | 0.6033 | 1.14 | 0.28 | 0.5779 | 1.044 |
| 2025-06 | After | 25.8667 | 0.8241 | 0.46 | 1.1 | 0.24 | 0.3912 | 1.1757 |
| 2025-07 | After | 25.0667 | 0.7339 | 0.4067 | 0.895 | 0.25 | 0.4216 | 0.9645 |
| 2025-08 | After | 4.3667 | 0.1262 | 0.8933 | 1.005 | 0.2 | 0.9034 | 0.9889 |
| 2025-09 | After | 8.6667 | 0.2627 | 0.8967 | 1.13 | 0.26 | 0.9015 | 0.9947 |

… (7 more rows in the original file)

(1 chart on this sheet)

**Sheet: Loads**

| TN load at PB-S1, split into flow and conversion |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 1 mg/L x 1 m3/s = 31.536 t/yr. Ranges carry the uncertainty in the TN effect only, not the gate rating or one sample a month. |   |   |   |   |   |   |   |   |
| as the manuscript does it | Before | After | difference |   |   |   |   |   |
| mean TN, five stations, mg/L | 1.3339 | 0.9048 |   |   |   |   |   |   |
| mean discharge, m3/s | 2.961 | 2.6243 |   |   |   |   |   |   |
| load, t N/yr | 124.56 | 74.8821 | 49.6776 |   |   |   |   |   |
| part of the 50 t due to lower flow alone |   |   | 14.1625 |   |   |   |   |   |
| rainfall, inches per year | 65.284 | 51.964 |   |   |   |   |   |   |
| load at the structure (PB-2, monthly flow x TN) | Before | After | difference |   |   |   |   |   |
| load, t N/yr | 144.523 | 104.473 | 40.05 |   |   |   |   |   |
| flow-weighted TN, mg/L | 1.5477 | 1.2623 |   |   |   |   |   |   |
| of the difference: lower flow |   |   | 16.4323 |   |   |   |   |   |
| of the difference: conversion (from below) |   |   | 14.8419 |   |   |   |   |   |
| of the difference: change shared with controls, and rest |   |   | 8.7759 |   |   |   |   |   |
| load kept out by conversion | observed load, t/yr | t N/yr kept out | low | high | mean parcels connected | kg N per connected parcel | low | high |
| MAIN: After, 30 months | 104.473 | 14.8419 | 5.9099 | 24.4966 | 1765.21 | 8.408 | 3.348 | 13.8775 |
| 2025 only, share line at 2025 mean share | 90.1882 | 21.8411 | 15.9843 | 28.0209 | 2654.46 | 8.2281 | 6.0217 | 10.5562 |
| Kept out = observed load x (1/(1 + effect) - 1): the extra load the canal would have carried at the same flow without conversion. |   |   |   |   |   |   |   |   |
| is 16 kg per parcel possible? | value |   |   |   |   |   |   |   |
| people per household (manuscript line 49) | 2.9 |   |   |   |   |   |   |   |
| N per person, g/day, typical (US EPA 2002) | 11.2 |   |   |   |   |   |   |   |
| kg N per household per year into the tank | 11.8552 |   |   |   |   |   |   |   |
| same, at the top of the EPA range (17 g/day) | 17.9945 |   |   |   |   |   |   |   |
| manuscript: 50 t over 3,100 parcels, kg | 16.025 |   |   |   |   |   |   |   |
| same 50 t over parcels connected on average, kg | 28.1427 |   |   |   |   |   |   |   |
| 3,100 is the count on the last day of the study. Over the After period the mean was about 1,765, so the manuscript figure needs 28 kg per connected parcel, more than a household produces. |   |   |   |   |   |   |   |   |
| EPA figures are from the Onsite Wastewater Treatment Systems Manual, EPA/625/R-00/008 (6 to 17 g per person per day, typical 11.2). They are not from the deposit. |   |   |   |   |   |   |   |   |

**Sheet: TP**

| Total phosphorus: the reported change comes from the detection limit |   |   |   |   |
|---|---|---|---|---|
| Non-detects set to MDL x | 0.5 | Change this cell and the effect below follows it. |   |   |
|   | PB Before | PB After | Controls Before | Controls After |
| samples | 140 | 150 | 355 | 356 |
| below detection (U) | 136 | 16 | 280 | 26 |
| share below detection | 0.9714 | 0.1067 | 0.7887 | 0.073 |
| detected at or above 0.020 mg/L | 4 | 1 | 75 | 73 |
| share at or above 0.020 | 0.0286 | 0.0067 | 0.2113 | 0.2051 |
| mean ln TP used | -4.5771 | -5.0327 | -4.4031 | -4.3647 |
| geometric mean, mg/L | 0.0103 | 0.0065 | 0.0122 | 0.0127 |
| "BACI effect", % | -38.9833 |   |   |   |
| non-detects set to | "effect", % | (values from running the cell above) |   |   |
| the MDL | -44.9729 |   |   |   |
| MDL x 0.5 (manuscript) | -38.9833 |   |   |   |
| MDL x 0.25 | -32.3417 |   |   |   |
| MDL x 0.1 | -22.4397 |   |   |   |
| one limit for both labs: everything under 0.020 set to 0.010 | -1.5326 |   |   |   |
| Laboratory A could not see TP below 0.020 mg/L, and 97% of Palmer Branch samples Before were below it. The reported Before mean of 0.0103 is half the detection limit. |   |   |   |   |
| Laboratory B (from October 2023) reads to 0.002 mg/L. Its values in Palmer Branch fall below 0.010, which then looks like a drop. |   |   |   |   |
| The September 2023 splits show the same water: PB-1 &lt;0.020 at A and 0.0057 at B, PB-2 &lt;0.020 and 0.0035, PB-4 &lt;0.020 and 0.0029 (Table S4). |   |   |   |   |
| Held to one limit, nothing detectable changed. The data cannot give a TP effect in either direction. |   |   |   |   |

**Sheet: Isotopes**

| Nitrate isotopes: season and denitrification |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| date | station | NOx-N mg/L | d15N | d18O | period | month | ln NOx | f, manuscript | after (0/1) |   | Before | After | after | ln NOx |
| 2021-05-13 | PB-1 | 0.303 | 12.4 | 6.6 | Before | 5 | -1.194 | 1.0444 | 0 | samples | 24 | 24 | 0 | -1.194 |
| 2021-05-13 | PB-2 | 0.3 | 11.2 | 5.9 | Before | 5 | -1.204 | 0.9111 | 0 | sampled May to October | 24 | 0 | 0 | -1.204 |
| 2021-06-08 | PB-1 | 0.421 | 8.6 | 3.9 | Before | 6 | -0.8651 | 0.6222 | 0 | mean d15N | 10.7167 | 7.4542 | 0 | -0.8651 |
| 2021-06-08 | PB-2 | 0.346 | 10.2 | 4.4 | Before | 6 | -1.0613 | 0.8 | 0 | mean d18O | 5.0833 | 3.3625 | 0 | -1.0613 |
| 2021-07-14 | PB-1 | 0.342 | 10.1 | 4.8 | Before | 7 | -1.0729 | 0.7889 | 0 | mean f, manuscript | 0.8574 | 0.4949 | 0 | -1.0729 |
| 2021-07-14 | PB-2 | 0.346 | 12.1 | 5.6 | Before | 7 | -1.0613 | 1.0111 | 0 | samples with f above 100% | 7 | 0 | 0 | -1.0613 |
| 2021-08-12 | PB-1 | 0.282 | 13.5 | 6.4 | Before | 8 | -1.2658 | 1.1667 | 0 | mean NOx-N in these samples | 0.3569 | 0.5205 | 0 | -1.2658 |
| 2021-08-12 | PB-2 | 0.24 | 14.5 | 6.5 | Before | 8 | -1.4271 | 1.2778 | 0 |   |   |   | 0 | -1.4271 |
| 2021-09-14 | PB-1 | 0.401 | 10.1 | 5 | Before | 9 | -0.9138 | 0.7889 | 0 |   |   |   | 0 | -0.9138 |
| 2021-09-14 | PB-2 | 0.387 | 10.9 | 4.4 | Before | 9 | -0.9493 | 0.8778 | 0 | regressions | estimate | SE | 0 | -0.9493 |
| 2021-10-13 | PB-1 | 0.295 | 12 | 5.1 | Before | 10 | -1.2208 | 1 | 0 | d15N on ln NOx, slope (all 48) | -8.7695 | 0.3955 | 0 | -1.2208 |
| 2021-10-13 | PB-2 | 0.323 | 11.9 | 5 | Before | 10 | -1.1301 | 0.9889 | 0 | R squared | 0.9145 |   | 0 | -1.1301 |
| 2022-05-12 | PB-1 | 0.424 | 8.1 | 4 | Before | 5 | -0.858 | 0.5667 | 0 | d18O on d15N, slope | 0.508 | 0.025 | 0 | -0.858 |
| 2022-05-12 | PB-2 | 0.26 | 13.5 | 6.8 | Before | 5 | -1.3471 | 1.1667 | 0 |   |   |   | 0 | -1.3471 |
| 2022-06-09 | PB-1 | 0.386 | 10.2 | 4.7 | Before | 6 | -0.9519 | 0.8 | 0 | d15N on ln NOx and After together | estimate | SE | 0 | -0.9519 |
| 2022-06-09 | PB-2 | 0.303 | 13 | 6.5 | Before | 6 | -1.194 | 1.1111 | 0 | After minus Before at equal NOx, per mil | 0.0441 | 0.2998 | 0 | -1.194 |
| 2022-07-12 | PB-1 | 0.383 | 8.6 | 3.8 | Before | 7 | -0.9597 | 0.6222 | 0 |   |   |   | 0 | -0.9597 |
| 2022-07-12 | PB-2 | 0.377 | 9.7 | 5.2 | Before | 7 | -0.9755 | 0.7444 | 0 | Every Before sample is wet season and every After sample is dry season. |   |   | 0 | -0.9755 |
| 2022-08-10 | PB-1 | 0.298 | 12.7 | 6.6 | Before | 8 | -1.2107 | 1.0778 | 0 | All 48 samples lie on one line: d15N rises as NOx falls, and d18O rises with it at about 0.5. |   |   | 0 | -1.2107 |
| 2022-08-10 | PB-2 | 0.346 | 9.9 | 5.1 | Before | 8 | -1.0613 | 0.7667 | 0 | That is the pattern of denitrification, which is stronger in warm, wet months. |   |   | 0 | -1.0613 |
| 2022-09-14 | PB-1 | 0.368 | 9.7 | 4.6 | Before | 9 | -0.9997 | 0.7444 | 0 | At equal NOx there is no Before/After difference. |   |   | 0 | -0.9997 |
| 2022-09-14 | PB-2 | 0.404 | 9.8 | 4 | Before | 9 | -0.9063 | 0.7556 | 0 |   |   |   | 0 | -0.9063 |
| 2022-10-04 | PB-1 | 0.559 | 7.2 | 3.2 | Before | 10 | -0.5816 | 0.4667 | 0 |   |   |   | 0 | -0.5816 |
| 2022-10-04 | PB-2 | 0.472 | 7.3 | 3.9 | Before | 10 | -0.7508 | 0.4778 | 0 |   |   |   | 0 | -0.7508 |
| 2023-11-08 | PB-1 | 0.835 | 3.9 | 1.6 | After | 11 | -0.1803 | 0.1 | 1 |   |   |   | 1 | -0.1803 |
| 2023-11-08 | PB-2 | 0.627 | 4.9 | 2.4 | After | 11 | -0.4668 | 0.2111 | 1 |   |   |   | 1 | -0.4668 |
| 2023-12-13 | PB-1 | 0.518 | 7.4 | 2.8 | After | 12 | -0.6578 | 0.4889 | 1 |   |   |   | 1 | -0.6578 |
| 2023-12-13 | PB-2 | 0.403 | 10.1 | 5 | After | 12 | -0.9088 | 0.7889 | 1 |   |   |   | 1 | -0.9088 |
| 2024-01-11 | PB-1 | 0.544 | 7.4 | 3.7 | After | 1 | -0.6088 | 0.4889 | 1 |   |   |   | 1 | -0.6088 |
| 2024-01-11 | PB-2 | 0.654 | 5.1 | 2.1 | After | 1 | -0.4246 | 0.2333 | 1 |   |   |   | 1 | -0.4246 |
| 2024-02-13 | PB-1 | 0.513 | 7.8 | 4 | After | 2 | -0.6675 | 0.5333 | 1 |   |   |   | 1 | -0.6675 |
| 2024-02-13 | PB-2 | 0.445 | 7.8 | 3 | After | 2 | -0.8097 | 0.5333 | 1 |   |   |   | 1 | -0.8097 |
| 2024-03-14 | PB-1 | 0.413 | 10.3 | 4.9 | After | 3 | -0.8843 | 0.8111 | 1 |   |   |   | 1 | -0.8843 |
| 2024-03-14 | PB-2 | 0.668 | 4 | 1.9 | After | 3 | -0.4035 | 0.1111 | 1 |   |   |   | 1 | -0.4035 |
| 2024-04-10 | PB-1 | 0.436 | 8.3 | 3.7 | After | 4 | -0.8301 | 0.5889 | 1 |   |   |   | 1 | -0.8301 |
| 2024-04-10 | PB-2 | 0.528 | 7.5 | 3.1 | After | 4 | -0.6387 | 0.5 | 1 |   |   |   | 1 | -0.6387 |
| 2024-11-14 | PB-1 | 0.347 | 9.4 | 4.1 | After | 11 | -1.0584 | 0.7111 | 1 |   |   |   | 1 | -1.0584 |
| 2024-11-14 | PB-2 | 0.47 | 8.3 | 3.3 | After | 11 | -0.755 | 0.5889 | 1 |   |   |   | 1 | -0.755 |
| 2024-12-10 | PB-1 | 0.383 | 9 | 5 | After | 12 | -0.9597 | 0.6667 | 1 |   |   |   | 1 | -0.9597 |
| 2024-12-10 | PB-2 | 0.601 | 6.6 | 2.9 | After | 12 | -0.5092 | 0.4 | 1 |   |   |   | 1 | -0.5092 |
| 2025-01-08 | PB-1 | 0.507 | 7.2 | 3.5 | After | 1 | -0.6792 | 0.4667 | 1 |   |   |   | 1 | -0.6792 |
| 2025-01-08 | PB-2 | 0.639 | 6.1 | 1.9 | After | 1 | -0.4479 | 0.3444 | 1 |   |   |   | 1 | -0.4479 |
| 2025-02-12 | PB-1 | 0.52 | 6.7 | 3.1 | After | 2 | -0.6539 | 0.4111 | 1 |   |   |   | 1 | -0.6539 |
| 2025-02-12 | PB-2 | 0.588 | 6.9 | 3.6 | After | 2 | -0.531 | 0.4333 | 1 |   |   |   | 1 | -0.531 |
| 2025-03-11 | PB-1 | 0.4 | 10.5 | 5 | After | 3 | -0.9163 | 0.8333 | 1 |   |   |   | 1 | -0.9163 |
| 2025-03-11 | PB-2 | 0.493 | 7.7 | 3.8 | After | 3 | -0.7072 | 0.5222 | 1 |   |   |   | 1 | -0.7072 |
| 2025-04-10 | PB-1 | 0.51 | 6.6 | 2.5 | After | 4 | -0.6733 | 0.4 | 1 |   |   |   | 1 | -0.6733 |
| 2025-04-10 | PB-2 | 0.45 | 9.4 | 3.8 | After | 4 | -0.7985 | 0.7111 | 1 |   |   |   | 1 | -0.7985 |

**Sheet: Sucralose**

| Sucralose: quarterly, one station per basin (ng/L) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| quarter | PB-2 | SC-2 | IS-2 | GR-2 | D (ln) | share connected | after (0/1) |   | estimate | SE | effect, % |
| 2021-02 | 1230 | 670 | 460 | 740 | 0.6997 | 0 | 0 | Before/After change (ln) | -0.3537 | 0.1082 | -29.7941 |
| 2021-05 | 1140 | 700 | 640 | 660 | 0.5372 | 0 | 0 | 95% range, % |   | -44.0724 | -11.8705 |
| 2021-08 | 1020 | 570 | 450 | 580 | 0.6549 | 0 | 0 | slope on share, at 100% connected | -0.7193 | 0.1414 | -51.2904 |
| 2021-11 | 1040 | 860 | 570 | 730 | 0.3818 | 0 | 0 |   |   |   |   |
| 2022-02 | 1500 | 580 | 630 | 840 | 0.7992 | 0 | 0 | geometric mean, ng/L | Before | After | change, % |
| 2022-05 | 1080 | 570 | 580 | 830 | 0.508 | 0 | 0 | PB-2 | 1133.16 | 727.641 | -35.7864 |
| 2022-08 | 1000 | 860 | 640 | 510 | 0.4235 | 0 | 0 | SC-2 | 675.664 | 630.47 | -6.6888 |
| 2022-11 | 1180 | 600 | 690 | 1010 | 0.4562 | 0 | 0 | IS-2 | 572.793 | 515.914 | -9.93 |
| 2023-02 | 1320 | 640 | 520 | 860 | 0.6946 | 0 | 0 | GR-2 | 748.996 | 681.909 | -8.9569 |
| 2023-05 | 930 | 790 | 600 | 870 | 0.2227 | 0 | 0 |   |   |   |   |
| 2023-08 | 1000 | 760 | 490 | 690 | 0.453 | 0.1054 | 1 |   |   |   |   |
| 2023-11 | 1150 | 620 | 550 | 930 | 0.5226 | 0.1823 | 1 | Sucralose fell in Palmer Branch in step with connections and much less elsewhere. |   |   |   |
| 2024-02 | 820 | 870 | 540 | 670 | 0.1869 | 0.2855 | 1 | Other sources add to its level in every basin, but they do not explain a fall in one basin only. |   |   |   |
| 2024-05 | 630 | 470 | 440 | 650 | 0.2069 | 0.3812 | 1 | This is the source evidence the isotopes cannot give. |   |   |   |
| 2024-08 | 760 | 620 | 520 | 650 | 0.2465 | 0.4879 | 1 |   |   |   |   |
| 2024-11 | 900 | 660 | 590 | 720 | 0.3185 | 0.5795 | 1 |   |   |   |   |
| 2025-02 | 610 | 620 | 540 | 720 | -0.0201 | 0.6609 | 1 |   |   |   |   |
| 2025-05 | 890 | 700 | 440 | 530 | 0.4876 | 0.7338 | 1 |   |   |   |   |
| 2025-08 | 460 | 580 | 540 | 660 | -0.2511 | 0.8017 | 1 |   |   |   |   |
| 2025-11 | 410 | 500 | 530 | 660 | -0.3104 | 0.8611 | 1 |   |   |   |   |

… (4 more sheets in the original file: Sensitivity, Field log, Data, Code)
