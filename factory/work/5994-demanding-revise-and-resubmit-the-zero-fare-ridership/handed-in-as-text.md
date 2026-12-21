# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RTER-25-0417\_replication.zip

[Open the file](output/RTER-25-0417_replication.zip) · ZIP archive, 157 KB

```
RTER-25-0417_replication/README.md  (3,958 bytes)
RTER-25-0417_replication/code/step5_outputs.py  (20,595 bytes)
RTER-25-0417_replication/code/step4_cost.py  (5,453 bytes)
RTER-25-0417_replication/code/step3_checks.py  (5,616 bytes)
RTER-25-0417_replication/code/step2_effects.py  (7,917 bytes)
RTER-25-0417_replication/code/step1_submitted.py  (1,973 bytes)
RTER-25-0417_replication/code/make_practice_data.py  (5,081 bytes)
RTER-25-0417_replication/code/run_all.py  (1,515 bytes)
RTER-25-0417_replication/code/rterlib.py  (14,202 bytes)
RTER-25-0417_replication/results/results_workbook.xlsx  (46,086 bytes)
RTER-25-0417_replication/results/run_log.txt  (9,781 bytes)
RTER-25-0417_replication/results/figure1.png  (98,003 bytes)
RTER-25-0417_replication/data/PUT_FILES_HERE.txt  (91 bytes)
RTER-25-0417_replication/requirements.txt  (76 bytes)
```

## RTER-25-0417\_response\_letter.docx

[Open the file](output/RTER-25-0417_response_letter.docx) · Word document, 44 KB

Linnton College of Transportation  
Portland, Oregon

22 June 2026

Priya Pruitt, Co-Editor  
Regional Transport Economics Review

**Manuscript RTER-25-0417, revised.** New title: “What Free Fares Buy: The Ridership Gain and Its Cost at Small Transit Agencies”

Dear Priya,

Thank you for the decision and for three useful reports. **The main findings of the paper have changed**, and as section 3 of the guidelines asks, we say so first.

**What changed**

|                                                      | **Submitted** | **Revised**      | **95% interval**                          |
|------------------------------------------------------|---------------|------------------|-------------------------------------------|
| Effect of zero fare on ridership                     | 34 percent    | 23 percent       | 20 to 26 percent                          |
| Cost per added boarding, zero fare (2022 dollars)    | \$2.27        | \$8.41           | \$7.41 to \$9.55                          |
| Cost per added boarding, more service (2022 dollars) | \$16.99       | \$14.06          | not given; rests on an assumed elasticity |
| Under the \$5.00 grant limit?                        | Yes           | No, on full cost |                                           |

**Why the ridership effect fell.** Reviewing the Cooperative’s files for this revision, we found a problem that the reports do not raise directly. Twelve of the seventeen adopters changed how they count passengers when they gave up fares, or when the board made the change permanent: the farebox came out and automatic passenger counters went in. In 450 hand-checked trips the farebox caught 85.5 percent of passengers and the automatic counter 99.7 percent. So about 17 percent was added to reported boardings with no new riders. The information was in our project files in 2025 and we did not use it. The new estimator and correct dates alone move the estimate from 34 to 37 percent; correcting the counts then brings it to 26. At four adopters the same ballot measure also paid for more service; taking that out gives 23 percent. The five adopters that kept the same counting device give 24 percent. At three of them operators keyed every boarding once fares ended. We assume that the farebox ratio holds there too, and say so in the paper; our data agreement allows the tests to be published only as totals, so we can offer no separate figure.

**Why the cost rose.** The submitted table counted only lost fares, divided by an inflated number of riders. It left out the savings on fare collection, the paratransit fares and trips that federal rules tie to a zero fixed-route fare, and the bus hours agencies added after fares ended.

##### **For you as editor**

*The state associations.* If they are already quoting “by a third” or \$2.27, please tell them both figures are withdrawn. The abstract, Table 3 and the conclusion now give the same numbers: 23 percent, \$8.41, \$14.06 and \$5.00. Zero fare still costs less per rider than added service at average hourly cost; if an extra hour costs half that, the two cost the same. On full operating cost zero fare does not clear the grant limit. We have not established which costs the Fund counts, and the answer turns on it: lost fares alone are \$2.94 per added boarding, which would pass. The paper says so, and tells agencies to ask the Fund before they apply.

*Where the referees disagree.* We made four choices. (a) Referee 1 wants clean comparisons; Referee 2 wants log revenue hours and agency trends in the regression. We followed Referee 1 for the main estimate, dealt with the service problem directly, and report every specification Referee 2 asked for in Appendix Table A3, one change at a time and all together. All together they give 10 percent, which we think understates the effect, because the hours control and the trends each absorb part of it. (b) Referee 2 wants all of 2020 kept, and we keep the years; but we drop the quarters in which non-adopters were themselves fare-free. (c) Referee 3 wants us to tell agencies to drop the fare. The new numbers do not support that. (d) Referee 3 wants agencies named. Our data agreement forbids it.

*Data.* Clause 4.1 of the agreement bars us from passing the files to a publisher or its data editor, in original or recoded form. Bruce Nunez will therefore receive all the code, an aggregate results workbook, the log of our run, and a program that writes invented data in the same layout, so that he can run everything from start to finish. To reproduce our numbers he would have to apply to the Cooperative, which normally decides in six weeks. The Data Availability Statement says this. If the journal needs the check on the real data before acceptance, the application should go in now.

*Co-author.* Professor Lockhart is at a field site and out of contact until 6 July. She agreed to the revision going to you in both names, but she has not seen the final numbers. I will ask her to confirm them on her return, and would ask you not to send the paper to production before then. The agreement also requires a courtesy copy to the Cooperative before publication, which I will send.

*Length.* The main text is about 3,700 words including tables and abstract, with three tables and one figure. The abstract is 149 words.

#### Referee 1

> **1. Design.** *Two-way fixed effects uses earlier adopters as controls for later ones. Use an estimator built only on clean comparisons, show how far the answer moves, and report group-time averages by cohort.*

