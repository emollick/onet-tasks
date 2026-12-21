# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SRCJ-26-041\_response\_to\_reviewers.docx

[Open the file](output/SRCJ-26-041_response_to_reviewers.docx) · Word document, 44 KB

**Response to Reviewers**

Manuscript SRCJ-26-041

Revised title: College Courses and Misconduct in Prison: A Waitlist Comparison

We thank the editor and both reviewers. Their comments changed the analysis, the results, and what we claim. The revised primary comparison includes all 142 men who were given a seat and all 126 who were waitlisted. It uses a negative binomial model with time at risk and prior infractions. The difference is smaller than the one we first reported, it is clear only for minor infractions, and it did not appear in one of the three terms. We have removed the claim that college courses reduce misconduct from the title, abstract, discussion, and conclusion.

The table shows how the main figures changed. Comments are quoted in italics, with our response beneath each.

|                                           | Submitted version                                | Revised version                                                        |
|-------------------------------------------|--------------------------------------------------|------------------------------------------------------------------------|
| Seated group in main comparison           | 113 completers                                   | 142 men given a seat                                                   |
| Cases in main model                       | 231                                              | 268                                                                    |
| Model                                     | OLS on raw counts                                | Negative binomial with time at risk                                    |
| Prior infractions in model                | No                                               | Yes                                                                    |
| Main result                               | 47% fewer infractions (raw means, 0.95 vs. 1.79) | 29% lower adjusted rate, IRR = 0.71, 95% CI \[0.56, 0.91\], *p* = .006 |
| Adjusted infractions per 100 men per year | Not reported                                     | 141 seated, 198 waitlisted                                             |
| Serious infractions                       | Not reported                                     | IRR = 0.86, 95% CI \[0.58, 1.27\], *p* = .438                          |
| Minor infractions                         | Not reported                                     | IRR = 0.65, 95% CI \[0.49, 0.87\], *p* = .003                          |
| Completers vs. waitlist                   | Main result                                      | Secondary, IRR = 0.57, 95% CI \[0.44, 0.76\], *p* \< .001              |

#### Editor

##### Editor, Point 1

> *First, the analysis should include everyone who was given a seat (Reviewer 2, Comment 1).*

**Response.** Done. The primary comparison now includes all 142 men given a seat and all 126 waitlisted men, each counted in the group to which he was first assigned. Please see our response to Reviewer 2, Comment 1.

**Where:** Method, Sample; Results, Primary Comparison; Tables 2 to 4.

##### Editor, Point 2

> *Second, the outcome is a count observed over unequal lengths of time, and it needs a model suited to that (Reviewer 1, Comments 1 and 2).*

**Response.** Done. We replaced the OLS model with a negative binomial model that includes the log of observed time as an offset. Please see our responses to Reviewer 1, Comments 1 and 2.

**Where:** Method, Time at Risk and Analysis; Tables 2 and 3.

##### Editor, Point 3

> *Third, the title, abstract, discussion, and policy recommendations need to say what the design can support and no more. If the results change, that will not count against you.*

**Response.** Done. The title no longer states a cause. The abstract ends by saying that the design cannot show that the courses caused the difference. We rewrote the discussion and conclusion and withdrew the recommendations that states expand programs on the strength of this study and that facilities consider course completion in custody and housing decisions. The results did change, and we report the smaller figures throughout.

**Where:** Title; Abstract; Discussion (all sections); Conclusion.

##### Editor, Language and Guidelines

> *Please note the section on language, which has changed since you submitted.*

**Response.** The manuscript now uses person-first language. The older terms appear only in the titles of cited works. We also checked the revision against the rest of the August 2026 guidelines: The abstract and main text are within the limits, there are four tables and no figures, and we added a data availability statement.

**Where:** Throughout; Data Availability Statement, before the references.

#### Reviewer 1

##### Reviewer 1, Comment 1: Follow-Up Time

> *The authors mention that some men were transferred or released before the 12 months were over, and then compare raw counts as if everyone had been watched for a year. A man who leaves after two months has had little time to be written up. How long was each group observed? Please report rates and build time at risk into the model.*

**Response.** The reviewer is right, and the groups differed. Seated men were observed for an average of 336 days and waitlisted men for 299. The full 365 days were observed for 85.9% of seated men and 59.5% of waitlisted men. Transfer was the main reason, at 32.5% of waitlisted men and 9.9% of seated men. The agency places an education hold on seated students that makes routine transfer less likely, and we now say so.

We report rates per 100 men per year of observed time (133 seated, 218 waitlisted, unadjusted), and time at risk is in every model. Because waitlisted men were observed for less time, counting time properly makes the unadjusted gap wider, not narrower. The result was similar when we used only the 197 men observed for the full year, IRR = 0.71, 95% CI \[0.53, 0.93\], *p* = .013.

**Where:** Method, Time at Risk and Analysis; Results, Follow-Up and Unadjusted Rates; Tables 2 and 4; Limitations.

##### Reviewer 1, Comment 2: Model

> *Infractions are counts, with many zeros and a few men who have a lot. OLS is the wrong tool. I would expect a Poisson or negative binomial model, with the choice justified, and incidence rate ratios with 95% confidence intervals.*

