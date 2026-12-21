# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Nicolet\_EMS\_Referendum\_Analysis.xlsx

[Open the file](output/Nicolet_EMS_Referendum_Analysis.xlsx) · Excel workbook, 455 KB

**Sheet: Read\_me**

| Nicolet County EMS referendum: analysis workbook |   |   |
|---|---|---|
| Companion to the report of February 20, 2026. Key\_numbers lists the figures used in the report and links each one to its calculation. |   |   |
| Integrity checks | ALL OK |   |
| Sheet | What it does | Source |
| Key\_numbers | Each number in the report, in order, linked to its cell | All sheets |
| Letter\_check | The letter's factual claims beside our figures | Answer the Call letter, Feb 3, 2026 |
| Checks | Totals against the canvass, published survey figures and weighting targets | Canvass, topline report |
| Regions | Section 1: results by region, what moved the total, what a win would have taken | Returns\_2022, Returns\_2024 |
| Matched\_units | Section 1: the same ground in both years, allowing for annexation and combined wards | Returns; clerk memo items 2 and 3 |
| Ward\_age | Section 2: ward age and Yes %, county and inside each region | Returns\_2024 |
| Ballot\_layout | Section 3: blanks by side of ballot; what they cost | Returns; clerk memo item 1 |
| Survey\_results | Section 4: headline to best estimate, with checks | Survey\_data |
| Survey\_groups | Sections 2 and 4: support by region, age, gender, education, party | Survey\_data |
| Timing | Section 5: November and April electorates | Returns, spring ballots, Survey\_data |
| Survey\_weights | Weighting targets, factors and design effects | Benchmarks, Survey\_data |
| Benchmarks | Voter file counts; education target | population\_benchmarks.xlsx |
| Returns\_2022 / Returns\_2024 | Canvass by reporting unit with our region and ballot-side coding | Clerk's SOVC files, ward profile, spring ballots |
| Survey\_data | All 1,204 interviews plus our computed columns | NCO-2601\_respondent\_file.csv |
| Conventions and choices to check |   |   |
| Blue figures are typed from a source file. Black figures are formulas. Yellow marks our main estimate. |   |   |
| Yes % always means Yes / (Yes + No). Over votes and blanks are left out, as in the canvass and the letter. |   |   |
| Regions follow the survey: City of Marchand, City of Port Renard, villages, inland towns, lakeshore towns (Beaulieu, Kessler, La Rive, Two Elms, Vanderhoef). |   |   |
| City Wards 37 and 38 did not exist in 2022; that land was in Town of Marchand Wards 2 and 3. Regions reports each year's boundaries as they stood; Matched\_units puts the land back together. |   |   |
| Extra blanks: side-2 wards are compared with side-1 wards in the same region. We assume the missing voters would have split like their neighbors who did vote. Ballot\_layout block D tests other splits. |   |   |
| Education: the firm did not weight on it. Our target multiplies ACS citizens 18+ by statewide CPS registration rates. Registered-voter education in this county is not directly known. |   |   |
| Weighting factors were solved outside Excel (a repeated-adjustment routine). To verify, see that the "Achieved" columns on Survey\_weights match the targets. |   |   |
| Margins of error are 95% and allow for unequal weights. They treat the weighting targets as exact and do not cover nonresponse, question order or wording. |   |   |
| Survey\_results block C, and the weighting factors, are the only pasted results. Everything else recalculates. |   |   |
| November 2022 and the two Aprils are stand-ins for future electorates, not forecasts of them. |   |   |

**Sheet: Key\_numbers**

| Numbers used in the report, in report order |   |   |   |   |
|---|---|---|---|---|
| Values are live links. Follow any formula in column C back to the working. |   |   |   |   |
| Section | Number | Value | Where it comes from | Note |
| Page 1 | Best estimate, ballot wording: Yes | 0.4595 | Survey\_results, cell C10 |   |
| Page 1 | Best estimate: No | 0.4345 | Survey\_results, cell D10 |   |
| Page 1 | Best estimate: undecided | 0.1059 | Survey\_results, cell E10 |   |
| Page 1 | Margin on each figure (+/-) | 0.0517 | Survey\_results, cell F10 | Includes cost of weighting |
| Page 1 | Margin on the Yes-No gap (+/-) | 0.0988 | Survey\_results, cell H10 |   |
| Page 1 | Yes as % of decided voters | 0.514 | Survey\_results, cell I10 |   |
| Page 1, 1 | People switching from No to Yes who would have reversed 2024 | 1680 | Regions, cell F53 | 2022: 753, see Regions F52 |
| 1 | County Yes % 2022 | 0.4894 | Regions, cell F11 |   |
| 1 | County Yes % 2024 | 0.48 | Regions, cell F23 |   |
| 1 | Loss 2022 | -1505 | Regions, cell G11 |   |
| 1 | Loss 2024 | -3359 | Regions, cell G23 |   |
| 1 | City of Marchand: Yes % 2022 | 0.587 | Regions, cell F6 |   |
| 1 | City of Port Renard: Yes % 2022 | 0.4705 | Regions, cell F7 |   |
| 1 | Villages: Yes % 2022 | 0.4671 | Regions, cell F8 |   |
| 1 | Inland towns: Yes % 2022 | 0.3076 | Regions, cell F9 |   |
| 1 | Lakeshore towns: Yes % 2022 | 0.4147 | Regions, cell F10 |   |
| 1 | City of Marchand: Yes % 2024 | 0.5983 | Regions, cell F18 |   |
| 1 | City of Port Renard: Yes % 2024 | 0.4632 | Regions, cell F19 |   |
| 1 | Villages: Yes % 2024 | 0.4711 | Regions, cell F20 |   |
| 1 | Inland towns: Yes % 2024 | 0.309 | Regions, cell F21 |   |
| 1 | Lakeshore towns: Yes % 2024 | 0.4155 | Regions, cell F22 |   |
| 1 | Towns Yes % 2022 | 0.3479 | Regions, cell F12 |   |
| 1 | Towns Yes % 2024 | 0.3493 | Regions, cell F24 |   |
| 1 | Town deficit 2022 | -5838 | Regions, cell G12 |   |
| 1 | Town deficit 2024 | -8017 | Regions, cell G24 |   |
| 1 | Town Yes votes, growth | 0.3916 | Regions, cell C36 |   |
| 1 | Town No votes, growth | 0.383 | Regions, cell D36 |   |
| 1 | Towns incl. annexed land, Yes % 2022 | 0.3479 | Matched\_units, cell F109 | Same territory both years |
| 1 | Towns incl. annexed land, Yes % 2024 | 0.3516 | Matched\_units, cell G109 |   |
| 1 | Votes on the question, Marchand 2022 | 32072 | Regions, cell H6 |   |
| 1 | Votes on the question, Marchand 2024 | 31941 | Regions, cell H18 |   |
| 1 | Votes on the question, elsewhere 2022 | 38815 | Regions, cell H13 |   |
| 1 | Votes on the question, elsewhere 2024 | 52082 | Regions, cell H25 |   |
| 1 | Growth elsewhere | 0.3418 | Regions, cell G37 |   |
| 1 | Marchand share of votes on the question 2022 | 0.4524 | Regions, cell I6 |   |
| 1 | Marchand share 2024 | 0.3801 | Regions, cell I18 |   |
| 1 | Effect of turnout pattern (points) | -0.0105 | Regions, cell C43 |   |
| 1 | Effect of blanks (points) | -0.0036 | Regions, cell C44 |   |
| 1 | Effect of regional Yes rates (points) | 0.0046 | Regions, cell C45 |   |
| 1 | Marchand surplus 2022 | 5578 | Regions, cell G6 |   |
| 1 | Deficit elsewhere 2022 | -7083 | Regions, cell G13 |   |
| 1 | Marchand surplus 2024 | 6279 | Regions, cell G18 |   |
| 1 | Deficit elsewhere 2024 | -9638 | Regions, cell G25 |   |
| 1 | Democrat for governor 2022, two-party | 0.5452 | Regions, cell L11 |   |
| 1 | Democrat for president 2024, two-party | 0.5099 | Regions, cell L23 |   |
| 1 | Opponents citing taxes | 0.4485 | Survey\_results, cell C42 | Both wordings |
| 1 | Opponents: do not trust county | 0.1923 | Survey\_results, cell E42 |   |
| 1 | Opponents: not needed | 0.1691 | Survey\_results, cell D42 |   |
| 1 | Undecided: need more information | 0.4998 | Survey\_results, cell F43 |   |
| 1 | Ballots cast, growth outside Marchand | 0.3688 | Regions, cell B37 |   |
| 1 | Ballots cast, growth in Marchand | 0.1088 | Regions, cell B30 |   |
| 1 | Town areas where Yes % rose | 21 | Matched\_units, cell F110 |   |
| 1 | Town areas compared | 34 | Matched\_units, cell G110 |   |
| 1 | Marchand Yes % needed to win, 2022 | 0.6104 | Regions, cell F50 |   |
| 1 | Marchand Yes % needed to win, 2024 | 0.6509 | Regions, cell F51 |   |
| 1 | Measure behind Democrat for governor, 2022 | 0.0558 | Regions, cell M11 |   |
| 1 | Measure behind Democrat for president, 2024 | 0.0299 | Regions, cell M23 |   |

… (84 more rows in the original file)

**Sheet: Letter\_check**

