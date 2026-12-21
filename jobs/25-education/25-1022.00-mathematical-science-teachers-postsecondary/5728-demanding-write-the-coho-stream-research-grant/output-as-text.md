# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Project\_Narrative\_LOI\_26-118.docx

[Open the file](output/1_Project_Narrative_LOI_26-118.docx) · Word document, 361 KB

Full proposal to the Tennant Rivers Fund, 2027 awards (letter of inquiry 26-118). Ingrid Le and Tunde Bradley, Sellwood Graduate Institute of Applied Sciences, with the Barlow Foothills Watershed Council. **Request: \$440,161** over four years, July 1, 2027 to June 30, 2031.

##### We are changing the question, and why

Our letter promised the trustees a yes or no, by 2031, on whether coho are declining. We cannot keep that promise. The letter said coho were falling by 8.3 percent a year. That figure was our mistake. Divers counted at night until 2022 and have counted by day since 2023, and by day they see about a third fewer fish. Allowing for that, our best estimate is a fall of 0.8 percent a year, but the truth could be anything from a 12 percent fall to a 12 percent rise. **Today, nobody can say whether these fish are declining.**

Four more summers will not settle it. Good years and bad years move all the streams together, so a summer counts once however many streams we visit. If coho are falling by 5 percent a year, we would have a 48 percent chance of showing it by 2031. An 80 percent chance would take counts until about 2034. We will report the trend in 2031 with its margin of error, but we will not promise that it settles the matter.

##### The question we can answer

**If logs are placed in a stream, does the number of young coho there rise by half or more?** The Watershed Council told us that is the gain that would keep it placing wood, at close to \$40,000 a site. For much less, it would spend the money on culverts.

##### What will be done

The Council has money from other sources to place logs in up to ten of the sites where it counts fish. Sixteen of its sites suit a fair test. We have drawn eight by lot to get logs in summer 2027. The other eight will get none. Council divers will count coho at all sixteen every summer from 2027 to 2030: 112 visits. Both groups live through the same good and bad years, so the difference between them measures the wood.

##### What it costs

\$440,161. Of that, \$190,954 pays the Council’s divers, about \$1,705 a visit; \$121,817 supports a graduate student for two years; \$93,212 covers faculty, data, travel and publication; and \$34,178 is indirect costs. The logs, about \$308,000, are paid for by a state grant and a timber settlement. If they are not in place by September 30, 2028, we will say so and stop.

##### What the trustees will be able to say in June 2031

One of three things:

- **“Wood works here.”** If it truly raises coho by half, we have an 85 percent chance of showing a gain.

- **“Wood does not do enough here.”** If it does nothing, we have an 85 percent chance of ruling out a gain of half or more.

- **“We still cannot tell.”** The risk is greatest, about one in three, if the true gain is modest, around 20 to 30 percent. If that is the result, we will use those words.

#### 1. What the 2019–2026 counts show

Since 2019 the Council has snorkeled 24 reaches, each 100 m long, on 12 streams every late summer except 2020. We hold all 230 survey records. Our letter regressed log density (coho per square meter of pool) on year, with an intercept for each reach. That analysis had two faults.

**It ignored a change of method.** Every survey from 2019 to 2022 was made at night. After an injury, the Council moved to day surveys in 2023. Coho hold close to cover by day and spread into open water after dark, so day divers see fewer. In 2023 the Council surveyed ten reaches both ways, one to four days apart. All ten night counts were higher in density, by 58 percent on average (95% interval 37 to 82). Switching method midway looks exactly like a decline: run the letter’s regression on simulated counts from a perfectly steady population, with this change of method, and the average result is a fall of 8.0 percent a year. The letter reported 8.3.

Figure 1. The fall reported in our letter is the change from night to day counts

(picture: Season average coho density. Night counts 2019, 2021, 2022 and 2023 are higher than day counts 2023 to 2026. The line in the letter falls 8.3 percent a year; the corrected lines are almost flat.)

Season averages adjusted for which reaches were surveyed. The 2023 night point rests on ten reaches.

**It treated 230 visits as 230 independent facts about time.** All the streams share good and bad years, so for a trend the independent units are the seasons, and there are seven. The model that respects this, for visit *k* to reach *i* in season *t*, is

(picture: log(density) = mu + beta t + lambda night + s(i) + y(t) + sy(it) + e(itk)) (1)

where *s*, *y*, *sy* and *e* are independent normal deviations for reach, season, reach-within-season and visit. We fitted it to all 230 records by restricted maximum likelihood (REML). Table 1 gives the terms that every calculation below uses. The visit term rests on 56 same-method repeats and the 10 night–day pairs of 2023.

Table 1. Variance terms, as standard deviations on the natural log scale

| **Term**                 | **What it is**            | **Estimate** | **95% range** | **What informs it** |
|--------------------------|---------------------------|--------------|---------------|---------------------|
| Reach, σ*_(s)*           | Lasting differences       | 0.61         | 0.46–0.85     | 24 reaches          |
| Season, σ*_(y)*          | Years good or bad for all | 0.23         | 0.13–0.53     | 7 seasons           |
| Reach × season, σ*_(sy)* | A reach’s own years       | 0.30         | 0.25–0.36     | 164 reach-seasons   |
| Visit, σ*_(e)*           | Repeats in a season       | 0.22         | 0.18–0.26     | 66 repeat pairs     |

The night term is 0.437 (standard error 0.087): night density is 55 percent higher, or day density 35 percent lower. The trend is −0.0077 a year (standard error 0.0446). With 7 seasons less 3 fitted terms there are 4 degrees of freedom, and the 95 percent interval runs from −12 to +12 percent a year. The last two summers were poor. They may be the start of a decline or two bad years; seven seasons cannot tell these apart. We withdraw the letter’s 8.3 percent, its *p*-value and its forecast for 2031.

#### 2. Primary question and design

**Does placing large wood in a reach raise late-summer coho density there by 50 percent or more, compared with similar reaches left alone?**

**Why 50 percent.** It is the figure on which a decision turns. The Council’s restoration manager wrote to us on December 2, 2026 that wood costs close to \$40,000 a reach; that half again as many coho would be reason to go on, for the Council and for the state; and that much less would send the money to culverts. A gain of that size is plausible. In a study of 30 streams in western Oregon and Washington, summer coho density was about 1.8 times as high in reaches with placed wood (Roni and Quinn 2001). A later meta-analysis found gains on average but wide variation between projects (Whiteway et al. 2010).

