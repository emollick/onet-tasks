# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HWR-26-0147\_decision\_letter.eml

[Open the file](inputs/HWR-26-0147_decision_letter.eml) · email, 6 KB

```
From: Regina Oliver <editor@hospitalityworkforcereview.org>
To: Wei Marshall <wei.marshall@olmosbasin.edu>
Cc: Beverly Garza <beverly.garza@olmosbasin.edu>
Date: Thu, 10 Sep 2026 10:42:17 -0500
Subject: Decision on HWR-26-0147: minor revision

Manuscript HWR-26-0147
"Short Notice: How Advance Scheduling Reduces Turnover Among Hourly Hotel
Employees"

Dear Dr. Marshall,

Thank you for submitting this research note to Hospitality Workforce Review.
Two reviewers have now read it, and Jack Young, who handled it as associate
editor, has read it independently. All three see a useful paper on a question
our readers care about. I am pleased to invite a minor revision.

Please attend to every comment below. Three matters will decide the outcome.

First, the employees work in 24 hotels, and the analysis treats them as
independent (Reviewer 1, comment 1). Standard errors clustered by hotel will
be sufficient for our purposes. A multilevel model is welcome but not
required.

Second, Hypothesis 3 rests on a result close to the .05 level. Please report
whatever the corrected analysis shows. We do publish null findings, and a
hypothesis that is not supported would not count against the paper so long as
the text is brought into line with it throughout.

Third, the language needs to match the design (Reviewer 2, comment 6).

The revision is due by Friday, September 25, 2026. Please follow the
Guidelines for Revised Manuscripts, which are attached to this message. I do
not expect to send the paper back to Reviewer 2. Reviewer 1 has asked to see
the new tables.

Sincerely,
Regina Oliver
Editor, Hospitality Workforce Review

----------------------------------------------------------------------
REVIEWER 1
----------------------------------------------------------------------

This is a clear, readable study with a real strength in the six-month
employment records. My concerns are with the analysis, and all can be
addressed with the data in hand.

1. Employees are nested in hotels, and I would expect notice to be largely a
matter of hotel policy. The reported standard errors assume 439 independent
observations. Please report the intraclass correlation for turnover intention
(and for notice, if convenient), and re-estimate all models with standard
errors clustered by hotel. With only 24 clusters, please judge the linear
models against a t distribution with 23 degrees of freedom. The authors may
wish to cite Cameron, A. C., & Miller, D. L. (2015). A practitioner's guide to
cluster-robust inference. Journal of Human Resources, 50(2), 317-372.

2. Department is described in the sample but is missing from the models. Food
and beverage staff probably get shorter notice than housekeeping staff and
probably quit more often as well, which would inflate the notice coefficient.
Please add department indicators to every model and make these the reported
results. I would also like to be told, in the response, whether it is the
clustering or the departments that changes anything.

3. The interaction clears the .05 level only narrowly, and that is with
uncorrected standard errors. If it survives comments 1 and 2, please test the
simple slopes with the corrected standard errors. If it does not, please say
so plainly, reconsider whether Figure 1 is still needed, and revise the
abstract, the discussion, and the conclusion accordingly.

4. Table 3 gives log-odds and asterisks, which few readers can interpret.
Please report odds ratios with 95% confidence intervals and exact p values.
Please also give the result as predicted probabilities, for example the
average predicted probability of leaving at 3 days and at 14 days of notice
with the other variables left as observed. Exact p values would help in Table
2 too.

----------------------------------------------------------------------
REVIEWER 2
----------------------------------------------------------------------

I enjoyed this paper. Managers talk about this problem constantly, and it
deserves good evidence. I have the following suggestions.

1. Departure combines everyone who left for any reason. People who were fired,
or whose seasonal assignment ended, did not choose to leave, and the theory is
about choosing. Please say how many departures were of each kind, and re-
estimate the departure model with discharges and ended assignments dropped, so
that voluntary quits are compared with those who stayed.

2. The authors say how many questionnaires came back but not how many people
were invited. Please give the response rate and some evidence on whether the
final sample resembles the people who were invited.

3. Notice, support, and turnover intention all appear to come from the same
questionnaire at the same time. Common method bias is therefore a serious
concern for the main finding. Please address this.

4. "The scale was reliable" is not enough. Please report coefficient alpha for
both scales and give the wording of the items.

5. The literature review misses the study closest to this one: Choper, J.,
Schneider, D., & Harknett, K. (2022). Uncertain time: Precarious schedules and
job turnover in the US service sector. ILR Review, 75(5), 1099-1132. It
follows hourly retail and food service workers over time and finds that those
with more unstable and unpredictable schedules are more likely to leave their
jobs. The claim that little is known about what employees actually do needs to
be adjusted, and the contribution restated with this study in view.

6. The title says advance scheduling "reduces" turnover, and similar wording
runs through the abstract, results, discussion, and conclusion. Hotels were
not assigned to give more or less notice. Those that post early may also be
better managed in other ways. Please use language that fits an observational
study, and discuss this explanation among the limitations.

7. The practical implications could have been written without doing the study.
What should a general manager do differently on Monday morning? Please tie the
advice to the size of the effects and to the notice these hotels actually
give.

8. A single measurement of notice is thin. I recommend that the authors
collect a second wave of scheduling and turnover data, so that changes in
notice can be related to changes in turnover.

9. Minor: the abstract says 26 hotels, and the method section says 24.
```

## HWR-26-0147\_manuscript.docx

[Open the file](inputs/HWR-26-0147_manuscript.docx) · Word document, 101 KB

**Short Notice: How Advance Scheduling Reduces Turnover Among Hourly Hotel Employees**

Manuscript HWR-26-0147

Research Note

Anonymized for review

Submitted May 18, 2026

#### Abstract