**Response.** We agree and have dropped the OLS model. We chose the negative binomial because the counts were overdispersed. The Pearson dispersion statistic from the Poisson model was 1.44, and the likelihood ratio test favored the negative binomial (*p* \< .001). The negative binomial predicted 97 men with no infractions, against 96 observed, so we saw no need for a separate zero-inflated model. The Poisson predicted 86. The primary result is IRR = 0.71, 95% CI \[0.56, 0.91\], *p* = .006. A Poisson model with robust standard errors gave nearly the same answer, IRR = 0.72, 95% CI \[0.56, 0.92\], *p* = .009.

**Where:** Method, Analysis; Results, Primary Comparison; Tables 3 and 4.

##### Reviewer 1, Comment 3: Comparability of the Groups

> *Table 1 pools everyone, so I cannot tell whether the seated and waitlisted men were alike at the start. Please show the two groups side by side with a standardized difference for each characteristic. The authors say they have infractions for the 12 months before the term. This is probably the best single predictor of the outcome, and it is not in the table or the model. It should be in both.*

**Response.** Table 1 now shows the two groups side by side with a standardized difference for each characteristic, and prior infractions are in both the table and the model. The groups were not fully alike. Seated men had fewer prior infractions (*M* = 0.69 vs. 0.94, standardized difference = −0.24) and were about a year older (standardized difference = 0.24). The text says that these differences favor the seated group.

The reviewer was also right about prediction. Prior infractions were the strongest predictor in the model, IRR = 1.47 for each additional infraction, 95% CI \[1.33, 1.61\], *p* \< .001. Leaving them out would have made the difference between the groups look larger (IRR = 0.64 instead of 0.71).

**Where:** Results, Comparability of the Groups and Primary Comparison; Tables 1 and 3.

##### Reviewer 1, Comment 4: How Seats Were Assigned

> *The design rests on this, and the paper says almost nothing about it. Who decided? On what basis? Did anyone on the waitlist get a seat later in the follow-up year? If so, how were they handled, and does it matter to the result?*

**Response.** We added a section on this. Seats were filled at each facility each term in the order in which eligible applications were date-stamped, until the class was full. There was no lottery and no interview. The facility programs office could pass over an applicant for a separation order or a conflicting work assignment. Those cases were not logged, though program staff recall only a handful. The date stamps were not kept, so we cannot adjust for application order. We now list this first among the limitations.

Thirteen of the 73 men waitlisted in fall 2023 or spring 2024 were given a seat the following term, during their follow-up year. No one waitlisted in fall 2024 was. We kept the 13 in the waitlist group, where they were first assigned. It does matter to the size of the result. Without them the difference is larger, IRR = 0.65, 95% CI \[0.51, 0.83\], *p* \< .001. We report that figure but do not prefer it. A man had to remain at the facility to be given a later seat, and all 13 were observed for the full year with a low rate of infractions (85 per 100 men per year). Dropping them from one group only would repeat, on the other side, the problem Reviewer 2 identified.

**Where:** Method, Eligibility and Seat Assignment; Results, Checks on the Primary Result; Table 4; Limitations.

##### Reviewer 1, Comment 5: Causal Language

> *“Reduce,” “effect,” “prevent,” and “makes prisons safer” are all too strong for an observational comparison. The estimate of 80 infractions prevented per 100 students should come out or be redone from the new model with suitable caution.*

**Response.** We removed these claims. The estimate of 80 infractions prevented is gone. In its place we give the adjusted rates in each group and the difference between them (57 per 100 men per year, 95% CI \[16, 99\]), described as a difference and not as infractions prevented. The discussion tells administrators not to expect a set number of infractions to be avoided. We also removed the suggestion that a full degree program would do more and the description of courses as low cost, since we have no data on either.

**Where:** Title; Abstract; Results, Primary Comparison; Discussion, Implications for Practice; Conclusion.

#### Reviewer 2

##### Reviewer 2, Comment 1: Dropping the 29 Men Who Did Not Finish

> *This is my main concern. Men are removed from class because they get into trouble. Taking them out of the college group, with no similar step on the waitlist side, tilts the comparison toward the program. The main analysis should compare everyone given a seat with everyone waitlisted. I have no objection to seeing completers as a secondary analysis, as long as readers are told how to read it. Please also tell us why the 29 left and what their infraction records look like.*

**Response.** We agree, and the main analysis now compares everyone given a seat with everyone waitlisted (*N* = 268). The difference is smaller as a result. The primary estimate is IRR = 0.71, 95% CI \[0.56, 0.91\], *p* = .006. The same model run on completers only gives IRR = 0.57, 95% CI \[0.44, 0.76\], *p* \< .001.

Of the 29, 12 withdrew by choice, 9 were removed (usually after a disciplinary charge), 6 were transferred during the term, and 2 were released during the term. They had 67 infractions, or 296 per 100 men per year, compared with 99 among completers and 218 on the waitlist. The rate was 368 among men who were removed and 250 among men who withdrew. The 29 were one fifth of the seated men and had half of the group’s serious infractions (32 of 64).

Completers are now a secondary analysis, and the text tells readers not to read it as the result of finishing a course. The reviewer’s concern proved most important for serious infractions. Among completers only, the ratio was 0.52, 95% CI \[0.33, 0.83\]. With everyone given a seat included, it was 0.86, 95% CI \[0.58, 1.27\].