##### Which reaches

Of the 24 reaches, 16 can serve as independent units. Eight cannot:

- **BF-02, BF-14 and BF-23** cannot have wood: no bank access for an excavator, a county bridge just downstream, and an owner who declined.

- **BF-11 and BF-20** already have it, placed in August 2022.

- **BF-09** is being sold, and access ends on December 31, 2028.

- **BF-06 and BF-18** lie 300 m and 260 m upstream of BF-05 and BF-17. Fish can move between reaches that close, so each pair is one unit, not two. We kept the downstream reach of each. The upstream reach will get no wood.

The 16 are BF-01, 03, 04, 05, 07, 08, 10, 12, 13, 15, 16, 17, 19, 21, 22 and 24. Reaches on the same stream are at least 4.4 km apart. Access agreements for all 16 run to the end of 2031 or later. Appendix A gives the details.

**What the results will describe.** The Council chose its reaches in 2019 for road access and willing owners, not at random from the 190 km of coho stream in the foothills. Drawing lots makes the comparison fair within these 16 reaches. Carrying the answer to other streams is a matter of judgment, and we will say so in the final report.

##### Which reaches get wood

We drew lots. Four pairs of reaches share a stream. We paired the other eight by drainage area, largest with next largest. Within each pair a random number chose the reach that gets wood (Appendix A shows the numbers, so that anyone can repeat the draw). We drew once and kept the result:

- **Wood in 2027:** BF-01, BF-04, BF-05, BF-07, BF-13, BF-16, BF-17, BF-21.

- **No wood:** BF-03, BF-08, BF-10, BF-12, BF-15, BF-19, BF-22, BF-24.

This replaces the Council’s working list, which puts first the reaches where coho fell most in the last two summers. That is a sensible way to spend restoration money but an unsafe way to test it. Reaches picked because they just had bad years tend to recover on their own (Barnett et al. 2005). We simulated the Council’s rule on reaches where wood does nothing: compared with those last two summers, the ten top-ranked reaches still “gained” an average of 36 percent on the rest.

Chance did not balance everything. Coho fell more in the last two summers in the wood reaches (31 percent, adjusted for method) than in the comparison reaches (8 percent). Because we did not redraw, we will also report the result without 2025 and 2026 in the baseline.

##### When

The contractor can build in summer 2027 or summer 2028, but not both. We chose 2027. It gives three full seasons after the wood has been through a winter (2028, 2029 and 2030), against two. With two day visits a season the chance of detection is 88 percent for 2027 and 79 percent for 2028. It also leaves 2028 in reserve: the state’s half of the wood money must be spent by September 30, 2028, so a 2028 job that slipped would be lost.

The Council needs the final list by March 1, 2027, before the trustees meet. Sending it costs the Fund nothing and commits the Fund to nothing. Eight jobs should take about four weeks from July 15, and so end before surveys begin on August 20.

##### What is counted, and the test

All surveys follow the Council’s protocol (version 4) between August 20 and September 30. In 2027 each reach gets one day visit. In 2028 each gets two. In 2029 and 2030 each gets one by day and one by night. The busiest season has 32 visits, and one crew can do 48.

The outcome is log density. The “before” seasons are the seven from 2019 to 2026 and the “after” seasons are 2028 to 2030. The 2027 season, weeks after construction, is reported but left out of the test. We use night counts through 2022 and day counts from 2023, so that within any one season every reach is counted the same way and the method cancels. For each reach we take the average after minus the average before, net of the season averages. We then compare the eight wood reaches with the eight others by a two-sample *t*-test: two-sided, 5 percent level, 14 degrees of freedom. This is a before–after, control–impact design (Stewart-Oaten et al. 1986) with replicate reaches and a random draw. As a check that needs no variance model, we will set the result against all 256 ways the draw could have come out.

**How we will read the result.** If the 95 percent interval for the gain lies wholly above zero, wood works here. If it lies wholly below 50 percent, wood does not do enough. If it does both, wood helps but by less than half. If it does neither, we cannot tell.

There is one test, after the 2030 season. Yearly reports will give counts by group but no test. Reaches are analyzed as drawn, even if logs later move.

#### 3. The chance of an answer

The unit is the reach. For *n* reaches, half with wood, the standard error of the estimated gain on the log scale is

![SE = square root of (4/n) times \[ sigma-sy squared times (1/Ta + 1/Tb) + sigma-e squared times ( (1/Ta squared) times the sum over after seasons of 1/m(t) + 1/Nb ) \]](media/image3.png) (2)

with *T_(a)* = 3 seasons after; *T_(b)* = 6.75 seasons before, on average (four reach-seasons were missed); *m_(t)* = 2, 1 and 1 day visits in 2028, 2029 and 2030; and *N_(b)* = 9.1 visits per reach before (146 visits to 16 reaches). Season and reach effects cancel. With *n* = 16, the first term is 0.304² × (0.333 + 0.148) = 0.0445. The second is 0.217² × (0.278 + 0.110) = 0.0183. So *SE* = √(0.0628 ÷ 4) = 0.125. A gain of 50 percent is log 1.5 = 0.405, or 3.24 standard errors. With 14 degrees of freedom the power is **85 percent**. Simulating 20,000 complete data sets with the real pattern of past visits also gave 85 percent, and a false alarm rate of 4.9 percent.

**What the answer will look like.** The 95 percent interval will be the estimate times or divided by about 1.31. An estimated gain of 50 percent would come with a range of about 15 to 96 percent. That is enough to say whether wood works, but not enough to say whether the gain is 40 or 60 percent.

Table 2. What we would conclude, for different true gains (simulated)

| **True gain from wood**        | **None** | **20%** | **30%** | **50%** | **80%** |
|--------------------------------|----------|---------|---------|---------|---------|
| “Wood works here”              | 2%       | 28%     | 50%     | **85%** | 99%     |
| “Wood does not do enough here” | **85%**  | 37%     | 18%     | 2%      | 0%      |
| “We still cannot tell”         | 13%      | 37%     | 33%     | 13%     | 1%      |

Columns may add to slightly more than 100, because an interval can lie above zero and below 50 percent at once.

Table 3. If our assumptions are off: chance of detecting a 50 percent gain (simulated)

