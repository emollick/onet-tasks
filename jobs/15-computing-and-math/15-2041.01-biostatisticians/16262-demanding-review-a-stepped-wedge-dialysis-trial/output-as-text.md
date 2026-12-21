# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CLEAR-Line\_v2.1\_comment\_log.xlsx

[Open the file](output/CLEAR-Line_v2.1_comment_log.xlsx) · Excel workbook, 14 KB

**Sheet: Comment log**

| Number | Protocol section | What the protocol says | Concern | What we recommend | Class | Grantee response |
|---|---|---|---|---|---|---|
| 1 | 4.1, 5.3, 9.3 | Twelve facilities are randomized individually to three steps, stratified by region. The facility is the cluster. 8,100 allocations. | On April 22 the managers agreed that both of a coordinator’s facilities go live on the same day. So there are six units to randomize, not twelve. With three steps and region strata that leaves 36 orders, and 16 once comment 2 is applied. The smallest honest p-value is then 1/16 = 0.06. | Randomize the six coordinator pairs (VAC-1 to VAC-6), one pair per go-live date, with six dates. Drop the region strata; the facility terms in the model deal with regional differences. State the pairs in 5.3 and treat the pair as the cluster throughout. | A |   |
| 2 | 4.1, 5.3, 6.4, 13, App. B | Go-live on January 1, May 1 and September 1, 2027. Any facility can be in any step. (The call notes add: if Lincoln draws January, redraw.) | Lincoln will not start before May 1 (move and licensing). Manteca and Tracy cannot go live from December 1 to April 30 (IT freeze); the protocol and call notes do not mention this. Redrawing until the result suits changes the set of possible orders, so the test must be based on the orders that were … | Use January 1, February 1, May 1, September 1, October 1 and November 1. VAC-2 and VAC-6 can be drawn only for May 1 or later. List all 288 permitted orders, save the list, then draw one with the recorded seed. No redraws. Other dates are fine if there are six, exactly two fall before May 1, none … | A |   |
| 3 | 3, 7.1, 7.2, 9.3, synopsis | Primary endpoint is BSI in patients with a catheter, per 1,000 catheter-days. | The program removes catheters, so it changes the denominator. An infection avoided by taking the line out is not credited, and the patients left on catheters may be the sickest. In the pilot, catheter BSI per month fell 41% but per catheter-day only 9% (1.75 to 1.59). | Make the primary endpoint all BSI (any access) per 1,000 patient-months in every in-center patient, with log patient-months as the offset. Keep the 7.1 event rule. Show catheter BSI per 1,000 patient-months and per 1,000 catheter-days as supporting description, with no claim from the latter. | A |   |
| 4 | 9.3 | Log of culture sets per 100 patient-months is a term in the primary model. | The fever rule raises culturing, so this adjusts away part of what the program does. In the 24-month history, BSI rise about one for one with cultures (exponent 0.96 to 1.02). With the 53% rise seen in the pilot, a program that prevented nothing would show a rate ratio of about 0.65. The term also … | Remove the term from the primary model and every model built on it. This reverses comment 4 of our February review. Report culture sets per 100 patient-months each month, live and not yet live, as a process measure. | A |   |
| 5 | 6.1 (element 4), 6.2, 11; Toolkit 4 | The fever response starts at go-live. Before that, facilities follow their own policies. | In 2.1, eight facilities usually start antibiotics on a phone order and culture “if time allows.” After go-live every fever gets two sets first. More infections will then be found under CLEAR-Line even if no more occur, which hides benefit. Removing the culture term (comment 4) does not solve this. | Make the “culture first” step (two sets before any antibiotic, no waiting for a call) standing policy at all twelve facilities by August 1, 2026. The rest of the program, including follow-up of results, stays tied to go-live. Say in 6.2 that usual care now includes it. Confirm the cost is under the … | A |   |
| 6 | 6.4, 8.2, 9.3 | The new blood culture system applies to every facility, so period effects account for it. | The change is on March 1, 2027 for North and July 1, 2027 for South, each in mid-period. The new system found 71 true positives against 60 (18% more). Period effects common to all facilities cannot absorb a change that reaches six facilities four months early. Without region strata, it could be … | Add a term equal to 1 for facility-months on the new system: North from March 2027, South from July 2027. Use calendar month in place of the four periods. Correct 8.2. | A |   |
| 7 | 6.1, 9.3 | The effect is immediate after the transition month and constant. One 0/1 indicator. | Pilot BSI per 1,000 patient-months: 17.6 before, then 16.7, 13.0 and 5.5 in months 1–3, 4–6 and 7–9. Access work takes months. When an effect builds, a single indicator compares new facilities with long-live ones and is biased. With the pilot pattern and your dates, the 9.3 model (culture term left … | Replace the indicator with time since go-live in three bands: months 2–3, 4–6, and 7 or later (go-live month is month 1 and is set aside). Primary result: the average of the three log rate ratios weighted 2:3:3, that is, months 2 to 9. Report all three bands. Delete “immediate and constant” from … | A |   |
| 8 | 9.3, 9.4 | GEE with the facility as cluster, exchangeable correlation and sandwich errors. Permutation p-value over 8,100 allocations; GEE confidence interval alongside. | Sandwich errors are unreliable with six clusters. A p-value from one method and an interval from another can disagree. Most of the 8,100 allocations could never have been drawn. | Fit a Poisson model with facility terms, calendar month, the lab term (comment 6) and the bands (comment 7). Take the p-value for the average effect from the 288 permitted orders: p = the share with an effect at least as large. Get the 95% interval by inverting the same test, and state how. The … | A |   |
| 9 | 9.2 | The primary set leaves out CLEAR-Line months with adherence under 80. Late facilities count as usual care until actual go-live. | Only live facilities have scores, so months are removed from one side only, probably the hardest ones. Moving late starters back to usual care also departs from the randomized schedule. Both flatter the program. | Primary set: every facility-month, classed by scheduled go-live date, less the scheduled go-live month. Report adherence by facility and month. The under-80 exclusion can be a labeled sensitivity analysis. | A |   |
| 10 | 9.1, 9.8, 13, App. B | Interim analysis after month 8, information fraction 0.50, boundary p below 0.003, 0.049 left for the final test. All facilities may go live at once, or the trial may stop for futility. | By month 8 only the first step is live. By our estimate the information is about 40% at best and nearer 20% if the effect builds up. Only 225 first steps are possible even under 5.3 as written, so p cannot go below 0.004. Two crews cannot train all the rest at once, and the award requires every … | Delete 9.8 and the interim entries in 13 and Appendix B. Test the primary endpoint once, at 0.05. Keep the four safety committee calls and the committee’s right to act on harm. The month 8 progress report, which releases payment 3, is still due. | A |   |
| 11 | 9.5.1 | Chi-square test of the proportion with a catheter, December 2027 against September 2026, all facilities combined. | This is a before-and-after comparison with no control. Catheter use was already drifting down (30.3% to 28.8% over 24 months). It treats the same patients as different people and ignores facilities and the 14 months between. | Logistic model of the monthly proportion in every in-center patient, all 16 months, with facility, calendar month and the bands from comment 7. Use the permitted orders. Report the difference in percentage points for each band. No lab term. | A |   |
| 12 | 3 (Secondary 2), 9.5.2 | Kaplan-Meier curves and log-rank test. Usual-care survival runs to go-live; CLEAR-Line survival runs from go-live. | The same patients appear in both groups, existing patients enter the second only if they survived the first, the groups cover different calendar time, and clustering is ignored. There are about 26 deaths a month (619 in 24 months), so the trial cannot confirm a realistic reduction. | Month-by-month survival model (death yes/no each patient-month) with facility, calendar month, the bands, age, diabetes and time since first dialysis. Each patient changes from usual care to CLEAR-Line at the scheduled go-live. Use the permitted orders. Report an estimate and interval. Reword the … | A |   |
| 13 | 8.3, 9.5.4, 13, App. B | Surveys in September 2026 and December 2027. Paired t-test in patients with both. Improvement with p below 0.05 is reported as an effect of CLEAR-Line. | In December 2027 every facility is live, so there is no comparison. About 30% will not be reached twice, and those who are will be healthier. The t-test ignores facilities. | Move wave 2 to August 2027, when three pairs are live and three are not. No charge with 60 days’ notice (by June 2, 2027). Draw the 40 patients per facility at random from the census and say so in 8.3. Use a linear mixed model of both waves and all respondents, with random terms for patient, … | A |   |
| 14 | 7.3, 9.6 | Chi-square test of patients with at least one complication. If p is above 0.05, CLEAR-Line is reported as not increasing complications. | A non-significant test is not evidence of safety, above all in a small trial. Time at risk differs between the two conditions. Coordinators’ logs were “mostly clerical” before (2.1), so complications will be recorded more fully once the program starts. | Analyze complications per 100 patient-months with facility, calendar month and the bands. Dr. Cooper and the safety committee set the largest acceptable increase before randomization, using past access logs. Conclude “no increase larger than the margin” only if the upper 95% limit is below it. Use … | A |   |
| 15 | 2.2, 9.9, synopsis | 83% power for a rate ratio of 0.60: twelve clusters, immediate and constant effect, variation between facilities removed. | The 41% is a fall in monthly counts, not in the planned rate, which fell 9%. There are six clusters. The effect is gradual. The 9.3 model has no facility effects to remove variation. Excluded months and the lab change are ignored. Our rough simulation with the recommended design gives about 50% … | Withdraw 83%. Redo the calculation by simulation before the draw: six pairs, the 288 orders, the model in comment 8, 15.0 BSI per 1,000 patient-months (770 in 51,441), about 2,180 patients a month, and several effect sizes and build-up patterns. Report the figure whatever it is. It is not a pass … | A |   |
| 16 | 9.5.3 | Primary model with BSI with hospital admission as the outcome, per 1,000 catheter-days. | It inherits the denominator and culture-volume problems in comments 3 and 4. Events are about half as many (370 against 770 in 24 months). | Use the recommended primary model with patient-months as the offset. Report as an estimate. It is a useful check on the primary result, since serious infections depend less on how readily a facility cultures. | B |   |
| 17 | 9.5.5 | Primary model for IV antimicrobial starts, patient-months as offset, no culture volume term. | The denominator and the omission are right. The model still needs the changes in comments 6 to 8. | Keep the endpoint and offset. Use the bands, calendar month, facility and lab terms, and the permitted orders. Say that “culture first” is common to all facilities, so this measures the rest of the program. | B |   |
| 18 | 9.7 | Interaction by access type in use in the month, facility size and region. | Current access type is changed by the program, so those groups are not comparable. Region overlaps with the lab change dates. Six pairs give little power. | Group patients by access on September 1, 2026 or at first treatment. Keep size and region. Show estimates with intervals and describe them as exploratory. | B |   |
| 19 | 3, 9.10 | Each secondary endpoint is tested at 5% without adjustment. Objectives are worded “to determine whether.” | Five more tests at 5% give roughly a one in five chance of at least one false finding. The award says any claim of effectiveness must rest on the primary analysis. | Report secondary results as estimates with 95% intervals and make no claims of effectiveness from them. Say so in 9.10. | B |   |
| 20 | 6.4, 8.1, 8.5 | Manteca and Tracy change EHR in March 2027. A facility-month with no laboratory feed is left out if it cannot be recovered. | A change of system can shift how access type, catheter dates and antimicrobial starts are recorded, at one coordinator’s two facilities only. It could look like a program effect. | Extract at least one month from both systems around March 15, 2027, compare every endpoint variable and document any differences. List missing facility-months and the reason for each. | B |   |
| 21 | 8.1 (data dictionary) | step is coded 1/2/3. No fields for coordinator pair, lab system or scheduled date. | The recommended models cannot be run from the current fields. | Code step 1 to 6. Add coordinator pair, scheduled and actual go-live dates, lab system for each facility-month, and access type at study entry. | B |   |
| 22 | 1 | “619 BSI in catheter patients, a rate of 1.6 per 1,000 catheter-days.” | The history file gives 703 BSI in catheter patients. 619 is the total of the Deaths column. The rate is right: 703 in 451,178 catheter-days is 1.56. | Change 619 to 703. | C |   |
| 23 | 7.1 | Contaminants are counted as BSI. The February response said they would be reported separately; the protocol does not say so. | More culturing brings more contaminants, though the same culture rule everywhere should balance them. | Add one sensitivity analysis of the primary endpoint without events flagged cx\_contam. | C |   |
| 24 | 9.3 | Only data from September 2026 are analyzed. | The 24-month history could steady each facility’s usual-care level. In our rough simulation it raised power for a 40% reduction from about 49% to 56%. | Consider adding the pre-trial months as usual-care months. If you do, write it into 9.3 before the draw. Otherwise use it as a sensitivity analysis. | C |   |

**Sheet: Key**

| Class | Meaning | Comments |
|---|---|---|
| A | Must be settled before randomization. Payment 2 depends on these. | 1 to 15 |
| B | Must be settled before data lock or the relevant analysis. | 16 to 21 |
| C | Suggestion. | 22 to 24 |
| Letter condition | Change | Comments |
| 1 | Randomize coordinator pairs on six dates | 1, 2 |
| 2 | Primary endpoint per patient-month | 3 |
| 3 | Culture first everywhere; culture volume out of the model | 4, 5 |
| 4 | Lab system by date and region | 6 |
| 5 | Effect by time since go-live | 7 |
| 6 | p-value and interval from permitted orders | 8 |
| 7 | Count every facility from its scheduled date | 9 |
| 8 | No interim analysis | 10 |
| 9 | Survey date; catheter use, mortality, survey and safety analyses | 11 to 14 |
| 10 | Redo the power calculation | 15 |
| How we got our rough figures |   |   |
| Event rates, culture rates and pilot changes come from the surveillance history and pilot workbooks as supplied. The culture exponent is from a Poisson regression of monthly BSI on log culture sets, with and without facility and month terms. |   |   |
| Chance of success: simulated Poisson counts for six pairs at March 2026 census and 24-month rates, modest drift between pairs (SD 0.12 on the log scale in each four-month block), a 12% rise from the new lab system, the 288 permitted orders, and a two-sided 5% test. 400 to 600 trials per case. Read … |   |   |
| Extra culture sets: usual-care rate of 3.0 sets per 100 patient-months, raised by 53%, from August 2026 to the month before each pair’s go-live, averaged over the 288 orders. |   |   |

## CLEAR-Line\_v2.1\_review\_letter.docx

[Open the file](output/CLEAR-Line_v2.1_review_letter.docx) · Word document, 46 KB

May 15, 2026

Ingrid Cooper, MD, Medical Director, Feather River Dialysis Cooperative, Sacramento, CA

Copy: Otis Thompson, Board Chair, Camellia Kidney Health Fund

**Re: CLEAR-Line protocol v2.1 (May 6, 2026): statistical review**

Dear Dr. Cooper,

**Recommendation: accept with conditions.** CLEAR-Line is worth testing and the stepped design is right. But the statistical plan in v2.1 would not answer the main question, or most of the others. Ten changes would fix that. Your award allows all of them, and none needs a larger award, more facilities or a later end date.

| **Payment 2 (\$386,000)** | **Not released yet.** We release it when the ten conditions on page 2 are in the protocol and we have checked them. |
|---------------------------|---------------------------------------------------------------------------------------------------------------------|
| **Randomization**         | Cannot happen before payment 2. June 15 still works if the revised protocol reaches us by June 1.                   |
| **Start and end dates**   | No change: September 1, 2026 to December 31, 2027.                                                                  |

##### Why we cannot accept the plan as written

1.  **The trial has six units to randomize, not twelve, and could never reach significance.** Your managers agreed that both of a coordinator’s facilities go live together. Lincoln, Manteca and Tracy cannot start in January. That leaves 16 possible orders, not 8,100, so the smallest p-value the planned test can honestly give is 1 in 16, or 0.06.

2.  **The main measure misses the benefit of taking catheters out.** It counts infections per catheter-day, so a patient who no longer has a catheter drops out of the result. In your pilot, monthly infections in catheter patients fell 41%. Per catheter-day they fell 9%.

3.  **The program changes how hard facilities look for infection.** Its fever rule means more cultures (up 53% in the pilot). The plan adjusts for that in a way that would make a program that prevented nothing look as if it cut infections by about a third.

4.  **The plan assumes the full benefit arrives at once.** In the pilot it built up over nine months. If that happens again, the planned model would report no effect from a program that had cut infections by about 40%.

5.  **Several other questions have no fair comparison.** Catheter use and quality of life are compared before and after, with no usual-care group. The mortality groups are not alike. The safety test would treat “not significant” as proof of safety.

##### What the trial can tell us once this is fixed

It will give a fair test of whether CLEAR-Line lowers bloodstream infection across all in-center patients, and show how the benefit builds. It is still a small trial. By our rough check it has about an even chance of confirming a 40% reduction that arrives early, and three in four for 50%. If the benefit builds as slowly as in the pilot, the chance is nearer three in ten. **A smaller benefit would probably come out as “not proven,” which would not mean the program failed.** It cannot settle whether the program saves lives.

#### The ten conditions

Each must be in the protocol before randomization. The last column gives the comment number in the enclosed log, where the detail is. These are the class A comments.

|        | **Change to make**                                                                                                                                                                                                                                                                               | **Sections**                                  | **Log**  |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|----------|
| **1**  | **Randomize the six access coordinators, each with both of their facilities, one coordinator per date.** Use six dates in 2027: January 1, February 1, May 1, September 1, October 1, November 1. Drop the region strata. List the permitted orders first, then draw once, with no redraws.      | 4.1, 5.3, 6.4, 13, App. B                     | 1, 2     |
| **2**  | **Make the primary endpoint all bloodstream infections, with any access, per 1,000 in-center patient-months.**                                                                                                                                                                                   | 3, 7.1, 7.2, 9.3                              | 3        |
| **3**  | **Put the “culture first” step at all twelve facilities by August 1, 2026,** and take culture volume out of the model. The rest of the program stays tied to go-live.                                                                                                                            | 6.1, 6.2, 9.3; Toolkit 4                      | 4, 5     |
| **4**  | **Account for the new lab system by its actual date on each courier route:** North March 1, 2027; South July 1, 2027.                                                                                                                                                                            | 6.4, 8.2, 9.3                                 | 6        |
| **5**  | **Let the effect build up.** Estimate it by time since go-live. Make the primary result the average over months 2 to 9.                                                                                                                                                                          | 6.1, 9.3                                      | 7        |
| **6**  | **Take the p-value and the confidence interval from the permitted orders only,** with the coordinator pair as the unit.                                                                                                                                                                          | 9.3, 9.4                                      | 8        |
| **7**  | **Count every facility from its scheduled date.** Do not drop months for low adherence, and do not move late starters back to usual care.                                                                                                                                                        | 9.2                                           | 9        |
| **8**  | **Remove the interim analysis** and test once, at 5%. Keep the safety committee calls.                                                                                                                                                                                                           | 9.1, 9.8, 13, App. B                          | 10       |
| **9**  | **Move the second patient survey from December to August 2027, and replace the analyses** of catheter use, mortality, the survey and access complications with those in the next table. Set the safety margin and use the same complication log at all twelve facilities from September 1, 2026. | 3, 7.3, 8.3, 9.5.1, 9.5.2, 9.5.4, 9.6, App. B | 11 to 14 |
| **10** | **Withdraw the 83% power figure and redo it** for six units, the new endpoint and a gradual effect. A low figure will not by itself hold up payment, since the size of the trial is fixed. We need to know it before the draw.                                                                   | 9.9, synopsis                                 | 15       |

##### The new go-live dates

The order is drawn among VAC‑1 (Yuba City, Marysville), VAC‑2 (Roseville, Lincoln), VAC‑3 (Chico, Oroville), VAC‑4 (Elk Grove, Galt), VAC‑5 (Stockton North, Lodi) and VAC‑6 (Manteca, Tracy).

| **Go-live, 2027**                         | **Who can be drawn**                                                                                                    | **Eight-week notice by**               |
|-------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| **January 1 and February 1**              | VAC‑1, VAC‑3, VAC‑4 or VAC‑5. Lincoln will not start before May 1. The IT freeze at Manteca and Tracy runs to April 30. | November 6 and December 7, 2026        |
| **May 1**                                 | Any coordinator not yet drawn, now including VAC‑2 and VAC‑6                                                            | March 6, 2027                          |
| **September 1, October 1 and November 1** | Any coordinator not yet drawn                                                                                           | July 7, August 6 and September 6, 2027 |

This gives 288 permitted orders (4 × 3 × 4 × 3 × 2 × 1), which is enough for the test to work. Each date needs one crew at one coordinator’s two facilities, so it fits the crew contract and spreads out the surgeon slots. No date falls in a month when the lab changes over. Some facilities still give usual care through October 2027; under v2.1 none do after August. The cost is that the last two coordinators start one and two months later than the current last date, so your managers should hear that before the draw. Other dates would also work if there are six, with exactly two before May 1 and three on each side of the August survey.

#### The analysis we recommend, objective by objective

All the models share four features, called **“the common terms”** in the table: a term for each facility; a term for each calendar month; time since go-live in three bands (months 2 to 3, 4 to 6, and 7 or later), with the go-live month set aside as you planned; and every facility counted from its scheduled date. “Permitted orders” means p-values and confidence intervals come from the 288 possible draws. Secondary 3 and 5 follow from the primary analysis, so their details are class B.

| **Objective**                                      | **Population and denominator**                                                                                                                              | **Model**                                                                                                                              | **Time and clustering**                                                                                                                                         | **What the result can say**                                                                                                                                                          |
|----------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Primary: bloodstream infection (BSI)**           | Every in-center patient, any access. All BSI as counted in 7.1, per 1,000 patient-months.                                                                   | Poisson model of monthly counts, with patient-months as offset, the common terms and a term for the new lab system. No culture volume. | Single result: average over months 2 to 9 (bands weighted 2:3:3). All three bands also shown. Coordinator pair is the unit; permitted orders.                   | Whether the program as a whole, including catheter removal, lowers BSI, and how fast. Rates in catheter patients, per patient-month and per catheter-day, are shown as support only. |
| **Secondary 1: catheter use**                      | Every in-center patient on each month’s census date. A catheter beside a maturing fistula or graft counts, as now.                                          | Logistic model of the monthly proportion with the common terms. Report percentage points.                                              | As primary, using all 16 months, not just the first and last.                                                                                                   | How many fewer patients per 100 use a catheter, and how long that takes. It cannot say whether each removal was right for the patient.                                               |
| **Secondary 2: mortality**                         | Every in-center patient from September 1, 2026 or first treatment, until death, transplant, change to home dialysis or transfer out. Person-months at risk. | Month-by-month survival model with the common terms, age, diabetes and time since starting dialysis.                                   | Each patient counts as usual care until the facility’s go-live and as CLEAR-Line after. Patients are compared within the same calendar month. Permitted orders. | An estimate with its confidence interval. It cannot confirm a realistic reduction, so change “determine whether CLEAR-Line reduces” to “estimate the effect on.”                     |
| **Secondary 3: BSI with hospital admission**       | Every in-center patient, per 1,000 patient-months.                                                                                                          | Primary model.                                                                                                                         | As primary.                                                                                                                                                     | Whether serious infections move the same way as the primary result. About half as many events, so a wider interval.                                                                  |
| **Secondary 4: quality of life and access burden** | Random sample of 40 patients per facility in September 2026 and August 2027. All respondents, including replacements.                                       | Linear mixed model of both waves: change at facilities already live minus change at those not yet live.                                | Both waves in the same month everywhere. Random terms for patient, facility and coordinator, with a correction for only six pairs.                              | Difference in scores after 4 to 8 months of the program, against usual care at the same time. Only a large difference will show clearly.                                             |
| **Secondary 5: IV antimicrobial starts**           | Every in-center patient, per 100 patient-months, as planned.                                                                                                | Primary model without culture volume, as planned, plus the lab term.                                                                   | As primary.                                                                                                                                                     | Whether the program changes IV antimicrobial starts beyond any effect of “culture first,” which all facilities will share.                                                           |
| **Safety: access complications**                   | Every in-center patient, per 100 patient-months. Same log and definitions at all twelve facilities from September 1, 2026.                                  | Rate model with the common terms. Compare the upper 95% confidence limit with a margin fixed before randomization.                     | As primary.                                                                                                                                                     | Either “any increase is smaller than the margin” or “we could not rule out a larger increase.” Never “no increase” because p is above 0.05.                                          |
| **Exploratory: differences between groups**        | As primary. Group patients by access on September 1, 2026 or at first treatment, not by current access, which the program changes.                          | Primary model plus an interaction term for facility size, region or starting access.                                                   | As primary.                                                                                                                                                     | Patterns to follow up, not findings. Region overlaps with the lab change dates.                                                                                                      |

#### Why these changes matter

##### What your pilot shows

These are your pilot figures for Placerville and Jackson combined. The counts are small and there was no comparison group, so we use them only to see what kind of effect to plan for.

|                      | **All BSI (number)** | **All BSI per 1,000 patient-months** | **Catheter BSI per 1,000 catheter-days** | **Patients with a catheter** | **Culture sets per 100 patient-months** |
|----------------------|----------------------|--------------------------------------|------------------------------------------|------------------------------|-----------------------------------------|
| **Before, 6 months** | 19                   | 17.6                                 | 1.75                                     | 30%                          | 2.9                                     |
| **Months 1 to 3**    | 9                    | 16.7                                 | 1.80                                     | 27%                          | 4.6                                     |
| **Months 4 to 6**    | 7                    | 13.0                                 | 1.68                                     | 18%                          | 4.5                                     |
| **Months 7 to 9**    | 3                    | 5.5                                  | 1.00                                     | 13%                          | 4.1                                     |

**The benefit came late, and alongside fewer catheters.** That fits what you said on the April 22 call: it takes most patients a few months to go from referral to having the line out. A model with a single on/off switch compares facilities that have just gone live with facilities that went live long ago, and reads the difference as background change. We put the pilot pattern through the section 9.3 model, leaving out the culture term. For all 16 possible orders it gave a rate ratio between 0.99 and 1.01: no effect.

##### Cultures and the laboratory

**Culture volume is part of the program’s effect, not background.** In your own 24-month history, infections found rise almost one for one with cultures drawn. If CLEAR-Line raises cultures by half, the model expects half as many infections again and credits the program with the gap. Simply dropping the adjustment would hide some of the benefit, because better culturing finds more infections. The fix is to make culturing the same everywhere before the trial starts: two sets before any antibiotic, without waiting for a call. The trial then tests everything else in CLEAR-Line.

We estimate about 350 extra culture sets across the facilities waiting to go live. The award allows local policy changes under \$10,000 in total, so this fits if each set costs less than about \$28, briefing included. Please confirm the cost. Order bottles early, since Placerville ran out twice, and load any order set at Manteca and Tracy before their freeze starts on December 1.

**The lab change is not the same for everyone, so period effects do not cover it.** North moves on March 1 and South on July 1, each in the middle of a study period. In Buttes’s own comparison the new system found 71 true infections where the old one found 60, or 18% more. It also does better when a patient has already had an antibiotic, which is one more reason to have every facility culture first.

##### Dropped months, interim analysis, mortality, survey and safety

**Dropped months.** Only facilities on CLEAR-Line have adherence scores, so the plan would remove months from one side only, and probably the months when the program was struggling. The result would look better than what a typical facility can expect.

**Interim.** By month 8 only the first group has gone live, so the comparison has well under half its final information. Even on the protocol’s own count there are only 225 possible first groups. The smallest p-value is therefore 0.004, and the boundary of 0.003 cannot be crossed. Nor could two crews take all the remaining facilities live at once. Payment 3 depends on your month 8 progress report, not on this analysis.

**Mortality.** The plan restarts the clock at go-live. Many patients would appear in both groups, existing patients would enter the second only if they had survived the first, and the two groups would cover different seasons. The twelve facilities see about 26 deaths a month, so even a 40% fall in all deaths would be hard to confirm.

**Survey.** In December 2027 every facility is on the program, so nothing separates its effect from a year of aging and illness. In August three coordinator pairs will be live and three will not. Mokelumne will move a wave free of charge with 60 days’ notice, so tell them by June 2, 2027.

**Safety.** More fistulas and grafts will mean more access procedures, so some rise in complications is likely. You and the safety committee should decide how large a rise would be acceptable in return for fewer infections, using your past access logs as a guide to the usual level. Coordinators will also log more carefully once the program starts, which is why the same log is needed everywhere from day one.

#### Where this reverses our February review

You accepted every comment in our February review, and three of those changes now need to come out. Our advice to adjust for culture volume was wrong for a program that itself changes culturing. Stratifying by region made sense for twelve separate facilities, but with six coordinators it leaves too few possible orders. We also raised the idea of an interim analysis, and this design cannot support one. We are sorry for the extra work. The permutation test and the categorical calendar terms stay, with months in place of four-month periods.

#### What should stay as it is

- The stepped-wedge design, the twelve facilities, and every facility receiving the program before the end of data collection.

- The open cohort, the exclusions, and counting patients who move at the facility where they dialyze on the census date (5.2).

- The BSI event rule, including the 21-day and one-day windows (7.1), and setting aside the go-live month (4.1).

- The monthly adherence audits. Report them; just do not use them to choose which months count.

- The consent waiver, the data checks and the four safety committee calls.

#### What we assumed

- The coordinator pairs in your March 31 roster will still hold at randomization, and the April 22 agreement on joint go-live stands.

- Lincoln can start on May 1, 2027, and the Manteca and Tracy freeze ends on April 30. If either slips, the facility is still counted from its scheduled date.

- Routine “culture first” is acceptable to your medical staff as usual care. It and the survey date will need an IRB amendment, in place before September 1.

- Our chance-of-success figures are a rough simulation from your surveillance history. They do not replace Mr. Howard’s calculation.

#### Next steps

Please send George Fowler a tracked version 2.2, with the response column of the log filled in, by **Monday, June 1**. This letter is the Fund’s written agreement, under section 3 of Schedule 2 of the award, to the changes it asks for. We will check version 2.2 against the ten conditions so that payment 2 can be released and the draw can go ahead on June 15. If you need longer, the draw can move without delaying September 1, because the first facilities do not need notice until November 6. The class B comments can wait for Mr. Howard’s analysis plan, before data lock at the latest. Class C comments are suggestions.

Thank you for sharing the pilot data and surveillance history. They made this review much more useful.

Sincerely,

\[Name to be added\]

Statistical reviewer, for the Camellia Kidney Health Fund

Enclosure: CLEAR-Line v2.1 comment log (Excel), for Sean Howard
