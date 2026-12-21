# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPE\_technical\_report\_template.docx

[Open the file](inputs/CPE_technical_report_template.docx) · Word document, 39 KB

\[Subtitle: type of report, task\]

**Prepared for**

\[Client\]

\[Agreement no.\]

**Prepared by**

Calloway Pryor Environmental, Inc.

601 South Harbor Freeway Plaza, Suite 2300, Los Angeles, CA 90071

\[Authors\]

\[Report no.\]

\[Month year\]

\[DRAFT or FINAL\]

#### House style (delete this page)

**Headings.** Use the built-in Heading 1, 2 and 3. Number them 1, 1.1, 1.1.1. Executive summary and references are not numbered.

**Contents.** Automatic table of contents after the cover. Page numbers must be right when the file goes out.

**Tables.** Number in order. Caption above, style Caption. Text in style Table Text. Source or note below, style Source Note. Repeat the header row if a table breaks over a page.

**Figures.** Number in order. Caption below. Label axes with units. Must read in black and white. Add alt text.

**Every table and figure.** Mention it in the text before it appears.

**Numbers.** Dollars in millions to one decimal. Dollars per trip to the nearest ten cents. Values under \$1 to the nearest cent. Trips in millions to one or two decimals. Percentages to a whole number, or one decimal in tables. Coefficients to three or four decimals. Give the year of the dollars.

**Uncertainty.** Give the 95% interval with any headline estimate, in the form \$42.1 million (95% interval \$33.8 million to \$51.2 million). Use “significant” only for statistical tests.

**Citations.** Author and year in the text. Reference list in alphabetical order, one format throughout. Cite only what the report uses.

**Wording.** Define a technical term where it first appears. Write “we” for the study team. No recommendation beyond the scope of work.

**File name.** Report number, short title, Draft or Final, date as YYYY-MM-DD.

#### Executive summary

\[One page at most.\]

\[Table of contents\]

#### 1 \[First section\]

\[Body text, style Normal.\]

##### 1.1 \[Subsection\]

\[Body text.\]

Table 1. \[Caption\]

| **\[Row label\]** | **\[Column, unit\]** | **\[Column, unit\]** |
|-------------------|----------------------|----------------------|
| \[ \]             | \[ \]                | \[ \]                |

Source: \[ \]. Note: \[ \].

\[Figure\]

Figure 1. \[Caption\]

#### References

\[ \]

#### Appendix A \[Title\]

\[ \]

## Model\_notes\_VK\_2026-03-04.docx

[Open the file](inputs/Model_notes_VK_2026-03-04.docx) · Word document, 39 KB

#### Model notes for the write-up: Santa Monica Bay beach recreation study

Vikram Kelly, 4 March 2026. Goes with results workbook v4.

##### What was done and why

The Authority wants dollar values for two things: losing access to a Bay beach, and having fewer days on which a beach is posted for bacteria. Nobody pays a market price for a beach day, so we infer value from what people give up to get there. The method is a travel cost random utility model of which beach people choose and whether they go at all.

The Authority will set these benefits against project costs in its own capital plan. We were not asked for costs.

##### Survey

- Address-based random sample of Los Angeles County households, drawn and fielded by Fieldline Survey Research (Joseph Long). Mail invitation to a web survey, paper questionnaire to those who had not answered after three weeks. English and Spanish. \$5 prepaid, \$15 on completion.

- Four waves. Each covered one calendar month: June, July, August, September 2024. A fresh 3,400 addresses each time. The adult with the next birthday answered.

- People filled in a trip table (Q5): number of day trips to each of 14 listed beaches in the month. Trips with a night away (Q6) are left out.

- Beaches outside the county (Q7) were 6% of all reported day trips. They are not in the choice set. In the model, a day at one of them counts as a day with no trip.

- Weights are raked to ACS targets. See the Sample sheet. The sample before weighting is older, better off and less Hispanic than the county.

- Nonresponse check: Fieldline sent 1,200 nonrespondents a one-question postcard. 187 came back. The share who had been to the beach in the reference month was lower than among our respondents, and the gap is about two standard errors. We made no adjustment for it. It suggests the trip totals, and every dollar total built on them, are more likely high than low. It does not bear on the per-trip values in the same way.

##### Travel cost

- Round-trip miles × 28.6 cents (fuel 18.6, maintenance and tires 10.0; no insurance or depreciation), plus the summer day parking fee. The sum is divided by the number of adults in the usual party (Q9).

- Plus round-trip time at one third of the hourly wage. Hourly wage = household income / 2,080, using the amount written in or the midpoint of the bracket (Q16). One third is the usual convention (Cesario 1976; Parsons 2017).

- Distances and times from road network software, home block group to main lot, Saturday 10 a.m. departure. Everyone is treated as driving. 4% said they usually come by bus, bike or on foot.

##### Posting days

- From the County ocean water log. The County posts a warning sign when a sample exceeds a state bacteria standard (for enterococcus, 104 per 100 mL in a single sample). The beach stays open. A closure follows a sewage release, and water contact is prohibited. We count a day if any station on the beach was posted or closed.

- The variable is the count for that beach in that month, so it varies over beaches and over the four months.

##### Model

Person n, beach j, day t in month m. Utility of a trip to beach j:

V(njm) = α(j) + β(c) · TC(nj) + β(q) · Posting days(jm)

Utility of taking a trip at all, with z the person and month variables:

U(nm) = γ′z(nm) + λ · ln Σj exp( V(njm) / λ )

Probability of a trip on a given day = exp(U) / (1 + exp(U)). Given a trip, the probability of beach j = exp(V(j)/λ) / Σ exp(V(k)/λ). Utility of staying home is set to zero. Each person has as many choice occasions as there are days in the month (30 or 31).