**Where:** Method, Sample; Results, Follow-Up and Unadjusted Rates, Primary Comparison, and Completers; Tables 2 and 4.

##### Reviewer 2, Comment 2: Type of Infraction

> *An infraction can be a weapon or an untucked shirt. The authors have the class of each offense. Is the difference found for serious misconduct, for minor misconduct, or for both? The answer matters for any claim about safety.*

**Response.** It is clear for minor misconduct only. Following the agency’s own categories, we grouped Classes A and B as serious and Class C as minor. For minor infractions, IRR = 0.65, 95% CI \[0.49, 0.87\], *p* = .003. For serious infractions, IRR = 0.86, 95% CI \[0.58, 1.27\], *p* = .438. That interval includes both a much lower rate and a higher one, so we cannot say whether seated men had fewer serious infractions. We also tell readers that the two ratios did not clearly differ from each other (*p* = .199). Class A infractions (27 in all) were too few to model alone. We have withdrawn the claim about safety.

**Where:** Method, Infractions; Results, Serious and Minor Infractions; Table 4; Discussion, What the Pattern May Mean and Implications for Practice.

##### Reviewer 2, Comment 3: Facilities and Terms

> *The men are clustered in three prisons and three terms, and the model ignores this. Wooldredge et al. (2001) make the case for multilevel models in misconduct research. Please consider one, or explain what you did instead and why.*

**Response.** We considered a multilevel model and decided against it as the primary model. With only three facilities, the variance between facilities cannot be estimated with any confidence, and the examples in Wooldredge et al. (2001) have many more facilities than ours. We used indicators for facility and term instead, which remove average differences between facilities and between terms from the comparison.

We then checked this choice. Indicators for all nine facility-term groups gave IRR = 0.71, 95% CI \[0.56, 0.91\]. A random intercept for the nine groups gave IRR = 0.69, 95% CI \[0.54, 0.88\]. Standard errors clustered on the nine groups gave a wider interval that includes 1.00, 95% CI \[0.49, 1.04\], *p* = .072. Nine groups are too few for that last method to be reliable, but we report it and treat the primary result as tentative.

The comment also led us to test whether the difference varied by term, and it did (*p* = .005). In fall 2023, seated men did not have a lower rate, IRR = 1.43, 95% CI \[0.87, 2.36\]. The IRRs were 0.61 in spring 2024 and 0.51 in fall 2024. We cannot explain this pattern, and we report it in the abstract, results, discussion, and conclusion. The difference did not clearly vary by facility (*p* = .736).

**Where:** Method, Analysis; Results, Terms and Facilities, and Checks on the Primary Result; Tables 3 and 4.

##### Reviewer 2, Comment 4: Sample Size

> *The text says 239 and Table 2 says 231. What happened to the other eight?*

**Response.** They had no reading score on file, so they dropped out of the regression. Five were waitlisted and three were completers. We should have said so. With the 29 men restored, 10 men have no reading score (five seated, five waitlisted). We now keep all 268 in the model by multiple imputation. Using only the 258 men with recorded scores gives nearly the same result, IRR = 0.71, 95% CI \[0.56, 0.92\], *p* = .009. Every table states its number of cases.

**Where:** Method, Baseline Characteristics and Analysis; notes to Tables 1 and 3; Table 4.

##### Reviewer 2, Comment 5: Literature and Theory

> *The background leans on recidivism studies and then moves straight to Hirschi. There is research on education and misconduct inside prison, and some of it is not encouraging. French and Gendreau (2006), Lahm (2009), and Pompoco et al. (2017) belong here, and Steiner et al. (2014) would bring the discussion of predictors up to date. A little more on why a course might change behavior, and whether that would apply equally to all kinds of misconduct, would help the authors interpret what they find.*

**Response.** We reorganized the background under three headings and added all four studies. A new section reviews research on education and misconduct inside prison, including the finding of French and Gendreau (2006) that the average effect of educational and vocational programs was close to zero. Steiner et al. (2014) now joins Gendreau et al. (1997) in the section on predictors.

We also expanded the theory. The paper sets out three reasons a course might be related to conduct: a stake worth protecting, the use of time, and the classroom as a place for change (Szifris et al., 2018; Giordano et al., 2002). For each, it says whether serious as well as minor misconduct should be affected. It adds two explanations that involve no change in students, namely who applies early and how officers use discretion. The discussion returns to these ideas.

**Where:** Background (all sections); Discussion, opening section and What the Pattern May Mean; References.

##### Reviewer 2, Comment 6: Size of the Difference

> *Once the model is revised, please give readers the result in plain terms, such as expected infractions per 100 men per year in each group.*

**Response.** Done. The model gives an expected 141 infractions per 100 men per year for men given a seat and 198 for waitlisted men, a difference of 57, 95% CI \[16, 99\]. Table 4 gives the same figures for each outcome and analysis: 90 and 138 for minor infractions, and 51 and 60 for serious infractions.

**Where:** Abstract; Results, Primary Comparison; Table 4.

##### Reviewer 2, Comment 7: Release Outcomes

> *Do the authors have any data on what happened after release? If so, a sentence or two would add interest. If not, please say so in the limitations.*

**Response.** We do not. Our agreement with the agency covers infraction records up to the end of the follow-up year, and we have no records of rearrest, return to prison, or employment. The limitations now say so.

**Where:** Discussion, Limitations (last paragraph).