| **What changes**                                                                                                             | **Chance** |
|------------------------------------------------------------------------------------------------------------------------------|------------|
| **Nothing: the design as proposed**                                                                                          | **85%**    |
| Reach × season SD is 0.36, its upper 95% limit, not 0.30                                                                     | 75%        |
| Visit SD is 0.26, its upper 95% limit, not 0.22                                                                              | 81%        |
| Both at their upper limits                                                                                                   | 71%        |
| Both estimated from the 16 study reaches alone (0.33 and 0.22)                                                               | 81%        |
| A reach’s good and bad years persist: correlation 0.3 from one year to the next (the data suggest 0; 0.3 is the upper limit) | 69%        |
| Wood works better in some reaches than others (SD 0.2 on the log scale)                                                      | 74%        |
| Two of the eight wood reaches are not built                                                                                  | 78%        |
| All wood is a year late, with the revised schedule in section 6                                                              | 80%        |
| The true gain is 40 percent / 60 percent, not 50                                                                             | 70% / 93%  |

So the design clears 80 percent on our best estimates and falls to about 70 percent if we are unlucky. More visits would not cure that: with both terms at their upper limits, six visits a season at every reach would give 79 percent. More reaches would, but the network has no more that qualify, and none could be opened before summer 2028.

Figure 2. Reaches matter more than visits (left); how the chance grows with the gain (right)

(picture: Left: chance of detecting a 50 percent gain against visits per season for 10, 12 and 16 reaches. Sixteen reaches are above 80 percent at every number of visits; twelve and ten stay below. Right: chance of detection against true gain for the proposed design.)

Table 4. Other ways to spend the money (50 percent gain, wood in 2027, formula 2)

| **Reaches × visits each season**                                    | **Visits a season** | **Chance** | **Survey cost, 2028–2030** |
|---------------------------------------------------------------------|---------------------|------------|----------------------------|
| 10 × 6 (second crew needed)                                         | 60                  | 69%        | \$295,000                  |
| 12 × 6 (second crew needed)                                         | 72                  | 79%        | \$339,000                  |
| 16 × 2, all by day                                                  | 32                  | 88%        | \$145,000                  |
| 16 × 3, all by day                                                  | 48                  | 89%        | \$204,000                  |
| 16 × 6 (second crew needed)                                         | 96                  | 91%        | \$427,000                  |
| **Proposed:** 16 × 2, with one of the two by night in 2029 and 2030 | 32                  | **85%**    | \$164,000                  |

The night visits cost \$19,000 and three points of power in the main test. We think that is a fair price for protection against the one error that could make the main result wrong rather than merely imprecise (section 4).

#### 4. Secondary questions

**Are coho declining?** Each summer’s counts at the 16 reaches will extend the record to 11 seasons, fitted with model (1) plus a term for the wood. What the design can show is limited by the number of seasons. For *T* seasons and *R* reaches visited *m* times, approximately,

![SE of the trend = square root of \[ (sigma-y squared + sigma-sy squared / R + sigma-e squared / (R m)) / sum over seasons of (t - mean t) squared \]](media/image5.png) (3)

The first term does not shrink as reaches or visits are added, a point well known from regional monitoring networks (Larsen et al. 2001). For the letter’s design (40 reaches, three visits, four seasons) this gives 0.107, and the power to detect a fall of 5 percent a year is **6 percent, not 82**. The letter’s figure came from leaving out the two season terms, which gives 0.44 ÷ √(480 × 1.25) = 0.018.

With all 11 seasons, the full model gives a standard error of 0.024 and 8 degrees of freedom. We can therefore expect:

- an estimate good to about 5 or 6 percentage points a year either way;

- an 80 percent chance of detecting a fall of 7.3 percent a year or steeper;

- a 48 percent chance of detecting a fall of 5 percent a year. This ranges from 15 to 83 percent, because the season term is itself poorly known. Keeping all 24 reaches with six visits each would give 47 percent.

These figures assume that good and bad years do not run in spells. If they do, the trend will be harder still to judge (section 5). If the interval in 2031 still includes zero, we will report that the question is open and how many more seasons would be needed to close it.

**Are there more fish, or only fish that are easier or harder to see?** Logs make cover, and coho hide in cover by day. If wood hides fish from day divers, the main test will understate the gain. Night counts are the check. With 32 night–day pairs in 2029 and 2030, we can measure any change that wood makes in the night-to-day ratio to within about −20 to +25 percent. That would reveal a large bias but not a small one. Logs also scour pools. If pools grow, fish per square meter understates fish per reach, so we will report pool area and coho per 100 m beside density. Coho per 100 m is noisier (61 percent power), because the pool area surveyed in a reach varies by about 36 percent from visit to visit. That is why it is not the main outcome.

**What we cannot show.** More coho in a reach may be fish that moved in from nearby, not fish the stream would otherwise have lost. This design measures the reach, not the stream or the population.

#### 5. A method that others can use

**The problem.** Many river studies face what we face: few reaches, few seasons, and variances estimated from the same few. Standard intervals for model (1) are then too short. Corrections exist (Satterthwaite 1946; Kenward and Roger 1997; the bootstrap of Halekoh and Højsgaard 2014), but each starts from a single estimate of the variances. With seven to eleven seasons, that estimate may be far off. And if good and bad years run in spells, as they may for a fish with a three-year life cycle, the correlation can hardly be estimated at all. We simulated the Council’s own survey with no trend and asked how often each method reports one. The answer should be 5 percent.

Table 5. How often each method finds a trend that is not there (should be 5%)

| **Method**                                        | **7 seasons, years independent** | **7 seasons, years correlated** | **11 seasons, years independent** | **11 seasons, years correlated** |
|---------------------------------------------------|----------------------------------|---------------------------------|-----------------------------------|----------------------------------|
| Regression in our letter, with a night term added | 51%                              | 48%                             | 45%                               | 52%                              |
| Model (1), large-sample interval                  | 10%                              | 18%                             | 7%                                | 22%                              |
| Model (1), Satterthwaite’s correction             | 6%                               | 12%                             | 6%                                | 17%                              |
| Model (1), degrees of freedom = seasons − 3       | 4%                               | 8%                              | 4%                                | 15%                              |

These are 500 to 600 simulated surveys per column, so each figure is good to within 2 to 4 points (5 in the first row). “Correlated” means a correlation of 0.5 between one season and the next. The lesson is that existing corrections are adequate if years are independent. If years are correlated, every method reports false trends, and eleven seasons are too few to tell which case holds. That is the gap we mean to close.