Done. We use the Callaway and Sant’Anna (2021) design with never-adopting agencies as controls. On the data as submitted it moves the estimate from 0.293 to 0.308, so the estimator was not what was wrong with the paper. The larger movements come from the corrections to the data, and Table 2 adds them one at a time: correct dates and controls (0.312), counts on one basis (0.234), levy-funded service removed (0.205).

While doing this we found that the treatment variable followed the date of the board’s vote. In some cases fares ended later, and four agencies had stopped collecting in spring 2020, more than a year before the vote. We now date the policy from the first quarter without fares, checked against fare revenue.

Averages by adoption cohort are in Appendix Table A2, and the workbook has every cohort by quarter. Four cohorts start low and build slowly; the 2020 cohort starts higher, at 0.11. Its counts are the least certain: riders boarded by the rear door from spring 2020, away from the farebox, which stayed the counter at most of these agencies until 2021, so the test ratio may not apply. If riders were missed that way the early effect is understated, so this does not explain the higher start. Few agencies were then charging fares to compare with. Row 8 of Table 2 leaves the cohort out and gives 22 percent. Dating by actual zero fare gives each of the five cohorts at least three agencies, which the data agreement requires.

Where: Sections 3, 4 and 7; Table 2; Appendix B; Appendix C, Table A2.

> **2. Inference.** *The standard errors are implausibly small. Say how many independent adoption decisions there are and base the inference on that.*

Agreed. There are fifteen independent decisions, because some boards run more than one agency, among 43 governing bodies. We now resample governing bodies and use the *t* distribution with fourteen degrees of freedom. On the submitted regression alone, clustering raises the standard error from 0.0065 to 0.023. The preferred estimate has a standard error of 0.012. In a permutation test that deals the fifteen decisions out at random, none of 1,999 draws is as large as our estimate.

Where: Section 4, last paragraph; Table 2; Appendix B.

> **3. Pre-trends.** *Replace Figure 1 with estimated event-time coefficients and intervals, with at least eight pre-adoption quarters.*

Done: quarters −8 to +10, with every adopter present at every quarter. The seven estimated pre-adoption coefficients are all within 0.017 of zero (joint test *p* = 0.70). We also plot the uncorrected series, because it shows the problem: about half of the leap in the first quarter was the change of counter, and about a sixth was levy-funded service.

Where: Figure 1; Section 5.

> **4. Magnitude.** *What elasticity does the estimate imply, how is it computed at a price of zero, and is it consistent with Simpson-Curtin?*

A log elasticity does not exist at zero. We report the shrinkage ratio, −0.23 (interval −0.26 to −0.20), which is the form of the Simpson-Curtin rule, and the midpoint arc elasticity, −0.10. The rule’s −0.33 is outside the interval: the response is about two-thirds of what it predicts. The submitted 34 percent would have matched the rule, for the wrong reason.

Where: Section 5, “Elasticity”; Appendix G.

> **5. Minor.** *State whether the text converts log points to percentages. Shorten the abstract.*

Both done. Table 2 now has a column of percentages and its note gives the formula. The abstract is down from 177 words to 149.

Where: Table 2; Section 4; Abstract.

#### Referee 2

> **1. Service is omitted.** *Log revenue hours belongs on the right-hand side of the main specification.*

The referee is right that service was a real omission, and it changed the paper. We have not put log hours in the main specification, for the following reason.

Hours changed for two different reasons. At four adopters a levy paid for more service on the day fares ended. That is a confounder, and it inflated our estimate. We remove it using three non-adopters that had similar levy-funded expansions with fares unchanged, and separately by leaving all seven agencies out (Table 2, rows 5 and 7).

The rest of the increase came afterwards. Hours at adopters do not rise for three quarters after fares end and then climb to 12 percent above the comparison group. The service records speak for a minority: five of the seventeen adopters recorded trips added for overloads, standing loads or pass-ups after fares ended, and no non-adopter recorded any. For the other twelve we infer the reason from the timing, and say so in the paper. On that evidence we treat the later hours as a result of zero fare. Holding them fixed would remove riders the policy brought.

The estimates with log hours are in Appendix Table A3 and Section 5. Added to the submitted regression, log hours gives 0.192. With corrected counts it gives 0.121, against 0.194 with the levy indicator. The coefficient on hours is then 0.78, against an elasticity of 0.56 from the levy expansions, which is what one would expect if hours also follow riders. A reader who wants the effect with service held fixed can use the smaller figure.

The cost with hours held constant depends on which effect is used, and Appendix Table A5 gives both. If we take out the riders the extra hours bring at the assumed elasticity of 0.6, the effect is 0.154 (16.7 percent) and an added boarding costs \$6.79. At 0.121 (12.8 percent) it costs \$8.82. We prefer the first, because a coefficient of 0.78 takes out riders who led agencies to add hours as well as riders the hours brought. Both are above the \$5.00 limit and below the \$14.06 for added service. The extra hours are not ignored in our main figure: they are charged to zero fare in Table 3, at \$3.43 per added boarding.

Where: Section 3, “Service added at the same time”; Section 5, “Service responds to riders”; Section 6; Tables 2 and 3; Appendix Tables A3 and A5.

> **2. Agency trends.** *Include agency-specific linear trends in the main specification.*

Reported, but not as the main specification. The effect builds over six quarters, so a straight line fitted through the whole period takes part of it for trend: the estimate falls from 0.194 to 0.166. If the trends are fitted only to quarters before fares ended, the estimate is 0.222. Figure 1 shows no difference in trend before adoption.

Where: Appendix Table A3 and Appendix C, “Trends”.

> **3. The pandemic.** *Quarter effects take out the pandemic for everyone. Keep the full sample and delete column 3.*

We have deleted the column and kept the years after 2020. We cannot keep every quarter. Quarter effects remove what is common to all agencies, but 24 of the 29 non-adopters also stopped collecting fares in 2020. For those quarters they received the same treatment, and their ridership rose by about 9 percent. We drop those 74 agency-quarters and keep all others. That leaves five comparison agencies in the second quarter of 2020, eight in the third and thirteen in the fourth. Keeping them lowers the two-way estimate from 0.194 to 0.185. Stopping at the end of 2019 gives 22 percent.

Where: Section 3, “When fares ended”; Table 2, row 8; Appendix Table A3.

> **4. Weights.** *Weight by ridership.*

