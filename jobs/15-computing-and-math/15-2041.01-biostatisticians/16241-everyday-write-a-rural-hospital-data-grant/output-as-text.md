# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MTF\_27-R-041\_Application\_Parts\_A-F.docx

[Open the file](output/MTF_27-R-041_Application_Parts_A-F.docx) · Word document, 56 KB

Reliable Hip Fracture Feedback for Critical Access Hospitals

#### A. Summary

A broken hip is among the most dangerous injuries an older person can suffer. Among hospitals in our network, about one patient in sixteen dies within 30 days of surgery. Northlake Clinical Registry Network records these operations at hospitals in Vermont, New Hampshire, Maine and northern New York, and each spring tells every hospital how its patients did.

The smallest rural hospitals mostly get no answer. They do about 20 of these operations a year, so one year’s result is largely luck. For 2025, 12 of the 17 received a page marked “not reported.” Yet they must decide how to staff weekend surgery and, in some places, whether to keep doing hip surgery at all.

We will build a fairer measure. It will use seven years of records instead of one and say plainly how sure we are. We will test it against the present method, counting false alarms and missed problems. Eight small hospitals will decide how the results are worded and shown.

At the end, every small hospital in the network will have a two-page report in place of the blank one. It will show how quickly patients reach surgery, what can be said about deaths and return stays, and one thing to do next. Some answers will still be “too few patients to tell,” and the report will say so. The first reports go out in spring 2029. Members’ dues will pay for them from then on.

#### B. Project narrative

##### 1. Need

Hip fracture is common in old age and often fatal \[1\]. In our four-state region, many patients have their operation at a critical access hospital (CAH), the smallest kind of rural hospital: 2,647 operations in our registry since 2019. Patients, clinicians and hospital boards all need to know whether that care is going well.

Our own annual report does not tell them. For each hospital and year it divides the deaths observed by the deaths expected given how sick the patients were (O/E) and calls the result High, Low or As expected. A hospital with fewer than 30 cases that year is marked “NR,” not reported. The rule guards against false alarms, but it falls entirely on the smallest hospitals:

- For 2025, 12 of the 17 CAHs doing hip fracture surgery were marked NR. No larger hospital was.

- Since 2019, 100 of 123 yearly CAH results (81%) were NR. Ten of the 17 have never had a mortality result from us.

Lowering the cutoff would only hand out more noise. At 30 cases we expect about two deaths. A hospital with exactly two has a 95% interval for O/E running from 0.1 to 3.8, so it could be excellent or alarming, and it would take six deaths for our method to call it High. In our data, a CAH’s O/E in one year says nothing about its O/E the next (correlation –0.1 across 105 pairs of years). Other surgical registries have met the same problem \[2, 3\].

CAH quality leads told us in September 2026 what this means in practice. One described holding up a page that says “NR” each spring when the board asks how the hospital did on hips. Two keep their own spreadsheets of deaths and do not know whether two in a year is bad. (At the network’s death rate, a hospital with 20 cases will see two or more in over a third of years by chance alone.) Some CAHs are deciding whether to keep hip fracture surgery, and they are deciding without data. If a CAH stops, its patients must travel for the operation. Methods for steadier estimates exist \[4, 5\]. Our CAHs lack a version tested on their own data and put in a form their boards can use.

##### 2. Aims

| **Aim**      | **What we will do**                                                                                                                                                                                             | **Product**                                                                                            |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| **1. Build** | Fit one statistical model to seven years of data on three outcomes: death within 30 days, surgery within 48 hours, and unplanned readmission within 30 days. State how reliable each measure is at CAH volumes. | A model giving every hospital an estimate with honest uncertainty; reliability tables by hospital type |
| **2. Test**  | Predict 2024–2025 from 2019–2023 and compare with the current O/E method. Use simulated data, where the truth is known, to count false alarms and missed problems.                                              | A published comparison, including where the new method does not help                                   |
| **3. Use**   | Design a two-page report with eight CAHs, test it with readers, and put it into the annual reporting cycle.                                                                                                     | A report template issued to all CAHs from spring 2029                                                  |

##### 3. Data and early results

The registry holds every operative hip fracture in patients aged 50 and over at member hospitals since January 2019. Trained abstractors enter about 140 items per case. In the 2025 audit, re-abstraction agreed with the original on 96.4% of key items. This project uses the locked 2019–2025 file: 19,535 cases from 38 hospitals, of which 37 (17 CAHs) were operating in 2025. Survival at 30 days is known for 99.0% of cases and time to surgery for 97.8%. Patients treated without surgery are not in the registry.

Table 1. Hip fracture cases, 2019–2025, by hospital type