- Model 1: beach choice only, trip-takers only. Conditional logit. A check on the site-choice part.

- Model 2: the full repeated nested logit. This is the one we report (Morey et al. 1993 is the classic reference for the structure).

- Model 3: Model 2 plus posting days × enters the water (Q8) and × child under 12. Shows who is behind the Model 2 average. Not used for the scenarios.

- Weighted maximum likelihood, standard errors clustered by respondent.

The 13 beach constants soak up everything about a beach that holds still over the summer: sand, waves, pier, facilities, and its usual water quality. That means β(q) comes from month-to-month changes at the same beach, after the county-wide month effect on going at all. Without the constants, a popular beach with a lot of postings would muddy the estimate (Murdock 2006). S7 in the Sensitivity sheet shows the model without them.

##### Welfare

For a change from state 0 to state 1, value per person per day is

CV = \[ ln(1 + exp(U1)) − ln(1 + exp(U0)) \] / ( −β(c) )

(Small and Rosen 1981). Take the weighted mean, multiply by days, sum over the months, multiply by 7.71 million adults. Intervals are from 1,000 draws of the Model 2 coefficients (Krinsky and Robb 1986). They cover estimation error only, not the time-value choice and not nonresponse.

- Loss per trip displaced is what a person loses when their beach is shut but they can still go to another or do something else. For one small beach this model gives close to λ / −β(c), which is \$17.89, whatever the beach. So the near-identical per-trip figures come from the logit form. They are not a finding that all beaches are equally good. Where beaches really differ is in how many trips they get.

- Losses for single beaches do not add up. Each row assumes the other 13 are open. With all 12 Bay beaches shut the nearby substitutes go too, so the loss is larger than the sum of the 12 rows.

- Willingness to pay for a posting day is per trip, for one posting day fewer in that month at the beach visited. It is not the cost of a day when a beach is posted.

##### Scenarios (agreed with Walter Nakamura, November 2025)

- A. Dockweiler shut for 14 days in July. The length is close to what a large sewage release would cause. Other beaches open, posting days unchanged. The model treats the 14 days like any others in July.

- B. Posting days cut by half in every month at the four Bay beaches with the most of them.

- C. No more than two posting days in any month at any Bay beach. Months already at two or fewer stay as they are.

##### Limits to mention

- The wage share for time matters more than any other choice we made. See S1 and S2.

- The posting effect is real in the statistical sense at the 5% level, but only just. Scenario B and C ranges run from almost nothing to about twice the central figure.

- Adult residents on day trips only. No visitors from outside the county, no children, no overnight trips. County lifeguard counts include all of those and count some people more than once, so our per-trip values should not simply be multiplied by lifeguard attendance.

- Recreation value only. No medical costs or lost work from swimming-related illness, no local business revenue, no ecological value. A posting day tells us how people respond to warnings. It is not a measure of health risk. Given et al. (2006) deals with illness costs.

- One summer. Summer 2024 came before the January 2025 Palisades Fire, which changed access, parking and water conditions at Will Rogers and Topanga in particular. We have no survey data from after the fire and made no adjustment. The numbers describe 2024.

- Recall over one month. People may round.

- Model 2 allows no unobserved differences in how often people go, beyond clustering the standard errors.

## SMB\_beach\_model\_results\_v4.xlsx

[Open the file](inputs/SMB_beach_model_results_v4.xlsx) · Excel workbook, 27 KB

**Sheet: ReadMe**

| Santa Monica Bay beach recreation model: results for reporting |   |
|---|---|
| Run v4, 27 Feb 2026, V. Kelly. This is the final run. Everything in the report should come from here. |   |
| Sheet | What it holds |
| Disposition | Survey mailing, returns and cleaning, by wave |
| Sample | Respondent characteristics, unweighted and weighted, against the raking targets |
| Sites | 14 beaches in the choice set: location, parking, posting days, sample trips, travel cost, estimated trips |
| TripStats | Trip-taking by month; make-up of travel cost |
| Coefs | Models 1, 2 and 3, with standard errors. Model 2 is the preferred model |
| WTP | Willingness to pay per trip for one fewer posting day in the month |
| AccessLoss | Loss if a beach is unavailable all season, one beach at a time, and all 12 Bay beaches together |
| Scenarios | Dockweiler 14-day closure; two posting-reduction scenarios |
| Sensitivity | Model 2 re-run under other assumptions |
| Conventions |   |
| Money is 2024 dollars. |   |
| Season = 1 June to 30 September 2024 (122 days). |   |
| Trips = day trips to the 14 beaches by adults (18+) living in households in Los Angeles County (7.71 million adults). |   |
| Standard errors are robust and clustered by respondent. Ranges are 95% intervals, 1,000 Krinsky-Robb draws. |   |
| Losses are shown as positive numbers. |   |
| Figures are unrounded; round in the report. |   |

**Sheet: Disposition**