Reported in the appendix. The main estimate is unweighted because the question is what happens when a board ends fares, and each board is one decision. With weights, four adopters would carry 51 percent of the adopters’ weight. We weight by boardings in 2012 and 2013, since current boardings are the outcome. The result is 24 percent, against 23 unweighted. Using it in Table 3, which pools boardings, would give \$8.00 and not \$8.41.

With log hours, agency trends, the full sample and weights all in one regression, as the referee proposes, the estimate is 0.091 (standard error 0.013), or 10 percent. It is the lowest we find, and we report it. We think it understates the effect: the coefficient on hours rises to 0.90, well above the 0.56 from the levy expansions, and the trends absorb part of a gain that builds over time.

Where: Appendix Tables A3 and A5; Appendix C, “Weights” and “All together”.

> **5. Reach.** *Draw out what the result means for large urban systems.*

We decline. Nothing in the panel resembles a large urban system. Our agencies recover less than a tenth of cost from fares and mostly have room on their buses; a large system recovers more and would have to add capacity at the peak. Either would change the cost per rider, in ways these data cannot measure. The conclusion now says that the results should not be carried over.

Where: Section 7, last paragraph.

#### Referee 3

> **1. The ridership numbers.** *Say more about where they come from.*

This turned out to be the question that mattered most. Section 3 now explains how boardings are counted, how many agencies changed method and when, and how we correct for it.

Where: Section 3, “How boardings are counted”; Appendix A and Table A1.

> **2. A table naming the seventeen agencies.** *List each with adoption date, old fare and ridership change.*

We cannot do this. The agreement under which we hold the data bars us from naming any agency or making it identifiable, and from publishing an estimate that rests on fewer than three. In its place Appendix Table A6 gives the effect by size of fleet (up to 10, 11 to 20, more than 20 peak vehicles) and by old base fare (\$1.00, \$1.25, \$1.50), so that a manager can find the group nearest to their own system. Size makes little difference. Gains run from 19 percent at a \$1.00 fare to 27 percent at \$1.50.

Where: Appendix F, Table A6.

> **3. Table 3.** *Show the inputs line by line.*

Done. Table 3 now builds the cost from the boardings, fares, collection savings, paratransit and bus hours, each with its amount and its share of the cost per rider, and does the same for added service. The workbook has the table with live formulas, so a manager can put in their own figures. Every input is a total over the seventeen adopters.

Where: Table 3; Section 6; Appendix Table A5.

> **4. The conclusion is too shy.** *Tell small agencies outright to drop the fare.*

We decline. With correct counts and full costs, a new rider costs \$8.41. That is cheaper than added service if an extra hour costs the average, and no cheaper if it costs half that. It is above the grant limit on every version of the full cost we tried, though agencies need to ask which costs the Fund counts. Whether it is worth paying is for a board to decide. We give two pieces of practical advice: budget for close to three dollars of cost for each dollar of fares given up, and test the new counters against the fareboxes before removing them.

Where: Section 7.

> **5. The literature review.** *It could lose a page.*

Cut from three paragraphs to two, and two of the works discussed have been dropped. It was under a page to begin with, so a full page could not come out.

Where: Section 2.

Yours sincerely,

Minh Hunter and Margaret Lockhart  
Linnton College of Transportation

## RTER-25-0417\_revised\_paper.docx

[Open the file](output/RTER-25-0417_revised_paper.docx) · Word document, 140 KB

**SIMULATED for a research study - not a real record**

What Free Fares Buy: The Ridership Gain and Its Cost at Small Transit Agencies

Minh Hunter and Margaret Lockhart

*Linnton College of Transportation, Portland, Oregon*

Revised for Regional Transport Economics Review as a Short Article, June 2026. Manuscript RTER-25-0417.

#### Abstract

When a small transit agency ends fares, its ridership count usually jumps. Part of that jump is not riders: most such agencies replaced fareboxes with automatic sensors, which catch passengers fareboxes miss. We follow 46 agencies in five western states from 2012 to 2022; seventeen ended fares permanently. Counts as reported show a 34 percent gain. After correcting counts, and removing service added at the same time and pandemic fare suspensions, the gain is 23 percent (95 percent interval, 20 to 26). With lost fares, paratransit and extra bus hours paid for, each added boarding costs \$8.41 in 2022 dollars (\$7.41 to \$9.55). Added service costs an estimated \$14.06, though the two tie if extra hours cost half the average. On full cost zero fare exceeds the \$5.00 limit of the region’s main ridership grant; on lost fares alone (\$2.94) it would pass. Which costs count is not established.

Keywords: zero-fare transit, fare elasticity, small agencies, passenger counting, difference-in-differences. JEL: R41, R48, H42.

#### 1. Introduction

A bus agency in a town of forty thousand people typically recovers less than a tenth of its operating cost from fares. Some of that goes straight back out on counting rooms, farebox repair and printed passes. It is not surprising that boards ask whether the farebox is worth keeping. Seventeen of the 46 agencies in our panel decided that it was not, and have run without fares since dates between 2014 and 2020.

The case for zero fare is usually made with before-and-after counts from a single system. Volinski (2012), in the standard review of American practice, reports increases between 20 and 60 percent. Such counts have two weaknesses. They cannot separate the policy from fuel prices, the local economy or a trend already under way. And they assume that a boarding is counted the same way before and after. The farebox is often the counter as well as the till, so an agency that removes it has to count its riders by some other means.

This paper deals with both. We compare agencies that ended fares with agencies that were charging them, and we use the Cooperative’s equipment records and 450 hand-checked trips to put every boarding on one counting basis. Zero fare raises ridership by 23 percent. Treated the usual way, the same returns would have said 34 percent. The gain is large and well measured, and it is about two-thirds of the size that the unadjusted counts suggest.

We then ask what a board would ask: what does each new rider cost? The fares given up are the smaller part of the answer. Paratransit becomes free as well and carries more trips, and agencies run more bus hours in the quarters that follow. With all of this included an added boarding costs \$8.41 in 2022 dollars. Added service would cost \$14.06 per boarding by the same accounting. Both figures charge bus hours at their average cost; if an extra hour costs half that, the two options cost the same. On full cost, zero fare is above the \$5.00 limit of the main regional grant program. On lost fares alone it would be under it, and we have not established which costs the program counts.