| Answer the Call letter of February 3, 2026: each factual claim checked |   |   |   |   |
|---|---|---|---|---|
| Letter figure typed from the letter; our figure is a live link. |   |   |   |   |
| Point | Claim in the letter | Letter | Our figure | Finding |
| 1 | Support fell: 2022 Yes % | 0.489 | 0.4894 | Correct. |
| 1 | Support fell: 2024 Yes % | 0.48 | 0.48 | Correct. |
| 1 | Loss in 2022 | -1505 | -1505 | Correct. |
| 1 | Loss in 2024 | -3359 | -3359 | Correct. |
| 1 | Town deficit 2022 | -5838 | -5838 | Correct. |
| 1 | Town deficit 2024 | -8017 | -8017 | Correct count, wrong cause: more people voted. The towns' Yes % did not fall (next row). |
| 1 | "Town voters turned against us": change in towns' Yes % | fell | 0.0014 | Not supported. Same or slightly higher, including on identical territory (Matched\_units). |
| 2 | Older wards vote No: correlation | -0.65 | -0.641 | Arithmetic is about right. It reflects city against country; inside every region the pattern is near zero or reversed. |
| 2 | Seniors are the opposition: 65+ Yes minus No, ballot wording | negative | 0.1008 | Not supported. Seniors lean Yes. Same in the coalition's own May 2024 poll. |
| 3 | Marchand ballots left blank on the question | 5030 | 5030 | Correct count, but includes wards with a normal ballot and blanks that happen in any election. |
| 3 | Blanks caused by layout (all side-2 wards) | 5,030 implied | 3931.44 | Includes Eddy Falls 1-2 and Town of Marchand 1-2, which the letter leaves out. |
| 3 | "This measure passes" without the layout: margin | win | -2771.05 | Not supported. Still a loss. |
| 4 | Support | 0.56 | 0.561 | Correct as published, but averages two different questions. |
| 4 | Opposition | 0.36 | 0.3562 | As above. |
| 4 | Yes on the ballot question, education corrected | 56% implied | 0.4595 | A dead heat, not a clear lead. |
| 4 | Margin of error, all 1,204, after weighting (firm: 2.8) | 0.028 | 0.0332 | Firm's figure leaves out the effect of its own weights. |
| 4 | Regions with majority support, ballot wording | 4 | 2 | Marchand at 50.6% and the villages at 50.3% are within error of half; the other three are below. |
| 5 | April voters are oldest: 65+ share, April 2025 less November 2022 | older | 0.0265 | True but modest, and it does not hurt: seniors lean Yes. |
| 5 | April worse than November: difference in Yes | worse | 0.0103 | Not supported. No measurable difference. |

**Sheet: Checks**

| Reconciliation and integrity checks |   |   |   |   |
|---|---|---|---|---|
| Every row should read OK. |   |   |   | ALL OK |
| Check | Computed | Expected | Difference | Result |
| 2022 ballots: ward rows add to the clerk's county total | 73747 | 73747 | 0 | OK |
| 2022 Yes: ward rows add to the clerk's county total | 34691 | 34691 | 0 | OK |
| 2022 No: ward rows add to the clerk's county total | 36196 | 36196 | 0 | OK |
| 2022 over votes: ward rows add to the clerk's county total | 62 | 62 | 0 | OK |
| 2022 under votes: ward rows add to the clerk's county total | 2798 | 2798 | 0 | OK |
| 2022 top-ticket DEM: ward rows add to the clerk's county total | 39394 | 39394 | 0 | OK |
| 2022 top-ticket REP: ward rows add to the clerk's county total | 32864 | 32864 | 0 | OK |
| 2022 registered: ward rows add to the clerk's county total | 98970 | 98970 | 0 | OK |
| 2022 Election Day registrations: ward rows add to the clerk's county total | 6774 | 6774 | 0 | OK |
| 2022: Yes + No + over + under = ballots in every row (sum of absolute gaps) | 0 | 0 | 0 | OK |
| 2024 ballots: ward rows add to the clerk's county total | 92263 | 92263 | 0 | OK |
| 2024 Yes: ward rows add to the clerk's county total | 40332 | 40332 | 0 | OK |
| 2024 No: ward rows add to the clerk's county total | 43691 | 43691 | 0 | OK |
| 2024 over votes: ward rows add to the clerk's county total | 85 | 85 | 0 | OK |
| 2024 under votes: ward rows add to the clerk's county total | 8155 | 8155 | 0 | OK |
| 2024 top-ticket DEM: ward rows add to the clerk's county total | 45895 | 45895 | 0 | OK |
| 2024 top-ticket REP: ward rows add to the clerk's county total | 44106 | 44106 | 0 | OK |
| 2024 State Q1 under votes: ward rows add to the clerk's county total | 5102 | 5102 | 0 | OK |
| 2024 registered: ward rows add to the clerk's county total | 95886 | 95886 | 0 | OK |
| 2024 Election Day registrations: ward rows add to the clerk's county total | 11028 | 11028 | 0 | OK |
| 2024: Yes + No + over + under = ballots in every row (sum of absolute gaps) | 0 | 0 | 0 | OK |
| Matched units reproduce both years' Yes and No totals | 0 | 0 | 0 | OK |
| Spring 2023 ballots add to source file total | 47167 | 47167 | 0 | OK |
| Spring 2025 ballots add to source file total | 58267 | 58267 | 0 | OK |
| Adults 18+ in ward profile | 124224 | 124224 | 0 | OK |
| Survey interviews | 1204 | 1204 | 0 | OK |
| Voter file total | 107285 | 107285 | 0 | OK |
| Firm's headline support reproduced (published 56%) | 0.56 | 0.56 | 0 | OK |
| Firm's headline oppose reproduced (published 36%) | 0.36 | 0.36 | 0 | OK |
| Main weight averages 1 | 1 | 1 | -0 | OK |
| Vote-history weight averages 1 | 1 | 1 | 0 | OK |
| Main weight: largest miss on any target | 0 | 0 | 0 | OK |
| Vote-history weight: largest miss on any target | 0 | 0 | 0 | OK |
| Decomposition adds to the actual change | 0 | 0 | 0 | OK |
| Recall check weight reproduces actual 2024 Yes % | 0 | 0 | 0 | OK |

**Sheet: Regions**