#### Other Changes

In revising, we made four changes that no one asked for.

1.  We removed a sentence saying that students received no special privileges. The education hold makes that statement inaccurate, and the hold is now described in Method and Limitations.

2.  We restated the hypothesis to refer to men given a seat, to match the primary comparison. The limitations say that the present model and the split by type of infraction were settled on after an earlier analysis of the same data.

3.  We made two summaries of earlier work more exact. The text now notes that Bozick et al. (2018) found no clear difference in employment, and it says specifically what Duwe and Clark (2014) found on hours and earnings.

4.  We added a recommendation that programs with more applicants than seats keep application times, log applicants who are passed over, obtain infraction dates, and assign seats by lottery where a facility agrees.

## SRCJ-26-041\_revised\_manuscript.docx

[Open the file](output/SRCJ-26-041_revised_manuscript.docx) · Word document, 52 KB

**College Courses and Misconduct in Prison: A Waitlist Comparison**

Manuscript SRCJ-26-041 (blinded for review)

#### Abstract

Prison college programs are usually judged by what happens after release. Less is known about conduct inside. We compared infractions among 142 men given a seat in a credit-bearing college course at three state prisons and 126 eligible applicants who were waitlisted. Seats were filled in application order, not by lottery. Negative binomial models accounted for unequal follow-up and adjusted for prior infractions and other characteristics. The adjusted rate was 141 infractions per 100 men per year for seated men and 198 for waitlisted men (incidence rate ratio = 0.71, 95% CI \[0.56, 0.91\]). The difference was clear for minor infractions, uncertain for serious ones, and did not appear in the first of three terms. Men who completed the course had lower rates still, but completion itself depends partly on conduct. The design cannot show that the courses caused the difference.

*Keywords:* correctional education, college in prison, institutional misconduct, waitlist comparison, negative binomial regression

**College Courses and Misconduct in Prison: A Waitlist Comparison**

College programs have returned to American prisons. Pell Grants, which had been closed to people in state and federal prisons since 1994, were reopened to students in approved programs in July 2023, and colleges that had run small privately funded programs for years are now joined by new ones. The administrators who must find classrooms, officers, and movement slots for these programs have a fair question: What does the institution get in return?

Most of the evidence that advocates offer in reply concerns release. The best-known review found that people who took part in correctional education had 43% lower odds of recidivating than people who did not (Davis et al., 2013). An updated meta-analysis also found lower recidivism among participants, though no clear difference in finding work after release (Bozick et al., 2018). In Minnesota, earning a postsecondary degree in prison was associated with lower recidivism and with more hours worked and higher earnings (Duwe & Clark, 2014). These results say little about how a program is related to daily life in the institution.

This study looks at daily life. We ask whether men who were given a seat in a college course had a lower rate of disciplinary infractions over the following year than men who applied for the same courses, were eligible, and were placed on a waitlist. Because both groups applied, the comparison addresses one common objection to studies of this kind, which is that people who sign up for college are more motivated than those who do not. It does not answer every objection. Seats went to the eligible men who applied first, not to men chosen at random, and the groups may differ in ways our records do not show. We therefore report an adjusted association and not an effect. We also ask whether the difference appears for serious misconduct, for minor misconduct, or for both.

#### Background

College instruction in American prisons grew after Pell Grants were created in 1972 and shrank quickly after 1994, when people in prison lost eligibility. The programs that survived were mostly small. They depended on private gifts and volunteer faculty. Few had the staff to study their own results, and those that did tended to study release outcomes, because those were the outcomes that funders asked about.

##### Predictors of Misconduct

Misconduct is costly. Infractions consume officer time, lead to lost sentence credits and restrictive housing, and can put both staff and incarcerated people at risk. The factors that predict it are well studied. In their meta-analysis, Gendreau et al. (1997) found that age, criminal history, antisocial attitudes and associates, and features of the institution itself were among the stronger predictors. A later systematic review reached a compatible conclusion: Age and prior record, including prior misconduct, are among the most consistent predictors, and characteristics of the prison matter as well (Steiner et al., 2014). A comparison of students with other people in prison must therefore take earlier misconduct into account and attend to which prison each person is in. On the second point, Wooldredge et al. (2001) argued for models that recognize that people are nested within facilities.

##### Education and Misconduct Inside Prison

Research on education and conduct inside prison is smaller than the recidivism literature and more mixed. French and Gendreau (2006) reviewed prison programs with misconduct as the outcome. Behavioral programs did best, and the average effect for educational and vocational programs was close to zero.

Later studies suggest that the type of program matters. Lahm (2009) compared education programs among men in state prisons in Kentucky, Ohio, and Tennessee and found that college was the type linked to fewer rule violations. In Ohio, Pompoco et al. (2017) studied GED, vocational, and college programs and looked separately at people who finished and people who started but did not finish. Benefits for misconduct and for returns to prison depended on the type of program and on completion, and they were clearest for GED and college programs. People who finish a program may have been changed by it, or they may be the people who were least likely to get into trouble in the first place. A study of finishers alone cannot tell these apart.

##### Why a Course Might Be Related to Conduct