| Survey disposition by wave (address-based sample, mail push-to-web with paper follow-up) |   |   |   |   |   |
|---|---|---|---|---|---|
|   | June wave | July wave | August wave | September wave | Total |
| Addresses mailed | 3400 | 3400 | 3400 | 3400 | 13600 |
| Returned undeliverable | 271 | 284 | 277 | 286 | 1118 |
| Ineligible (no adult resident, business) | 14 | 11 | 15 | 12 | 52 |
| Completed questionnaires | 556 | 571 | 547 | 540 | 2214 |
| of which web | 389 | 407 | 391 | 384 | 1571 |
| of which paper | 167 | 164 | 156 | 156 | 643 |
| Removed: trip table incomplete | 16 | 15 | 15 | 15 | 61 |
| Removed: home location could not be geocoded | 6 | 5 | 5 | 6 | 22 |
| Removed: more than 30 trips or inconsistent answers | 3 | 4 | 3 | 3 | 13 |
| Analysis sample | 531 | 547 | 524 | 516 | 2118 |
| Response rate | 0.1785 | 0.1839 | 0.176 | 0.1741 | 0.1781 |
| Response rate = completes / (mailed – undeliverable – ineligible). |   |   |   |   |   |
| Each wave asked about trips in the calendar month just ended. |   |   |   |   |   |
| Nonresponse postcard (Fieldline, Oct–Nov 2024) |   |   |   |   |   |
|   | Count | Share |   |   |   |
| Postcards sent to nonrespondents | 1200 |   |   |   |   |
| Returned | 187 | 0.1558 |   |   |   |
| Took at least one beach trip in the reference month | 68 | 0.3636 |   |   |   |

**Sheet: Sample**

| Analysis sample (n = 2,118), unweighted and weighted |   |   |   |
|---|---|---|---|
| Characteristic | Unweighted | Weighted | County adult target |
| Age 18–34 | 0.2347 | 0.305 | 0.305 |
| Age 35–54 | 0.3711 | 0.35 | 0.35 |
| Age 55 and over | 0.3942 | 0.345 | 0.345 |
| Household income under \$60,000 | 0.2573 | 0.345 | 0.345 |
| Household income \$60,000–\$124,999 | 0.3636 | 0.335 | 0.335 |
| Household income \$125,000 or more | 0.3791 | 0.32 | 0.32 |
| Child under 12 at home | 0.2668 | 0.29 | 0.29 |
| Hispanic or Latino | 0.305 | 0.46 | 0.46 |
| San Fernando / Santa Clarita | 0.1926 | 0.2 | 0.2 |
| Westside / Malibu | 0.1048 | 0.07 | 0.07 |
| Central LA | 0.119 | 0.12 | 0.12 |
| South LA | 0.0633 | 0.1 | 0.1 |
| South Bay / Harbor | 0.1468 | 0.11 | 0.11 |
| Gateway / Long Beach | 0.1525 | 0.16 | 0.16 |
| San Gabriel Valley / Pomona | 0.1917 | 0.2 | 0.2 |
| Antelope Valley | 0.0293 | 0.04 | 0.04 |
| Usually enters the water (Q8) | 0.4145 | 0.4263 | n/a |
| Took at least one beach trip in reference month | 0.4339 | 0.4402 | n/a |
| Weights |   |   |   |
| Minimum | 0.4124 |   |   |
| Maximum | 3.8477 |   |   |
| Design effect from weighting | 1.225 |   |   |
| Mean household income, weighted (\$) | 103117 |   |   |
| Mean adults in usual party, weighted (Q9) | 1.9336 |   |   |
| Raked to age, household income, child at home, ethnicity and region. Targets: ACS 2019–2023, adults in households. |   |   |   |

**Sheet: Sites**

| Beaches in the choice set |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Beach | In Bay? | Latitude | Longitude | Parking, summer day (\$) | Posting days Jun | Posting days Jul | Posting days Aug | Posting days Sep | Posting days season | Sample trips | Mean one-way miles, trips taken | Mean travel cost, trips taken (\$) | Estimated trips, season (million) |
| Leo Carrillo | Yes | 34.045 | -118.935 | 12 | 2 | 0 | 3 | 1 | 6 | 18 | 44.7165 | 44.6048 | 0.3048 |
| Zuma | Yes | 34.015 | -118.822 | 12 | 0 | 1 | 0 | 2 | 3 | 65 | 40.4015 | 44.1421 | 0.9918 |
| Malibu Surfrider | Yes | 34.035 | -118.678 | 13 | 14 | 9 | 17 | 11 | 51 | 42 | 30.6493 | 36.2743 | 0.6909 |
| Topanga | Yes | 34.038 | -118.582 | 10 | 11 | 5 | 8 | 13 | 37 | 60 | 26.0325 | 33.9348 | 0.8601 |
| Will Rogers | Yes | 34.03 | -118.525 | 12 | 6 | 9 | 2 | 7 | 24 | 105 | 21.5286 | 32.0358 | 1.582 |
| Santa Monica | Yes | 34.008 | -118.498 | 12 | 12 | 19 | 8 | 15 | 54 | 224 | 20.0027 | 34.3992 | 3.1312 |
| Venice | Yes | 33.985 | -118.473 | 11 | 3 | 7 | 1 | 5 | 16 | 272 | 19.8413 | 32.6127 | 3.9361 |
| Dockweiler | Yes | 33.93 | -118.437 | 10 | 4 | 2 | 9 | 3 | 18 | 157 | 19.4033 | 30.5908 | 2.3139 |
| Manhattan | Yes | 33.885 | -118.411 | 9 | 1 | 3 | 0 | 2 | 6 | 255 | 18.4099 | 30.8959 | 3.6672 |
| Hermosa | Yes | 33.862 | -118.401 | 8 | 2 | 0 | 4 | 1 | 7 | 182 | 20.1114 | 30.7258 | 2.8655 |
| Redondo | Yes | 33.84 | -118.391 | 8 | 13 | 6 | 10 | 16 | 45 | 126 | 18.1496 | 29.3005 | 1.808 |
| Torrance | Yes | 33.815 | -118.391 | 8 | 1 | 2 | 0 | 3 | 6 | 103 | 20.1369 | 28.6604 | 1.6224 |
| Cabrillo | No | 33.709 | -118.283 | 6 | 10 | 16 | 12 | 7 | 45 | 52 | 27.739 | 32.8954 | 0.7752 |
| Long Beach City | No | 33.765 | -118.17 | 6 | 8 | 4 | 12 | 6 | 30 | 155 | 21.5473 | 29.1969 | 2.4797 |
| All 14 |   |   |   |   | 87 | 83 | 86 | 92 | 348 | 1816 | 21.5307 | 32.0984 | 27.0287 |
| 12 Bay beaches |   |   |   |   | 69 | 63 | 62 | 79 | 273 | 1609 |   |   | 23.7739 |
| Estimated trips, all 14: 95% interval 25.5 to 29.4 million. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Posting days = days in the month with a bacteria posting or a closure at any sampling station on the beach (County ocean water log). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cabrillo and Long Beach City are outside the Authority's area. They are in the model as substitutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample trips are unweighted counts; miles, cost and estimated trips are weighted. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TripStats**