**What is new.** We will build intervals by inverting a test whose critical value is not computed at one estimate of the variances and the correlation, but at the least favorable values in a set that the data cannot rule out, with the error rate adjusted for the size of that set. The principle is that of Berger and Boos (1994). The new work is to make it exact enough and fast enough for crossed reach-and-season models with a change of method partway through the record.

**How a reader will know it worked.** Before any after-wood data are analyzed, we will publish a scoring plan: a grid of 8 to 24 reaches, 6 to 15 seasons, season SD from 0 to 0.5, correlation from 0 to 0.6, with and without a change of method. The four methods in Table 5, Kenward–Roger, the bootstrap and ours are run on the same 5,000 simulated data sets per setting. Ours succeeds if its false alarm rate is no more than 6 percent in every setting and if, where an existing method also meets that mark, our interval is no more than 25 percent wider. If it fails, we will publish the table and recommend the existing method that scored best. Either way the code goes out as a documented R package, with the Barlow counts as the worked example. The main test in section 2 does not depend on the new method.

#### 6. Work plan and risks

| **Year**         | **Field**                                                                                                                                          | **Analysis and reporting**                                                                                                                                                                  |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Before the award | Le sends the list of eight reaches to Willie Rivera by March 1, 2027.                                                                              | None charged to the Fund.                                                                                                                                                                   |
| 1: 2027–28       | Rivera’s program places wood, July 15 to August 31. Gregory Hart’s crew makes 16 day visits. Le and Bradley check all 16 reaches against the list. | Bradley (July) builds the simulator and drafts the scoring plan. Le (August) writes the analysis plan. Jean Hudson sets up the data and deposits both plans, dated, before the 2028 season. |
| 2: 2028–29       | Hart’s crew: 32 day visits. Le checks reaches.                                                                                                     | Le (June 2029) drafts the method. Hudson checks the season’s data. Bradley is away June 10 to September 5, 2028 and is not paid by the project this year.                                   |
| 3: 2029–30       | Hart’s crew: 16 day and 16 night visits.                                                                                                           | A doctoral student starts July 1, 2029. Student and Bradley (July) run the scoring plan and write the R package. Le supervises. Methods paper submitted by June 2030.                       |
| 4: 2030–31       | Hart’s crew: 16 day and 16 night visits, done by September 30, 2030.                                                                               | Student runs the planned analysis, November to February. Le and Bradley check it independently. Data and code public by June 30, 2031. Le writes the final report (June 2031).              |

A short report goes to the Fund each August 1, and the last by July 31, 2031. The student starts in Year 3 for two reasons: the last counts and the main analysis fall in Years 3 and 4, and by then we will know the wood is in.

##### What depends on someone else’s money

The wood is not part of this budget. It is a separate Council program, run by Willie Rivera and paid for by a state restoration grant and a timber settlement. The Council’s estimate for our eight reaches is \$308,200. Its permit covers every reach marked feasible, which includes all 16. Rivera has written that reaches can be swapped, that fewer than ten can be built in the network if we ask, that wood can go in during 2027 if our list arrives by March 1, and that nothing else is planned in any of the 24 reaches through 2031. This plan relies on nothing from the Council that it has not put in writing.

- **If the wood is late,** it can go in during summer 2028. The after seasons become 2029 and 2030. We would then make one visit to each reach in 2028 and three day visits in 2029 and 2030, and drop the night visits and one conference trip. The cost is no higher, and power is 80 percent.

- **If six or seven of the eight are built,** we go on (six gives 78 percent), and say so in the next report.

- **If fewer than six are in place by September 30, 2028,** the main question cannot be answered. We will tell the Fund within 30 days and stop. The student will not have been appointed, and most of the award, \$314,871 in Years 3 and 4, will be unspent.

##### What else could go wrong

- **Smoke or high water.** The crew has room for 48 visits a season and we plan at most 32, so up to 16 can be rescheduled.

- **Night work.** The Council’s board ended night surveys in November 2022 after a crew member was hurt. Its 2026 quotation offers them again, with a safety lead. If it withdraws them, both visits will be by day. Power in the main test rises to 88 percent, the cost falls, and the check on hidden fish is lost.

- **Changes of crew.** People will come and go over four years. Reaches in a pair will be visited close together and, where the Council can arrange it, by the same divers, so that a change falls on both groups alike. Divers can see the logs, so the counts cannot be blind.

- **Logs that move.** We will note it at each year’s site visit. The main test does not change.

#### 7. People

**Ingrid Le, Associate Professor of Statistics, leads the project** and answers for the primary analysis and all reports. PhD in statistics, 2012; at the Institute since 2014. Dr. Le’s research is on tests and confidence intervals for mixed models with few groups, which is the statistical problem here. Dr. Le has led two completed awards: state water quality sampling design (2017–2020, \$212,000) and interval estimation for variance components (2020–2023, \$186,000). Dr. Le has supervised 5 doctoral and 14 master’s students and will supervise this one. Time on the project: one month in Years 1 and 4, half a month in Years 2 and 3.

**Tunde Bradley, Assistant Professor of Applied Mathematics,** is responsible for the simulator, the scoring plan and the R package. PhD in applied mathematics, 2020; at the Institute since 2021. Dr. Bradley works on fast simulation and bootstrap methods for dependent data and is the author of two R packages in public use. Time on the project: one month in Years 1 and 3, half a month in Year 4, none in Year 2.

**Jean Hudson, Research Data Manager,** runs the Institute’s data repository. Hudson will check each season’s data, keep the record of versions and make the deposits: two weeks a year.

**A doctoral student** in statistics or applied mathematics will be supported for 24 months, July 1, 2029 to June 30, 2031, and will run the primary analysis and the scoring plan.

**Barlow Foothills Watershed Council,** Sandy, founded in 1997, has run this survey since 2019. Gregory Hart, Executive Director, is a biologist with 22 years in the basin and is responsible for the surveys. Willie Rivera, Restoration Program Manager, has led 31 wood placement projects, maintains the survey protocol and runs the wood program.

#### 8. Data and code

Everything will be kept in the Institute’s research data repository, which issues DOIs and keeps deposits for at least ten years. The analysis plan, the draw and the scoring plan will be public before the 2028 season. The 2027–2030 counts, the analysis code and the R package will be public by June 30, 2031: data under a CC BY 4.0 license and code under the MIT license. Reaches will be identified by number and stream, without coordinates, because most are on private land.

The 2019–2026 counts belong to the Council. We hold them for this project and will seek the Council’s permission to publish them with ours. If it is not given, we will publish the fitted estimates and their standard errors by reach, so that the main test can still be checked.