There are at least three reasons to expect students to have fewer infractions, and they do not all predict the same pattern. The first is that a student has something to lose. A man who is removed from class after a charge gives up a seat he applied for and credits he has partly earned. Hirschi (1969) described this as commitment, the stake in conformity that makes rule breaking costly. If commitment is at work, it should restrain conduct that a person weighs in advance, and it should matter for any infraction that could cost him the seat. It may matter less for a fight that starts in the moment or for conduct driven by debts, threats, or disputes on the housing unit.

The second reason is the ordinary use of time. A class fills hours that would otherwise be idle and puts students in a supervised room. This should matter most for minor infractions, such as being in an unauthorized area, which depend on where a person is and what he is doing. It should also fade once the course ends.

The third reason is that the classroom itself may matter. Sykes (1958) counted the loss of autonomy among the deprivations of prison life. For a few hours each week, students are called on to speak, make choices about their work, and listen to people they disagree with. Szifris et al. (2018) describe prison education as a hook for change, a safe space, and a source of new social bonds, building on the idea of hooks for change in desistance research (Giordano et al., 2002). If a course works in this way, the difference should reach serious as well as minor misconduct and should last beyond the term, although one course may be too little to produce it.

There are also reasons to see a difference that has nothing to do with change in students. Men who apply early may be better organized or more settled than men who apply late. Officers have discretion over minor rule breaking in particular, and they may treat a man known as a student differently. Our data cannot separate these possibilities.

We expected that men given a seat would have a lower rate of infractions than waitlisted men. We left open whether the difference would be the same for serious and minor infractions.

#### Method

##### Program and Setting

The study took place in three men’s prisons in one southeastern state, referred to here as Facilities A, B, and C. A small nonprofit program offers credit-bearing courses in criminal justice and general education at all three through a partner college. Each term, the program runs one class of about 16 students per facility. Classes meet twice a week for 15 weeks and are taught in person by college faculty, using the same syllabi, readings, and grading standards that are used on the partner college’s main campus. Students who pass earn three semester credits.

##### Eligibility and Seat Assignment

To be eligible, an applicant needed a high school diploma or equivalency, no Class A (most serious) infraction in the 6 months before the term, and a projected release date at least 4 months after the first day of class. Seats were filled separately at each facility each term, in the order in which applications were date-stamped, until the class was full. Every eligible applicant after that point was placed on the waitlist. There was no lottery and no interview. The facility programs office could pass over an applicant because of a separation order or a work assignment that conflicted with class. These cases were not logged, although program staff recall only a handful. The date stamps were not kept after seats were assigned, so we cannot adjust for order of application.

Two features of the process continued after assignment. First, the corrections agency places an education hold on seated students, which makes a routine transfer less likely while they are enrolled. Waitlisted men have no hold. Second, some waitlisted men received a seat later. Of the 73 men waitlisted in fall 2023 or spring 2024, 13 were given a seat the following term, while we were still counting their infractions. No one waitlisted in fall 2024 was seated during follow-up, because there was no spring 2025 intake at these facilities.

##### Sample

The sample is every eligible applicant in three terms, fall 2023, spring 2024, and fall 2024: 142 men who were given a seat and 126 who were waitlisted, 268 in all. Each man appears once, under his first application. Of the 142 seated men, 113 completed the course and 29 did not. Among the 29, 12 withdrew by choice; 9 were removed by the facility or the program, usually after a disciplinary charge; 6 were transferred to another prison during the term; and 2 were released during the term.

The primary comparison includes all 268 men in the group to which they were first assigned. Seated men count as seated whether or not they finished, and waitlisted men count as waitlisted whether or not they were seated later. This approach keeps the comparison from depending on what happened after seats were assigned, including the misconduct that led to some removals. A secondary analysis compares the 113 men who completed the course with the 126 waitlisted men (*n* = 239).

##### Measures

###### Infractions

The outcome is the number of disciplinary infractions for which a man was found guilty during follow-up. Records came from the state corrections agency, which groups offenses into three classes. Class A is the most serious (e.g., weapon possession, assault likely to cause injury, drug possession). Class B is next (e.g., fighting, threats, disobeying an order). Class C is the least serious (e.g., being in an unauthorized area, profane language, extra property). We analyze the total and, following the agency’s own reports, divide it into serious (Classes A and B) and minor (Class C). Class A infractions were too few to model alone (27 across both groups).

###### Time at Risk

Follow-up opened on the first day of class and ran for 365 days. It closed early if a man was released or transferred to another prison, because the agency supplied infractions only for time housed at the study facility. Leaving the class did not close follow-up, so men who withdrew or were removed were followed like everyone else. Observed time ranged from 31 to 365 days.

###### Baseline Characteristics

We measured the number of guilty findings in the 12 months before the first day of class, age in years, race (1 = Black, 0 = all other), custody level (1 = medium, 0 = minimum), sentence length in months, and reading score in grade equivalents from the Test of Adult Basic Education. We also report months served on the current sentence. Reading scores were missing for 10 men (5 seated, 5 waitlisted). All other fields were complete.

##### Analysis

We first compared the groups on each baseline characteristic using standardized differences, which express the gap between groups in standard deviation units. We treat values above 0.10 in either direction as worth noting. We then calculated infraction rates per 100 men per year, dividing total infractions by total time observed.