| Trip-taking and travel cost |   |   |   |   |
|---|---|---|---|---|
| Month | n | Took 1+ trip, unweighted | Took 1+ trip, weighted | Mean trips per adult, weighted |
| June | 531 | 0.4501 | 0.4568 | 0.8075 |
| July | 547 | 0.4808 | 0.4887 | 1.1123 |
| August | 524 | 0.4447 | 0.4594 | 0.9661 |
| September | 516 | 0.3566 | 0.3559 | 0.6198 |
| All waves | 2118 | 0.4339 | 0.4402 | 0.8767 |
| Mean cost per trip taken, per adult, weighted | \$ |   |   |   |
| Vehicle operating | 6.9273 |   |   |   |
| Parking | 5.4999 |   |   |   |
| Travel time | 19.6712 |   |   |   |
| Total travel cost | 32.0984 |   |   |   |
| Other |   |   |   |   |
| One-way miles | 21.5307 |   |   |   |
| One-way minutes | 46.9954 |   |   |   |
| Trips in sample | 1816 |   |   |   |
| Respondents with 1+ trip | 919 |   |   |   |

**Sheet: Coefs**

| Model estimates (weighted) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Variable | Model 1 coef | Model 1 s.e. | Model 1 p | Model 2 coef | Model 2 s.e. | Model 2 p | Model 3 coef | Model 3 s.e. | Model 3 p |
| Travel cost (\$) | -0.0579 | 0.0034 | 0 | -0.0371 | 0.0031 | 0 | -0.0371 | 0.0031 | 0 |
| Posting days in month | -0.0209 | 0.0099 | 0.0359 | -0.0137 | 0.0067 | 0.0402 | -0.0007 | 0.0079 | 0.9318 |
| Posting days × usually enters the water | – | – | – | – | – | – | -0.018 | 0.0074 | 0.0157 |
| Posting days × child under 12 at home | – | – | – | – | – | – | -0.0115 | 0.0079 | 0.143 |
| Beach constant: Leo Carrillo | -1.0971 | 0.3014 | 0.0003 | -0.7732 | 0.2318 | 0.0009 | -0.7652 | 0.2311 | 0.0009 |
| Beach constant: Zuma | -0.3075 | 0.2094 | 0.1419 | -0.2397 | 0.1433 | 0.0946 | -0.2361 | 0.1431 | 0.099 |
| Beach constant: Malibu Surfrider | -0.9225 | 0.1956 | 0 | -0.6388 | 0.1462 | 0 | -0.6331 | 0.1456 | 0 |
| Beach constant: Topanga | -1.2167 | 0.1628 | 0 | -0.8202 | 0.1371 | 0 | -0.8128 | 0.1363 | 0 |
| Beach constant: Will Rogers | -0.7775 | 0.1497 | 0 | -0.5197 | 0.113 | 0 | -0.5148 | 0.1129 | 0 |
| Beach constant: Venice | -0.0498 | 0.133 | 0.7081 | -0.0266 | 0.0879 | 0.7622 | -0.0248 | 0.0879 | 0.7775 |
| Beach constant: Dockweiler | -0.6244 | 0.1395 | 0 | -0.4041 | 0.1004 | 0.0001 | -0.3994 | 0.1002 | 0.0001 |
| Beach constant: Manhattan | -0.2521 | 0.1534 | 0.1003 | -0.1561 | 0.1013 | 0.1232 | -0.1563 | 0.1013 | 0.1228 |
| Beach constant: Hermosa | -0.5071 | 0.1555 | 0.0011 | -0.325 | 0.1066 | 0.0023 | -0.323 | 0.1065 | 0.0024 |
| Beach constant: Redondo | -0.7547 | 0.1284 | 0 | -0.4912 | 0.0999 | 0 | -0.4846 | 0.0995 | 0 |
| Beach constant: Torrance | -0.9615 | 0.1735 | 0 | -0.6298 | 0.1307 | 0 | -0.6279 | 0.1306 | 0 |
| Beach constant: Cabrillo | -1.206 | 0.1731 | 0 | -0.8022 | 0.1441 | 0 | -0.7958 | 0.1435 | 0 |
| Beach constant: Long Beach City | -0.4154 | 0.1283 | 0.0012 | -0.2715 | 0.0859 | 0.0016 | -0.2644 | 0.0857 | 0.002 |
| Nesting parameter (λ) | – | – | – | 0.6629 | 0.0686 | 0 | 0.6603 | 0.0686 | 0 |
| Take a trip: constant | – | – | – | -3.4281 | 0.1559 | 0 | -3.4999 | 0.1608 | 0 |
| Take a trip: July | – | – | – | 0.3319 | 0.1017 | 0.0011 | 0.3311 | 0.1017 | 0.0011 |
| Take a trip: August | – | – | – | 0.1737 | 0.1022 | 0.0891 | 0.1738 | 0.1022 | 0.0892 |
| Take a trip: September | – | – | – | -0.2158 | 0.1188 | 0.0693 | -0.2159 | 0.1187 | 0.069 |
| Take a trip: Age 35–54 | – | – | – | -0.0078 | 0.092 | 0.9321 | -0.0085 | 0.0921 | 0.926 |
| Take a trip: Age 55 and over | – | – | – | -0.4687 | 0.0956 | 0 | -0.4693 | 0.0955 | 0 |
| Take a trip: ln(household income / \$90,000) | – | – | – | 0.3103 | 0.0702 | 0 | 0.3102 | 0.0703 | 0 |
| Take a trip: Child under 12 at home | – | – | – | 0.0133 | 0.0882 | 0.8804 | 0.0779 | 0.0967 | 0.4204 |
| Take a trip: Usually enters the water | – | – | – | 0.4008 | 0.0764 | 0 | 0.5024 | 0.0864 | 0 |
| Fit | Model 1 | Model 2 | Model 3 |   |   |   |   |   |   |
| Structure | Conditional logit, site choice only | Repeated nested logit, trip and site | As Model 2, posting effect varies |   |   |   |   |   |   |
| Respondents | 919 | 2118 | 2118 |   |   |   |   |   |   |
| Trips | 1816 | 1816 | 1816 |   |   |   |   |   |   |
| Log pseudo-likelihood | -4407.69 | -12409 | -12403.1 |   |   |   |   |   |   |
| Log pseudo-likelihood, equal shares | -4900.53 | – | – |   |   |   |   |   |   |
| McFadden pseudo-R² | 0.1006 | – | – |   |   |   |   |   |   |
| Wald test, two interactions = 0: chi-sq (2) | – | – | 8.1568 |   |   |   |   |   |   |
| p-value | – | – | 0.0169 |   |   |   |   |   |   |
| Santa Monica is the base beach. June, age 18–34, no child, stays out of the water are the base categories. |   |   |   |   |   |   |   |   |   |
| Model 2 and 3 travel cost, posting and beach constants are on the trip-utility scale. Divide by λ to compare with Model 1. |   |   |   |   |   |   |   |   |   |
| λ is tested against 1 (no nesting) as well as 0: Model 2, t = 4.91 for λ = 1. |   |   |   |   |   |   |   |   |   |
| Model 1 log-likelihood covers site choice only, so it cannot be compared with Models 2 and 3. |   |   |   |   |   |   |   |   |   |