#### 2. Background

The rule of thumb attributed to Simpson and Curtin holds that ridership falls by about a third of one percent for each one percent rise in fares (Curtin 1968). McCollom and Pratt (2004) review several decades of fare changes and find the rule a fair average, with smaller responses in large cities and at peak hours. Going to zero may not be the same as going to a low price. It removes the need for exact change, speeds boarding, and tells people who have never used the bus that they may get on without learning a tariff. Hodge, Orrell and Strauss (1994) set out these channels for systems in Washington State. Cats, Susilo and Reimal (2017) find that ridership in Tallinn rose by much less than supporters had forecast, though fares there were low and use was high to begin with.

Agencies compete for discretionary grants. The Interstate Small Systems Fund, the largest such program in the region covered here, accepts a ridership project only if it costs less than \$5.00 per added boarding in 2022 dollars (Interstate Small Systems Fund 2022). We use that figure as a benchmark in Section 6.

#### 3. Data

**The panel.** Returns made to the Interstate Small Transit Data Cooperative by 46 member agencies in Oregon, Washington, Idaho, Montana and California give us 44 quarters, from the first of 2012 to the last of 2022. Six of the 2,024 agency-quarters have no boardings return. The outcome is the log of unlinked passenger trips on fixed-route service. The 46 agencies answer to 43 governing bodies, because some boards run more than one system. Seventeen agencies, under fifteen governing bodies, ended fares permanently. Table 1 compares the groups before any adoption. Adopters were larger on average. Agency effects absorb such differences in level.

**How boardings are counted.** At the start of the panel nearly all members took their monthly boardings from registering fareboxes. Many later moved to automatic passenger counters (APCs). Twelve of the seventeen adopters made that move when they gave up fares, or when the board made the change permanent. Five did not: they kept the fareboxes running as counters or had moved to APCs earlier. At the three that kept fareboxes, operators keyed every boarding once fares ended. The Cooperative tested both devices against a checker who rode and counted by hand. Over 450 trips at ten agencies the farebox recorded 85.5 percent of the passengers the checker saw, and the APC recorded 99.7 percent. A switch from one to the other therefore adds about 17 percent to reported boardings with no change in riders. Non-adopters confirm it. Thirteen of them changed method while continuing to charge fares, and their reported boardings stepped up by 20 percent. We divide each agency’s boardings by the test ratio for the device in use that quarter. We assume that the farebox ratio also holds where operators key every boarding. The tests may be published only as totals over all tested agencies, so we can offer no separate figure.

**Table 1. Agency characteristics, 2012 to 2013**

|                                    | **Adopters** |          | **Non-adopters** |          |
|------------------------------------|--------------|----------|------------------|----------|
|                                    | **Mean**     | **S.D.** | **Mean**         | **S.D.** |
| Boardings per quarter, as reported | 112,072      | 81,406   | 77,089           | 37,329   |
| Vehicle revenue hours per quarter  | 9,569        | 6,395    | 6,400            | 3,143    |
| Fare revenue per quarter (\$)      | 86,829       | 65,773   | 56,288           | 28,411   |
| Adult base fare, January 2012 (\$) | 1.19         | 0.20     | 1.16             | 0.18     |
| Unemployment rate (%)              | 7.7          | 1.6      | 7.9              | 1.2      |
| Gasoline price (\$ per gallon)     | 3.78         | 0.21     | 3.78             | 0.20     |
| Service-area population            | 43,698       | 20,211   | 50,229           | 41,816   |
| Agencies                           | 17           |          | 29               |          |
| Governing bodies                   | 15           |          | 28               |          |
| Agency-quarters                    | 136          |          | 232              |          |

Note: Means and standard deviations over agency-quarters, first quarter of 2012 to last quarter of 2013. Boardings are as reported, before correction, and are available for 136 and 230 agency-quarters. Dollar amounts are in nominal dollars of 2012 and 2013.

**When fares ended.** We date the policy from the first quarter in which an agency collected no fares and did not resume, which is not always the quarter of the vote. Some boards voted well ahead. Four agencies stopped collecting in spring 2020 as a pandemic measure and voted to make it permanent in 2021. Fare revenue in the panel falls to zero in exactly the quarters we use. The pandemic matters for the comparison group too: 24 of the 29 non-adopters suspended fares for part of 2020 and 2021. While suspended they are not a fare-charging comparison, and we drop those 74 agency-quarters. That leaves few comparisons at the height of the pandemic: five non-adopters were charging fares in the second quarter of 2020, eight in the third and thirteen in the fourth. Row 8 of Table 2, which stops at the end of 2019, does not depend on them.

**Service added at the same time.** At four adopters the ballot measure that ended fares also paid for about a quarter more revenue hours from the same day. Three non-adopters had levy-funded expansions of similar size with fares unchanged. Their boardings rose by 13 percent on 23 percent more hours, an elasticity of 0.56. We use that rise to take the levy-funded service out of the zero-fare estimate.

#### 4. Method

With staggered adoption and effects that build over time, a two-way fixed effects regression uses agencies that are already fare-free as controls for later adopters. We avoid that by building the estimate only from clean comparisons, following Callaway and Sant’Anna (2021). For adopters *i* whose fares ended in quarter *g*, the effect *e* quarters later is

θ(*g*, *e*) = mean*_(i)* \[ *y*(*i*, *g*+*e*) − *y*(*i*, *g*−1) \] − mean*_(c)* \[ *y*(*c*, *g*+*e*) − *y*(*c*, *g*−1) \],

where *c* runs over non-adopters charging fares in both quarters and *y* is log boardings, corrected for counting method and net of the levy step. The quarter-on-quarter change at the controls removes the season, the economy and the collapse of travel in 2020. The average effect weights θ(*g*, *e*) by the number of adopters over all quarters from *e* = 0. It has a causal reading if adopters and fare-charging agencies would have moved in parallel without the policy. Appendix B gives details.

A board votes once, so the unit of evidence is the governing body and not the agency-quarter. We have fifteen independent adoption decisions among 43 governing bodies. Standard errors come from 1,999 bootstrap samples of governing bodies, each of which repeats the counting correction and the levy step. Intervals use the *t* distribution with fourteen degrees of freedom (Cameron, Gelbach and Miller 2008 discuss why few clusters call for such care). We convert log points to percentages as 100 × (exp(*b*) − 1) throughout.