Infractions are counts, with many zeros and a few high values, so ordinary least squares is a poor fit (Osgood, 2000). We used negative binomial regression with the log of observed time as an offset, which models the rate and gives each man weight in keeping with how long he was observed. A Poisson model assumes that the variance equals the mean once the predictors are taken into account, and these data were more dispersed than that. The Pearson dispersion statistic from the Poisson model was 1.44, and a likelihood ratio test favored the negative binomial (χ² of at least 14.9 in every imputed data set, *p* \< .001). The negative binomial model also reproduced the number of men with no infractions (97 predicted, 96 observed), while the Poisson model predicted 86.

The primary model includes group and all of the baseline characteristics listed above except months served, together with indicators for facility and term. Results are incidence rate ratios (IRRs). An IRR of 1.00 means equal rates, and an IRR below 1.00 means a lower rate among seated men. To express the result in plain terms, we used the model to estimate the rate we would expect if every man in the analysis had the same characteristics but was seated or waitlisted, and we report these as adjusted infractions per 100 men per year. To keep all 268 men in the model, we imputed missing reading scores 50 times from the other study variables, including the outcome, and combined the estimates by standard multiple-imputation rules.

Men in the sample were grouped in three prisons and three terms. Wooldredge et al. (2001) recommend multilevel models for such data, but their examples have many more facilities than ours. With three facilities, the variance between facilities cannot be estimated with any confidence. We used indicators instead, which remove all average differences between facilities and between terms from the comparison. We checked this choice in three ways: with a separate indicator for each of the nine facility-term groups in which seats were assigned; with a random intercept for those nine groups; and with standard errors that allow outcomes to be correlated within the nine groups, using a *t* distribution with 8 degrees of freedom.

Other checks used only men with recorded reading scores, left out the 13 men who were seated later, limited the sample to men observed for the full 365 days, used a Poisson model with robust standard errors, added months served, and left out the man with the most infractions. We also tested whether the difference varied by term and by facility. The study was approved by the partner college’s institutional review board and by the state corrections agency.

#### Results

##### Comparability of the Groups

Table 1 shows the two groups side by side. They were close on sentence length, time served, and facility, but not on everything. Seated men were older by about a year (standardized difference = 0.24) and had fewer infractions in the year before the term, an average of 0.69 compared with 0.94 (standardized difference = −0.24). Seated men were also less likely to be Black and had somewhat higher reading scores, and more of them came from fall 2023, when the waitlist was shortest. The differences in age and prior infractions favor the seated group, so part of any raw gap between the groups was present before the first class.

##### Follow-Up and Unadjusted Rates

The groups were not observed for the same length of time (Table 2). Seated men were observed for an average of 336 days and waitlisted men for 299. Most seated men (85.9%) but only 59.5% of waitlisted men were observed for the full 365 days. The main reason was transfer, which ended follow-up for 41 waitlisted men (32.5%) and 14 seated men (9.9%), as the education hold would lead us to expect. Release ended follow-up for 10 waitlisted men and 6 seated men.

Seated men had 174 infractions, or 133 per 100 men per year. Waitlisted men had 225, or 218 per 100 men per year. Most were minor (110 of 174 among seated men and 157 of 225 among waitlisted men).

The 29 men who did not complete the course had 67 infractions, or 296 per 100 men per year. This is three times the rate among completers (99) and higher than the rate on the waitlist. The men who were removed had the highest rate of all, and all nine had at least one infraction. These counts include any infraction that led to removal. The men who withdrew by choice also had a high rate, and they had entered the term with more prior infractions than any other group (*M* = 1.67). Together, the 29 were one fifth of the seated men but had half of the group’s serious infractions (32 of 64).

##### Primary Comparison

Table 3 shows the primary model. With prior infractions, the other characteristics, facility, and term held constant, the infraction rate among men given a seat was 29% lower than the rate among waitlisted men, IRR = 0.71, 95% CI \[0.56, 0.91\], *p* = .006. In plain terms, the model gives an expected 141 infractions per 100 men per year for seated men and 198 for waitlisted men, a difference of 57, 95% CI \[16, 99\]. The interval is wide, and the data fit anything from a slight difference to a large one.

Prior infractions were by far the strongest predictor. Each additional infraction in the year before the term was associated with a 47% higher rate during follow-up, IRR = 1.47, 95% CI \[1.33, 1.61\], *p* \< .001. No other characteristic was clearly related to the rate. Leaving prior infractions out of the model would have made the difference between the groups look larger (IRR = 0.64).

##### Serious and Minor Infractions

The difference was clear only for minor infractions (Table 4). The adjusted rate of minor infractions was 90 per 100 men per year among seated men and 138 among waitlisted men, IRR = 0.65, 95% CI \[0.49, 0.87\], *p* = .003. For serious infractions, the adjusted rates were 51 and 60, IRR = 0.86, 95% CI \[0.58, 1.27\], *p* = .438. That interval runs from a rate 42% lower to a rate 27% higher, so we cannot say whether seated men had fewer serious infractions. Nor can we say that the pattern truly differs by type. When the two ratios were compared directly, the difference between them was within the range of chance (ratio of IRRs = 1.31, 95% CI \[0.87, 2.00\], *p* = .199).

##### Completers