Hotels often post work schedules only a few days ahead, leaving hourly employees to absorb the cost of late changes. We examine whether longer schedule notice reduces turnover, and whether a supportive supervisor protects employees from the effects of short notice. Survey responses from 439 hourly employees in 26 hotels in a large metropolitan area of the southern United States were matched to records of their employment status six months later. Each additional day of notice lowered turnover intention and reduced the likelihood that an employee left within six months. Supervisor support buffered the effect: short notice raised turnover intention most among employees who felt unsupported by their supervisors. The findings show that hotels can cut turnover by posting schedules earlier, and that training supervisors to be supportive offers a second remedy where earlier posting is not feasible.

*Keywords:* work schedules, schedule notice, turnover, supervisor support, hourly employees, hotels

**Short Notice: How Advance Scheduling Reduces Turnover Among Hourly Hotel Employees**

Turnover among hourly employees is one of the most persistent management problems in the hotel industry. Replacing a room attendant, server, or front desk agent consumes recruiting and training time, strains the coworkers who cover the vacancy, and erodes service while a new hire learns the job (Tracey & Hinkin, 2008). Managers usually reach first for pay. Pay matters, but hourly employees also live with a second feature of the job that the hotel controls directly: when they find out what hours they will work.

Schedules in hotels follow occupancy forecasts, group bookings, and banquet orders, all of which move until shortly before the shift. Many properties respond by posting schedules late and changing them often. The practice passes part of the risk of uncertain demand from the employer to the employee (Lambert, 2008). An employee who learns on Thursday that she works Saturday must find child care, trade hours at a second job, or rearrange transportation in two days. Several cities, along with the state of Oregon, now require covered employers to post schedules in advance, commonly by 14 days. Most hotel employees in the United States work where no such rule applies, and the length of notice they receive is left to the property.

Most of what is known about unpredictable schedules comes from retail and food service and concerns work–life conflict, health, and well-being (Henly & Lambert, 2014; Schneider & Harknett, 2019). Less is known about hotels, where departments on the same property can work to quite different planning horizons. Less is known, too, about what employees do, as opposed to what they say they may do. And little attention has been paid to the person who builds and delivers the schedule, the immediate supervisor.

This study addresses these gaps. We ask whether longer schedule notice reduces turnover intention and actual departures among hourly hotel employees, and whether perceived supervisor support weakens the effect of short notice. We make three contributions. First, we extend research on schedule notice to hotels. Second, we match survey responses to employment records six months later, so that departures are observed and not only intended. Third, we demonstrate that supervisor support buffers employees against short notice, which identifies a lever that managers can use when forecasts do not allow earlier posting.

#### Theory and Hypotheses

##### Schedule Notice and Turnover

Schedule notice is the time between the posting of a work schedule and the start of the shift. It is distinct from the number of hours an employee works and from how much those hours vary from week to week. Two employees may have equally variable hours and yet differ in how much warning they receive, and it is the warning that allows an employee to plan around the variation (Henly & Lambert, 2014).

Conservation of resources theory holds that people strive to obtain and protect what they value, and that stress follows when those resources are lost or threatened (Hobfoll, 1989). Time that can be planned is such a resource. Short notice threatens it directly and drains others in turn: the goodwill of relatives who provide care at the last minute, income from a second job, and rest. Unpredictable schedules have been linked to psychological distress, poor sleep, and unhappiness among hourly service workers (Schneider & Harknett, 2019). Employees who expect these losses to continue can stop them by leaving. Thoughts of leaving are among the strongest predictors of leaving itself (Griffeth et al., 2000), and the hourly labor market in hospitality offers many comparable jobs. Managers in hospitality face related conflicts between work and family, and these are tied to their own thoughts of leaving (Cleveland et al., 2007). We therefore expect:

*Hypothesis 1.* Schedule notice is negatively related to turnover intention.

*Hypothesis 2.* Schedule notice is negatively related to the likelihood of leaving the hotel within six months.

##### The Role of Supervisor Support

Employees form general beliefs about how far their organization values their contribution and cares about their well-being (Eisenberger et al., 1986), and they form similar beliefs about their supervisors. Perceived supervisor support is associated with retention, in part because employees see the supervisor as an agent of the organization (Eisenberger et al., 2002). In hotels the supervisor is usually also the person who writes the schedule, hears requests for changes, and approves trades.

Within conservation of resources theory, support is itself a resource that can offset the loss of others. An employee who receives a schedule late but trusts her supervisor to allow a trade, or to explain why the change was needed, stands to lose less than one who does not. Short notice should therefore matter most when support is low.

*Hypothesis 3.* Perceived supervisor support moderates the negative relationship between schedule notice and turnover intention, such that the relationship is weaker when support is high.

#### Method

##### Sample and Procedure

We studied hourly employees at 24 hotels in a large metropolitan area in the southern United States. The hotels range from limited-service properties of about 90 rooms to full-service convention hotels, and all schedule hourly employees by the week. Neither the state nor any city in the area requires advance notice of schedules. At each hotel we drew a random sample of hourly employees with at least 30 days of service on September 8, 2025, and invited them to complete a paper or tablet questionnaire, in English or Spanish, during paid time between September 8 and September 26, 2025. Participation was voluntary, and managers did not see individual responses. We received 474 questionnaires.

Respondents were asked for permission to link their answers to employment records. Twelve declined and were removed. We removed another 14 respondents who had left most of the attitude items blank, and 9 whose hourly wage was not available. The final sample is 439 employees. Their average age was 40.5 years, and 66% worked full time. They worked in housekeeping (178), food and beverage (109), front office and guest services (102), and engineering and maintenance (50). The hotels then reported the employment status of each participant as of March 31, 2026.

##### Measures

*Schedule notice.* Notice is the average number of days between the posting of the schedule and the start of the shift, over all shifts the employee worked in the eight weeks from July 7 to August 31, 2025.

*Turnover intention.* We adapted three items from the Michigan Organizational Assessment Questionnaire (Cammann et al., 1983), rated from 1 (*strongly disagree*) to 7 (*strongly agree*). The scale was reliable.