#### 5. Results

Table 2 moves from the conventional estimate to ours one step at a time. Row 1 is a two-way fixed effects regression on the counts as reported, dated from the board’s vote: 0.293, or 34 percent. Using only clean comparisons moves it up a little, to 0.308 (row 2). Correct dates and a fare-charging comparison group leave it there (row 3). The choice of estimator is not what matters in these data.

Putting the counts on one basis is what matters. It takes the estimate from 0.312 to 0.234 (row 4). Taking out levy-funded service lowers it to 0.205 (row 5). That is our preferred figure: boardings rise by 23 percent, with a 95 percent interval from 20 to 26. When the fifteen adoption decisions are dealt out at random among the 43 boards 1,999 times, no draw gives an estimate as large; the largest is 0.115.

The checks agree. The five adopters that kept the same counting device show 24 percent (row 6). At three of them operators began keying every boarding, and we assume that the test ratio still holds there (Section 3). If keying caught more riders, row 6 is too high. Leaving out every agency with a levy-funded expansion gives 22 percent (row 7), as does stopping before the pandemic (row 8). If we take the counting step from the non-adopters that changed method, where it is somewhat larger than in the tests, the effect is 21 percent (row 9). The checks in Table 2 run from 21 to 24 percent. Regressions that hold revenue hours fixed or fit agency trends to the whole period give less, for reasons set out below and in Appendix C.

**Table 2. Effect of zero fare on log boardings**

|                                                             | **Estimate** | **Std. error** | **Percent** | **95% interval (percent)** | **Adopters / boards** | **Clusters** | **Obs.**  |
|-------------------------------------------------------------|--------------|----------------|-------------|----------------------------|-----------------------|--------------|-----------|
| **One step at a time**                                      |              |                |             |                            |                       |              |           |
| \(1\) Two-way fixed effects, vote dates, counts as reported | 0.293        | 0.023          | 34.0        | 27.6 to 40.7               | 17 / 15               | 43           | 2,018     |
| \(2\) Clean comparisons only                                | 0.308        | 0.020          | 36.1        | 30.4 to 42.1               | 17 / 15               | 43           | 2,018     |
| \(3\) … and actual zero-fare dates, fare-charging controls  | 0.312        | 0.022          | 36.6        | 30.3 to 43.2               | 17 / 15               | 43           | 1,945     |
| \(4\) … and counts corrected for method                     | 0.234        | 0.013          | 26.3        | 22.8 to 29.9               | 17 / 15               | 43           | 1,945     |
| **(5) … and levy-funded service netted out (preferred)**    | **0.205**    | **0.012**      | **22.8**    | **19.6 to 26.0**           | **17 / 15**           | **43**       | **1,945** |
| **Checks on row 5**                                         |              |                |             |                            |                       |              |           |
| \(6\) Adopters with no change of counting device            | 0.217        | 0.011          | 24.3        | 20.7 to 28.0               | 5 / 5                 | 33           | 1,417     |
| \(7\) Levy-funded agencies left out                         | 0.200        | 0.013          | 22.1        | 18.6 to 25.8               | 13 / 11               | 36           | 1,645     |
| \(8\) Data to the end of 2019                               | 0.199        | 0.011          | 22.0        | 18.9 to 25.1               | 13 / 11               | 39           | 1,339     |
| \(9\) Counting step estimated from the panel                | 0.188        | 0.014          | 20.7        | 17.0 to 24.4               | 17 / 15               | 43           | 1,945     |

Note: The dependent variable is the log of unlinked passenger trips per quarter. The sample is up to 46 agencies, first quarter of 2012 to last quarter of 2022. Percent is 100 × (exp(estimate) − 1). Clusters are governing bodies; “adopters / boards” gives adopting agencies and the governing bodies that decided for them. Row 1 has standard errors clustered by governing body. Rows 2 to 9 have standard errors from 1,999 bootstrap samples of governing bodies. Intervals use the *t* distribution with adopting boards less one degrees of freedom. In row 6 adopters used the same counting device before and after fares ended; at three of the five, operators keyed every boarding once fares ended (Section 3). Row 9 replaces the paired tests with the step seen at non-adopters and uses an imputation estimator (Appendix B).

Figure 1 shows the timing. In the two years before fares ended the estimates lie within 0.017 of zero and a joint test finds nothing (*p* = 0.70). On the counts as reported, ridership leaps by 0.163 in the first quarter. About half of that is the change of counter: with the counts corrected, the figure is 0.083. With levy-funded service also taken out it is 0.055, and the rest of the gain arrives over about six quarters. The average is 12 percent over the first four quarters and 26 percent from the seventh quarter on. People discover a free bus gradually. Appendix Table A2 reports the averages by adoption cohort, which run from 17 to 26 percent.

**Service responds to riders.** Levy-funded hours aside, revenue hours at adopters do not rise for three quarters after fares end and are 12 percent higher by the eighth. On average over the period they are up 9 percent (Appendix Table A4). That timing suggests that hours follow riders. The records agree where they speak: after fares ended, five of the seventeen adopters recorded trips added for overloads, standing loads or pass-ups, and no non-adopter recorded any. The entries are few and mostly small, and for the other twelve adopters we infer the reason from the timing alone. We therefore treat revenue hours as partly a result of zero fare. A regression that holds them fixed removes riders the policy brought in. With log hours as a control, the estimate falls from 0.194 to 0.121 and hours take a coefficient of 0.78, well above the 0.56 that levy expansions produce on their own (Appendix Table A3). With agency trends, ridership weights and the suspended quarters added as well, it is 0.091, or 10 percent. We leave hours out of the ridership equation and charge for them in Section 6, which also gives the cost with hours held constant.

(picture: Line chart of the effect on log boardings from eight quarters before to ten quarters after fares ended. The corrected series is flat at zero before, 0.05 in the first quarter and about 0.23 after two years. The series from counts as reported jumps to 0.16 at once and reaches about 0.35.)

**Figure 1. Effect on log boardings by quarter from the end of fares**