|                                           | **CAH**          | **Community**    | **Referral**     | **All**   |
|-------------------------------------------|------------------|------------------|------------------|-----------|
| Hospitals operating in 2025               | 17               | 14               | 6                | 37        |
| Cases, 2019–2025                          | 2,647            | 7,452            | 9,436            | 19,535    |
| Median cases per hospital, 2025           | 20               | 82               | 229              | 56        |
| Surgery within 48 hours                   | 67.1%            | 76.6%            | 74.5%            | 74.3%     |
| Died within 30 days                       | 7.3%             | 6.9%             | 5.6%             | 6.3%      |
| Deaths observed / expected (95% interval) | 1.17 (1.01–1.35) | 1.08 (0.99–1.18) | 0.89 (0.81–0.97) | 1.00      |
| Unplanned readmission within 30 days      | 10.9%            | 11.0%            | 12.8%            | 11.9%     |
| Missing: walking ability / albumin        | 19% / 42%        | 12% / 30%        | 7% / 17%         | 10% / 25% |
| Missing: dementia / time to surgery       | 9% / 4%          | 7% / 2%          | 4% / 2%          | 6% / 2%   |

O/E uses the current risk model. Its intervals reflect chance in the number of deaths only, not differences among hospitals within a type.

Two findings shape the plan. First, CAHs get fewer patients to surgery within 48 hours, and this measure is far steadier than deaths: a CAH’s rate in one year partly predicts its rate the next (correlation 0.45). Second, CAHs as a group have had 17% more deaths than the risk model expects. That could reflect care, or frailty the model cannot see: it leaves out walking ability and albumin (a blood protein that falls with poor nutrition and illness) because of gaps, which are worst at CAHs. We cannot yet say which.

From pilot models we calculated **reliability**: the share of the variation in hospitals’ results that is real and not luck, from 0 (all luck) to 1 (all real). A common standard is 0.70 \[6\].

Table 2. Reliability of each measure (95% interval) at typical case volumes (cases in parentheses)

| **Measure**             | **CAH, one year (20)** | **CAH, all years (140)** | **Community, one year (82)** | **Referral, one year (229)** | **Cases needed for 0.40 / 0.70** |
|-------------------------|------------------------|--------------------------|------------------------------|------------------------------|----------------------------------|
| Surgery within 48 hours | **0.56** (0.45–0.68)   | **0.90** (0.85–0.94)     | 0.84                         | 0.94                         | about 10 / 36                    |
| Died within 30 days     | **0.09** (0.05–0.17)   | **0.41** (0.26–0.58)     | 0.29                         | 0.54                         | about 130 / 460                  |
| Unplanned readmission   | **0.07** (0.03–0.14)   | **0.35** (0.19–0.54)     | 0.24                         | 0.47                         | about 170 / 600                  |

Volumes are medians of hospitals operating in 2025. Reliability = τ² / (τ² + 1/\[*n p*(1–*p*)\]) on the log-odds scale, with *p* the network rate and τ the between-hospital SD from pilot random-intercept models: 0.58 (95% interval 0.46–0.75) for surgery within 48 hours, 0.29 (0.21–0.41) for death, 0.19 (0.13–0.28) for readmission. Intervals carry the uncertainty in τ only.

Table 2 sets what we can promise. **One year of deaths at a CAH will not support a result under any method.** Seven years together barely pass 0.40, and that is a best case, because the formula assumes a hospital never changes. Readmission falls short even with all years. Time to surgery is where CAHs gain most and soonest: usable with caution from one year, and strong when years are combined.

##### 4. Approach

The number of hospitals and patients is fixed, so a power calculation would not inform the design. Precision and reliability are what matter, and we report both throughout.

###### Aim 1. A steadier estimate

The model treats each hospital as one of a group. A hospital with many cases is judged almost wholly on its own record; one with few is pulled toward the average until its own data say otherwise. It uses all seven years but is not a fixed average: a hospital may improve or slip, and the report gives its latest level. The three outcomes inform one another if they prove related.

*For the statistical reader.* For patient *i*, hospital *h*, year *t* and outcome *k*: logit Pr(*y*_(ihtk) = 1) = α_(kt) + **x**_(i)′**β**_(k) + γ_(k)*z*_(h) + *u*_(hk) + *v*_(hkt). The *u*_(hk) are trivariate normal across outcomes with free correlations; *v*_(hkt) is a first-order autoregressive drift; *z*_(h) is hospital type, in one version and left out of the other. **x** holds the current risk factors plus walking ability and albumin; those suited to time to surgery, a process measure, are settled with our surgeon consultant before fitting. Standard deviations have half-normal priors and the correlation matrix an LKJ prior. We fit in Stan from R \[7\], check convergence and posterior predictive fit to hospital-year counts, and vary the priors. Reliability is recomputed from the fitted model, drift included. Each hospital is compared with the network for its own case mix, so two hospitals should not be compared directly \[8\], and we will not rank them \[9\].