*Departure.* Departure was coded 1 if the employee had left the hotel by March 31, 2026, and 0 otherwise. Employees who transferred to a sister property were coded 0.

*Perceived supervisor support.* Four items adapted from Eisenberger et al. (2002) measured the extent to which employees felt their supervisor valued and cared about them, on the same 7-point scale. The scale was reliable.

*Control variables.* We controlled for age in years, tenure in months, base hourly wage in dollars, and full-time status (1 = full time), each taken from payroll records. These have been related to turnover in earlier work (Griffeth et al., 2000).

##### Analysis

Hypotheses 1 and 3 were tested with ordinary least squares regression. Notice and support were centered at their sample means before the product term was formed (Aiken & West, 1991). Hypothesis 2 was tested with logistic regression. Scale scores are the mean of the items answered. All tests are two-tailed.

#### Results

Table 1 reports means, standard deviations, and correlations. Employees received an average of 6.8 days of notice (*SD* = 3.5). By the end of March 2026, 126 of the 439 employees (29%) had left. Notice was negatively correlated with turnover intention (*r* = −.26) and with departure (*r* = −.24).

Table 2 reports the regressions for turnover intention. Controls were entered in Model 1. In Model 2, notice was negatively related to turnover intention (*b* = −0.084, *p* \< .001), as was supervisor support (*b* = −0.359, *p* \< .001). Hypothesis 1 was supported: a longer period of notice reduces turnover intention.

Model 3 added the interaction of notice and support, which was significant (*b* = 0.027, *p* \< .05). Figure 1 plots the interaction at one standard deviation above and below the mean of support. The effect of notice was more than twice as strong when support was low (*b* = −0.116, *p* \< .001) as when it was high (*b* = −0.051, *p* \< .05). Hypothesis 3 was supported.

Table 3 reports the logistic regressions for departure. Notice was negatively related to departure after the controls and supervisor support were included (*b* = −0.163, *p* \< .001). Each additional day of notice therefore reduced the likelihood that an employee would leave. Hypothesis 2 was supported.

#### Discussion

This study set out to learn whether the notice hourly hotel employees receive of their schedules affects whether they stay. It does. Longer notice lowered turnover intention and, six months later, reduced the likelihood that employees had left. Supportive supervisors protected employees from the harm done by short notice. These results held with age, tenure, wage, and full-time status controlled.

##### Theoretical Implications

The findings extend research on unpredictable schedules in three ways. First, they show that the consequences documented in retail and food service arise in hotels as well. Second, they connect notice to behavior. Earlier studies have mainly examined conflict, distress, and intentions; we show that employees act on short notice by leaving. This is what conservation of resources theory predicts for employees who can stop a continuing loss only by moving to another job (Hobfoll, 1989).

Third, the findings establish supervisor support as a buffer. Employees who felt supported were far less sensitive to short notice than those who did not. Support thus appears to work as a substitute resource: what the schedule takes away, the supervisor can partly restore. This extends work on perceived supervisor support (Eisenberger et al., 2002), which has treated support mainly as a direct influence on retention, and it suggests that models of scheduling and turnover are incomplete if they leave the supervisor out.

##### Practical Implications

Our results have clear implications for hotel managers. Hotels should recognize that schedules matter to employees and should seek to improve their scheduling practices. Managers should communicate with employees about schedules and should consider the needs of the workforce when making decisions. Where earlier posting is not possible, hotels can offset the effects of short notice by training supervisors to be supportive. Doing so will reduce turnover and its costs.

##### Limitations and Future Research

The study has limitations. The hotels are in a single metropolitan area, and practices elsewhere may differ, particularly where law requires advance notice. The hotels also chose to take part, and those with the worst scheduling practices may have declined. Finally, we did not measure how often schedules were changed after posting, which may matter as much as how early they were posted. Future research should examine changes after posting alongside notice, and should test whether the findings hold in other parts of the hospitality industry.

#### Conclusion

Hotels cannot always know how many rooms they will fill next week. They can decide how early to tell employees when they will work. Our findings show that telling them earlier reduces turnover, and that a supportive supervisor softens the blow when the schedule comes late.

#### Ethics and Data Statement

The study protocol was approved by the institutional review board of the lead author’s institution (details withheld for review). Participants gave informed consent, with separate permission to link survey responses to employment records. The agreements with the participating hotels do not allow public release of the data. The analysis code is available from the authors. The authors declare no conflict of interest and received no external funding.

#### References

Aiken, L. S., & West, S. G. (1991). *Multiple regression: Testing and interpreting interactions*. Sage.

Cammann, C., Fichman, M., Jenkins, G. D., Jr., & Klesh, J. R. (1983). Assessing the attitudes and perceptions of organizational members. In S. E. Seashore, E. E. Lawler III, P. H. Mirvis, & C. Cammann (Eds.), *Assessing organizational change: A guide to methods, measures, and practices* (pp. 71–138). Wiley.

Cleveland, J. N., O’Neill, J. W., Himelright, J. L., Harrison, M. M., Crouter, A. C., & Drago, R. (2007). Work and family issues in the hospitality industry: Perspectives of entrants, managers, and spouses. *Journal of Hospitality & Tourism Research, 31*(3), 275–298.

Eisenberger, R., Huntington, R., Hutchison, S., & Sowa, D. (1986). Perceived organizational support. *Journal of Applied Psychology, 71*(3), 500–507.

Eisenberger, R., Stinglhamber, F., Vandenberghe, C., Sucharski, I. L., & Rhoades, L. (2002). Perceived supervisor support: Contributions to perceived organizational support and employee retention. *Journal of Applied Psychology, 87*(3), 565–573.

Griffeth, R. W., Hom, P. W., & Gaertner, S. (2000). A meta-analysis of antecedents and correlates of employee turnover: Update, moderator tests, and research implications for the next millennium. *Journal of Management, 26*(3), 463–488.