The 113 men who completed the course had a lower adjusted rate than waitlisted men, IRR = 0.57, 95% CI \[0.44, 0.76\], *p* \< .001, and the difference appeared for both serious and minor infractions. These figures should not be read as the result of finishing a course. Completion happened after seats were assigned, and it depended partly on conduct, because removals usually followed a disciplinary charge. Taking those men out of the seated group, with no similar step on the waitlist side, lowers the seated group’s rate whether or not the course did anything. The serious infractions show this plainly. The difference is clear when only completers are counted (IRR = 0.52) and uncertain when everyone given a seat is counted (IRR = 0.86).

##### Terms and Facilities

The difference was not the same in every term, Wald χ²(2) = 10.5, *p* = .005. In fall 2023, seated men did not have a lower rate. Their unadjusted rate was 148 per 100 men per year, compared with 133 for waitlisted men, and the adjusted ratio was above 1.00 but imprecise, IRR = 1.43, 95% CI \[0.87, 2.36\], *p* = .162. In spring 2024 and fall 2024, seated men had lower rates, with IRRs of 0.61 and 0.51. Much of the change was on the waitlist side, where the unadjusted rate rose from 133 in the first term to 255 in the second and 232 in the third. We have no data that explain this pattern. The ratio did not differ clearly by facility, Wald χ²(2) = 0.6, *p* = .736.

##### Checks on the Primary Result

The main result was similar under most other specifications (Table 4). Using only men with recorded reading scores, only men observed for the full year, or a Poisson model with robust standard errors gave IRRs between 0.71 and 0.72. Results were also similar with indicators for the nine facility-term groups (IRR = 0.71), with a random intercept for those groups (IRR = 0.69, 95% CI \[0.54, 0.88\]), with months served added (IRR = 0.72), and without the man who had the most infractions (14; IRR = 0.73). Leaving out the 13 waitlisted men who were seated later made the difference larger, IRR = 0.65, 95% CI \[0.51, 0.83\], *p* \< .001. These 13 men had a low rate (85 per 100 men per year), and all were observed for the full year. We do not prefer this estimate, because a man had to remain at the facility to be given a later seat, and removing such men from one group only would tilt the comparison.

One check gave a weaker result. When outcomes were allowed to be correlated within the nine facility-term groups, the estimate was unchanged but the interval widened to include 1.00, 95% CI \[0.49, 1.04\], *p* = .072. Nine groups are too few for this method to be reliable, but the wider interval fits the variation across terms. We treat the result as tentative for that reason.

#### Discussion

Men who were given a seat in a college course had a lower rate of infractions over the following year than eligible men who applied for the same courses and were waitlisted. After adjustment, the difference was about 57 infractions per 100 men per year. It was clear for minor infractions and uncertain for serious ones. It appeared in two of the three terms we studied and not in the first.

These results fit with studies that have linked college, in particular, to fewer rule violations (Lahm, 2009; Pompoco et al., 2017). They do not contradict French and Gendreau’s (2006) finding of an average effect close to zero for educational and vocational programs, since that average covers many kinds of programs, and one of our three terms showed no sign of a lower rate. The results also agree with the long-standing finding that earlier misconduct is among the best predictors of later misconduct (Steiner et al., 2014). In our data it accounted for part of the raw gap between the groups.

##### What the Pattern May Mean

The concentration of the difference in minor infractions is worth attention, although our data cannot establish that minor and serious infractions follow different patterns. If it holds up, it fits best with the simplest explanations. Students spend part of the week in a supervised room, with less chance to be somewhere they should not be, and they have a seat to protect. It is weaker support for the idea that a single course changes how a man sees himself, which would be expected to reach serious misconduct too. It is also what we would see if officers gave known students the benefit of the doubt on small violations. Because our file has counts and not dates, we cannot tell whether the difference arose during the 15 weeks of class or in the months afterward.

Men who withdrew or were removed had the highest rates in the study. We cannot say whether leaving class contributed to later infractions or whether the same difficulties led to both. Either way, a program that reports outcomes only for its graduates is likely to look better than its full record supports.

##### Implications for Practice

The findings support modest conclusions. Administrators deciding whether to host a college program can take from this study that men given seats had a lower overall rate of infractions, with most of the difference in minor ones. They should not expect a set number of infractions to be avoided, and they should not expect a program to make a facility safer in the sense of fewer weapons, assaults, or fights, because our estimate for serious misconduct is too uncertain to support that. Nor do the results support using course completion in custody or housing decisions.

Programs can improve the evidence. Those with more applicants than seats should keep the date and time of each application, log every case in which an applicant is passed over and why, and obtain the date of each infraction. Where a facility agrees, assigning seats by lottery among eligible applicants would be fair to applicants and would go a long way toward answering the question our design leaves open.

##### Limitations

The most important limitation is that seats were not assigned at random. They went to the men who applied first. Application order is not in our records, so we could not adjust for it, and men who apply early may differ from men who apply late in ways that also affect conduct. We adjusted for the seated group’s fewer prior infractions, but there may be other differences that we could not see, and the few cases in which applicants were passed over were not recorded.

Follow-up was also unequal. Our models account for the amount of time observed, but they assume that men who left early would have gone on at a rate similar to that of comparable men who stayed. The education hold probably kept more seated men at the facility, and some transfers may themselves have been related to conduct. The result was similar among men observed for the full year, but that does not settle the matter. Thirteen waitlisted men were given a seat the following term, so the waitlist is not a pure comparison group. In addition, 13 men had served less than 12 months on their current sentence when the term began (4 seated, 9 waitlisted), so their count of prior infractions may cover a shorter time in custody.