**Which average should a small hospital be pulled toward?** Leave hospital type out, and CAHs are drawn to an average set mostly by large hospitals, which can make poor results at low volume look ordinary \[10\]. Put it in, and each CAH is drawn to the typical CAH \[11\]; but then CAHs are judged against one another, and a shortfall common to them all becomes the norm. Experts disagree \[12\]. We will report both versions, compare every hospital with the network in each, publish the CAH group’s difference from the network so that neither version can bury it, and discuss the tradeoff with the partner panel.

###### Could a small hospital with a real problem be hidden?

Yes, it could. Pulling an estimate toward the average steadies it and also softens bad news. But such a hospital is hidden today, and Table 3 shows how often each method would notice.

Table 3. Worked example from pilot figures: a CAH with 20 cases a year

| **If the hospital’s true death rate is…**                    | **same as network (6.3%)** | **1.5 times (9.5%)** | **twice (12.6%)** |
|--------------------------------------------------------------|----------------------------|----------------------|-------------------|
| Today’s method, one year, with no 30-case rule: called High  | 1%                         | 4%                   | 10%               |
| Today’s method on seven years combined: called High          | 2%                         | 25%                  | 71%               |
| New method, seven years: average estimate                    | 6.4%                       | 7.8%                 | 9.3%              |
| New method: at least a 90% chance of being above the network | 3%                         | 35%                  | 79%               |

Binomial calculation with 140 cases over seven years, patients of average risk, the pilot τ of 0.29 and no drift; with drift, detection would be lower. The Aim 2 simulation replaces these figures.

The estimate for the hospital at twice the rate is too mild (9.3% against 12.6%), but the warning still comes four times in five. A hospital at 1.5 times the rate would be missed more often than not. Most of the gain comes from combining years; the model adds steadier estimates, allowance for change, and a plain statement of doubt. Four safeguards:

- The report gives the **chance that the hospital’s rate is above the network’s** \[13, 14\] (for time to surgery, below it) in place of High and Low flags, so a softened estimate cannot stand alone.

- Every hospital sees its **own counts**, with how often chance alone would produce them, even when no estimate is shown.

- “Too few cases to tell” is never worded as “no problem.” We will propose to the panel that our liaison call any hospital whose chance passes the alert level while its estimate is withheld.

- The panel sets the alert level after seeing the missed problems and false alarms at each setting.

###### Keeping incomplete records from tilting the results

Gaps can bias results either way. If a blank for walking ability is read as “walks normally,” frail patients look healthy, too few deaths are expected, and CAHs look worse than they are. If a blank is read as a sign of frailty, CAHs look better than they are. Dropping the fields, as we do now, ignores frailty altogether. We will use multiple imputation \[15\]: each gap is filled 50 times with values plausible for that patient, and the spread among them carries into the final uncertainty. The imputation model includes the outcomes, all risk factors, year and hospital, so a CAH’s gaps are not filled as if its patients were at a referral center. We then refit (a) without the two fields and (b) assuming patients with gaps were frailer, then fitter, than their records suggest, and (c) bound the 48-hour rate by counting missing times as all met, then all missed. If a hospital’s message depends on these choices, its report will carry a caution.

Cases belong to the hospital that operated, as now; a further run assigns transferred patients to their first hospital.

###### Aim 2. Does it beat what we do now?

*Prediction.* We fit to 2019–2023 and predict each hospital’s 2024 and 2025 counts, with those outcomes withheld from the imputation as well. The comparators are the latest one-year O/E under the current rule, O/E from all five years combined, and the risk model with no hospital effect. We score each forecast with the log score \[16\] and check that 90% prediction intervals hold about 90% of counts. *Success* is a better score than the current method at CAHs for surgery within 48 hours, and one no worse for the two rarer outcomes. With 65 CAH deaths in the test years, real data alone will not settle mortality.

*Simulation* \[17\]. We generate 500 registries per scenario with our real case volumes and known truth: no hospital differs; the pilot spread; a few CAHs at 1.5 and 2 times the network rate; CAHs worse as a group; a sudden recent rise; and gaps concentrated in frailer patients. We count false alarms, missed problems, bias and interval coverage by hospital type (simulation error at most 2.2 percentage points). *Success* is fewer missed problems at CAHs than the current method, with no more than 5% false alarms at average hospitals. If O/E from combined years does as well as our model, we will recommend that simpler method.