Henly, J. R., & Lambert, S. J. (2014). Unpredictable work timing in retail jobs: Implications for employee work–life conflict. *ILR Review, 67*(3), 986–1016.

Hobfoll, S. E. (1989). Conservation of resources: A new attempt at conceptualizing stress. *American Psychologist, 44*(3), 513–524.

Lambert, S. J. (2008). Passing the buck: Labor flexibility practices that transfer risk onto hourly workers. *Human Relations, 61*(9), 1203–1227.

Schneider, D., & Harknett, K. (2019). Consequences of routine work-schedule instability for worker health and well-being. *American Sociological Review, 84*(1), 82–114.

Tracey, J. B., & Hinkin, T. R. (2008). Contextual factors and cost profiles associated with employee turnover. *Cornell Hospitality Quarterly, 49*(1), 12–27.

**Table 1**

*Means, Standard Deviations, and Correlations*

| Variable                   | M     | SD    | 1        | 2        | 3     | 4   | 5    | 6       | 7       |
|----------------------------|-------|-------|----------|----------|-------|-----|------|---------|---------|
| 1\. Turnover intention     | 3.70  | 1.32  | —        |          |       |     |      |         |         |
| 2\. Departure (1 = left)   | 0.29  | 0.45  | .26\*\*  | —        |       |     |      |         |         |
| 3\. Schedule notice (days) | 6.83  | 3.47  | −.26\*\* | −.24\*\* | —     |     |      |         |         |
| 4\. Supervisor support     | 4.56  | 1.20  | −.34\*\* | −.14\*\* | .02   | —   |      |         |         |
| 5\. Age (years)            | 40.47 | 9.47  | −.13\*\* | −.04     | .00   | .01 | —    |         |         |
| 6\. Tenure (months)        | 26.50 | 24.10 | −.10\*   | −.17\*\* | .01   | .03 | .01  | —       |         |
| 7\. Hourly wage (\$)       | 15.89 | 1.69  | −.26\*\* | −.25\*\* | .12\* | .04 | −.04 | .16\*\* | —       |
| 8\. Full time (1 = yes)    | 0.66  | 0.47  | −.11\*   | −.07     | .07   | .07 | −.02 | −.01    | .15\*\* |

*Note.* N = 439. \* p \< .05. \*\* p \< .01.

**Table 2**

*Ordinary Least Squares Regressions Predicting Turnover Intention*

| Predictor          | Model 1              | Model 2              | Model 3              |
|--------------------|----------------------|----------------------|----------------------|
| Intercept          | 7.774\*\*\* (0.634)  | 7.267\*\*\* (0.582)  | 7.196\*\*\* (0.581)  |
| Age                | −0.020\*\* (0.006)   | −0.019\*\* (0.006)   | −0.018\*\* (0.006)   |
| Tenure             | −0.003 (0.003)       | −0.003 (0.002)       | −0.003 (0.002)       |
| Hourly wage        | −0.191\*\*\* (0.036) | −0.165\*\*\* (0.034) | −0.164\*\*\* (0.033) |
| Full time          | −0.220 (0.129)       | −0.128 (0.118)       | −0.107 (0.118)       |
| Schedule notice    |                      | −0.084\*\*\* (0.016) | −0.083\*\*\* (0.016) |
| Supervisor support |                      | −0.359\*\*\* (0.046) | −0.366\*\*\* (0.046) |
| Notice × Support   |                      |                      | 0.027\* (0.013)      |
| R²                 | .098                 | .253                 | .260                 |

*Note.* *N* = 439. Unstandardized coefficients, with standard errors in parentheses. Notice and support are mean centered. \* p \< .05. \*\* p \< .01. \*\*\* p \< .001.

**Table 3**

*Logistic Regressions Predicting Departure Within Six Months*

| Predictor            | Model 1              | Model 2              |
|----------------------|----------------------|----------------------|
| Intercept            | 5.436\*\*\* (1.277)  | 7.267\*\*\* (1.415)  |
| Age                  | −0.014 (0.012)       | −0.014 (0.012)       |
| Tenure               | −0.016\*\* (0.006)   | −0.017\*\* (0.006)   |
| Hourly wage          | −0.336\*\*\* (0.075) | −0.316\*\*\* (0.077) |
| Full time            | −0.198 (0.229)       | −0.075 (0.240)       |
| Schedule notice      |                      | −0.163\*\*\* (0.038) |
| Supervisor support   |                      | −0.258\*\* (0.096)   |
| Pseudo R² (McFadden) | .075                 | .131                 |

*Note.* *N* = 439. Log-odds coefficients, with standard errors in parentheses. \* p \< .05. \*\* p \< .01. \*\*\* p \< .001.

**Figure 1**

*Turnover Intention by Schedule Notice and Supervisor Support*

(picture)

*Note.* Controls held at their means. Notice is plotted from one standard deviation below to one standard deviation above its mean.

## HWR\_revision\_guidelines\_2026.pdf

[Open the file](inputs/HWR_revision_guidelines_2026.pdf) · PDF, 4 KB