| What changed between 2022 and 2024, by region |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeds report section 1. Yes % is always Yes / (Yes + No), the same basis the clerk and the letter use. |   |   |   |   |   |   |   |   |   |   |   |   |
| November 2022 |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Ballots cast | Yes | No | Under votes | Yes % | Margin (Yes - No) | Votes on question | Share of votes on question | Share of ballots | Under vote % | Top-ticket DEM % (2-party) | Top-ticket DEM minus Yes |
| City of Marchand | 33383 | 18825 | 13247 | 1283 | 0.587 | 5578 | 32072 | 0.4524 | 0.4527 | 0.0384 | 0.6523 | 0.0653 |
| City of Port Renard | 7146 | 3230 | 3635 | 276 | 0.4705 | -405 | 6865 | 0.0968 | 0.0969 | 0.0386 | 0.5173 | 0.0468 |
| Villages | 13257 | 5961 | 6801 | 485 | 0.4671 | -840 | 12762 | 0.18 | 0.1798 | 0.0366 | 0.5286 | 0.0615 |
| Inland towns | 12455 | 3682 | 8288 | 474 | 0.3076 | -4606 | 11970 | 0.1689 | 0.1689 | 0.0381 | 0.3601 | 0.0525 |
| Lakeshore towns | 7506 | 2993 | 4225 | 280 | 0.4147 | -1232 | 7218 | 0.1018 | 0.1018 | 0.0373 | 0.4312 | 0.0165 |
| Nicolet County | 73747 | 34691 | 36196 | 2798 | 0.4894 | -1505 | 70887 | 1 | 1 | 0.0379 | 0.5452 | 0.0558 |
| Both groups of towns | 19961 | 6675 | 12513 | 754 | 0.3479 | -5838 | 19188 | 0.2707 | 0.2707 | 0.0378 |   |   |
| Everywhere outside City of Marchand | 40364 | 15866 | 22949 | 1515 | 0.4088 | -7083 | 38815 | 0.5476 | 0.5473 | 0.0375 |   |   |
| November 2024 |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Ballots cast | Yes | No | Under votes | Yes % | Margin (Yes - No) | Votes on question | Share of votes on question | Share of ballots | Under vote % | Top-ticket DEM % (2-party) | Top-ticket DEM minus Yes |
| City of Marchand | 37014 | 19110 | 12831 | 5030 | 0.5983 | 6279 | 31941 | 0.3801 | 0.4012 | 0.1359 | 0.6301 | 0.0318 |
| City of Port Renard | 9954 | 4378 | 5073 | 494 | 0.4632 | -695 | 9451 | 0.1125 | 0.1079 | 0.0496 | 0.4846 | 0.0213 |
| Villages | 17023 | 7555 | 8481 | 976 | 0.4711 | -926 | 16036 | 0.1909 | 0.1845 | 0.0573 | 0.5046 | 0.0335 |
| Inland towns | 17715 | 5114 | 11434 | 1157 | 0.309 | -6320 | 16548 | 0.1969 | 0.192 | 0.0653 | 0.3381 | 0.0291 |
| Lakeshore towns | 10557 | 4175 | 5872 | 498 | 0.4155 | -1697 | 10047 | 0.1196 | 0.1144 | 0.0472 | 0.4095 | -0.006 |
| Nicolet County | 92263 | 40332 | 43691 | 8155 | 0.48 | -3359 | 84023 | 1 | 1 | 0.0884 | 0.5099 | 0.0299 |
| Both groups of towns | 28272 | 9289 | 17306 | 1655 | 0.3493 | -8017 | 26595 | 0.3165 | 0.3064 | 0.0585 |   |   |
| Everywhere outside City of Marchand | 55249 | 21222 | 30860 | 3125 | 0.4075 | -9638 | 52082 | 0.6199 | 0.5988 | 0.0566 |   |   |
| Change, 2022 to 2024 |   |   |   |   |   |   |   |   |   |   |   |   |
| Region | Ballots cast % | Yes votes % | No votes % | Yes % (points) | Margin | Votes on question % | Share of votes on question (points) |   |   |   |   |   |
| City of Marchand | 0.1088 | 0.0151 | -0.0314 | 0.0113 | 701 | -0.0041 | -0.0723 |   |   |   |   |   |
| City of Port Renard | 0.3929 | 0.3554 | 0.3956 | -0.0073 | -290 | 0.3767 | 0.0156 |   |   |   |   |   |
| Villages | 0.2841 | 0.2674 | 0.247 | 0.004 | -86 | 0.2565 | 0.0108 |   |   |   |   |   |
| Inland towns | 0.4223 | 0.3889 | 0.3796 | 0.0014 | -1714 | 0.3825 | 0.0281 |   |   |   |   |   |
| Lakeshore towns | 0.4065 | 0.3949 | 0.3898 | 0.0009 | -465 | 0.3919 | 0.0178 |   |   |   |   |   |
| Nicolet County | 0.2511 | 0.1626 | 0.2071 | -0.0094 | -1854 | 0.1853 | 0 |   |   |   |   |   |
| Both groups of towns | 0.4164 | 0.3916 | 0.383 | 0.0014 | -2179 | 0.386 | 0.0458 |   |   |   |   |   |
| Everywhere outside City of Marchand | 0.3688 | 0.3376 | 0.3447 | -0.0013 | -2555 | 0.3418 | 0.0723 |   |   |   |   |   |
| Why the countywide Yes share fell: one step at a time |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Countywide Yes % | Change | How it is computed |   |   |   |   |   |   |   |   |   |
| 2022 result | 0.4894 |   | Actual |   |   |   |   |   |   |   |   |   |
| + 2024 turnout pattern | 0.4789 | -0.0105 | 2022 regional Yes rates, weighted by each region's share of 2024 BALLOTS |   |   |   |   |   |   |   |   |   |
| + 2024 blanks on the question | 0.4754 | -0.0036 | Same, weighted by each region's share of 2024 VOTES ON THE QUESTION (picks up the Marchand drop-off) |   |   |   |   |   |   |   |   |   |
| + 2024 regional Yes rates = 2024 result | 0.48 | 0.0046 | 2024 regional Yes rates and 2024 votes: the actual result |   |   |   |   |   |   |   |   |   |
| Total change |   | -0.0094 |   |   |   |   |   |   |   |   |   |   |
| Order of steps matters slightly. Doing the regional rates first, on 2022 weights, gives: |   |   |   |   |   |   | 0.0055 | (rates) and | -0.0149 | (mix and blanks) |   |   |
| What it would have taken |   |   |   |   |   |   |   |   |   |   |   |   |
| Marchand Yes % needed to win, all else unchanged: 2022 |   |   |   |   | 0.6104 |   |   |   |   |   |   |   |
| Marchand Yes % needed to win, all else unchanged: 2024 |   |   |   |   | 0.6509 |   |   |   |   |   |   |   |
| Voters who would have had to switch from No to Yes: 2022 |   |   |   |   | 753 |   |   |   |   |   |   |   |
| Voters who would have had to switch from No to Yes: 2024 |   |   |   |   | 1680 |   |   |   |   |   |   |   |

**Sheet: Matched\_units**

| Same ground, both years |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The clerk combined wards differently in the two elections and the City annexed parts of Town of Marchand Wards 2 and 3 in January 2023. Each row covers identical territory in both years. |   |   |   |   |   |   |   |   |
| Matched unit | Yes 2022 | No 2022 | Yes 2024 | No 2024 | Yes % 2022 | Yes % 2024 | Change (points) | Town? (1 = yes) |
| City of Marchand W1 | 517 | 327 | 472 | 287 | 0.6126 | 0.6219 | 0.0093 | 0 |
| City of Marchand W2 | 466 | 251 | 428 | 228 | 0.6499 | 0.6524 | 0.0025 | 0 |
| City of Marchand W3 | 463 | 454 | 437 | 336 | 0.5049 | 0.5653 | 0.0604 | 0 |
| City of Marchand W4 | 476 | 294 | 446 | 268 | 0.6182 | 0.6246 | 0.0065 | 0 |
| City of Marchand W5 | 663 | 478 | 613 | 411 | 0.5811 | 0.5986 | 0.0176 | 0 |
| City of Marchand W6 | 461 | 320 | 437 | 269 | 0.5903 | 0.619 | 0.0287 | 0 |
| City of Marchand W7 | 361 | 358 | 357 | 300 | 0.5021 | 0.5434 | 0.0413 | 0 |
| City of Marchand W8 | 437 | 338 | 512 | 357 | 0.5639 | 0.5892 | 0.0253 | 0 |
| City of Marchand W9 | 620 | 404 | 675 | 420 | 0.6055 | 0.6164 | 0.011 | 0 |
| City of Marchand W10 | 607 | 417 | 648 | 434 | 0.5928 | 0.5989 | 0.0061 | 0 |
| City of Marchand W11 | 537 | 326 | 456 | 299 | 0.6222 | 0.604 | -0.0183 | 0 |
| City of Marchand W12 | 489 | 302 | 433 | 247 | 0.6182 | 0.6368 | 0.0186 | 0 |
| City of Marchand W13 | 435 | 408 | 386 | 347 | 0.516 | 0.5266 | 0.0106 | 0 |
| City of Marchand W14 | 504 | 308 | 553 | 350 | 0.6207 | 0.6124 | -0.0083 | 0 |
| City of Marchand W15 | 458 | 270 | 413 | 215 | 0.6291 | 0.6576 | 0.0285 | 0 |
| City of Marchand W16 | 694 | 562 | 644 | 490 | 0.5525 | 0.5679 | 0.0154 | 0 |
| City of Marchand W17 | 376 | 283 | 351 | 242 | 0.5706 | 0.5919 | 0.0213 | 0 |
| City of Marchand W18 | 511 | 362 | 451 | 299 | 0.5853 | 0.6013 | 0.016 | 0 |
| City of Marchand W19 | 517 | 360 | 496 | 305 | 0.5895 | 0.6192 | 0.0297 | 0 |
| City of Marchand W20 | 450 | 323 | 391 | 282 | 0.5821 | 0.581 | -0.0012 | 0 |
| City of Marchand W21 | 574 | 379 | 530 | 323 | 0.6023 | 0.6213 | 0.019 | 0 |
| City of Marchand W22 | 564 | 301 | 598 | 317 | 0.652 | 0.6536 | 0.0015 | 0 |
| City of Marchand W23 | 679 | 485 | 736 | 507 | 0.5833 | 0.5921 | 0.0088 | 0 |
| City of Marchand W24 | 500 | 293 | 490 | 304 | 0.6305 | 0.6171 | -0.0134 | 0 |
| City of Marchand W25 | 569 | 455 | 622 | 485 | 0.5557 | 0.5619 | 0.0062 | 0 |
| City of Marchand W26 | 584 | 347 | 617 | 326 | 0.6273 | 0.6543 | 0.027 | 0 |
| City of Marchand W27 | 545 | 331 | 576 | 325 | 0.6221 | 0.6393 | 0.0171 | 0 |
| City of Marchand W28 | 627 | 417 | 675 | 472 | 0.6006 | 0.5885 | -0.0121 | 0 |
| City of Marchand W29 | 576 | 390 | 594 | 414 | 0.5963 | 0.5893 | -0.007 | 0 |
| City of Marchand W30 | 577 | 420 | 647 | 440 | 0.5787 | 0.5952 | 0.0165 | 0 |
| City of Marchand W31 | 409 | 341 | 446 | 344 | 0.5453 | 0.5646 | 0.0192 | 0 |
| City of Marchand W32 | 577 | 330 | 619 | 332 | 0.6362 | 0.6509 | 0.0147 | 0 |
| City of Marchand W33 | 458 | 484 | 491 | 513 | 0.4862 | 0.489 | 0.0028 | 0 |
| City of Marchand W34 | 778 | 496 | 837 | 505 | 0.6107 | 0.6237 | 0.013 | 0 |
| City of Marchand W35 | 346 | 319 | 382 | 333 | 0.5203 | 0.5343 | 0.014 | 0 |
| City of Marchand W36 | 420 | 314 | 455 | 316 | 0.5722 | 0.5901 | 0.0179 | 0 |
| City of Port Renard W1 | 204 | 238 | 267 | 357 | 0.4615 | 0.4279 | -0.0337 | 0 |
| City of Port Renard W2 | 178 | 237 | 275 | 316 | 0.4289 | 0.4653 | 0.0364 | 0 |
| City of Port Renard W3 | 381 | 291 | 481 | 387 | 0.567 | 0.5541 | -0.0128 | 0 |
| City of Port Renard W4 | 300 | 401 | 414 | 556 | 0.428 | 0.4268 | -0.0012 | 0 |
| City of Port Renard W5 | 294 | 324 | 409 | 456 | 0.4757 | 0.4728 | -0.0029 | 0 |
| City of Port Renard W6 | 254 | 306 | 321 | 437 | 0.4536 | 0.4235 | -0.0301 | 0 |
| City of Port Renard W7 | 180 | 254 | 264 | 354 | 0.4147 | 0.4272 | 0.0124 | 0 |
| City of Port Renard W8 | 299 | 371 | 407 | 505 | 0.4463 | 0.4463 | 0 | 0 |
| City of Port Renard W9 | 291 | 351 | 380 | 467 | 0.4533 | 0.4486 | -0.0046 | 0 |
| City of Port Renard W10 | 315 | 279 | 425 | 422 | 0.5303 | 0.5018 | -0.0285 | 0 |
| City of Port Renard W11-12 | 534 | 583 | 735 | 816 | 0.4781 | 0.4739 | -0.0042 | 0 |
| Village of Eddy Falls W1 | 184 | 224 | 185 | 234 | 0.451 | 0.4415 | -0.0095 | 0 |
| Village of Eddy Falls W2 | 286 | 310 | 309 | 318 | 0.4799 | 0.4928 | 0.013 | 0 |
| Village of Eddy Falls W3 | 283 | 350 | 372 | 424 | 0.4471 | 0.4673 | 0.0203 | 0 |
| Village of Eddy Falls W4 | 344 | 314 | 416 | 408 | 0.5228 | 0.5049 | -0.0179 | 0 |
| Village of Eddy Falls W5 | 249 | 339 | 334 | 426 | 0.4235 | 0.4395 | 0.016 | 0 |
| Village of Eddy Falls W6 | 306 | 316 | 382 | 420 | 0.492 | 0.4763 | -0.0157 | 0 |
| Village of Eddy Falls W7 | 315 | 351 | 380 | 441 | 0.473 | 0.4629 | -0.0101 | 0 |
| Village of Harmon W1 | 301 | 343 | 390 | 433 | 0.4674 | 0.4739 | 0.0065 | 0 |
| Village of Harmon W2 | 328 | 324 | 426 | 419 | 0.5031 | 0.5041 | 0.0011 | 0 |
| Village of Harmon W3 | 209 | 282 | 287 | 363 | 0.4257 | 0.4415 | 0.0159 | 0 |