**Sheet: WTP**

| Willingness to pay per trip for one fewer posting day in the month at the beach visited (2024 \$) |   |   |   |   |
|---|---|---|---|---|
| Estimate | WTP | s.e. (delta) | 95% low | 95% high |
| Model 1, all trips | 0.3604 | 0.1735 | 0.0476 | 0.7199 |
| Model 2, all adults (preferred) | 0.3688 | 0.1788 | 0.0032 | 0.731 |
| Model 3, stays out of water, no child under 12 | 0.0182 | 0.2124 | -0.3823 | 0.4377 |
| Model 3, enters water, no child under 12 | 0.5029 | 0.2118 | 0.1175 | 0.8821 |
| Model 3, stays out of water, child under 12 | 0.3296 | 0.256 | -0.1447 | 0.8516 |
| Model 3, enters water, child under 12 | 0.8144 | 0.2469 | 0.3566 | 1.364 |
| WTP = posting coefficient / travel cost coefficient. Unit: dollars, per trip, per posting day in that month. |   |   |   |   |
| Model 3 rows add the interaction terms that apply to each group. |   |   |   |   |

**Sheet: AccessLoss**

| Loss from losing access for the whole season (2024 \$) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Beach unavailable | Estimated trips, season (million) | Loss, season (\$ million) | 95% low | 95% high | Loss per trip displaced (\$) | 95% low | 95% high |
| Leo Carrillo | 0.3048 | 5.4709 | 3.284 | 9.2569 | 17.9517 | 15.905 | 19.9229 |
| Zuma | 0.9918 | 17.9319 | 13.0685 | 24.0774 | 18.0805 | 16.0542 | 20.0272 |
| Malibu Surfrider | 0.6909 | 12.444 | 8.4507 | 18.409 | 18.0104 | 15.9532 | 19.9601 |
| Topanga | 0.8601 | 15.5036 | 11.2468 | 21.263 | 18.025 | 15.9754 | 19.9778 |
| Will Rogers | 1.582 | 28.6725 | 22.1754 | 36.5446 | 18.1242 | 16.0751 | 20.0622 |
| Santa Monica | 3.1312 | 57.4358 | 46.2488 | 69.5444 | 18.3433 | 16.2838 | 20.2763 |
| Venice | 3.9361 | 72.5763 | 59.9152 | 85.9205 | 18.4386 | 16.3965 | 20.3514 |
| Dockweiler | 2.3139 | 42.0774 | 33.7909 | 51.2351 | 18.1843 | 16.1392 | 20.1384 |
| Manhattan | 3.6672 | 67.4296 | 54.528 | 80.9692 | 18.3871 | 16.3593 | 20.3427 |
| Hermosa | 2.8655 | 52.4005 | 42.3589 | 65.3406 | 18.2867 | 16.218 | 20.2288 |
| Redondo | 1.808 | 32.8034 | 26.126 | 41.6331 | 18.1438 | 16.0873 | 20.1039 |
| Torrance | 1.6224 | 29.3975 | 21.9243 | 37.2801 | 18.1202 | 16.0658 | 20.0676 |
| Cabrillo | 0.7752 | 13.9579 | 9.9921 | 19.4118 | 18.0059 | 15.9488 | 19.9588 |
| Long Beach City | 2.4797 | 45.6053 | 36.1255 | 55.5079 | 18.3917 | 16.4028 | 20.2928 |
| All 12 Bay sites at once | 23.7739 | 567.716 | 510.384 | 649.674 | 23.8798 | 21.7317 | 26.533 |
| Rows 1–14: that beach alone is unavailable and the other 13 stay open. Last row: all 12 Bay beaches unavailable, Cabrillo and Long Beach City open. |   |   |   |   |   |   |   |
| Loss per trip displaced = season loss / season trips to the beach or beaches that become unavailable. |   |   |   |   |   |   |   |