```
Hospitality Workforce Review, Guidelines for Revised Manuscripts
1
Hospitality Workforce Review
Guidelines for Revised Manuscripts  |  Effective January 2026
1. What to submit
Two Word files (.docx): the revised manuscript and the response to reviewers. Name them with the
manuscript number, R1, and the type of file, for example HWR-00-0000.R1_manuscript.docx and
HWR-00-0000.R1_response.docx.
Review remains double-blind. Neither file may name the authors, their institution, the participating
organizations, or the city in which the study was done.
2. The revised manuscript
Keep the layout of the original submission: 12-point Times New Roman, double spaced, with tables and
figures on separate pages after the references. Tables may be single spaced.
Show new and rewritten text in blue. Deleted text need not be shown. If a whole table has been replaced, set
its title in blue; the body may stay black.
Length limits: abstract, 200 words; main text, 8,000 words for articles and 3,500 words for research notes,
not counting the abstract, references, tables, and figures. Research notes may have no more than five tables
and figures in all.
References and tables follow APA style, seventh edition.
3. Reporting statistics
State the sample size in every table and, where observations are grouped, the number of groups.
Give the estimate, its standard error, and the exact p value to three decimals (p < .001 where smaller).
Asterisks may not stand in for p values in regression tables.
Give 95% confidence intervals for the estimates that test hypotheses. For logistic models, report odds ratios
with their confidence intervals.
Report results that do not support a hypothesis with the same completeness as those that do. Describe
associations as associations unless the design supports a causal claim.
4. The response to reviewers
Begin with a short note to the editor that summarizes the main changes.
Reproduce every comment from the editor and each reviewer in order, followed by your response. Say what
was changed and where, by section and page. Quote short passages of new text where that helps.
Where you have not followed a suggestion, say so and explain why. Reviewers do not expect agreement on
every point. They do expect an answer.
Report supplementary results that do not belong in the article in the response itself.
5. Deadlines
Minor revisions are due on the date given in the decision letter. Requests for more time go to the managing
editor, Lisa Boyd, at office@hospitalityworkforcereview.org.
```

## codebook\_v4.xlsx

[Open the file](inputs/codebook_v4.xlsx) · Excel workbook, 7 KB

**Sheet: Variables**

| Variable | Label | Values / units | Source | Notes |
|---|---|---|---|---|
| resp\_id | Respondent ID | Pnn-nn | Assigned | Property code plus running number |
| property | Property code | P01 to P26 | Assigned | 24 codes in the file. P09 and P17 not used, see field log |
| dept | Department | 1 Housekeeping / laundry; 2 Food and beverage; 3 Front office and guest services; 4 Engineering and maintenance | HR roster |   |
| ft | Full-time status | 1 full time; 0 part time | HR roster | Property's own definition, 30 or 32 hours |
| age | Age | Years, at 9/8/2025 | HR roster |   |
| tenure\_mo | Tenure | Months, at 9/8/2025 | HR roster | At this property |
| wage | Base hourly wage | Dollars, excludes tips | Payroll | Blank where HR did not return it |
| notice | Schedule notice | Days, one decimal | Scheduling system export | Posting timestamp to shift start, averaged over all shifts worked 7/7 to 8/31/2025. Pulled by property, not asked on the questionnaire |
| sup1 | My supervisor really cares about my well-being. | 1 strongly disagree to 7 strongly agree | Questionnaire Q6a |   |
| sup2 | My supervisor values my contribution to the department. | 1 to 7 | Questionnaire Q6b |   |
| sup3r | My supervisor shows little concern for me. | 1 to 7 | Questionnaire Q6c | Reverse worded. Raw answer in file, recode 8 - x |
| sup4 | Help is available from my supervisor when I have a problem. | 1 to 7 | Questionnaire Q6d |   |
| ti1 | I often think about quitting this job. | 1 to 7 | Questionnaire Q9a |   |
| ti2 | I will probably look for a new job in the next year. | 1 to 7 | Questionnaire Q9b |   |
| ti3 | If I could choose again, I would not choose to work at this hotel. | 1 to 7 | Questionnaire Q9c |   |
| complete | Attitude items completed | 1 yes; 0 no | Coded at data entry | 0 = more than half of the seven attitude items blank |
| sep\_code | Employment status at 3/31/2026 | 0 to 5, see next sheet | HR separation report | Reported by each property in the first week of April 2026 |

**Sheet: Separation codes**

| sep\_code | Meaning | HR category | Notes |
|---|---|---|---|
| 0 | Still employed at the property | Active |   |
| 1 | Resigned | Voluntary | With or without two weeks' notice |
| 2 | No call / no show, job abandonment | Voluntary | All 24 properties process this as a voluntary quit |
| 3 | Discharged | Involuntary | Attendance, conduct or performance |
| 4 | End of seasonal or temporary assignment | Involuntary | End date set by the property |
| 5 | Transferred to a sister property | Active | Still with the company, counted as not left |

## field\_log\_2025.xlsx

[Open the file](inputs/field_log_2025.xlsx) · Excel workbook, 9 KB

**Sheet: Fielding**