Guilty findings reflect the decisions of officers and hearing staff as well as the behavior of the men. The sample was small, with few serious infractions, and it came from three men’s prisons in one state and from applicants who had already met eligibility rules on education and recent conduct. The results may not apply to women’s facilities or to other states. We settled on the present model and on the split by type of infraction after an earlier analysis of the same data, and we examined several outcomes and subgroups, so individual *p* values should be read with care.

Finally, we have no data on what happened after release. Our agreement with the agency covers infraction records up to the end of follow-up, and we have no records of rearrest, return to prison, or employment.

#### Conclusion

Over the year after a college course began, men who were given a seat had a lower rate of infractions than men who applied and were waitlisted. Most of the difference was in minor infractions. It was smaller when everyone given a seat was counted than when only completers were, and it was not present in every term. The study cannot show that the courses were the reason. As college in prison expands under restored Pell Grant eligibility, programs should keep the records, and where possible hold the lotteries, that would support a firmer answer.

#### Data Availability Statement

The individual records used in this study were supplied by a state corrections agency under a data use agreement and are not publicly available. Facilities are identified only by letter. Names and agency identification numbers were removed before the analysis file was built.

#### References

Bozick, R., Steele, J., Davis, L., & Turner, S. (2018). Does providing inmates with education improve postrelease outcomes? A meta-analysis of correctional education programs in the United States. *Journal of Experimental Criminology, 14*(3), 389–428.

Davis, L. M., Bozick, R., Steele, J. L., Saunders, J., & Miles, J. N. V. (2013). *Evaluating the effectiveness of correctional education: A meta-analysis of programs that provide education to incarcerated adults*. RAND Corporation.

Duwe, G., & Clark, V. (2014). The effects of prison-based educational programming on recidivism and employment. *The Prison Journal, 94*(4), 454–478.

French, S. A., & Gendreau, P. (2006). Reducing prison misconducts: What works! *Criminal Justice and Behavior, 33*(2), 185–218.

Gendreau, P., Goggin, C. E., & Law, M. A. (1997). Predicting prison misconducts. *Criminal Justice and Behavior, 24*(4), 414–431.

Giordano, P. C., Cernkovich, S. A., & Rudolph, J. L. (2002). Gender, crime, and desistance: Toward a theory of cognitive transformation. *American Journal of Sociology, 107*(4), 990–1064.

Hirschi, T. (1969). *Causes of delinquency*. University of California Press.

Lahm, K. F. (2009). Educational participation and inmate misconduct. *Journal of Offender Rehabilitation, 48*(1), 37–52.

Osgood, D. W. (2000). Poisson-based regression analysis of aggregate crime rates. *Journal of Quantitative Criminology, 16*(1), 21–43.

Pompoco, A., Wooldredge, J., Lugo, M., Sullivan, C., & Latessa, E. J. (2017). Reducing inmate misconduct and prison returns with facility education programs. *Criminology & Public Policy, 16*(2), 515–547.

Steiner, B., Butler, H. D., & Ellison, J. M. (2014). Causes and correlates of prison inmate misconduct: A systematic review of the evidence. *Journal of Criminal Justice, 42*(6), 462–470.

Sykes, G. M. (1958). *The society of captives: A study of a maximum security prison*. Princeton University Press.

Szifris, K., Fox, C., & Bradbury, A. (2018). A realist model of prison education, growth, and desistance: A new theory. *Journal of Prison Education and Reentry, 5*(1), 41–62.

Wooldredge, J., Griffin, T., & Pratt, T. (2001). Considering hierarchical models for research on inmate behavior: Predicting misconduct with multilevel data. *Justice Quarterly, 18*(1), 203–231.

**Table 1**

*Baseline Characteristics of Men Given a Seat and Men Waitlisted*

[TABLE]

*Note.* Values are *M* (*SD*) or *n* (%). The standardized difference is the seated value minus the waitlisted value, divided by the pooled standard deviation.

ᵃ *n* = 137 seated and 121 waitlisted; scores were missing for five men in each group.

**Table 2**

*Follow-Up and Unadjusted Infraction Rates, by Group and Course Outcome*

[TABLE]

*Note.* *N* = 268. Rates are infractions per 100 men per year of observed time. Serious = Classes A and B; minor = Class C. Transferred or released refers to men who left the facility during the term (six transferred, two released). Their rates rest on 597 days of observation in total and are unstable.

**Table 3**

*Negative Binomial Regression of Infractions on Seat Assignment*

[TABLE]

*Note.* *N* = 268. IRR = incidence rate ratio; CI = confidence interval. The model includes the log of observed time as an offset. Missing reading scores (*n* = 10) were multiply imputed (50 data sets). Dispersion parameter = 0.22 (*SE* = 0.08).

**Table 4**

*Adjusted Infraction Rates and Incidence Rate Ratios by Outcome, Sample, and Specification*

[TABLE]

*Note.* Rates are adjusted infractions per 100 men per year. All models include the variables in Table 3. In the secondary comparison, the seated rate is the rate for completers, and the results should not be read as the effect of completing a course (see text). Results by term come from one model with a separate seat coefficient for each term. Clustered *SE*s use nine groups and a *t* distribution with 8 degrees of freedom. IRR = incidence rate ratio; CI = confidence interval; *SE* = standard error.