Note: Estimated effects relative to the quarter before fares ended (quarter −1), with 95 percent intervals. The dependent variable is the log of unlinked passenger trips. Solid line: specification of Table 2, row 5. Dashed line: row 3, counts as reported. The gap between the lines is the counting correction plus levy-funded service. All seventeen adopters are observed in every quarter shown; 46 agencies, 1,945 agency-quarters, 43 governing-body clusters (fifteen adopting). Standard errors from 1,999 bootstrap samples of governing bodies. Joint test of quarters −8 to −2: *F*(7, 8) = 0.67, *p* = 0.70.

**Elasticity.** A logarithmic elasticity is undefined when the new price is zero. Two measures survive. The shrinkage ratio divides the change in boardings by the change in fare, each as a share of its starting value: 22.8/(−100) = −0.23. The midpoint arc elasticity is −0.10. The Simpson-Curtin rule is a shrinkage ratio of about −0.33 and would predict a gain of a third. Our interval, −0.26 to −0.20, excludes it. The response is about two-thirds of what the rule implies when it is stretched to a 100 percent cut, a size of change it was not built on. The unadjusted estimate of 34 percent matches the rule almost exactly, but largely because the counting method changed.

Our estimate sits at the low end of Volinski’s (2012) range. Where those systems also changed the way they counted, the published gains would be overstated for the same reason. We have not established how many did.

#### 6. What does a new rider cost?

Table 3 pools the seventeen adopters, using their finance returns for the four quarters before fares ended. They carried 8.86 million boardings a year on the corrected basis, so a gain of 22.8 percent is 2.02 million. Against that we set every change in the operating budget that the policy brings.

Fares given up come to \$5.94 million, less \$0.77 million no longer spent on collecting them. Federal rules cap the fare for complementary paratransit under the Americans with Disabilities Act (ADA) at twice the fixed-route fare (49 CFR 37.131(c)), and twice nothing is nothing. ADA fares are lost too, and ADA trips rise by 21 percent at \$46.68 each. Last come the extra bus hours described in Section 5. The total is \$16.95 million a year, or \$2.86 for every dollar of fares given up.

Each added boarding costs \$8.41, with an interval from \$7.41 to \$9.55. Stopping at lost fares would give \$2.94 and would miss two-thirds of the bill.

On full operating cost, zero fare does not meet the \$5.00 limit. No bootstrap sample puts the full cost that low. Before extra bus hours the figure is \$4.97, which cannot be told apart from the limit (\$4.41 to \$5.80). But that subtotal counts riders carried by the extra hours without paying for the hours. If an agency refused to add hours, it would save their cost and lose the riders they bring. If those riders are taken out at an elasticity of 0.6, the gain is 16.7 percent and the cost \$6.79. At the 12.8 percent from the regression that holds hours fixed, it is \$8.82 (Appendix Table A5). If extra hours and extra ADA trips cost only half the average, it would be \$5.71. The verdict turns on which costs the Fund counts, and we have not established that. Lost fares alone come to \$2.94 per added boarding, or \$2.56 net of collection savings, and either would pass. An agency should ask the Fund which costs it counts before presenting zero fare as a project that clears the limit.

**Table 3. Cost per added boarding, 2022 dollars**

|                                                   | **Amount**   | **\$ per added boarding** |
|---------------------------------------------------|--------------|---------------------------|
| **Zero fare: added boardings**                    |              |                           |
| Boardings in the year before (million)            | 8.86         |                           |
| Added boardings a year, at 22.8 percent (million) | 2.02         |                           |
| **Zero fare: cost a year (\$ million)**           |              |                           |
| Fare revenue given up                             | 5.94         | 2.94                      |
| Less: fare collection no longer needed            | −0.77        | −0.38                     |
| ADA paratransit fares given up                    | 0.92         | 0.46                      |
| Extra ADA paratransit trips (84,400 at \$46.68)   | 3.94         | 1.95                      |
| Subtotal, before extra bus hours                  | 10.02        | 4.97                      |
| Extra bus hours (58,500 at \$118.39)              | 6.92         | 3.43                      |
| **Full cost of zero fare**                        | **16.95**    | **\$8.41**                |
| 95 percent interval                               | 15.1 to 18.4 | \$7.41 to \$9.55          |
| **More service instead, fares kept**              |              |                           |
| Cost of one more revenue hour (\$)                | 118.39       |                           |
| Boardings it brings                               | 8.04         |                           |
| Cost per added boarding, before fares             |              | 14.73                     |
| Less: fare the new rider pays                     |              | −0.67                     |
| **Net cost of more service**                      |              | **\$14.06**               |
| **Grant program limit**                           |              | **\$5.00**                |

Note: Seventeen adopting agencies pooled, one year, at 2022 prices; inputs are the four quarters before fares ended. One observation per agency (17). Boardings are corrected for counting method. The effects are the averages over all quarters since fares ended: boardings 22.8 percent (Table 2, row 5), revenue hours 8.8 percent and ADA trips 21.0 percent (Appendix Table A4). Costs are fully allocated operating costs, with no capital, and extra hours and trips are charged at the average. If an extra bus hour costs half the average, the two options tie: \$6.69 for zero fare and \$6.70 for more service. The grant limit is set against full operating cost. We have not established which costs the program counts, and lost fares alone (\$2.94) would be under the limit. Intervals are the 2.5th and 97.5th percentiles of 1,999 bootstrap samples of 43 governing bodies (fifteen adopting), holding the finance returns fixed. More service assumes a ridership elasticity of 0.6 with respect to revenue hours. Components may not sum because of rounding.

The alternative is to keep the fare and buy service. We take an elasticity of ridership with respect to revenue hours of 0.6, in the middle of the values reviewed by Evans (2004) and Pratt and Evans (2004) and close to the 0.56 from our own levy expansions. At the fully allocated average, an added hour costs \$118.39 and brings 8.0 boardings. Net of the fares those riders pay, that is \$14.06 each. Zero fare is cheaper per rider, by about \$5.65. The ranking depends on what an hour really costs. At half the average, the two options cost the same (\$6.69 and \$6.70). An agency that can add trips cheaply with buses and operators it already has should work out its own figure. Appendix Table A5 gives these and other variants.