| Property | Area | Type | Rooms | Agreed to take part | First visit | Drawn and invited | Returned | No linkage consent | Linked file | Attitude items incomplete | Wage missing | In analysis | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Airport | Select service | 142 | 2025-07-30 | 2025-09-15 | 28 | 19 | 0 | 19 | 1 | 0 | 18 |   |
| P02 | Downtown | Full service | 318 | 2025-07-24 | 2025-09-18 | 28 | 15 | 1 | 14 | 0 | 0 | 14 |   |
| P03 | Northwest / Medical Center | Select service | 148 | 2025-07-23 | 2025-09-16 | 30 | 21 | 1 | 20 | 0 | 0 | 20 |   |
| P04 | Northwest / Medical Center | Extended stay | 156 | 2025-07-28 | 2025-09-10 | 36 | 24 | 0 | 24 | 1 | 0 | 23 | Laundry crew surveyed on second visit, 9/17 |
| P05 | River Walk | Full service | 402 | 2025-07-16 | 2025-09-08 | 24 | 21 | 0 | 21 | 0 | 2 | 19 |   |
| P06 | River Walk | Full service | 355 | 2025-07-17 | 2025-09-10 | 24 | 15 | 0 | 15 | 0 | 0 | 15 |   |
| P07 | East Side | Select service | 178 | 2025-07-29 | 2025-09-18 | 39 | 25 | 0 | 25 | 3 | 2 | 20 |   |
| P08 | Airport | Full service | 274 | 2025-07-14 | 2025-09-12 | 40 | 29 | 1 | 28 | 0 | 1 | 27 | Banquet staff on tablets only |
| P09 | Downtown | Full service | 212 | 2025-07-28 |   |   |   |   |   |   |   |   | Withdrew 8/21/2025, change of management company. No sample drawn |
| P10 | Stone Oak | Select service | 168 | 2025-07-15 | 2025-09-17 | 34 | 23 | 0 | 23 | 2 | 0 | 21 |   |
| P11 | Far West | Resort | 486 | 2025-07-15 | 2025-09-11 | 37 | 17 | 1 | 16 | 0 | 0 | 16 | Two visits, 9/11 and 9/18 |
| P12 | Airport | Extended stay | 172 | 2025-07-22 | 2025-09-17 | 39 | 29 | 1 | 28 | 0 | 1 | 27 |   |
| P13 | Northwest / Medical Center | Full service | 290 | 2025-07-17 | 2025-09-11 | 27 | 16 | 0 | 16 | 0 | 1 | 15 |   |
| P14 | Downtown | Select service | 166 | 2025-07-17 | 2025-09-16 | 27 | 16 | 1 | 15 | 1 | 2 | 12 |   |
| P15 | Northeast / I-35 | Limited service | 124 | 2025-07-17 | 2025-09-18 | 35 | 28 | 1 | 27 | 1 | 0 | 26 |   |
| P16 | River Walk | Full service | 513 | 2025-07-21 | 2025-09-12 | 26 | 14 | 0 | 14 | 0 | 0 | 14 | Three visits. Spanish forms ran short first day, reprinted |
| P17 | South Side | Limited service | 98 | 2025-07-22 |   |   |   |   |   |   |   |   | Withdrew 8/29/2025, closed for renovation. No sample drawn |
| P18 | Northeast / I-35 | Select service | 133 | 2025-07-23 | 2025-09-12 | 20 | 12 | 0 | 12 | 0 | 0 | 12 |   |
| P19 | North / La Cantera | Resort | 447 | 2025-07-22 | 2025-09-18 | 19 | 12 | 0 | 12 | 1 | 0 | 11 |   |
| P20 | Far West | Select service | 139 | 2025-07-28 | 2025-09-17 | 20 | 11 | 1 | 10 | 1 | 0 | 9 |   |
| P21 | Downtown | Full service | 336 | 2025-07-25 | 2025-09-15 | 37 | 22 | 0 | 22 | 0 | 0 | 22 |   |
| P22 | South Side | Limited service | 96 | 2025-07-18 | 2025-09-18 | 22 | 17 | 1 | 16 | 0 | 0 | 16 | Night audit staff returned sealed envelopes by 9/26 |
| P23 | East Side | Extended stay | 164 | 2025-07-22 | 2025-09-09 | 36 | 29 | 1 | 28 | 0 | 0 | 28 |   |
| P24 | River Walk | Full service | 421 | 2025-07-28 | 2025-09-09 | 19 | 11 | 1 | 10 | 1 | 0 | 9 |   |
| P25 | Stone Oak | Full service | 248 | 2025-07-29 | 2025-09-15 | 35 | 22 | 1 | 21 | 2 | 0 | 19 |   |
| P26 | Airport | Select service | 171 | 2025-07-15 | 2025-09-08 | 36 | 26 | 0 | 26 | 0 | 0 | 26 |   |
| Total |   |   |   |   |   | 718 | 474 | 12 | 462 | 14 | 9 | 439 | 26 agreed, 24 fielded |

**Sheet: Invited sample**

| All employees drawn and invited, 24 fielded properties |   |   |   |
|---|---|---|---|
| Random draw of 19 to 40 hourly employees per property, number set by the release time each property agreed to. From HR rosters 9/8/2025, scheduling exports, and April 2026 separation reports. Totals only, individual records for non-respondents were not released to us. |   |   |   |
| Characteristic | N | Mean or % | SD |
| Age (years) | 718 | 40.5 | 9.73 |
| Tenure (months) | 718 | 26.46 | 24.35 |
| Base hourly wage (\$) | 709 | 15.78 | 1.64 |
| Schedule notice, 7/7 to 8/31/2025 (days) | 718 | 6.9 | 3.53 |
| Full time (%) | 718 | 66 |   |
| Housekeeping / laundry (%) | 718 | 39.4 |   |
| Food and beverage (%) | 718 | 28 |   |
| Front office and guest services (%) | 718 | 22.1 |   |
| Engineering and maintenance (%) | 718 | 10.4 |   |
| Left by 3/31/2026, codes 1 to 4 (%) | 718 | 30.9 |   |

## sched\_notice\_analytic\_v4.csv

[Open the file](inputs/sched_notice_analytic_v4.csv) · CSV table, 22 KB