The final report is the Fund’s to publish, whatever it says. A results paper will be submitted by June 30, 2031 and posted as a free preprint the same day.

##### Approved for the Sellwood Graduate Institute of Applied Sciences

Dr. Douglas Martinez, Dean of Research Date

#### References

Barnett AG, van der Pols JC, Dobson AJ. 2005. Regression to the mean: what it is and how to deal with it. *International Journal of Epidemiology* 34: 215–220.

Berger RL, Boos DD. 1994. P values maximized over a confidence set for the nuisance parameter. *Journal of the American Statistical Association* 89: 1012–1016.

Halekoh U, Højsgaard S. 2014. A Kenward–Roger approximation and parametric bootstrap methods for tests in linear mixed models: the R package pbkrtest. *Journal of Statistical Software* 59(9): 1–32.

Kenward MG, Roger JH. 1997. Small sample inference for fixed effects from restricted maximum likelihood. *Biometrics* 53: 983–997.

Larsen DP, Kincaid TM, Jacobs SE, Urquhart NS. 2001. Designs for evaluating local and regional scale trends. *BioScience* 51: 1069–1078.

Roni P, Quinn TP. 2001. Density and size of juvenile salmonids in response to placement of large woody debris in western Oregon and Washington streams. *Canadian Journal of Fisheries and Aquatic Sciences* 58: 282–292.

Satterthwaite FE. 1946. An approximate distribution of estimates of variance components. *Biometrics Bulletin* 2: 110–114.

Stewart-Oaten A, Murdoch WW, Parker KR. 1986. Environmental impact assessment: “pseudoreplication” in time? *Ecology* 67: 929–940.

Whiteway SL, Biron PM, Zimmermann A, Venter O, Grant JWA. 2010. Do in-stream restoration structures enhance salmonid abundance? A meta-analysis. *Canadian Journal of Fisheries and Aquatic Sciences* 67: 831–841.

#### Appendix A. Site schedule

Every survey site in the project. D is a day visit and N a night visit, all between August 20 and September 30. “Wood” reaches get wood in summer 2027; “comparison” reaches get none through 2031. All access agreements run to December 31, 2031 or later.

| **Pair** | **Reach**      | **Stream**          | **River km** | **Role**   | **2027** | **2028** | **2029** | **2030** | **Visits** |
|----------|----------------|---------------------|--------------|------------|----------|----------|----------|----------|------------|
| 1        | BF-03          | Dutcher Creek       | 0.9          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 1        | BF-04          | Dutcher Creek       | 5.3          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 2        | BF-07          | Harrow Creek        | 3.4          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 2        | BF-08          | Harrow Creek        | 8.1          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 3        | BF-15          | Wirth Creek         | 1.5          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 3        | BF-16          | Wirth Creek         | 6.2          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 4        | BF-21          | Lusted Fork         | 2.9          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 4        | BF-22          | Lusted Fork         | 7.5          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 5        | BF-19          | Bascom Creek        | 0.6          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 5        | BF-01          | Nettle Creek        | 1.2          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 6        | BF-05          | Little Harrow Creek | 2.1          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 6        | BF-12          | Tollgate Creek      | 5.0          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 7        | BF-24          | Sievers Creek       | 5.8          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 7        | BF-17          | Cold Spring Creek   | 3.1          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 8        | BF-13          | Mossback Creek      | 2.2          | **Wood**   | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
| 8        | BF-10          | Quarry Creek        | 4.6          | Comparison | 1 D      | 2 D      | 1 D, 1 N | 1 D, 1 N | 7          |
|          | **16 reaches** |                     |              | **8 + 8**  | **16**   | **32**   | **32**   | **32**   | **112**    |

**The draw.** Pairs 1 to 4 share a stream. Pairs 5 to 8 are the other eight reaches in order of drainage area (30.7, 18.6, 13.8, 12.9, 12.2, 11.1, 10.6 and 8.4 km²). The draw used Python’s random.Random(26118), seeded with our letter’s number, and one call to random() for each pair in order. A value below 0.5 sends the wood to the first reach listed; otherwise to the second. The eight values were 0.586, 0.384, 0.732, 0.457, 0.651, 0.372, 0.631, 0.318.

**Council reaches not in the project** (no visits, no wood): BF-02, BF-14 and BF-23 (wood not feasible); BF-11 and BF-20 (wood placed in 2022); BF-09 (access ends in 2028); BF-06 and BF-18 (too close to BF-05 and BF-17). Their 2019–2026 counts are used to estimate the variance terms and the trend to date.

#### Appendix B. Budget justification

All figures are in the accompanying workbook. Institute rates are those for fiscal year 2027, raised each July 1 by 3 percent for salaries and stipend, 5 percent for health insurance and 4 percent for tuition. Council prices are from its quotation 2026-31 and rise 3.5 percent each season after 2027. Each season’s surveys are invoiced in October and so fall in the award year that began on July 1.

##### A. Faculty summer salary and benefits: \$67,526

**Ingrid Le, 3 months, \$36,525.** One month in Year 1 (analysis plan), half a month in Years 2 and 3 (method; supervision) and one month in Year 4 (final analysis and report). A month is one-ninth of a nine-month salary: \$11,639 in Year 1.

**Tunde Bradley, 2.5 months, \$24,975.** One month in Year 1 (simulator), one in Year 3 (scoring plan and package) and half in Year 4 (independent check of the analysis). Nothing in Year 2, which includes the summer abroad. A month is \$9,579 in Year 1.

**Benefits, \$6,026,** at 9.8 percent of faculty summer salary.

##### B. Research data manager: \$15,554

**Jean Hudson, 2 weeks a year, \$11,337,** to check each season’s data, keep versions and make the deposits. \$1,354.85 a week in Year 1. **Benefits, \$4,217,** at 37.2 percent.

##### C. Graduate research assistant: \$121,817

**Stipend, 2 years, \$74,533.** One doctoral student, half time for 12 months in each of Years 3 and 4. The Institute appoints assistants for full years from July 1.

**Health insurance, \$10,109,** at the Institute’s flat yearly rate. **Tuition, \$37,175,** which goes with the stipend. Tuition is left out of the base for indirect costs.

##### D. Travel: \$7,032

**Vehicle, 18 days at \$74, \$1,332.** Six days in Year 1 to check all 16 reaches after the wood goes in, and four days in each later year to visit reaches and observe the crew.