#### 7. Conclusion

Ending fares at small transit agencies raises ridership by 23 percent. The gain builds over six quarters and lasts. It is about two-thirds of what the agencies’ own counts suggest, mainly because most of them changed how they count when they gave up fares, or when the board made the change permanent, and partly because some added levy-funded service at the same time. Each added boarding costs \$8.41 in 2022 dollars once paratransit and extra bus hours are paid for. That is less than the \$14.06 we estimate for a boarding won through added service at average hourly cost; if an extra hour costs half the average, the two cost the same. On full cost it is more than the \$5.00 limit of the main regional grant, though lost fares alone (\$2.94) would be under it, and agencies should check which costs that program counts.

Whether that is a good buy is for a board to decide. Zero fare also speeds boarding and relieves low-income riders of a cost, and we put no value on either. The practical advice is narrower. A board should budget for close to three dollars of cost for each dollar of fares it gives up, and it should test its new counters against its old fareboxes before the fareboxes go.

Four limits deserve mention. The counting correction comes from ten agencies and is applied to all; counts taken while fares were suspended in 2020 are the least certain. Riders then boarded by the rear door, away from the farebox, which was still the counter at most of the agencies that ended fares that year, so the test ratio may not hold. Few agencies were then charging fares to compare with. The estimate is about the same without those years (Table 2, row 8). The levy adjustment rests on three expansions. We know nothing about who the new riders are. And our agencies are small, with fares that cover under a tenth of cost and, mostly, room on the bus. Large urban systems differ on each count, and these results should not be carried over to them.

#### Data Availability Statement

The data belong to the Interstate Small Transit Data Cooperative and were supplied under agreement ISTDC-2024-118, which does not allow the authors to pass them to anyone else, including the journal, in original or recoded form. Other researchers may apply to the Cooperative for the same files: the panel, member file, board and service actions, equipment log, paired count tests and adopter finance returns. Applications are normally decided in six weeks. The replication package contains all the programs, a readme, the aggregate results behind every table and figure, and a program that writes invented data in the same layout, with which the programs can be run.

#### Acknowledgements and Disclosure

We thank Ashley Mason for research assistance, Barbara Hill for comments on an earlier draft, and three referees. Data were supplied by the Interstate Small Transit Data Cooperative under agreement ISTDC-2024-118. The findings are the authors’ own. The authors received no outside funding.

#### References

Borusyak, K., X. Jaravel, and J. Spiess. 2024. “Revisiting Event-Study Designs: Robust and Efficient Estimation.” *Review of Economic Studies* 91 (6): 3253–3285.

Callaway, B., and P. H. C. Sant’Anna. 2021. “Difference-in-Differences with Multiple Time Periods.” *Journal of Econometrics* 225 (2): 200–230.

Cameron, A. C., J. B. Gelbach, and D. L. Miller. 2008. “Bootstrap-Based Improvements for Inference with Clustered Errors.” *Review of Economics and Statistics* 90 (3): 414–427.

Cats, O., Y. O. Susilo, and T. Reimal. 2017. “The Prospects of Fare-Free Public Transport: Evidence from Tallinn.” *Transportation* 44 (5): 1083–1104.

Code of Federal Regulations. Title 49, Section 37.131(c). “Service Criteria for Complementary Paratransit: Fares.”

Curtin, J. F. 1968. “Effect of Fares on Transit Riding.” *Highway Research Record* 213: 8–20.

Evans, J. E. 2004. “Transit Scheduling and Frequency.” Chapter 9 in *Traveler Response to Transportation System Changes*. TCRP Report 95. Washington, DC: Transportation Research Board.

Hodge, D. C., J. D. Orrell III, and T. R. Strauss. 1994. *Fare-Free Policy: Costs, Impacts on Transit Service, and Attainment of Transit System Goals*. Olympia: Washington State Department of Transportation.

Interstate Small Systems Fund. 2022. *Program Guidance, 2022–2025 Cycle*.

McCollom, B. E., and R. H. Pratt. 2004. “Transit Pricing and Fares.” Chapter 12 in *Traveler Response to Transportation System Changes*. TCRP Report 95. Washington, DC: Transportation Research Board.

Pratt, R. H., and J. E. Evans. 2004. “Bus Routing and Coverage.” Chapter 10 in *Traveler Response to Transportation System Changes*. TCRP Report 95. Washington, DC: Transportation Research Board.

Volinski, J. 2012. *Implementation and Outcomes of Fare-Free Transit Systems*. TCRP Synthesis 101. Washington, DC: Transportation Research Board.

#### Online Appendix

The agreement with the Cooperative does not allow any agency or governing body to be named or made identifiable, or any estimate to rest on fewer than three acting agencies. Adoption cohorts are therefore labelled by year, and every group below has at least three adopters.

##### **A. Counting method**

The Cooperative’s equipment log gives the source of each agency’s monthly boardings and the date of any change. In the paired tests a checker counted boardings by hand while the farebox and the APC on the same bus were both recording. The agreement allows these results to be published only as totals over all tested agencies.

**Table A1. Paired passenger count tests**

|                             | **Passengers** | **Share of checker’s count** |
|-----------------------------|----------------|------------------------------|
| Checker, by hand            | 8,681          | 100.0%                       |
| Automatic passenger counter | 8,653          | 99.7%                        |
| Registering farebox         | 7,418          | 85.5%                        |

Note: Totals over 450 trips at ten agencies. The log of the ratio of APC to farebox is 0.154 (standard error 0.007, from 1,999 bootstrap samples of the ten agencies).

The non-adopters offer a second measure. Thirteen changed from farebox to APC while charging fares. A regression of their log reported boardings on an APC indicator, with the levy indicator and agency and quarter effects, gives 0.181 (standard error 0.010, clustered on 28 governing bodies; 1,197 agency-quarters). We prefer the tests because they compare the two devices on the same bus at the same moment. Row 9 of Table 2 shows the result with the larger step.

##### **B. Estimator and inference**

*Outcome.* Log boardings, less the log of the test ratio for the device in use, less the levy step times an indicator for quarters after a levy-funded expansion. The levy step is estimated on non-adopters in quarters they charged fares, with agency and quarter effects. It is 0.119 for boardings (standard error 0.006) and 0.211 for revenue hours. It rests on three expansions, so its standard error is probably too small. Row 7 of Table 2 does without it.