| resp\_id | property | dept | ft | age | tenure\_mo | wage | notice | sup1 | sup2 | sup3r | sup4 | ti1 | ti2 | ti3 | complete |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01-01 | P01 | 2 | 1 | 41 | 31 | 14.50 | 6.2 | 7 | 7 | 1 | 6 | 2 | 3 | 4 | 1 |
| P01-02 | P01 | 1 | 1 | 31 | 1 | 14.65 | 6.8 | 3 | 3 | 1 | 3 | 3 | 1 | 3 | 1 |
| P01-03 | P01 | 4 | 1 | 35 | 18 | 18.85 | 10.5 | 5 | 6 | 2 |   |   |   |   | 0 |
| P01-04 | P01 | 3 | 0 | 32 | 6 | 15.50 | 6.3 | 6 | 4 | 3 | 6 | 5 |   | 4 | 1 |
| P01-05 | P01 | 1 | 1 | 32 | 22 | 12.30 | 8.0 | 4 | 4 | 4 | 4 | 5 | 6 | 5 | 1 |
| P01-06 | P01 | 1 | 1 | 51 | 22 | 15.95 | 7.4 | 5 | 4 | 4 | 4 | 5 | 5 | 3 | 1 |
| P01-07 | P01 | 1 | 0 | 62 | 51 | 15.20 | 6.6 | 2 | 2 | 3 | 1 | 3 | 3 | 3 | 1 |
| P01-08 | P01 | 1 | 0 | 60 | 13 | 14.50 | 6.7 | 7 | 6 | 1 | 6 | 1 | 2 | 1 | 1 |
| P01-09 | P01 | 4 | 1 | 34 | 24 | 18.00 | 8.7 | 5 | 4 | 1 | 6 | 4 | 4 | 5 | 1 |
| P01-10 | P01 | 4 | 1 | 32 | 31 | 17.20 | 8.3 | 5 | 3 | 2 | 4 | 4 | 4 | 4 | 1 |
| P01-11 | P01 | 3 | 0 | 56 | 17 | 16.20 | 8.0 | 6 | 4 | 3 | 5 | 3 | 3 | 4 | 1 |
| P01-12 | P01 | 1 | 0 | 33 | 29 | 16.30 | 9.8 | 7 | 7 | 1 | 7 | 6 | 6 | 2 | 1 |
| P01-13 | P01 | 1 | 1 | 57 | 59 | 14.95 | 6.1 | 7 | 6 | 2 | 6 | 3 | 3 | 5 | 1 |
| P01-14 | P01 | 4 | 0 | 64 | 14 | 17.50 | 9.2 | 6 | 5 | 4 | 6 | 2 | 2 | 1 | 1 |
| P01-15 | P01 | 3 | 1 | 44 | 16 | 15.20 | 7.1 | 5 | 5 | 2 | 7 | 3 | 4 | 4 | 1 |
| P01-16 | P01 | 2 | 0 | 42 | 4 | 15.40 | 6.7 | 6 | 5 | 3 | 6 | 3 | 3 | 2 | 1 |
| P01-17 | P01 | 4 | 1 | 44 | 15 | 18.05 | 9.3 | 4 | 3 | 3 | 3 | 3 | 3 | 3 | 1 |
| P01-18 | P01 | 1 | 1 | 55 | 2 | 13.40 | 7.9 | 5 | 4 | 3 | 7 | 4 | 3 | 5 | 1 |
| P01-19 | P01 | 3 | 1 | 33 | 2 | 15.80 | 8.6 | 7 | 5 | 3 | 5 | 2 | 3 | 2 | 1 |
| P02-01 | P02 | 3 | 1 | 43 | 15 | 16.20 | 8.5 | 5 | 4 | 5 | 4 | 4 | 2 | 4 | 1 |
| P02-02 | P02 | 4 | 1 | 45 | 21 | 18.40 | 9.9 | 4 | 6 | 4 | 6 | 4 | 4 | 2 | 1 |
| P02-03 | P02 | 3 | 1 | 45 | 8 | 16.75 | 7.8 | 5 | 5 | 3 | 4 | 4 | 4 | 3 | 1 |
| P02-04 | P02 | 1 | 0 | 68 | 24 | 15.95 | 4.0 | 3 | 4 | 3 | 5 | 2 | 2 | 3 | 1 |
| P02-05 | P02 | 1 | 1 | 48 | 16 | 14.95 | 6.3 | 6 | 2 | 2 | 4 | 7 | 7 | 5 | 1 |
| P02-06 | P02 | 4 | 1 | 37 | 13 | 17.70 | 8.3 | 5 | 6 | 4 | 3 | 3 | 2 | 3 | 1 |
| P02-07 | P02 | 3 | 1 | 33 | 64 | 17.70 | 5.2 | 5 | 5 | 3 | 4 | 1 | 2 | 3 | 1 |
| P02-08 | P02 | 1 | 1 | 38 | 5 | 15.55 | 5.3 | 3 | 3 | 4 | 2 | 5 | 4 | 4 | 1 |
| P02-09 | P02 | 4 | 1 | 56 | 21 | 20.55 | 7.7 | 4 | 4 | 5 | 3 | 1 | 2 | 1 | 1 |
| P02-10 | P02 | 4 | 1 | 48 | 7 | 19.75 | 11.4 | 6 | 7 | 3 | 5 | 5 | 3 | 3 | 1 |
| P02-11 | P02 | 1 | 1 | 44 | 7 | 15.75 | 2.2 | 5 | 4 | 2 | 6 | 4 | 2 | 3 | 1 |
| P02-12 | P02 | 3 | 1 | 47 | 40 | 18.55 | 8.1 | 6 | 5 | 2 | 6 | 6 | 4 | 4 | 1 |
| P02-13 | P02 | 4 | 1 | 30 | 5 | 20.80 | 7.1 | 3 | 6 | 4 | 5 | 2 | 3 | 2 | 1 |
| P02-14 | P02 | 1 | 1 | 38 | 42 | 16.35 | 7.0 | 4 | 5 | 2 | 5 | 5 | 2 | 2 | 1 |
| P03-01 | P03 | 2 | 0 | 38 | 26 | 15.80 | 3.1 | 4 | 2 | 6 | 3 | 4 | 6 | 5 | 1 |
| P03-02 | P03 | 2 | 0 | 35 | 18 | 14.40 | 3.9 | 6 | 7 | 1 | 6 | 4 | 4 | 6 | 1 |
| P03-03 | P03 | 2 | 1 | 35 | 51 | 17.50 | 1.0 | 2 | 1 | 4 | 3 | 4 | 5 | 4 | 1 |
| P03-04 | P03 | 1 | 1 | 49 | 6 | 17.30 | 3.0 | 6 | 6 | 1 | 5 | 4 | 3 | 1 | 1 |
| P03-05 | P03 | 1 | 0 | 30 | 13 | 15.65 | 7.2 | 6 | 5 | 3 | 5 | 3 | 3 | 3 | 1 |
| P03-06 | P03 | 3 | 1 | 68 | 18 | 17.85 | 2.5 | 2 | 5 | 4 | 5 | 1 | 3 | 1 | 1 |
| P03-07 | P03 | 1 | 1 | 46 | 15 | 16.50 | 5.9 | 5 | 5 | 3 | 5 | 5 | 6 | 3 | 1 |
| P03-08 | P03 | 4 | 1 | 50 | 23 | 20.25 | 4.9 | 2 | 4 | 7 | 3 | 5 | 6 | 4 | 1 |
| P03-09 | P03 | 2 | 0 | 37 | 21 | 14.80 | 1.0 | 3 | 5 | 2 | 5 | 6 | 3 | 4 | 1 |
| P03-10 | P03 | 3 | 1 | 42 | 92 | 16.95 | 5.0 | 6 | 6 | 3 | 6 | 1 | 2 | 1 | 1 |
| P03-11 | P03 | 1 | 1 | 40 | 15 | 15.85 | 5.8 | 7 | 7 | 4 | 7 | 5 | 2 | 1 | 1 |
| P03-12 | P03 | 2 | 0 | 38 | 37 | 16.75 | 6.1 | 3 | 6 | 2 | 5 | 4 |   | 5 | 1 |
| P03-13 | P03 | 2 | 1 | 38 | 10 | 14.65 | 2.5 | 5 | 5 | 3 | 3 | 6 | 5 | 5 | 1 |
| P03-14 | P03 | 2 | 1 | 68 | 17 | 16.30 | 3.4 | 5 | 6 | 4 | 5 | 4 | 5 | 3 | 1 |
| P03-15 | P03 | 4 | 1 | 28 | 30 | 21.50 | 6.0 | 6 | 5 | 5 | 6 | 4 | 2 | 3 | 1 |
| P03-16 | P03 | 2 | 1 | 33 | 23 | 15.40 | 2.6 | 2 | 5 | 2 | 7 | 6 | 5 | 6 | 1 |
| P03-17 | P03 | 1 | 1 | 36 | 8 | 15.50 | 3.4 | 6 | 4 | 3 | 4 | 6 | 3 | 5 | 1 |
| P03-18 | P03 | 1 | 1 | 32 | 45 | 15.75 | 5.9 | 5 | 3 | 4 | 2 | 6 | 7 | 6 | 1 |
| P03-19 | P03 | 3 | 1 | 32 | 6 | 16.40 | 5.2 | 7 | 6 | 2 | 5 | 4 | 3 | 5 | 1 |
| P03-20 | P03 | 1 | 1 | 48 | 24 | 16.50 | 3.2 | 4 | 4 | 3 | 4 | 4 | 3 | 4 | 1 |
| P04-01 | P04 | 1 | 1 | 36 | 24 | 13.25 | 4.7 | 4 | 3 | 4 | 4 | 3 | 3 | 4 | 1 |
| P04-02 | P04 | 1 | 0 | 43 | 61 | 15.30 | 2.9 | 7 | 6 | 2 | 7 | 5 | 4 | 5 | 1 |
| P04-03 | P04 | 1 | 1 | 44 | 3 | 14.30 | 4.7 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 1 |
| P04-04 | P04 | 2 | 0 | 41 | 17 | 14.50 | 4.0 | 3 | 4 | 4 | 3 | 3 | 5 | 4 | 1 |
| P04-05 | P04 | 3 | 1 | 31 | 82 | 16.30 | 2.2 | 6 | 6 | 2 | 6 | 5 | 4 | 3 | 1 |
| P04-06 | P04 | 1 | 0 | 35 | 40 | 14.15 | 6.1 | 5 | 5 | 3 | 3 | 4 | 3 | 6 | 1 |