###### Aim 3. A report people can use

We start from a proposed display rule, which the panel may change. Reliability of 0.70 or higher: show the hospital’s estimate. 0.40 to 0.69: show it with a caution. Below 0.40: show only the network figure and the hospital’s own counts. Two rounds of 10 interviews with CAH readers test drafts filled with an invented hospital’s data. *Success* is at least 8 of 10 readers in round 2 correctly stating the result, how sure it is, and what to do next.

Table 4. Main risks

| **Risk**                                            | **What we will do**                                            |
|-----------------------------------------------------|----------------------------------------------------------------|
| Allowing for drift puts CAH mortality below 0.40    | Say so; show counts; lead with time to surgery                 |
| Data too thin for drift or for links among outcomes | Simplify in a fixed order: no links, then no drift             |
| An uncertain number is read as a grade              | Reports go only to the hospital; panel writes wording for CEOs |
| A panel hospital withdraws or stops hip surgery     | Continue with the rest; invite one of the nine other CAHs      |

##### 5. Partners

Eight CAHs have agreed in writing to serve on the panel: three in Vermont, two in New Hampshire, two in Maine and one in New York. Michael Turner, RN, quality director at a Vermont CAH, will co-chair it with Dr. Morales. The panel meets five times: four by video, under 90 minutes and never on a Monday, as CAHs asked, and once in person. Each hospital is paid \$200 per meeting and \$50 per interview; payments total \$9,000, or 6.8% of direct costs.

- **The panel decides** the display rule, the alert level, the wording and layout, and the “next step” on each report.

- **The panel advises on** the choice between the two versions of the model and on which outcomes lead.

- **NCRN decides** the statistical methods, and answers for data protection.

CAHs have already shaped this plan. Leads from six told us in September that time to surgery is what they can change, and asked for two pages at most, no jargon and one thing to do next. Panel members see their own hospital’s results and invented examples, never another hospital’s.

##### 6. Team and timeline

**Malia Morales, PhD** (principal investigator, 10% of full time) directs the work and co-chairs the panel. **Amy Hernandez, MS** (25%) builds and tests the model. **Joe Flores** (10%, then 5%) prepares the data. **Olivia Mills, MPH** (15%, then 20%) runs the panel and interviews. **Clyde Smith, MD**, an orthopaedic surgeon and chair of the registry’s clinical committee, advises for 36 hours as a paid consultant.

Table 5. Timeline, July 1, 2027 to December 31, 2028

|                                             | **2027** |       |       |       |       |       | **2028** |       |       |       |       |       |       |       |       |       |       |       |
|---------------------------------------------|----------|-------|-------|-------|-------|-------|----------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **Task and lead**                           | **J**    | **A** | **S** | **O** | **N** | **D** | **J**    | **F** | **M** | **A** | **M** | **J** | **J** | **A** | **S** | **O** | **N** | **D** |
| Data file, imputation (Flores, Hernandez)   |          |       |       |       |       |       |          |       |       |       |       |       |       |       |       |       |       |       |
| Aim 1: model (Hernandez, Morales)           |          |       |       |       |       |       |          |       |       |       |       |       |       |       |       |       |       |       |
| Aim 2: tests (Hernandez, Morales)           |          |       |       |       |       |       |          |       |       |       |       |       |       |       |       |       |       |       |
| Aim 3: drafts, interviews (Mills, Smith)    |          |       |       |       |       |       |          |       |       |       | 10    |       |       | 10    |       |       |       |       |
| Final template, code, manuscript (all)      |          |       |       |       |       |       |          |       |       |       |       |       |       |       |       |       |       |       |
| Panel meetings 1–5 (Mills, Turner, Morales) |          |       | 1     |       |       |       | 2        |       |       |       |       | 3     |       |       | 4     |       | 5     |       |
| Progress letters to the Fund (Morales)      |          |       |       |       |       |       | ●        |       |       |       |       |       | ●     |       |       |       |       |       |

“10” marks each round of 10 interviews. Panel meetings: (1) what matters, display rule; (2) choice of average; (3) first draft, test results, alert level; (4) revised report, in person; (5) final approval. One team member attends the Fund’s meeting in Concord in fall 2028. The final report reaches the Fund by March 1, 2029.

##### 7. Use and continuation

**What a hospital will do differently.** For most CAHs this will be the first result of their own on deaths or the first honest account of why there is none, beside a time-to-surgery figure they can act on:

- A **quality lead** sees whether surgery within 48 hours is behind the network and how sure that is, and takes up the suggested next step, such as weekend operating room cover or the protocol for holding blood thinners, the two causes of delay CAHs raised most.