*Comparisons.* The base is the quarter before fares ended. Controls for each comparison are non-adopters charging fares in both quarters. Adopters are never controls. Missing returns drop out of the comparisons they touch.

*Standard errors.* We resample governing bodies with all their agencies, separately within four groups (adopter or not, levy-funded expansion or not), and repeat every step, including a fresh draw of the ten tested agencies. The permutation test assigns the fifteen adoption dates at random to fifteen of the 43 governing bodies.

*Imputation estimator (Table 2, row 9).* Agency and quarter effects, an APC indicator and the levy indicator are fitted on untreated observations only. The effect is the average gap between actual and predicted log boardings in adopters’ zero-fare quarters (Borusyak, Jaravel and Spiess 2024).

##### **C. Adoption cohorts and other specifications**

**Table A2. Effects by adoption cohort, log points**

| **Year fares ended** | **Adopters** | **Quarters 0–3** | **Quarters 4–7** | **Quarters 8–10** | **All quarters** | **Percent** |
|----------------------|--------------|------------------|------------------|-------------------|------------------|-------------|
| 2014                 | 3            | 0.107 (0.021)    | 0.217 (0.024)    | 0.214 (0.028)     | 0.208 (0.023)    | 23          |
| 2016                 | 4            | 0.119 (0.026)    | 0.214 (0.023)    | 0.260 (0.026)     | 0.219 (0.025)    | 24          |
| 2017                 | 3            | 0.115 (0.022)    | 0.254 (0.027)    | 0.252 (0.032)     | 0.227 (0.027)    | 26          |
| 2018                 | 3            | 0.078 (0.021)    | 0.161 (0.033)    | 0.212 (0.044)     | 0.158 (0.025)    | 17          |
| 2020                 | 4            | 0.150 (0.049)    | 0.203 (0.026)    | 0.201 (0.025)     | 0.183 (0.024)    | 20          |

Note: The dependent variable is the log of unlinked passenger trips, with the specification of Table 2, row 5. The sample is 46 agencies and 1,945 agency-quarters, with 43 governing bodies. Standard errors, in parentheses, are the standard deviation of estimates for 499 placebo groups of the same size drawn from the non-adopters, because too few boards stand behind each group to cluster. Where one board runs several agencies in a group they are probably too small. The replication workbook gives the estimate for every cohort and quarter.

Four cohorts start low, at 0.03 to 0.04 in the first quarter, and build slowly. The 2020 cohort starts higher, at 0.11, on the least certain counts and the fewest comparison agencies. Its riders boarded by the rear door from spring 2020, and at most of its agencies the farebox stayed the counter until 2021. A rider at the rear door passes no farebox, so the test ratio may not apply. If such riders went uncounted, the early effect is understated, so this does not explain the higher start. Row 8 of Table 2 leaves the cohort out. The 2018 cohort is lowest and the 2017 cohort highest, and the gap between them is about twice its standard error.

**Table A3. Specifications proposed by referees, and others**

|                                                                                                                     | **Estimate** | **Std. error** | **Percent** | **Log hours coefficient** | **Obs.** |
|---------------------------------------------------------------------------------------------------------------------|--------------|----------------|-------------|---------------------------|----------|
| **Two-way fixed effects**                                                                                           |              |                |             |                           |          |
| Vote dates, counts as reported, log revenue hours added                                                             | 0.192        | 0.020          | 21.2        | 0.76 (0.10)               | 2,018    |
| Base: corrected counts, actual dates, levy indicator                                                                | 0.194        | 0.012          | 21.4        |                           | 1,945    |
| Base, log revenue hours in place of levy indicator                                                                  | 0.121        | 0.011          | 12.8        | 0.78 (0.05)               | 1,945    |
| Base plus agency linear trends                                                                                      | 0.166        | 0.015          | 18.0        |                           | 1,945    |
| Base plus unemployment, gasoline price, log population                                                              | 0.192        | 0.012          | 21.1        |                           | 1,945    |
| Base, weighted by 2012–13 boardings                                                                                 | 0.189        | 0.015          | 20.8        |                           | 1,945    |
| Base, suspended quarters kept as controls                                                                           | 0.185        | 0.013          | 20.3        |                           | 2,018    |
| Base, suspended quarters kept, with their own indicator                                                             | 0.194        | 0.012          | 21.4        |                           | 2,018    |
| All together: log revenue hours in place of levy indicator, agency trends, 2012–13 weights, suspended quarters kept | 0.091        | 0.013          | 9.6         | 0.90 (0.05)               | 2,018    |
| **Clean comparisons**                                                                                               |              |                |             |                           |          |
| Table 2 row 5, weighted by 2012–13 boardings                                                                        | 0.214        | 0.015          | 23.9        |                           | 1,945    |
| Imputation, agency trends fitted before zero fare only                                                              | 0.222        | 0.024          | 24.8        |                           | 1,945    |

Note: The dependent variable is the log of unlinked passenger trips. All rows have 46 agencies, seventeen adopters and 43 governing-body clusters (fifteen adopting). Two-way rows: agency and quarter effects, standard errors clustered by governing body. Last two rows: 1,999 bootstrap samples of governing bodies. In the row with a suspension indicator, its coefficient is 0.084 (standard error 0.016). “2012–13 boardings” is each agency’s mean before any adoption.

*Hours.* Adding log hours to the submitted regression takes it from 0.293 to 0.192. That this is near our preferred figure is a coincidence: the counts are still uncorrected, and the control removes riders the policy brought.

*Trends.* Because the effect builds over six quarters, a linear trend fitted to all quarters takes part of it for trend and the estimate falls to 0.166. When trends are fitted only to quarters before fares ended, the estimate is 0.222. Figure 1 shows no trend to remove.

*Weights.* The four largest adopters would carry 51 percent of the adopters’ weight. The estimates barely move.

*Pandemic.* Suspending fares raised ridership at non-adopters as well, by 9 percent, which is in line with the first-year effect at adopters. Keeping suspended agencies as controls therefore biases the estimate down, though not by much.


… (the rest is in the original file)