… (403 more rows and more columns in the original file)

## turnover\_models\_v4.do

[Open the file](inputs/turnover_models_v4.do) · DO file, 2 KB

```
* ---------------------------------------------------------------
* turnover_models_v4.do
* Schedule notice and turnover, hourly hotel employees
* Produces Tables 1-3 and Figure 1 of the May 2026 submission
* RR   last run 14 May 2026, Stata 18
* ---------------------------------------------------------------
clear all
set more off
import delimited "sched_notice_analytic_v4.csv", clear varnames(1)

* 462 rows = 474 returned less 12 who did not agree to record linkage

* --- exclusions -------------------------------------------------
drop if complete == 0              // 14, most attitude items blank
drop if missing(wage)              // 9, wage not returned by HR
count                              // 439

* --- scales (mean of items answered) ----------------------------
gen sup3 = 8 - sup3r               // reverse-worded item
egen support = rowmean(sup1 sup2 sup3 sup4)
egen turnint = rowmean(ti1 ti2 ti3)
alpha sup1 sup2 sup3 sup4
alpha ti1 ti2 ti3

* --- departure by 31 Mar 2026 -----------------------------------
* transfers (5) are still with the company, so 0
gen left6 = inlist(sep_code, 1, 2, 3, 4)

* --- centering --------------------------------------------------
summarize notice
gen notice_c = notice - r(mean)
summarize support
gen support_c = support - r(mean)
gen nxs = notice_c * support_c

* --- Table 1 ----------------------------------------------------
summarize turnint left6 notice support age tenure_mo wage ft
pwcorr turnint left6 notice support age tenure_mo wage ft, sig

* --- Table 2: turnover intention --------------------------------
regress turnint age tenure_mo wage ft
regress turnint age tenure_mo wage ft notice_c support_c
regress turnint age tenure_mo wage ft notice_c support_c nxs

* simple slopes at +/- 1 SD of support
summarize support_c
local sd = r(sd)
lincom notice_c - `sd'*nxs
lincom notice_c + `sd'*nxs

* --- Table 3: departure -----------------------------------------
logit left6 age tenure_mo wage ft
logit left6 age tenure_mo wage ft notice support

* --- Figure 1 drawn from the Table 2 Model 3 estimates ----------
```