- A **surgical committee** with two deaths learns whether that is unusual for its size, and whether to review the charts or keep watching.

- A **board** weighing the future of hip surgery has seven years of evidence, with its limits stated, instead of a page that says NR.

We do not claim that 48 hours is a proven threshold for saving lives. It is a standard of care. Longer waits went with more deaths in a large observational study \[18\], but a trial of very early surgery found no difference in deaths \[19\]. In England, national audit and feedback went with earlier surgery and lower mortality \[20\].

**What the grant pays for that dues do not.** Dues pay for chart abstraction, audits and the annual report as it stands. They do not pay for methods work. The grant pays once for building and testing the model, the partner hospitals’ time, and the new report’s design.

**Afterward.** The new report replaces the NR page in the annual report of spring 2029, within months of the grant’s end. The registry team will run it each year on the latest locked data, paid from member dues, and hospitals will have nothing new to enter. Program code and a synthetic data set will be public by December 31, 2028, for any registry with small hospitals. Findings, by hospital type only, go into our public network summary and a journal article.

#### C. References

1\. Brauer CA, Coca-Perraillon M, Cutler DM, Rosen AB. Incidence and mortality of hip fractures in the United States. *JAMA*. 2009;302(14):1573–1579.

2\. Dimick JB, Welch HG, Birkmeyer JD. Surgical mortality as an indicator of hospital quality: the problem with small sample size. *JAMA*. 2004;292(7):847–851.

3\. Krell RW, Hozain A, Kao LS, Dimick JB. Reliability of risk-adjusted outcomes for profiling hospital surgical quality. *JAMA Surgery*. 2014;149(5):467–474.

4\. Normand S-LT, Glickman ME, Gatsonis CA. Statistical methods for profiling providers of medical care: issues and applications. *Journal of the American Statistical Association*. 1997;92(439):803–814.

5\. Dimick JB, Staiger DO, Birkmeyer JD. Ranking hospitals on surgical mortality: the importance of reliability adjustment. *Health Services Research*. 2010;45(6 Pt 1):1614–1629.

6\. Adams JL, Mehrotra A, Thomas JW, McGlynn EA. Physician cost profiling: reliability and risk of misclassification. *New England Journal of Medicine*. 2010;362(11):1014–1021.

7\. Carpenter B, Gelman A, Hoffman MD, et al. Stan: a probabilistic programming language. *Journal of Statistical Software*. 2017;76(1):1–32.

8\. Shahian DM, Normand S-LT. Comparison of “risk-adjusted” hospital outcomes. *Circulation*. 2008;117(15):1955–1963.

9\. Goldstein H, Spiegelhalter DJ. League tables and their limitations: statistical issues in comparisons of institutional performance. *Journal of the Royal Statistical Society: Series A*. 1996;159(3):385–443.

10\. Silber JH, Rosenbaum PR, Brachet TJ, et al. The Hospital Compare mortality model and the volume-outcome relationship. *Health Services Research*. 2010;45(5 Pt 1):1148–1167.

11\. George EI, Rockova V, Rosenbaum PR, Satopaa VA, Silber JH. Mortality rate estimation and standardization for public reporting: Medicare’s Hospital Compare. *Journal of the American Statistical Association*. 2017;112(519):933–947.

12\. Normand S-LT, Ash AS, Fienberg SE, Stukel TA, Utts J, Louis TA. League tables for hospital comparisons. *Annual Review of Statistics and Its Application*. 2016;3:21–50.

13\. Jones HE, Spiegelhalter DJ. The identification of “unusual” health-care providers from a hierarchical model. *The American Statistician*. 2011;65(3):154–163.

14\. Lin R, Louis TA, Paddock SM, Ridgeway G. Loss function based ranking in two-stage, hierarchical models. *Bayesian Analysis*. 2006;1(4):915–946.

15\. White IR, Royston P, Wood AM. Multiple imputation using chained equations: issues and guidance for practice. *Statistics in Medicine*. 2011;30(4):377–399.

16\. Gneiting T, Raftery AE. Strictly proper scoring rules, prediction, and estimation. *Journal of the American Statistical Association*. 2007;102(477):359–378.

17\. Morris TP, White IR, Crowther MJ. Using simulation studies to evaluate statistical methods. *Statistics in Medicine*. 2019;38(11):2074–2102.

18\. Pincus D, Ravi B, Wasserstein D, et al. Association between wait time and 30-day mortality in adults undergoing hip fracture surgery. *JAMA*. 2017;318(20):1994–2003.