**Sheet: Scenarios**

| Scenario results (2024 \$) |   |   |   |
|---|---|---|---|
| A. Dockweiler closed 14 days in July (spill-type closure) |   |   |   |
| Measure | Estimate | 95% low | 95% high |
| Loss (\$ million) | 6.3973 | 4.966 | 7.9822 |
| Trips displaced (thousand) | 351.382 | 280.846 | 434.462 |
| Not taken at all (thousand) | 225.95 | 164.431 | 294.481 |
| Moved to another beach (thousand) | 125.432 | 79.2208 | 185.461 |
| Loss per trip displaced (\$) | 18.2061 | 16.1486 | 20.1693 |
| B and C. Fewer posting days, June to September |   |   |   |
| Measure | Estimate | 95% low | 95% high |
| B. Posting days halved at Santa Monica, Malibu Surfrider, Redondo and Topanga: benefit (\$ million) | 14.9599 | 0.1454 | 30.7648 |
| B. Added trips, all beaches (million) | 0.532 | 0.0052 | 1.076 |
| C. No more than 2 posting days a month at any Bay beach: benefit (\$ million) | 35.0041 | 0.3306 | 73.0647 |
| C. Added trips, all beaches (million) | 1.2437 | 0.0119 | 2.5826 |
| Posting days, season, 12 Bay beaches | Baseline | Scenario |   |
| B | 273 | 179.5 |   |
| C | 273 | 78 |   |
| B beaches are the four Bay beaches with the most posting days in the 2024 season (see Sites). |   |   |   |
| Benefits are gross. Project costs are not part of this study. |   |   |   |

**Sheet: Sensitivity**

| Model 2 re-run under other assumptions |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run | Respondents | Trips | Travel cost coef | s.e. | Posting coef | s.e. | λ | s.e. | WTP per posting day (\$) | s.e. | Loss per trip displaced, Santa Monica closed all season (\$) | Season loss, Santa Monica closed (\$ million) |
| S0  Model 2 as reported (time at 1/3 of wage) | 2118 | 1816 | -0.0371 | 0.0031 | -0.0137 | 0.0067 | 0.6629 | 0.0686 | 0.3688 | 0.1788 | 18.3433 | 57.4358 |
| S1  Time valued at zero | 2118 | 1816 | -0.0566 | 0.0062 | -0.0065 | 0.0036 | 0.3496 | 0.042 | 0.1143 | 0.0619 | 6.4646 | 20.4481 |
| S2  Time at 1/2 of wage | 2118 | 1816 | -0.0281 | 0.0024 | -0.0143 | 0.0069 | 0.6911 | 0.0726 | 0.5091 | 0.2459 | 25.1897 | 78.8318 |
| S3  Vehicle and parking cost not split among adults | 2118 | 1816 | -0.0312 | 0.0028 | -0.0138 | 0.0068 | 0.6799 | 0.0753 | 0.4427 | 0.2172 | 22.2929 | 69.8034 |
| S4  Drop respondents with 10+ trips in month | 2111 | 1734 | -0.0356 | 0.0029 | -0.0144 | 0.0064 | 0.6408 | 0.0665 | 0.4036 | 0.1798 | 18.4802 | 54.4447 |
| S5  Drop respondents living within 2 miles of a site | 2066 | 1752 | -0.0373 | 0.0031 | -0.0125 | 0.0068 | 0.6686 | 0.0707 | 0.334 | 0.1818 | 18.3583 | 57.4529 |
| S6  Unweighted | 2118 | 1816 | -0.0366 | 0.0028 | -0.0102 | 0.006 | 0.6704 | 0.0643 | 0.279 | 0.1638 | 18.8392 | 61.2797 |
| S7  No site constants | 2118 | 1816 | -0.0366 | 0.003 | -0.0156 | 0.0037 | 0.5783 | 0.0557 | 0.4266 | 0.0962 | 16.1057 | 28.5906 |
| S0 is the reported model. Every other run changes one thing only. |   |   |   |   |   |   |   |   |   |   |   |   |
| S7 drops the 13 beach constants (log pseudo-likelihood -12533.1 against -12409.0). |   |   |   |   |   |   |   |   |   |   |   |   |

## SOW\_extract\_Task\_5.pdf