… (50 more rows in the original file)

**Sheet: Ward\_age**

| Does an older ward mean a bigger No vote? |   |   |   |   |   |
|---|---|---|---|---|---|
| Feeds report section 2. Correlation of 65+ share with Yes % across 2024 reporting units, for the county and then inside each region. -1 = perfect downhill, 0 = no pattern. |   |   |   |   |   |
| Units compared | Units | Correlation, age and Yes % | Lowest 65+ % | Highest 65+ % | Average Yes % (region total) |
| Whole county (the letter's chart shows -0.65) | 108 | -0.641 | 0.0328 | 0.3601 | 0.48 |
| City of Marchand | 38 | 0.0522 | 0.0328 | 0.216 | 0.5983 |
| City of Port Renard | 11 | 0.2554 | 0.1401 | 0.2783 | 0.4632 |
| Villages | 21 | 0.1952 | 0.1223 | 0.2467 | 0.4711 |
| Inland towns | 23 | -0.1117 | 0.2201 | 0.3203 | 0.309 |
| Lakeshore towns | 15 | 0.424 | 0.2567 | 0.3601 | 0.4155 |
| Why: towns are both older and more opposed than the city. Compare a ward only with its neighbors and the age pattern disappears. Units with different ward counts are not weighted. |   |   |   |   |   |
| The letter plots one point per ward group; we could not reproduce its -0.65 to the second decimal, probably because of how it treats combined wards. The difference does not matter to the finding. |   |   |   |   |   |

**Sheet: Ballot\_layout**

| How much the back-of-ballot placement mattered |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feeds report section 3. Styles 3, 4 and 5 carried the question on side 2 in 2024 (clerk memo, item 1). Everyone else had it on side 1. |   |   |   |   |   |   |   |   |   |
| A. Ballots left blank on the county question, by where it was printed in 2024 |   |   |   |   |   |   |   |   |   |
| Wards | Ballots 2022 | Blank 2022 | Blank % 2022 | Ballots 2024 | Blank 2024 | Blank % 2024 | State Q1 blank 2024 | State Q1 blank % | Yes % 2024 |
| Question on side 1 in 2024 | 52509 | 1970 | 0.0375 | 67980 | 3180 | 0.0468 | 3785 | 0.0557 | 0.4516 |
| Question on side 2 in 2024 | 21238 | 828 | 0.039 | 24283 | 4975 | 0.2049 | 1317 | 0.0542 | 0.5753 |
| B. Extra blanks caused by the layout, and what they cost |   |   |   |   |   |   |   |   |   |
| Side-2 wards in | Ballots (side 2) | Blank (side 2) | Normal blank % (same region, side 1) | Blanks you would expect anyway | Extra blanks | Yes % of those who voted (side 2) | Extra Yes | Extra No | Net gain if all had voted |
| City of Marchand | 21430 | 4371 | 0.0423 | 906.21 | 3464.79 | 0.601 | 2082.41 | 1382.38 | 700.032 |
| Villages | 1322 | 275 | 0.0446 | 59.0231 | 215.977 | 0.4723 | 102.001 | 113.976 | -11.9758 |
| Inland towns | 1531 | 329 | 0.0512 | 78.3285 | 250.672 | 0.3003 | 75.2849 | 175.387 | -100.102 |
| Total | 24283 | 4975 |   | 1043.56 | 3931.44 | 0.5748 | 2259.7 | 1671.74 | 587.954 |
| C. Result with every ballot on side 1 |   |   |   |   |   |   |   |   |   |
| Yes | 42591.7 |   |   |   |   |   |   |   |   |
| No | 45362.7 |   |   |   |   |   |   |   |   |
| Yes % | 0.4842 |   |   |   |   |   |   |   |   |
| Margin | -2771.05 |   |   |   |   |   |   |   |   |
| D. How one-sided would the missing votes have to be to change the result? |   |   |   |   |   |   |   |   |   |
| Which blank ballots | Ballots | Yes % needed to erase the loss | Net gain at the Yes % shown | Yes % used |   |   |   |   |   |
| Our estimate of extra blanks | 3931.44 | 0.9272 | 587.954 | 0.5748 |   |   |   |   |   |
| All 5,030 Marchand blanks (the letter's figure), at Marchand's Yes rate | 5030 | 0.8339 | 988.803 | 0.5983 |   |   |   |   |   |
| Every blank ballot in the county, at the side-2 Yes rate | 8155 | 0.7059 | 1228.28 | 0.5753 |   |   |   |   |   |
| Highest Yes % in any reporting unit in 2024 |   | 0.6576 |   |   |   |   |   |   |   |
| Sensitivity: net gain from the extra blanks if those voters had split |   |   |   |   |   |   |   |   |   |
| Yes share | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |   |   |   |   |
| Net votes gained (2024 loss was 3,359) | 0 | 786.288 | 1572.58 | 2358.86 | 3145.15 |   |   |   |   |
| Side-2 share of the 5,030 Marchand blanks: |   | 4371 | and Marchand side-1 blanks: |   | 659 |   |   |   |   |

**Sheet: Survey\_results**

| Where voters stand: building from the headline to our estimate |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Margins are 95% and include the effect of weighting. Undecided includes the few refusals. Form A = people read the 2024 ballot question. Form B = people read a description with no tax figures. |   |   |   |   |   |   |   |   |   |
| A. All registered voters |   |   |   |   |   |   |   |   |   |
| Estimate | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Headline: both wordings averaged, firm's weights | 1204 | 0.561 | 0.3562 | 0.0828 | 0.0329 | 0.2048 | 0.0618 | 0.6117 | 0.0336 |
| Description wording (Form B), firm's weights | 602 | 0.6221 | 0.3152 | 0.0627 | 0.045 | 0.3069 | 0.0847 | 0.6637 | 0.045 |
| Ballot wording (Form A), firm's weights | 602 | 0.5003 | 0.3969 | 0.1028 | 0.0469 | 0.1034 | 0.0885 | 0.5576 | 0.0493 |
| Description wording (Form B), education corrected | 602 | 0.5734 | 0.3681 | 0.0584 | 0.0512 | 0.2053 | 0.0987 | 0.609 | 0.0524 |
| BALLOT WORDING, EDUCATION CORRECTED: our best estimate | 602 | 0.4595 | 0.4345 | 0.1059 | 0.0517 | 0.025 | 0.0988 | 0.514 | 0.0552 |
| B. Checks on the best estimate (ballot wording) |   |   |   |   |   |   |   |   |   |
| Estimate | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Also matched to how often people actually vote | 602 | 0.4569 | 0.4387 | 0.1045 | 0.0519 | 0.0182 | 0.0995 | 0.5102 | 0.0556 |
| Also matched to the actual 2024 result, using recalled vote | 602 | 0.4297 | 0.4644 | 0.1059 | 0.0517 | -0.0348 | 0.1 | 0.4806 | 0.0559 |
| C. If our education target is wrong (ballot wording; values computed outside Excel by re-raking) |   |   |   |   |   |   |   |   |   |
| Education target (bachelor's or higher) | Interviews | Yes | No | Undecided |   |   |   |   |   |
| 30.8% (adult citizens, no adjustment for registration) | 602 | 0.4534 | 0.4403 | 0.1062 |   |   |   |   |   |
| 33.8% (used) | 602 | 0.4595 | 0.4345 | 0.1059 |   |   |   |   |   |
| 40.0% (about what we see among regular November voters) | 602 | 0.4718 | 0.4231 | 0.1051 |   |   |   |   |   |
| D. Wording effect and comparison with the coalition's May 2024 poll |   |   |   |   |   |   |   |   |   |
| Description minus ballot wording, Yes, firm's weights |   | 0.1218 |   | +/- | 0.065 |   |   |   |   |
| Description minus ballot wording, Yes, education corrected |   | 0.1139 |   | +/- | 0.0728 |   |   |   |   |
| May 2024 poll, same description wording (support / oppose / undecided) | 500 | 0.58 | 0.32 | 0.1 | 0.044 |   |   |   |   |
| January 2026 minus May 2024, same wording, same style of weights |   | 0.0421 |   | +/- | 0.0629 | within error |   |   |   |
| What happened after the May 2024 poll: actual Yes %, November 2024 |   | 0.48 |   |   |   |   |   |   |   |
| E. Does the sample remember voting the way the county voted? (Yes as % of recalled Yes + No, November 2024) |   |   |   |   |   |   |   |   |   |
| Firm's weights |   | 0.594 |   |   |   |   |   |   |   |
| Our weights |   | 0.5485 |   |   |   |   |   |   |   |
| Actual |   | 0.48 |   |   |   |   |   |   |   |
| F. Party identification as a cross-check (Democratic share of Democrats + Republicans, leaners included) |   |   |   |   |   |   |   |   |   |
| Firm's weights |   | 0.5685 |   |   |   |   |   |   |   |
| Our weights |   | 0.5333 |   |   |   |   |   |   |   |
| Democratic share of two-party presidential vote, November 2024 |   | 0.5099 |   |   |   |   |   |   |   |
| G. Main reason for opposing or being undecided (Q10), both wordings, our weights |   |   |   |   |   |   |   |   |   |
| Group | Interviews | Taxes too high | Not needed, service fine | Do not trust county to run it | Need more information / confusing | Other |   |   |   |
| Opponents | 438 | 0.4485 | 0.1691 | 0.1923 | 0.1208 | 0.0693 |   |   |   |
| Undecided | 97 | 0.225 | 0.0214 | 0.1496 | 0.4998 | 0.1041 |   |   |   |
| H. Share "very concerned" about an ambulance taking more than 20 minutes (Q5), our weights |   |   |   |   |   |   |   |   |   |
| City of Marchand | 334 | 0.4079 |   |   |   |   |   |   |   |
| City of Port Renard | 131 | 0.3993 |   |   |   |   |   |   |   |
| Villages | 214 | 0.3842 |   |   |   |   |   |   |   |
| Inland towns | 203 | 0.2241 |   |   |   |   |   |   |   |
| Lakeshore towns | 322 | 0.2795 |   |   |   |   |   |   |   |

**Sheet: Survey\_groups**

| Who supports it and who does not |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Our weights. Ballot wording is the better guide to a vote but has half the interviews. Both-wordings figures run high for everyone; use them to compare groups, not to predict. |   |   |   |   |   |   |   |   |   |
| BALLOT WORDING (Form A) |   |   |   |   |   |   |   |   |   |
| Group | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Region |   |   |   |   |   |   |   |   |   |
| City of Marchand | 171 | 0.5127 | 0.372 | 0.1153 | 0.0929 | 0.1407 | 0.1743 | 0.5795 | 0.0985 |
| City of Port Renard | 65 | 0.3776 | 0.5434 | 0.079 | 0.1334 | -0.1658 | 0.2658 | 0.41 | 0.1438 |
| Villages | 101 | 0.5008 | 0.3863 | 0.1128 | 0.111 | 0.1145 | 0.2106 | 0.5645 | 0.1187 |
| Inland towns | 112 | 0.3745 | 0.535 | 0.0906 | 0.1026 | -0.1605 | 0.2008 | 0.4118 | 0.1101 |
| Lakeshore towns | 153 | 0.4156 | 0.4705 | 0.1139 | 0.0908 | -0.0549 | 0.1747 | 0.469 | 0.0985 |
| Age |   |   |   |   |   |   |   |   |   |
| 18-34 | 61 | 0.4714 | 0.4415 | 0.0872 | 0.145 | 0.0299 | 0.2786 | 0.5164 | 0.1526 |
| 35-49 | 137 | 0.4498 | 0.4578 | 0.0924 | 0.0968 | -0.008 | 0.1851 | 0.4956 | 0.1019 |
| 50-64 | 189 | 0.4291 | 0.4473 | 0.1236 | 0.0827 | -0.0182 | 0.1572 | 0.4896 | 0.0897 |
| 65 and over | 215 | 0.4909 | 0.3901 | 0.1189 | 0.0792 | 0.1008 | 0.1485 | 0.5572 | 0.0844 |
| Under 50 | 198 | 0.4605 | 0.4496 | 0.0898 | 0.0872 | 0.0109 | 0.1672 | 0.506 | 0.0918 |
| Under 65 | 387 | 0.4494 | 0.4488 | 0.1018 | 0.0635 | 0.0006 | 0.1215 | 0.5003 | 0.0676 |
| Gender |   |   |   |   |   |   |   |   |   |
| Women | 311 | 0.4745 | 0.4537 | 0.0718 | 0.0735 | 0.0208 | 0.1439 | 0.5112 | 0.0775 |
| Men | 291 | 0.4434 | 0.414 | 0.1426 | 0.0728 | 0.0294 | 0.1343 | 0.5172 | 0.0783 |
| Education |   |   |   |   |   |   |   |   |   |
| High school or less | 102 | 0.3846 | 0.5166 | 0.0989 | 0.1164 | -0.132 | 0.2236 | 0.4268 | 0.1242 |
| Some college or associate's | 186 | 0.4081 | 0.469 | 0.1229 | 0.0849 | -0.0609 | 0.1625 | 0.4653 | 0.0926 |
| Bachelor's or higher | 310 | 0.601 | 0.3043 | 0.0947 | 0.0635 | 0.2967 | 0.1164 | 0.6639 | 0.0639 |
| Party, with leaners |   |   |   |   |   |   |   |   |   |
| Democrat | 286 | 0.6459 | 0.2519 | 0.1021 | 0.0754 | 0.394 | 0.1394 | 0.7194 | 0.0773 |
| Independent | 59 | 0.4336 | 0.4116 | 0.1548 | 0.1764 | 0.022 | 0.311 | 0.513 | 0.1837 |
| Republican | 250 | 0.2419 | 0.6547 | 0.1035 | 0.0672 | -0.4128 | 0.1342 | 0.2698 | 0.0739 |
| DESCRIPTION WORDING (Form B) |   |   |   |   |   |   |   |   |   |
| Group | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Region |   |   |   |   |   |   |   |   |   |
| City of Marchand | 163 | 0.7001 | 0.2329 | 0.0671 | 0.0853 | 0.4672 | 0.1586 | 0.7504 | 0.0842 |
| City of Port Renard | 66 | 0.5396 | 0.4059 | 0.0545 | 0.1377 | 0.1337 | 0.269 | 0.5707 | 0.1423 |
| Villages | 113 | 0.5408 | 0.4145 | 0.0447 | 0.1116 | 0.1264 | 0.221 | 0.5661 | 0.1158 |
| Inland towns | 91 | 0.3603 | 0.6203 | 0.0194 | 0.1069 | -0.26 | 0.2138 | 0.3674 | 0.1088 |
| Lakeshore towns | 169 | 0.4842 | 0.4081 | 0.1077 | 0.0888 | 0.076 | 0.1729 | 0.5426 | 0.0971 |
| Age |   |   |   |   |   |   |   |   |   |
| 18-34 | 66 | 0.6256 | 0.3184 | 0.0561 | 0.1327 | 0.3072 | 0.2534 | 0.6627 | 0.1337 |
| 35-49 | 153 | 0.5061 | 0.4553 | 0.0386 | 0.0947 | 0.0507 | 0.1884 | 0.5264 | 0.098 |
| 50-64 | 188 | 0.4654 | 0.4395 | 0.095 | 0.0843 | 0.0259 | 0.1608 | 0.5143 | 0.0889 |
| 65 and over | 195 | 0.7491 | 0.215 | 0.0359 | 0.0694 | 0.5342 | 0.1339 | 0.777 | 0.069 |
| Under 50 | 219 | 0.5632 | 0.3899 | 0.0469 | 0.0819 | 0.1733 | 0.1594 | 0.5909 | 0.0835 |
| Under 65 | 407 | 0.528 | 0.4077 | 0.0642 | 0.061 | 0.1203 | 0.1179 | 0.5643 | 0.0629 |
| Gender |   |   |   |   |   |   |   |   |   |
| Women | 289 | 0.6276 | 0.316 | 0.0564 | 0.0713 | 0.3116 | 0.1363 | 0.6651 | 0.072 |
| Men | 313 | 0.5204 | 0.4192 | 0.0604 | 0.0717 | 0.1012 | 0.1393 | 0.5538 | 0.0742 |
| Education |   |   |   |   |   |   |   |   |   |
| High school or less | 93 | 0.4345 | 0.5215 | 0.044 | 0.1224 | -0.087 | 0.2405 | 0.4545 | 0.1258 |
| Some college or associate's | 169 | 0.5431 | 0.3995 | 0.0574 | 0.0894 | 0.1436 | 0.1716 | 0.5762 | 0.0909 |
| Bachelor's or higher | 335 | 0.7113 | 0.2169 | 0.0718 | 0.0561 | 0.4944 | 0.1014 | 0.7663 | 0.0537 |
| Party, with leaners |   |   |   |   |   |   |   |   |   |
| Democrat | 279 | 0.7933 | 0.1453 | 0.0614 | 0.0608 | 0.648 | 0.1109 | 0.8452 | 0.058 |
| Independent | 50 | 0.6881 | 0.2648 | 0.0471 | 0.1578 | 0.4233 | 0.3082 | 0.7221 | 0.1613 |
| Republican | 264 | 0.3243 | 0.6161 | 0.0596 | 0.0765 | -0.2919 | 0.1506 | 0.3448 | 0.0799 |
| BOTH WORDINGS COMBINED |   |   |   |   |   |   |   |   |   |
| Group | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Region |   |   |   |   |   |   |   |   |   |
| City of Marchand | 334 | 0.6042 | 0.3041 | 0.0917 | 0.0645 | 0.3002 | 0.1203 | 0.6652 | 0.066 |
| City of Port Renard | 131 | 0.4576 | 0.4755 | 0.0669 | 0.0974 | -0.0179 | 0.1922 | 0.4904 | 0.103 |
| Villages | 214 | 0.5217 | 0.401 | 0.0773 | 0.0787 | 0.1207 | 0.1531 | 0.5654 | 0.083 |

… (27 more rows in the original file)

**Sheet: Timing**

| November 2026 or April 2027? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feeds report section 5. Past electorates stand in for future ones: November 2022 for November 2026 (both midterms), April 2023 and April 2025 for April 2027 (Supreme Court springs). |   |   |   |   |   |   |   |   |   |
| A. Geography only: 2024 and 2022 regional Yes rates applied to each kind of electorate |   |   |   |   |   |   |   |   |   |
| Region | Ballots Nov 2022 | Ballots Nov 2024 | Ballots Apr 2023 | Ballots Apr 2025 | Yes % 2022 | Yes % 2024 |   |   |   |
| City of Marchand | 33383 | 37014 | 20840 | 24779 | 0.587 | 0.5983 |   |   |   |
| City of Port Renard | 7146 | 9954 | 4693 | 5871 | 0.4705 | 0.4632 |   |   |   |
| Villages | 13257 | 17023 | 9320 | 11456 | 0.4671 | 0.4711 |   |   |   |
| Inland towns | 12455 | 17715 | 7445 | 9915 | 0.3076 | 0.309 |   |   |   |
| Lakeshore towns | 7506 | 10557 | 4869 | 6246 | 0.4147 | 0.4155 |   |   |   |
| Total ballots | 73747 | 92263 | 47167 | 58267 |   |   |   |   |   |
| City of Marchand share | 0.4527 | 0.4012 | 0.4418 | 0.4253 |   |   |   |   |   |
| Expected Yes % at 2024 regional rates | 0.4949 | 0.4838 | 0.4952 | 0.4909 |   |   |   |   |   |
| Expected Yes % at 2022 regional rates | 0.4894 | 0.4789 | 0.4898 | 0.4857 |   |   |   |   |   |
| Assumes ballots left blank are spread evenly, i.e. the question is on side 1 everywhere. |   |   |   |   |   |   |   |   |   |
| Votes short of a tie, Nov 2022-size electorate at 2024 rates | 723.958 |   |   |   |   |   |   |   |   |
| Four Marchand wards with the fewest residents over 65 (8, 9, 10, 14), ballots | 3800 | 5140 | 1548 | 2166 |   |   |   |   |   |
| B. Survey, ballot wording, our weights: people with a record of voting in each kind of election |   |   |   |   |   |   |   |   |   |
| Estimate | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Voted November 2022 | 440 | 0.4843 | 0.4069 | 0.1088 | 0.0602 | 0.0775 | 0.1133 | 0.5435 | 0.0635 |
| Voted November 2024 | 561 | 0.4558 | 0.4338 | 0.1104 | 0.054 | 0.022 | 0.1028 | 0.5124 | 0.0578 |
| Voted April 2023 | 335 | 0.4834 | 0.4161 | 0.1005 | 0.0683 | 0.0673 | 0.1301 | 0.5374 | 0.0723 |
| Voted April 2025 | 397 | 0.4946 | 0.3931 | 0.1123 | 0.0626 | 0.1015 | 0.1175 | 0.5571 | 0.0662 |
| Say certain to vote November 2026 | 529 | 0.476 | 0.4182 | 0.1058 | 0.0556 | 0.0578 | 0.105 | 0.5323 | 0.0587 |
| Say certain to vote April 2027 | 412 | 0.4788 | 0.3958 | 0.1255 | 0.0602 | 0.083 | 0.1122 | 0.5474 | 0.0642 |
| C. Make-up of each group (both wordings, our weights) |   |   |   |   |   |   |   |   |   |
| Group | Interviews | 65 and over | Under 35 | Bachelor's or higher | City of Marchand |   |   |   |   |
| All registered voters | 1204 | 0.2247 | 0.2435 | 0.3352 | 0.4284 |   |   |   |   |
| Voted November 2022 | 876 | 0.2634 | 0.1742 | 0.3923 | 0.4565 |   |   |   |   |
| Voted November 2024 | 1118 | 0.2368 | 0.2214 | 0.3425 | 0.4154 |   |   |   |   |
| Voted April 2023 | 666 | 0.297 | 0.1325 | 0.4291 | 0.431 |   |   |   |   |
| Voted April 2025 | 796 | 0.2899 | 0.1402 | 0.4275 | 0.419 |   |   |   |   |
| Say certain to vote November 2026 | 1051 | 0.2451 | 0.2057 | 0.3636 | 0.4305 |   |   |   |   |
| Say certain to vote April 2027 | 836 | 0.2708 | 0.1477 | 0.4192 | 0.41 |   |   |   |   |
| D. Is the April-type group different from the November-type group? (ballot wording; allows for people who are in both) |   |   |   |   |   |   |   |   |   |
| Yes, April 2025 voters minus November 2022 voters |   | 0.0103 |   | +/- | 0.0435 | within chance |   |   |   |
| Yes minus No, April 2025 voters minus November 2022 voters |   | 0.024 |   | +/- | 0.0828 | within chance |   |   |   |
| E. Same groups after the recall check (recalled 2024 votes rescaled to the actual 2024 result) |   |   |   |   |   |   |   |   |   |
| Estimate | Interviews | Yes / support | No / oppose | Undecided | Margin, Yes (+/-) | Yes minus No | Margin, Yes minus No (+/-) | Yes % of decided | Margin, Yes % of decided (+/-) |
| Voted November 2022 | 440 | 0.4555 | 0.4353 | 0.1092 | 0.061 | 0.0201 | 0.1161 | 0.5113 | 0.0652 |
| Voted April 2025 | 397 | 0.4612 | 0.4221 | 0.1167 | 0.0628 | 0.0391 | 0.1189 | 0.5221 | 0.0674 |

**Sheet: Survey\_weights**

| How the January survey was reweighted |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| New weight = firm's weight x region x age x gender x education factor x constant. Factors were solved by iterative proportional fitting (raking) outside Excel and pasted as values; the "achieved" columns prove they hit every target. |   |   |   |   |   |   |   |   |
| Characteristic | Code | Target share | Factor (main weight) | Achieved | Miss (points) | Factor (vote-history check) | Achieved | Miss (points) |
| Region |   |   |   |   |   |   |   |   |
| City of Marchand | 1 | 0.4284 | 1.0412 | 0.4284 | -0 | 1.0452 | 0.4284 | -0 |
| City of Port Renard | 2 | 0.1094 | 0.9242 | 0.1094 | 0 | 0.9138 | 0.1094 | 0 |
| Villages | 3 | 0.1791 | 1.0535 | 0.1791 | -0 | 1.025 | 0.1791 | -0 |
| Inland towns | 4 | 0.1779 | 0.9188 | 0.1779 | 0 | 0.9335 | 0.1779 | 0 |
| Lakeshore towns | 5 | 0.1053 | 0.9852 | 0.1053 | 0 | 0.9983 | 0.1053 | 0 |
| Age |   |   |   |   |   |   |   |   |
| 18-34 | 18-34 | 0.2435 | 0.9718 | 0.2435 | -0 | 0.9063 | 0.2435 | 0 |
| 35-49 | 35-49 | 0.2551 | 1.0753 | 0.2551 | 0 | 1.053 | 0.2551 | -0 |
| 50-64 | 50-64 | 0.2767 | 0.99 | 0.2767 | -0 | 1.035 | 0.2767 | 0 |
| 65+ | 65+ | 0.2247 | 0.9654 | 0.2247 | -0 | 1.0119 | 0.2247 | -0 |
| Gender |   |   |   |   |   |   |   |   |
| Women | F | 0.5065 | 0.9828 | 0.5065 | 0 | 0.9873 | 0.5065 | -0 |
| Men | M | 0.4935 | 1.0183 | 0.4935 | -0 | 1.0134 | 0.4935 | 0 |
| Education |   |   |   |   |   |   |   |   |
| High school or less | HS | 0.2868 | 1.8904 | 0.2868 | -0 | 1.8107 | 0.2868 | -0 |
| Some college or associate's | SC | 0.3754 | 1.254 | 0.3754 | 0 | 1.2523 | 0.3754 | 0 |
| Bachelor's or higher | BA | 0.3378 | 0.6099 | 0.3378 | 0 | 0.6338 | 0.3378 | -0 |
| Refused education (left as is) | REF |   | 1 |   |   | 1 |   |   |
| Vote history (check weight only) |   |   |   |   |   |   |   |   |
| Voted in 0 of last 4 | 0 | 0.105 |   |   |   | 1.5615 | 0.105 | 0 |
| Voted in 1 of last 4 | 1 | 0.2131 |   |   |   | 1.0439 | 0.2131 | 0 |
| Voted in 2 of last 4 | 2 | 0.1881 |   |   |   | 1.0366 | 0.1881 | 0 |
| Voted in 3 of last 4 | 3 | 0.1649 |   |   |   | 0.9358 | 0.1649 | -0 |
| Voted in 4 of last 4 | 4 | 0.3289 |   |   |   | 0.882 | 0.3289 | -0 |
| Constant (average weight = 1) |   |   | 1 |   |   | 1 |   |   |
| What weighting costs in precision (design effect = n x sum of squared weights / square of sum) |   |   |   |   |   |   |   |   |
| Weight | Interviews | Design effect | Effective interviews | Margin of error, all 1,204 (points) |   |   |   |   |
| Firm's weight | 1204 | 1.3839 | 869.999 | 0.0332 |   |   |   |   |
| Our main weight | 1204 | 1.6849 | 714.586 | 0.0367 |   |   |   |   |
| Vote-history check | 1204 | 1.7308 | 695.615 | 0.0372 |   |   |   |   |
| Recall check weight: our main weight, with recalled Yes and No voters rescaled so recalled 2024 votes split the way the county actually did. |   |   |   |   |   |   |   |   |
| Factor, recalled Yes |   |   | 0.8751 |   |   |   |   |   |
| Factor, recalled No |   |   | 1.1518 |   |   |   |   |   |

… (4 more sheets in the original file: Benchmarks, Returns\_2022, Returns\_2024, Survey\_data)

## Nicolet\_EMS\_Referendum\_Report.docx

[Open the file](output/Nicolet_EMS_Referendum_Report.docx) · Word document, 362 KB

For Margaret Day and the Community Investment Committee, meeting of February 26, 2026. From Logan Dubois, Public Affairs. February 20, 2026.

[TABLE]

**Why it lost twice.** The City of Marchand votes Yes by about 59 to 41. Every other region of the county votes No, and together they outvote the city. That was true in 2022 and in 2024, and nothing in the returns or the January survey shows it has changed. The losses were narrow: 48.9 percent Yes, then 48.0. About 1,700 people switching from No to Yes would have reversed the second one.

**Who supports it.** Democrats, college graduates and Marchand residents do. Republicans, voters without a bachelor’s degree and inland-town residents lean against.

**The five points in Austin Garza’s letter**

| **The letter says**                     | **What the evidence shows**                                                                                                                                    | **Verdict**                  |
|-----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|
| 1\. We lost ground in the towns         | Town support held steady, at 34.8% in 2022 and 34.9% in 2024. The town deficit grew because 39% more town votes were cast.                                     | **Right count, wrong cause** |
| 2\. Seniors sank it                     | Older wards are mostly town wards, and the towns vote No. In the survey, voters 65 and over favor the ballot question 49 to 39. Younger voters split 45 to 45. | **Not supported**            |
| 3\. The Marchand ballot cost us the win | The layout left about 3,900 extra ballots blank and cost about 590 net votes. Without it, the measure still loses by about 2,800.                              | **Real, but far too small**  |
| 4\. The public is with us now           | The 56% averages two questions, one of which never mentions cost. On the ballot question, corrected for education, it is 46 to 43.                             | **Not shown**                |
| 5\. November, not April                 | The returns and the survey show no measurable difference between the dates. Older voters are not a reason to avoid April.                                      | **Not supported**            |

**How sure are we?** The counts and the ballot-layout finding are solid: they rest on the official canvass. The survey figure is not: each number could be off by 5 points either way, and the checks we can make suggest it flatters the measure. No one has tested what a campaign would change.

This report does not recommend for or against the endorsement or the \$350,000. Section 6 lists three things that would firm up the picture first.

#### 1. The towns did not turn. More of them voted.

The letter’s totals are right. The countywide Yes share slipped from 48.9 to 48.0 percent, and the town deficit grew from 5,838 votes to 8,017. But the towns did not become more opposed. Their Yes votes and their No votes both grew by about 39 percent, so the same split produced a bigger gap.

Table 1. Support barely moved in any region. The number of votes did.

| **Region**          | **Yes 2022** | **Yes 2024** | **Margin 2022** | **Margin 2024** | **Votes 2022** | **Votes 2024** | **Change in votes** |
|---------------------|--------------|--------------|-----------------|-----------------|----------------|----------------|---------------------|
| City of Marchand    | 58.7%        | 59.8%        | +5,578          | +6,279          | 32,072         | 31,941         | 0%                  |
| City of Port Renard | 47.1%        | 46.3%        | −405            | −695            | 6,865          | 9,451          | +38%                |
| Villages            | 46.7%        | 47.1%        | −840            | −926            | 12,762         | 16,036         | +26%                |
| Inland towns        | 30.8%        | 30.9%        | −4,606          | −6,320          | 11,970         | 16,548         | +38%                |
| Lakeshore towns     | 41.5%        | 41.6%        | −1,232          | −1,697          | 7,218          | 10,047         | +39%                |
| **County**          | **48.9%**    | **48.0%**    | **−1,505**      | **−3,359**      | **70,887**     | **84,023**     | **+19%**            |

Yes is the share of Yes plus No votes, the basis the clerk and the letter use. Lakeshore towns: Beaulieu, Kessler, La Rive, Two Elms, Vanderhoef.

Marchand annexed land from the Town of Marchand in 2023, and the clerk grouped small wards differently in the two years. On identical ground the towns moved from 34.8 to 35.2 percent Yes, and 21 of 34 town areas moved toward Yes.

**What changed was who was in the count.** The presidential election brought out 37 percent more ballots outside Marchand but only 11 percent more in the city. Then thousands of Marchand ballots left the question blank (section 3). The city’s share of the votes on this question fell from 45 to 38 percent.

Figure 1. What moved the countywide Yes share, in percentage points

(picture: Step chart. 48.9 percent in 2022, minus 1.0 from more votes cast outside Marchand, minus 0.4 from blank ballots, plus 0.5 from change within regions, to 48.0 percent in 2024.)

The vertical axis starts at 46% so the steps are visible. Workbook: Regions.

**Why it lost both times.** In 2022 Marchand gave the measure a 5,578-vote lead and the rest of the county erased it with a 7,083-vote deficit. In 2024 the figures were 6,279 and 9,638. To win on Marchand alone, the city would have needed to vote 61 percent Yes in 2022 and 65 percent in 2024. It gave 59 and 60.

The measure also ran behind the top Democratic candidate each time, by 5.6 points in 2022 and 3.0 in 2024, so some voters friendly to that ticket did not support it. When survey respondents who oppose the measure are asked why, 45 percent say taxes are already too high, 19 percent do not trust the county to run it, and 17 percent say service is fine now.

**The limit.** Returns count votes, not people. Some town voters may have switched each way and canceled out. We can say only that the net effect was close to zero.

#### 2. Seniors did not sink it

The letter’s chart is drawn correctly: across the county, older wards did vote No more often. But it compares the city with the country. The towns are older than Marchand, and they also oppose the measure for reasons that need not involve age. Compare wards only with others in the same region and the pattern disappears. In four of the five regions the older wards were, if anything, slightly more favorable.

Figure 2. Age and support, measured two ways

(picture: Left: scatter of wards by share of adults 65 and over and Yes vote, with nearly flat or rising trend lines inside four regions and a slightly falling one in inland towns. Right: support by age in the January survey and May 2024 poll; voters 65 and over are highest each time.)

January figures use our education-corrected weights. May 2024 figures are as published. Workbook: Ward_age, Survey_groups.

The survey asked individuals, which settles what a ward chart cannot. On the ballot question, voters 65 and over favor the measure 49 to 39, and everyone younger splits 45 to 45. That difference alone could be chance. With both wordings combined, seniors are 12 points more supportive (plus or minus 7), and the coalition’s own May 2024 poll also had them highest.

**One part of the letter holds up.** Cost matters to older voters. Support among them is 75 percent when they hear a description without tax figures and 49 percent when they hear the ballot question. That is a larger drop than among younger voters. It brings seniors down to about where everyone else is, not below.

**Who supports it.** The clear divides are party, education and place. Democrats, college graduates and Marchand residents favor it. Republicans, voters without a bachelor’s degree and inland-town residents lean against. Women and men hardly differ on the ballot question (47 and 44 percent Yes). Inland-town voters are also the least worried about slow ambulances: 22 percent are “very concerned” about a 20-minute wait, against 41 percent in Marchand.

Table 2. Who supports it and who does not

| **Group**                    | **Interviews** | **Ballot: Yes** | **Ballot: No** | **Margin on Yes** | **Both: Yes** | **Both: No** | **Margin on Yes** |
|------------------------------|----------------|-----------------|----------------|-------------------|---------------|--------------|-------------------|
| **Region**                   |                |                 |                |                   |               |              |                   |
| City of Marchand             | 171            | 51              | 37             | ±9                | 60            | 30           | ±6                |
| City of Port Renard          | 65             | 38              | 54             | ±13               | 46            | 48           | ±10               |
| Villages                     | 101            | 50              | 39             | ±11               | 52            | 40           | ±8                |
| Inland towns                 | 112            | 37              | 53             | ±10               | 37            | 57           | ±7                |
| Lakeshore towns              | 153            | 42              | 47             | ±9                | 45            | 44           | ±6                |
| **Age**                      |                |                 |                |                   |               |              |                   |
| 18–34                        | 61             | 47              | 44             | ±15               | 55            | 38           | ±10               |
| 35–49                        | 137            | 45              | 46             | ±10               | 48            | 46           | ±7                |
| 50–64                        | 189            | 43              | 45             | ±8                | 45            | 44           | ±6                |
| 65 and over                  | 215            | 49              | 39             | ±8                | 61            | 31           | ±6                |
| **Education**                |                |                 |                |                   |               |              |                   |
| High school or less          | 102            | 38              | 52             | ±12               | 41            | 52           | ±8                |
| Some college or associate's  | 186            | 41              | 47             | ±8                | 47            | 44           | ±6                |
| Bachelor's or higher         | 310            | 60              | 30             | ±6                | 66            | 26           | ±4                |
| **Party, including leaners** |                |                 |                |                   |               |              |                   |
| Democrat                     | 286            | 65              | 25             | ±8                | 72            | 20           | ±5                |
| Independent                  | 59             | 43              | 41             | ±18               | 55            | 34           | ±12               |
| Republican                   | 250            | 24              | 65             | ±7                | 28            | 63           | ±5                |

Percent; the rest are undecided. “Ballot” is the half of the sample read the ballot question. “Both” adds the half read the description; it runs high for everyone and is useful only for comparing groups. Interviews are for the ballot question. Margins are in points.

#### 3. The Marchand ballot hurt, but did not decide it

In 2024 the question was on the back of the ballot in City of Marchand wards 1–21 and 37. It was also on the back in four wards the letter does not mention: Eddy Falls 1–2 and Town of Marchand 1–2. The effect on those ballots is unmistakable.

Figure 3. Share of ballots left blank on each question

(picture: Bar chart. Blank rates were nearly equal in both sets of wards in 2022 and on the 2024 state question. On the 2024 county question they were 4.7 percent with side-1 ballots and 20.5 percent with side-2 ballots.)

The same wards had normal blank rates in 2022, and on the state question printed on the front in 2024. Workbook: Ballot_layout.

**The letter’s 5,030 is not the number lost to the layout.** It counts every blank in the city, including wards where the question was on the front and the few percent who skip it in any election. Taking out those normal blanks, and adding the wards outside the city, leaves about **3,900 ballots** that the layout cost.

**Those voters would not all have voted Yes.** If they had split as their neighbors did, about 57 to 43, the measure would have gained roughly 2,260 Yes votes and 1,670 No votes, or **590 net**. The loss would have been about 2,770 votes instead of 3,359, at 48.4 percent Yes.

To change the result, 93 percent of the missing voters would have had to vote Yes. The best ward in the county gave it 66 percent. Even counting all 5,030 blanks as the letter does, they would have had to vote 83 percent Yes.

**The limit.** We cannot know how people who skipped the question would have voted. But no plausible split closes the gap: at 80 percent Yes, the measure still loses by about 1,000.

#### 4. Where voters stand: a tie, not a clear lead

The published 56 percent is an accurate average of two different questions. A random half of respondents heard the ballot question, with its \$5.8 million a year and 17.2 percent levy increase. The other half heard a description of the service that never mentions cost. Only the first group tells us about a vote.

Figure 4. From the published headline to our estimate (percent)

(picture: Stacked bars of yes, undecided, no. Published headline 56, 8, 36. Description only 62, 6, 32. Ballot question 50, 10, 40. Ballot question education corrected 46, 11, 43. Also matched to 2024 vote 43, 11, 46.)

Our best estimate is the fourth bar. The fifth is a stress test. Workbook: Survey_results.

**Wording is worth 12 points.** Support is 62 percent on the description and 50 percent on the ballot question.

**The sample has too many college graduates.** They are 55 percent of the weighted sample but about 34 percent of registered voters, by our estimate from census and registration data. The firm did not adjust for this, and it matters because 60 percent of graduates say Yes against 40 percent of everyone else. Correcting it gives our best estimate: **46 Yes, 43 No, 11 undecided**.

**How sure we can be.** Each figure carries a margin of about 5 points. The gap between them carries about 10, so the survey fits anything from Yes ahead by 12 to No ahead by 7. The published 2.8-point margin covers the full sample and leaves out the effect of weighting.

The errors we cannot fully correct probably flatter the measure:

- Even after our correction, respondents recall voting 55 percent Yes in 2024. The county voted 48. Memory is unreliable, but adjusting for it gives 43 Yes and 46 No, or 48 percent of decided voters: the 2024 result again.

- Just before the ballot question, everyone was asked four questions about slow ambulances, missing night paramedics, emergency-room waits and equal care. Voters in a booth will not be.

- Only 7.1 percent of those contacted cooperated, and regular voters are overrepresented. Adjusting for voting history moves the result by less than a point, to 46 Yes and 44 No.

**Has opinion moved since 2024?** We see no evidence of it. The coalition’s May 2024 poll used the same cost-free description and found 58 percent support. Six months later the measure got 48. This January the description drew 62 percent on comparable weights, a 4-point change that is within the error of the two polls. The letter’s “eight points better than election night” sets that kind of number beside an actual vote.

The letter also claims majorities in four of five regions. On the ballot question, Marchand (51 percent) and the villages (50) sit at about half, within error. Port Renard and both groups of towns are below it.

#### 5. November 2026 or April 2027: the data do not favor either

The letter would avoid April because April voters are older. They are, modestly. But older voters are not the measure’s problem (section 2), so the reason fails. We compared the two kinds of electorate using past elections of each type.

Table 3. The two electorates side by side

|                                                           | **November type** | **April type**                         |
|-----------------------------------------------------------|-------------------|----------------------------------------|
| Elections used as a guide                                 | November 2022     | April 2025 (April 2023 in parentheses) |
| Ballots cast                                              | 73,747            | 58,267 (47,167)                        |
| City of Marchand share of ballots                         | 45%               | 43% (44%)                              |
| Voters 65 and over (survey)                               | 26%               | 29% (30%)                              |
| Expected Yes share if each region votes as it did in 2024 | 49.5%             | 49.1% (49.5%)                          |
| Survey, ballot question, among people who voted then      | 48 Yes, 41 No     | 49 Yes, 39 No (48 Yes, 42 No)          |

Expected shares assume no unusual number of blank ballots. Workbook: Timing.

**The returns** put either electorate at 49 to 49.5 percent Yes, just short. A 2022-size turnout with a clean ballot would leave the measure about 720 votes behind.

**The survey** shows a 1-point difference in Yes between the two groups, with a margin of 4. Both groups look better than registered voters as a whole, but their leads (8 and 10 points) are also inside the margin of error (11 and 12). After the same 2024 recall check, they shrink to 2 and 4.

So the choice should rest on other grounds. Three to weigh:

- **Turnout.** An April win takes fewer votes. But the four Marchand wards with the fewest seniors, all about 60 percent Yes, cast 3,800 ballots in November 2022 and 2,166 in April 2025.

- **Ballot space.** Crowded ballots are what pushed the question to the back in 2024. The risk returns in any election with a long ballot.

- **Time.** April allows five more months to test the question and the campaign. It may also delay funding. That is a question for the county’s lawyers.

#### 6. Where the evidence runs out, and what would firm it up

**What we cannot tell the committee**

- **What \$350,000 would buy.** Nothing in hand measures the effect of a campaign, for or against. In May 2024, 64 percent told the coalition’s pollster that slow response times made them much more likely to support the measure. It then lost.

- **How people will react to the next question.** The survey used the 2024 tax figures. A new vote would carry new ones.

- **The exact education mix of registered voters.** No file records it. If college graduates are 31 percent rather than 34, Yes is 45; if 40, it is 47. It is a tie either way.

- **What else will be on the ballot,** or who will turn out for it. Past elections are a guide, not a forecast.

**Three things that would help before money is committed**

1.  **A short new survey that asks the ballot question first,** with the dollar figures the county would actually print, and corrects for education. With about 1,200 interviews all on the ballot question, the margin would fall from 5 points to under 4. That still might not separate a narrow win from a narrow loss.

2.  **Layout proofs for every ballot style** from the county clerk before printing. We understand State Senate Districts 1 and 19, absent in 2024, are due on the November 2026 ballot. They cover the wards that had the question on the front last time. It fit on the front everywhere in November 2022, so this is something to check, not a prediction.

3.  **A reading from the county’s lawyers** on which dates state law allows and which budget year each would fund.

**About the data.** Vote counts are from the clerk’s official canvass; every ward total reconciles. Juneau Shores Health and the coalition shared the cost of the January survey, and the firm that ran it, Fieldnorth Research, also polled for the coalition in 2024. We recalculated all survey results from the 1,204 individual interviews. The survey covered registered voters on the state list, so people who register on Election Day are missing. Margins are at the 95 percent level. The companion workbook links the figures in this report to their calculations.