19\. HIP ATTACK Investigators. Accelerated surgery versus standard care in hip fracture (HIP ATTACK): an international, randomised, controlled trial. *The Lancet*. 2020;395(10225):698–708.

20\. Neuburger J, Currie C, Wakeman R, et al. The impact of a national clinician-led audit initiative on care and mortality after hip fracture in England: an external evaluation using time trends in non-audit data. *Medical Care*. 2015;53(8):686–691.

#### D. Data management and sharing

##### Source

The project uses records already held in the Hip Fracture Registry of Northlake Clinical Registry Network (NCRN): 19,535 operations from 2019 through 2025, in a file locked on August 31, 2026. Nothing new is collected from patients. Deaths come from linkage to state death records, with chart and telephone follow-up. The project does not depend on later years of data.

##### Protection

Registry data stay on an encrypted server in NCRN’s Burlington data center. Access is by named user with two-factor sign-in, and is logged and reviewed each quarter. Analysts work with a limited data set in which names, addresses and record numbers are replaced by a study number; the Registry Data Manager holds the key. Models are fitted inside the same secure environment, so no patient record leaves it.

##### Permission to use the data

Hospitals contribute data under a Participant Agreement. It allows results to be published for the whole network or by hospital type. It does not allow NCRN to release one hospital’s results to anyone but that hospital, even under a code, or to post or pass on patient-level data, even with identifiers removed. This application follows those terms, and so will every product. Counts of 1 to 10 patients are suppressed in publications. Panel members, interviewees and our surgeon consultant, who all come from member hospitals, will see invented examples, grouped results and, at most, their own hospital’s figures.

##### Human subjects

The registry operates under protocol 2018-041, approved by NCRN’s contracted review board with a waiver of individual consent and of HIPAA authorization. We will request an amendment adding this analysis when awards are announced, so that it is decided before July 1, 2027; decisions normally take 30 days. Interviews with hospital staff about report design have been found exempt in the past. We will request a determination early in 2028, before the first interview in May.

##### What will be shared

| **Product**                                                                                                                                                           | **Where**                                          | **When**                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------|--------------------------------------------------------|
| Program code (R and Stan): imputation, model, prediction test, simulation and report template                                                                         | NCRN page of an open public repository, with a DOI | By December 31, 2028                                   |
| Synthetic data set and guide, so that others can run the code. Hospitals, case volumes and patients are all generated from the model; none corresponds to a real one. | Same page, separate DOI                            | By December 31, 2028                                   |
| Findings by hospital type and network-wide, including reliability tables                                                                                              | Journal manuscript; NCRN public network summary    | Submitted by December 31, 2028; summary in spring 2029 |
| Each hospital’s own two-page report                                                                                                                                   | To that hospital only, in confidence               | Spring 2029, then yearly                               |

We offer synthetic rather than de-identified data because the Participant Agreement does not permit the latter. Before release, we will check that the synthetic file reproduces no real patient or hospital. A second analyst reruns every reported analysis before release.

#### E. Budget justification

**Total request: \$149,175** for July 1, 2027 to December 31, 2028: \$133,193 in direct costs and \$15,982 in indirect costs. Period 1 is the 12 months from July 1, 2027; Period 2 is the 6 months from July 1, 2028. Amounts are in whole dollars and match Form B.

##### 1. Personnel: \$116,213

Salaries start from each person’s actual fiscal year 2027 base and add NCRN’s usual 3.0% raise each July 1. Period 1 therefore uses the base × 1.03, and Period 2 uses half of the base × 1.03². Effort is the share of full time during each period.

Table 6. Salary calculation

| **Name**            | **FY27 base** | **Period 1: annual rate × effort** | **Period 1** | **Period 2: half of annual rate × effort** | **Period 2** | **Total**     |
|---------------------|---------------|------------------------------------|--------------|--------------------------------------------|--------------|---------------|
| Malia Morales, PhD  | \$148,000     | \$152,440 × 10%                    | \$15,244     | ½ × \$157,013 × 10%                        | \$7,851      | \$23,095      |
| Amy Hernandez, MS   | \$96,500      | \$99,395 × 25%                     | \$24,849     | ½ × \$102,377 × 25%                        | \$12,797     | \$37,646      |
| Joe Flores          | \$82,000      | \$84,460 × 10%                     | \$8,446      | ½ × \$86,994 × 5%                          | \$2,175      | \$10,621      |
| Olivia Mills, MPH   | \$64,000      | \$65,920 × 15%                     | \$9,888      | ½ × \$67,898 × 20%                         | \$6,790      | \$16,678      |
| **Salaries**        |               |                                    | **\$58,427** |                                            | **\$29,613** | **\$88,040**  |
| Fringe at 32.0%     |               |                                    | \$18,697     |                                            | \$9,476      | \$28,173      |
| **Total personnel** |               |                                    | **\$77,124** |                                            | **\$39,089** | **\$116,213** |