[Open the file](inputs/SOW_extract_Task_5.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SBSA-24-031, Exhibit A (extract)
Page 1
Santa Monica Bay Shoreline Authority
Professional Services Agreement SBSA-24-031
Exhibit A, Scope of Work (extract: Background and Task 5)
Consultant: Calloway Pryor Environmental, Inc.   Effective 8 April 2024, amended 18 November 2025
(Task 5 scenarios and schedule)
1. Background
The Santa Monica Bay Shoreline Authority is a joint powers authority of the County and the cities that
border the Bay. It was formed in 2009. It pays for projects that keep polluted runoff off the beaches, mainly
diversions that send dry-weather flow from storm drains to the sewer, and for replacing aging outfall
structures. Its area runs from Leo Carrillo in the north to Torrance in the south and takes in twelve public
beaches.
The Authority will adopt its 2027–2031 capital plan in autumn 2026. Staff can estimate what projects cost.
They have no current local figures for what beach users gain when a beach has fewer warnings, or lose when
one is closed. The purpose of this study is to supply those figures.
5. Task 5: Technical report
5.1 The Consultant shall prepare a technical report on the beach recreation value study (Tasks 2 to 4: survey,
data preparation, model estimation).
5.2 Readers. The report shall serve the Technical Advisory Committee, who will check the methods, and the
staff and board members of the Authority and its member cities, who are not economists. It will be posted on
the Authority’s website.
5.3 Contents. The report shall include:
(a) An executive summary of no more than one page, in plain language.
(b) Introduction: purpose, study area, and the questions addressed.
(c) Survey and data: sample design, response, weighting, travel cost, posting data, and a description of
trip-taking.
(d) Model: the approach in words and in equations, and the reasons for the main choices.
(e) Results: model estimates and the value of reduced posting days.
(f) Value of access: results for each beach and for all Bay beaches together, with at least one figure.
(g) Scenarios: A (14-day closure at Dockweiler in July), B (posting days halved at the four Bay beaches
with the most) and C (no more than two posting days a month at any Bay beach).
(h) Sensitivity of the results to the main assumptions, and the limits of the study, including how the figures
should and should not be used.
(i) References; Appendix A, full model estimates; Appendix B, survey questionnaire.
5.4 Length. Sections (b) to (h) together shall not exceed 12 pages, including tables and figures.
5.5 Limits. The report shall not compare benefits with project costs or recommend projects. The Authority
will do this in the capital plan.

--- page 2 of 2 ---
SBSA-24-031, Exhibit A (extract)
Page 2
5.6 Comments. The Consultant shall return the Committee’s comment sheet with a response to every
comment.
5.7 Schedule.
Item
Due
Results presentation to the Committee
12 February 2026 (done)
Draft technical report and completed comment sheet
20 March 2026
Committee review
3 April 2026
Final technical report
24 April 2026
5.8 Form. Draft in Microsoft Word. The title page shall carry the agreement number and the Consultant’s
report number.
```

## Survey\_questionnaire\_July\_2024.pdf

[Open the file](inputs/Survey_questionnaire_July_2024.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Fieldline Survey Research 24-118 · Wave 2 (July)
Page 1
Los Angeles County Beach Survey
July 2024 wave  ·  Paper version, English  ·  Fieldline Survey Research, project 24-118
Thank you for helping. The adult (18 or over) in your household with the next birthday should answer.
Please answer even if you never go to the beach. Your answers are confidential. It takes about 10 minutes.
Your beach trips in July 2024
Q1. In the last 12 months, did you go to any ocean beach in California?   [  ] Yes   [  ] No
Q2. How many times did you go to an ocean beach in July 2024, for any reason?   ______ times. If none, go
to Q8.
Q3. How many of those were day trips from your home, with no night away?   ______
Q4. How do you usually get there?   [  ] Car   [  ] Bus or train   [  ] Bike   [  ] On foot
Q5. For day trips in July 2024, write the number of times you went to each beach. If you went to two
beaches on one day, count the one where you spent more time.
Beach
Trips
Beach
Trips
Leo Carrillo
Dockweiler
Zuma
Manhattan
Malibu Surfrider
Hermosa
Topanga
Redondo
Will Rogers
Torrance
Santa Monica
Cabrillo
Venice
Long Beach City
Q6. How many of your July beach visits were part of a trip with one or more nights away from home?  
______
Q7. How many July day trips were to a beach outside Los Angeles County (for example Ventura or Orange
County)?   ______
You and the beach
Q8. When you go to the beach, do you usually go in the water (swim, surf, wade above the knee)?   [  ] Yes  
[  ] No   If you never go, what would you do? Please choose one.
Q9. Counting yourself, how many adults usually go together?   ______ adults.   And children under 18?  
______
Q10. Before you go, do you check whether there are water quality warnings?   [  ] Always   [  ] Sometimes  
[  ] Never
Q11. In July 2024, did you see or hear of a water quality warning at any beach on the list?   [  ] Yes, which:
____________________   [  ] No

--- page 2 of 2 ---
Fieldline Survey Research 24-118 · Wave 2 (July)
Page 2
You and your household
Q12. What is the nearest street corner to your home?   ____________________ and
____________________   ZIP code ____________
Q13. Your age:   ______
Q14. Are there children under 12 living in your home?   [  ] Yes   [  ] No
Q15. Are you of Hispanic, Latino or Spanish origin?   [  ] Yes   [  ] No
Q16. Household income before tax in 2023:   [  ] Under $30,000   [  ] $30,000–$59,999   [  ]
$60,000–$89,999   [  ] $90,000–$124,999   [  ] $125,000–$199,999   [  ] $200,000 or more.   If you prefer,
write the amount: $ ____________
Please return the form in the envelope provided. We will send your $15 within two weeks.
```

## TAC\_comments\_2026-02-20.docx

[Open the file](inputs/TAC_comments_2026-02-20.docx) · Word document, 37 KB

#### Technical Advisory Committee comments: beach recreation value study

Santa Monica Bay Shoreline Authority, Agreement SBSA-24-031, Task 5. Comments on the results presentation of 12 February 2026, collected by Walter Nakamura, 20 February 2026.

Consultant: please complete the last two columns and return with the draft report. Give the section of the report where each point is covered.

| **No.** | **Reviewer** | **Comment**                                                                                                                                                     | **Consultant response** | **Report section** |
|---------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|--------------------|
| 1       | PW           | Beaches differ in many ways you did not measure. Please explain, in the report, how you separate the effect of posting days from everything else about a beach. |                         |                    |
| 2       | PW           | The value of travel time is a judgment. Show how the main results change with it, in the body of the report and not only in an appendix.                        |                         |                    |
| 3       | PW           | The interval on the posting result is wide. Say so plainly wherever the dollar benefit of reduced postings is quoted, including the executive summary.          |                         |                    |
| 4       | JG           | A posting is a warning, not a case of illness. Please do not let readers take these figures as the health cost of poor water quality. State what is left out.   |                         |                    |
| 5       | JG           | What was the response rate, and how do you know the people who answered are like the people who did not?                                                        |                         |                    |
| 6       | JG           | The survey was done before the Palisades Fire. How should we read the results for Will Rogers and Topanga now?                                                  |                         |                    |
| 7       | GT           | Every beach seems to come out at about \$18 a trip. Our Council will ask why Venice is worth the same as Topanga. Please explain in words they can follow.      |                         |                    |
| 8       | GT           | Can we add up the beach-by-beach figures to get a total for our stretch of coast, or for the Bay?                                                               |                         |                    |
| 9       | GT           | Can city staff multiply the per-trip figure by lifeguard attendance counts to value a closure?                                                                  |                         |                    |

PW: Peter Webb (chair). JG: Jordan Green, public health. GT: Gary Taylor, city public works.

## references.bib

[Open the file](inputs/references.bib) · BIB file, 4 KB

```
% Beach recreation study reference list. Checked against the originals by V. Kelly, Jan 2026.

@article{bockstael1987,
  author  = {Bockstael, Nancy E. and Hanemann, W. Michael and Kling, Catherine L.},
  title   = {Estimating the value of water quality improvements in a recreational demand framework},
  journal = {Water Resources Research}, volume = {23}, number = {5}, pages = {951--960}, year = {1987},
  note    = {Early use of site choice models for beach water quality (Boston).}
}

@article{cesario1976,
  author  = {Cesario, Frank J.},
  title   = {Value of time in recreation benefit studies},
  journal = {Land Economics}, volume = {52}, number = {1}, pages = {32--41}, year = {1976},
  note    = {Origin of the one-third of wage convention.}
}

@article{english2018,
  author  = {English, Eric and von Haefen, Roger H. and Herriges, Joseph and Leggett, Christopher and Lupi, Frank and McConnell, Kenneth and Welsh, Michael and Domanski, Adam and Meade, Norman},
  title   = {Estimating the value of lost recreation days from the {Deepwater Horizon} oil spill},
  journal = {Journal of Environmental Economics and Management}, volume = {91}, pages = {26--45}, year = {2018},
  note    = {Recent large application to lost shoreline trips.}
}

@article{given2006,
  author  = {Given, Suzan and Pendleton, Linwood H. and Boehm, Alexandria B.},
  title   = {Regional public health cost estimates of contaminated coastal waters: a case study of gastroenteritis at southern {California} beaches},
  journal = {Environmental Science \& Technology}, volume = {40}, number = {16}, pages = {4851--4858}, year = {2006},
  note    = {Illness costs, which our study does not cover.}
}

@book{haab2002,
  author    = {Haab, Timothy C. and McConnell, Kenneth E.},
  title     = {Valuing Environmental and Natural Resources: The Econometrics of Non-Market Valuation},
  publisher = {Edward Elgar}, address = {Cheltenham, UK}, year = {2002}
}

@article{krinsky1986,
  author  = {Krinsky, Itzhak and Robb, A. Leslie},
  title   = {On approximating the statistical properties of elasticities},
  journal = {The Review of Economics and Statistics}, volume = {68}, number = {4}, pages = {715--719}, year = {1986},
  note    = {Simulation method for the intervals.}
}

@article{lew2005,
  author  = {Lew, Daniel K. and Larson, Douglas M.},
  title   = {Valuing recreation and amenities at {San Diego County} beaches},
  journal = {Coastal Management}, volume = {33}, number = {1}, pages = {71--86}, year = {2005},
  note    = {Nearest comparable study area. Cite for method. We have not converted its values to 2024 dollars.}
}

@incollection{mcfadden1974,
  author    = {McFadden, Daniel},
  title     = {Conditional logit analysis of qualitative choice behavior},
  booktitle = {Frontiers in Econometrics}, editor = {Zarembka, Paul},
  publisher = {Academic Press}, address = {New York}, pages = {105--142}, year = {1974}
}

@article{morey1993,
  author  = {Morey, Edward R. and Rowe, Robert D. and Watson, Michael},
  title   = {A repeated nested-logit model of {Atlantic} salmon fishing},
  journal = {American Journal of Agricultural Economics}, volume = {75}, number = {3}, pages = {578--592}, year = {1993},
  note    = {Structure of Model 2.}
}

@article{murdock2006,
  author  = {Murdock, Jennifer},
  title   = {Handling unobserved site characteristics in random utility models of recreation demand},
  journal = {Journal of Environmental Economics and Management}, volume = {51}, number = {1}, pages = {1--25}, year = {2006},
  note    = {Why we use a full set of beach constants.}
}

@incollection{parsons2017,
  author    = {Parsons, George R.},
  title     = {Travel cost models},
  booktitle = {A Primer on Nonmarket Valuation}, edition = {2nd}, editor = {Champ, Patricia A. and Boyle, Kevin J. and Brown, Thomas C.},
  publisher = {Springer}, address = {Dordrecht}, pages = {187--233}, year = {2017}
}

@article{small1981,
  author  = {Small, Kenneth A. and Rosen, Harvey S.},
  title   = {Applied welfare economics with discrete choice models},
  journal = {Econometrica}, volume = {49}, number = {1}, pages = {105--130}, year = {1981},
  note    = {Welfare formula.}
}

@book{train2009,
  author    = {Train, Kenneth E.},
  title     = {Discrete Choice Methods with Simulation}, edition = {2nd},
  publisher = {Cambridge University Press}, address = {Cambridge, UK}, year = {2009}
}
```