**Conference trips, 3 at \$1,900, \$5,700.** The student presents the method in Year 3; the student and Le present the results in Year 4.

##### E. Publication and data hosting: \$3,100

**One open-access article charge, \$2,400,** for the methods paper in Year 4. **Two repository deposits at \$350, \$700:** the analysis plan, draw and scoring plan in Year 1; the final data and code in Year 4.

##### F. Subaward, Barlow Foothills Watershed Council: \$190,954

One subaward for the life of the project. The prices include wages, gear, trucks, insurance and the Council’s overhead.

**Day surveys, 80 visits, \$95,759.** 16 in 2027, 32 in 2028, 16 in 2029 and 16 in 2030, at \$1,140 a visit in 2027, rising to \$1,263.94 in 2030. Two snorkelers and a recorder.

**Night surveys, 32 visits, \$58,946.** 16 in 2029 at \$1,810.37 and 16 in 2030 at \$1,873.73. They show whether logs hide fish from day divers. The higher price covers a safety lead and overtime.

**Season set-up, 4 seasons, \$26,133.** Crew training, gear service and the bank recorder: \$6,200 in 2027.

**Data entry, checking and transfer, 4 seasons, \$10,116.** \$2,400 in 2027. No season passes 48 visits, so no second crew is needed, and no new reaches are opened.

##### G. Indirect costs: \$34,178


… (the rest is in the original file)

## 2\_Budget\_LOI\_26-118.xlsx

[Open the file](output/2_Budget_LOI_26-118.xlsx) · Excel workbook, 19 KB

**Sheet: Budget**

| Does placing wood bring back young coho in the Barlow foothill streams? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Budget, July 1, 2027 to June 30, 2031. Sellwood Graduate Institute of Applied Sciences. Letter of inquiry 26-118. |   |   |   |   |   |   |
| What the money is for | Year 1<br>Jul 2027–Jun 2028 | Year 2<br>Jul 2028–Jun 2029 | Year 3<br>Jul 2029–Jun 2030 | Year 4<br>Jul 2030–Jun 2031 | Total | Share |
| Counting fish: the Watershed Council’s divers (subaward) | 26840 | 46658 | 57718 | 59738 | 190954 | 0.4338 |
| Faculty: summer salary and benefits | 23297 | 6581 | 17937 | 19711 | 67526 | 0.1534 |
| Research data manager: two weeks a year | 3718 | 3829 | 3945 | 4062 | 15554 | 0.0353 |
| Graduate student: two years, with tuition | 0 | 0 | 59870 | 61947 | 121817 | 0.2768 |
| Travel | 444 | 296 | 2196 | 4096 | 7032 | 0.016 |
| Publication and data hosting | 350 | 0 | 0 | 2750 | 3100 | 0.007 |
| Total direct costs | 54649 | 57364 | 141666 | 152304 | 405983 | 0.9224 |
| Indirect costs: 15 percent of the allowed base | 8197 | 5080 | 9859 | 11042 | 34178 | 0.0776 |
| Total requested | 62846 | 62444 | 151525 | 163346 | 440161 | 1 |
| The surveys | Summer 2027 | Summer 2028 | Summer 2029 | Summer 2030 | Total |   |
| Day visits | 16 | 32 | 16 | 16 | 80 |   |
| Night visits | 0 | 0 | 16 | 16 | 32 |   |
| Price of one day visit | 1140 | 1179.9 | 1221.2 | 1263.94 |   |   |
| Price of one night visit | 1690 | 1749.15 | 1810.37 | 1873.73 |   |   |
| Whole cost of a visit, with set-up and data entry | 1677.5 | 1458.06 | 1803.69 | 1866.81 | 1704.95 |   |
| Checks against the Fund’s rules |   |   |   |   |   |   |
| Total is within the \$480,000 limit (3.1) | Yes | 39839 | below the limit |   |   |   |
| Indirect costs are no more than 15 percent of the base (5.3) | Yes | 227854 | base over four years |   |   |   |
| No faculty member has more than one month in any year (5.1) | Yes |   |   |   |   |   |
| No season needs a second survey crew (48 visits or fewer) | Yes | 32 | visits in the busiest season |   |   |   |
| Units and prices behind every figure are on the second sheet. The source of each price is on the third. Each line is explained in Appendix B of the narrative. |   |   |   |   |   |   |

**Sheet: Units and prices**