- **Malia Morales, principal investigator** (1.8 person-months). Answers for the whole project. Directs the model design, sets the test plan, co-chairs the partner panel, and leads the manuscript and reports to the Fund.

- **Amy Hernandez, project biostatistician** (4.5 person-months). The largest share of the work. Sets up the imputation, programs and checks the model, runs the prediction test and simulation, builds the report template, and prepares the code and synthetic data for release.

- **Joe Flores, data manager** (1.5 person-months). Builds and documents the analysis file, traces transferred patients to their first hospital, and checks data questions at source. Effort falls from 10% to 5% in Period 2, once the file is complete.

- **Olivia Mills, partner coordinator** (3.0 person-months). Organizes the five panel meetings and 20 interviews, conducts the interviews, and carries what readers say into each draft. Effort rises from 15% to 20% in Period 2, when the second round of interviews and the final design take place.

**Fringe benefits** are charged at NCRN’s rate of 32.0% of salary for all staff in both periods.

##### 2. Other direct costs: \$16,980

**Consultants, \$5,400.** Clyde Smith, MD, is an orthopaedic surgeon at a member hospital and is not an NCRN employee. Dr. Smith advises on risk factors, on acceptable reasons for surgical delay, and on the clinical wording and next steps in the report. The cost is 24 hours in Period 1 (\$3,600) and 12 in Period 2 (\$1,800) at \$150 an hour, the Fund’s maximum.

**Payments to partner organizations, \$9,000.** All payments go to the hospital and not to the individual.

- Advisory panel, \$8,000: 8 hospitals × \$200 per meeting × 5 meetings. Three meetings fall in Period 1 (\$4,800) and two in Period 2 (\$3,200).

- Report-testing interviews, \$1,000: 20 interviews × \$50, with 10 in each period (\$500 and \$500).

This line is 6.8% of total direct costs, above the Fund’s 5% minimum (\$6,660). Panel payments alone are 6.0%.

**Travel and meetings, \$1,500,** all in Period 2.

- In-person panel meeting, White River Junction, September 2028, \$1,150: mileage for eight members at \$0.70 a mile, meeting room and lunch. The other four meetings are by video at no cost.

- The Fund’s grantee meeting, Concord, New Hampshire, fall 2028, \$350: one person, one night.

**Data and computing, \$1,080.** Added secure capacity on NCRN’s analysis server for fitting the model repeatedly in the imputation and simulation work: 18 months × \$60 (Period 1, \$720; Period 2, \$360; vendor quote Q-20817). Routine registry computing is not charged.

**Supplies and other, \$0.** None requested.

##### 3. Indirect costs: \$15,982

Charged at the Fund’s cap of 12% of total direct costs, rounded down to the whole dollar in each period: 12% of \$86,744 is \$10,409 in Period 1, and 12% of \$46,449 is \$5,573 in Period 2.

##### What the grant does not pay for

No funds are requested for equipment, tuition, journal subscriptions or lobbying, or for the registry’s routine work. Chart abstraction, audits, the yearly data lock and the annual report as it now stands stay on member dues. From spring 2029, dues also cover producing the new report. The request covers only the one-time work of building, testing and designing it with partner hospitals.

#### F. Applicant capability

##### Organization

Northlake Clinical Registry Network (NCRN) is an independent 501(c)(3) organization in Burlington, Vermont. Eleven hospitals founded it in 1998. It now runs clinical registries in hip fracture, joint replacement, colorectal surgery and stroke for hospitals in Vermont, New Hampshire, Maine and northern New York. Its 128 employees include nurse abstractors, data managers, a six-person biostatistics group and a hospital liaison team. Member dues provide most of its income; grants and contracts make up about a fifth.

This project fits that role. NCRN already holds the data, has the hospitals’ agreement to use them, and sends each hospital a confidential report every spring. A better report therefore has a ready route to every member critical access hospital (CAH).

##### Facilities

The biostatistics group uses R, Stan and SAS on a dedicated 64-core analysis server inside NCRN’s secure environment, described in Part D. Code is under version control. A second analyst reruns every reported analysis before release.

##### Relevant record

- **Hip Fracture Registry, since 2019.** 19,535 operations at 38 hospitals through 2025, with 30-day survival known for 99.0%. NCRN re-abstracts 5% of each hospital’s cases every year; agreement on key items was 96.4% in the 2025 audit.