| Units and prices, year by year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost = units × price, rounded to the whole dollar. Units (blue) are typed in. Prices come from the sheet “Price basis”. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Unit | Year 1: Jul 2027–Jun 2028 |   |   | Year 2: Jul 2028–Jun 2029 |   |   | Year 3: Jul 2029–Jun 2030 |   |   | Year 4: Jul 2030–Jun 2031 |   |   | All four years |   |
|   |   | Units | Price | Cost | Units | Price | Cost | Units | Price | Cost | Units | Price | Cost | Units | Cost |
| A. Faculty summer salary and benefits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ingrid Le, summer salary | month | 1 | 11639 | 11639 | 0.5 | 11988.2 | 5994 | 0.5 | 12347.8 | 6174 | 1 | 12718.2 | 12718 | 3 | 36525 |
| Tunde Bradley, summer salary | month | 1 | 9579 | 9579 | 0 | 9866.37 | 0 | 1 | 10162.4 | 10162 | 0.5 | 10467.2 | 5234 | 2.5 | 24975 |
| Benefits on faculty summer salary | % of salary | 21218 | 0.098 | 2079 | 5994 | 0.098 | 587 | 16336 | 0.098 | 1601 | 17952 | 0.098 | 1759 | 61500 | 6026 |
| Subtotal |   |   |   | 23297 |   |   | 6581 |   |   | 17937 |   |   | 19711 |   | 67526 |
| B. Research data manager |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jean Hudson, salary | week | 2 | 1354.85 | 2710 | 2 | 1395.49 | 2791 | 2 | 1437.36 | 2875 | 2 | 1480.48 | 2961 | 8 | 11337 |
| Benefits on staff salary | % of salary | 2710 | 0.372 | 1008 | 2791 | 0.372 | 1038 | 2875 | 0.372 | 1070 | 2961 | 0.372 | 1101 | 11337 | 4217 |
| Subtotal |   |   |   | 3718 |   |   | 3829 |   |   | 3945 |   |   | 4062 |   | 15554 |
| C. Graduate research assistant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stipend | 12-month year | 0 | 34608 | 0 | 0 | 35646.2 | 0 | 1 | 36715.6 | 36716 | 1 | 37817.1 | 37817 | 2 | 74533 |
| Health insurance | 12-month year | 0 | 4473 | 0 | 0 | 4696.65 | 0 | 1 | 4931.48 | 4931 | 1 | 5178.06 | 5178 | 2 | 10109 |
| Tuition | 12-month year | 0 | 16848 | 0 | 0 | 17521.9 | 0 | 1 | 18222.8 | 18223 | 1 | 18951.7 | 18952 | 2 | 37175 |
| Subtotal |   |   |   | 0 |   |   | 0 |   |   | 59870 |   |   | 61947 |   | 121817 |
| D. Travel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vehicle for site visits | day | 6 | 74 | 444 | 4 | 74 | 296 | 4 | 74 | 296 | 4 | 74 | 296 | 18 | 1332 |
| Conference trips | trip | 0 | 1900 | 0 | 0 | 1900 | 0 | 1 | 1900 | 1900 | 2 | 1900 | 3800 | 3 | 5700 |
| Subtotal |   |   |   | 444 |   |   | 296 |   |   | 2196 |   |   | 4096 |   | 7032 |
| E. Publication and data hosting |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Open-access article charge | article | 0 | 2400 | 0 | 0 | 2400 | 0 | 0 | 2400 | 0 | 1 | 2400 | 2400 | 1 | 2400 |
| Repository deposits | dataset | 1 | 350 | 350 | 0 | 350 | 0 | 0 | 350 | 0 | 1 | 350 | 350 | 2 | 700 |
| Subtotal |   |   |   | 350 |   |   | 0 |   |   | 0 |   |   | 2750 |   | 3100 |
| F. Subaward: Barlow Foothills Watershed Council |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day surveys | visit | 16 | 1140 | 18240 | 32 | 1179.9 | 37757 | 16 | 1221.2 | 19539 | 16 | 1263.94 | 20223 | 80 | 95759 |
| Night surveys | visit | 0 | 1690 | 0 | 0 | 1749.15 | 0 | 16 | 1810.37 | 28966 | 16 | 1873.73 | 29980 | 32 | 58946 |
| Season set-up | season | 1 | 6200 | 6200 | 1 | 6417 | 6417 | 1 | 6641.6 | 6642 | 1 | 6874.05 | 6874 | 4 | 26133 |
| Data entry, checking and transfer | season | 1 | 2400 | 2400 | 1 | 2484 | 2484 | 1 | 2570.94 | 2571 | 1 | 2660.92 | 2661 | 4 | 10116 |
| Subtotal |   |   |   | 26840 |   |   | 46658 |   |   | 57718 |   |   | 59738 |   | 190954 |
| Total direct costs |   |   |   | 54649 |   |   | 57364 |   |   | 141666 |   |   | 152304 |   | 405983 |
| Indirect costs (Guidelines 5.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total direct costs |   |   |   | 54649 |   |   | 57364 |   |   | 141666 |   |   | 152304 |   | 405983 |
| Less graduate tuition |   |   |   | 0 |   |   | 0 |   |   | -18223 |   |   | -18952 |   | -37175 |
| Less subaward above \$50,000 (once, not yearly) |   |   |   | 0 |   |   | -23498 |   |   | -57718 |   |   | -59738 |   | -140954 |
| Base for indirect costs |   |   |   | 54649 |   |   | 33866 |   |   | 65725 |   |   | 73614 |   | 227854 |
| Indirect costs at 15 percent of the base |   |   |   | 8197 |   |   | 5080 |   |   | 9859 |   |   | 11042 |   | 34178 |
| Subaward dollars inside the base |   |   |   | 26840 |   |   | 23160 |   |   | 0 |   |   | 0 |   | 50000 |
| Total requested |   |   |   | 62846 |   |   | 62444 |   |   | 151525 |   |   | 163346 |   | 440161 |

**Sheet: Price basis**

| Price basis: where each unit price comes from |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue figures are typed in. Black figures are calculated from them. Prices for later years are rounded to the cent. |   |   |   |   |   |   |   |   |   |
| Item | Unit | Starting price | Starting price is for | Yearly increase | Year 1<br>Jul 2027–Jun 2028 | Year 2<br>Jul 2028–Jun 2029 | Year 3<br>Jul 2029–Jun 2030 | Year 4<br>Jul 2030–Jun 2031 | Source |
| Institute salaries and rates |   |   |   |   |   |   |   |   |   |
| Ingrid Le, summer month | month | 11300 | FY27 | 0.03 | 11639 | 11988.2 | 12347.8 | 12718.2 | Institute rates, FY27: \$101,700 nine-month salary ÷ 9 |
| Tunde Bradley, summer month | month | 9300 | FY27 | 0.03 | 9579 | 9866.37 | 10162.4 | 10467.2 | Institute rates, FY27: \$83,700 nine-month salary ÷ 9 |
| Jean Hudson, week | week | 1315.38 | FY27 | 0.03 | 1354.85 | 1395.49 | 1437.36 | 1480.48 | Institute rates, FY27: \$68,400 twelve-month salary ÷ 52 |
| Graduate assistant stipend | 12-month year | 33600 | FY27 | 0.03 | 34608 | 35646.2 | 36715.6 | 37817.1 | Institute rates, FY27 (half time, 12 months) |
| Graduate assistant health insurance | 12-month year | 4260 | FY27 | 0.05 | 4473 | 4696.65 | 4931.48 | 5178.06 | Institute rates, FY27 |
| Graduate tuition | 12-month year | 16200 | FY27 | 0.04 | 16848 | 17521.9 | 18222.8 | 18951.7 | Institute rates, FY27 |
| Benefits on faculty summer salary | % of salary | 0.098 | FY27 | 0 | 0.098 | 0.098 | 0.098 | 0.098 | Institute rates, FY27 |
| Benefits on staff salary | % of salary | 0.372 | FY27 | 0 | 0.372 | 0.372 | 0.372 | 0.372 | Institute rates, FY27 |
| Travel, publication and data |   |   |   |   |   |   |   |   |   |
| Motor pool vehicle, fuel included | day | 74 | FY27 | 0 | 74 | 74 | 74 | 74 | Institute rates, FY27 |
| Conference trip, domestic | trip | 1900 | FY27 | 0 | 1900 | 1900 | 1900 | 1900 | Institute rates, FY27 (typical) |
| Open-access article charge | article | 2400 | FY27 | 0 | 2400 | 2400 | 2400 | 2400 | Institute rates, FY27 (typical) |
| Repository deposit | dataset | 350 | FY27 | 0 | 350 | 350 | 350 | 350 | Institute rates, FY27 |
| Watershed Council field work |   |   |   |   |   |   |   |   |   |
| Day survey, one reach, one visit | visit | 1140 | Summer 2027 | 0.035 | 1140 | 1179.9 | 1221.2 | 1263.94 | Council quotation 2026-31 |
| Night survey, one reach, one visit | visit | 1690 | Summer 2027 | 0.035 | 1690 | 1749.15 | 1810.37 | 1873.73 | Council quotation 2026-31 |
| Season set-up | season | 6200 | Summer 2027 | 0.035 | 6200 | 6417 | 6641.6 | 6874.05 | Council quotation 2026-31 |
| Data entry, checking and transfer | season | 2400 | Summer 2027 | 0.035 | 2400 | 2484 | 2570.94 | 2660.92 | Council quotation 2026-31 |
| Indirect cost rate (Guidelines 5.3) |   | 0.15 |   |   |   |   |   |   |   |
| Part of the subaward that carries indirect costs, once over the award (5.3) |   | 50000 |   |   |   |   |   |   |   |
| Most the Fund will pay on one award (3.1) |   | 480000 |   |   |   |   |   |   |   |
| Most visits one Council crew can make in a season (quotation, term 2) |   | 48 |   |   |   |   |   |   |   |

## 3\_Response\_to\_Panel\_LOI\_26-118.docx

[Open the file](output/3_Response_to_Panel_LOI_26-118.docx) · Word document, 40 KB

Letter of inquiry 26-118. Ingrid Le and Tunde Bradley, Sellwood Graduate Institute of Applied Sciences. Section numbers refer to the project narrative.

**The main change.** Reviewer 2’s first question led us to a mistake in our letter, and the proposal now asks a different primary question: does placing wood raise coho density by half or more?

##### Chair: a clear answer by 2031 on whether coho are going down

**We cannot deliver that, and our letter should not have promised it.** The 8.3 percent yearly fall we reported came mostly from the Council’s change from night to day counts in 2023. Corrected, the estimate is a fall of 0.8 percent a year, with a range from −12 to +12. Four more summers give a 48 percent chance of detecting a fall of 5 percent a year, and more sites would not help. We will report the trend in 2031 as a secondary result (section 4). The clear answer we can offer is on wood: an 85 percent chance of showing a gain if the true gain is half, and the same chance of ruling out a gain that large if wood does nothing.

##### 1.1 At least six visits a season, even at ten or twelve sites

**We disagree, though the point about noise is right.** In the Council’s 56 repeat pairs, two counts in a reach typically differ by about a third. But visits average that noise away quickly. What remains is each reach’s own good and bad years (SD 0.30, against 0.22 for a visit), and only more reaches or more seasons reduce that. Chance of detecting a 50 percent gain:

| **Reaches × visits each season**                     | **Crews** | **Chance** | **Survey cost, 2028–2030** |
|------------------------------------------------------|-----------|------------|----------------------------|
| 10 × 6                                               | 2         | 69%        | \$295,000                  |
| 12 × 6                                               | 2         | 79%        | \$339,000                  |
| 16 × 2, all by day                                   | 1         | 88%        | \$145,000                  |
| 16 × 3, all by day                                   | 1         | 89%        | \$204,000                  |
| **Proposed:** 16 × 2, half by night in 2029 and 2030 | 1         | **85%**    | \$164,000                  |

##### 1.2 The same Council crew throughout

**The same organization, yes; the same people, we cannot promise.** The Council has quoted for all four seasons. Its crews have already changed: the records show one regular diver leaving after 2023 and two joining that year. The design protects the main result. Within a season both groups are counted by the same crew and method, so a change of diver does not favor either group. We will ask for paired reaches to be visited close together by the same divers.

##### 2.1 The model behind the 82 percent

**The figure was wrong.** It came from 0.44 ÷ √(480 × 1.25) = 0.018, which treats 480 visits as independent and leaves out the good and bad years that all streams share. With that term (SD 0.23) and the reach-by-season term (0.30), the standard error is 0.107 and the power is 6 percent. Section 1 gives the model, each variance and its range, and how each was estimated. Section 3 works the new figure, 85 percent, by hand and confirms it by simulation. If both variance terms are at their upper 95 percent limits it falls to 71 percent. Table 3 gives the other cases, several of them below 80.

##### 2.2 The methods component is too vague

**Agreed; section 5 replaces it.** The problem is interval estimation when the variances, and the correlation between years, come from only 6 to 15 seasons. Current methods rely on a single estimate of them. Ours uses the least favorable values the data cannot rule out. It will be scored against six current methods on the same simulated data, to a pass mark fixed in advance: false alarms no higher than 6 percent in every setting, and intervals no more than 25 percent wider than a current method that also passes. We will publish the scores even if ours loses.

##### 2.3 How sixteen new sites would be chosen, and what population is described

**There are no new sites.** None could be opened before summer 2028, and adding sites does little for a trend. We use 16 of the Council’s 24 reaches, named in Appendix A with the reason each of the others is left out. The Council chose its reaches in 2019 for access, not at random, so the results describe these 16 reaches and not the 190 km of coho stream in the foothills.

##### 3.1 Drop the wood reaches, or ask the Council to wait until 2031

**Neither. We propose to use the wood.** Waiting is not open to the Council: the state’s half of the money must be spent by September 30, 2028. Dropping the ten reaches on its list would remove those where coho fell most in the last two summers, and that would bias a trend. Instead, eight of 16 suitable reaches, drawn by lot, get wood in summer 2027 and eight get none. The Council has told us in writing that it can build to a list we supply by March 1, 2027. Section 6 says what happens if the wood is late or is not placed.

##### 3.2 The price of a survey

**In 2027, \$1,140 by day and \$1,690 by night,** rising 3.5 percent a year. With season set-up and data entry, our 112 visits average \$1,705. The letter’s 480 surveys had not been priced. They would have needed 120 visits a season, when two crews can make 96, and the visits alone would have cost about \$577,000, more than the Fund’s limit. The new request is \$440,161. We have not asked for the remaining \$39,839: a second day visit in 2029 and 2030 would use nearly all of it and add about three points to the chance of detection.