- **Joint replacement risk model, 2021.** Dr. Morales led its redesign.

- **Study of stroke transfer, 2022–2024.** State-funded, led by Dr. Morales, and completed on time and on budget. Like this project, it had to deal with patients who move between hospitals.

- **Stroke report redesign, 2023.** Olivia Mills ran it with nine hospitals, the same kind of partnership proposed here.

##### People

- **Malia Morales, PhD,** Director of Biostatistics, has 14 years’ experience in provider profiling and registry methods, nine of them at NCRN.

- **Amy Hernandez, MS,** Biostatistician II, has spent six years at NCRN. Work includes maintaining the hip fracture risk model and the annual report program, and fitting the pilot models in Part B. Experienced in mixed models and Stan.

- **Joe Flores,** Registry Data Manager, has managed the hip fracture data since the registry opened. The role includes the annual lock, the audit sample and the death-record linkage.

- **Olivia Mills, MPH,** Hospital Liaison, works with the quality staff of every member CAH. Recorded the September 2026 call with CAH quality leads that shaped this plan.

- **Clyde Smith, MD,** orthopaedic surgeon at a member hospital, has chaired the registry’s clinical committee since 2020.

The people who will build the new report are those who produce the present one, so the knowledge stays in-house when the grant ends.

## MTF\_Form\_B\_budget\_27-R-041.xlsx

[Open the file](output/MTF_Form_B_budget_27-R-041.xlsx) · Excel workbook, 9 KB

**Sheet: Form B**

| MERROW-TILDEN FUND FOR RURAL HEALTH |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Form B - Project Budget     Program MTF-27-R, Registry and Secondary Data Grants |   |   |   |   |   |   |
| Applicant organization | Northlake Clinical Registry Network, Burlington, VT |   |   |   |   |   |
| Project title | Fair Measures for Small Hospitals: Reliable Hip Fracture Feedback for Critical Access Hospitals |   |   |   |   |   |
| Principal investigator | Malia Morales, PhD |   |   |   |   |   |
| Project start / end | July 1, 2027 / December 31, 2028 |   |   |   |   |   |
| 1. Personnel (name) | Role on project | Effort % Period 1 | Effort % Period 2 | Period 1 (\$) | Period 2 (\$) | Total (\$) |
| Malia Morales, PhD | Principal investigator | 0.1 | 0.1 | 15244 | 7851 | 23095 |
| Amy Hernandez, MS | Project biostatistician | 0.25 | 0.25 | 24849 | 12797 | 37646 |
| Joe Flores | Data manager | 0.1 | 0.05 | 8446 | 2175 | 10621 |
| Olivia Mills, MPH | Partner coordinator | 0.15 | 0.2 | 9888 | 6790 | 16678 |
|   |   |   |   |   |   | 0 |
|   |   |   |   |   |   | 0 |
| Salaries subtotal |   |   |   | 58427 | 29613 | 88040 |
| Fringe benefits (state rate) | 32.0% of salary, all staff |   |   | 18697 | 9476 | 28173 |
| A. Total personnel |   |   |   | 77124 | 39089 | 116213 |
| 2. Other direct costs | Basis of estimate |   |   | Period 1 (\$) | Period 2 (\$) | Total (\$) |
| Consultants | C. Smith, MD: 36 hours at \$150 (24; 12) |   |   | 3600 | 1800 | 5400 |
| Payments to partner organizations | 8 hospitals x 5 meetings x \$200; 20 interviews x \$50 |   |   | 5300 | 3700 | 9000 |
| Travel and meetings | Panel meeting in person \$1,150; Fund meeting \$350 |   |   | 0 | 1500 | 1500 |
| Data and computing | Secure computing: 18 months at \$60 (12; 6) |   |   | 720 | 360 | 1080 |
| Supplies | None requested |   |   | 0 | 0 | 0 |
| Other (specify) | None requested |   |   | 0 | 0 | 0 |
| B. Total other direct costs |   |   |   | 9620 | 7360 | 16980 |
| C. Total direct costs (A + B) |   |   |   | 86744 | 46449 | 133193 |
| D. Indirect costs (max 12% of C) | 12% of C, rounded down |   |   | 10409 | 5573 | 15982 |
| E. TOTAL REQUEST (C + D) |   |   |   | 97153 | 52022 | 149175 |
| Whole dollars. Complete shaded cells only. Total request may not exceed \$150,000. |   |   |   |   |   |   |
| List partner payments on their own line; see Guidelines section 5. |   |   |   |   |   |   |
| Submit as .xlsx. The budget justification goes in the application document, not here. |   |   |   |   |   |   |
