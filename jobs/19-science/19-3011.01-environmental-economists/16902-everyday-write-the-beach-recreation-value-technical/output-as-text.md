# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPE-24-0311-05\_SMB-Beach-Recreation-Value\_Draft\_2026-03-16.docx

[Open the file](output/CPE-24-0311-05_SMB-Beach-Recreation-Value_Draft_2026-03-16.docx) · Word document, 548 KB

Technical report, Task 5

**Prepared for**

Santa Monica Bay Shoreline Authority

Agreement no. SBSA-24-031

**Prepared by**

Calloway Pryor Environmental, Inc.

601 South Harbor Freeway Plaza, Suite 2300, Los Angeles, CA 90071

V. Kelly, J. Sullivan, J. Rogers

Report no. CPE-24-0311-05

March 2026

**DRAFT**

#### Executive summary

The Santa Monica Bay Shoreline Authority pays for projects that keep polluted runoff off twelve public beaches, from Leo Carrillo to Torrance. This report gives dollar values for two things the Authority has had no current local figures for: what residents lose when a beach is closed, and what they gain when there are fewer “posting days”, the days when a beach has a bacteria warning or is closed. The report does not look at what projects cost.

We surveyed 2,118 Los Angeles County adults about their day trips to the beach in summer 2024. Nobody buys a ticket to the beach, but people pay to get there in driving, parking and time. How far they travel, and which beach they choose, shows what a trip is worth to them. See Table 1.

| **Question**                                                                      | **Best estimate** | **95% interval**           |
|-----------------------------------------------------------------------------------|-------------------|----------------------------|
| Day trips by county adults to the Bay beaches and two beaches nearby              | 27.0 million      | 25.5 to 29.4 million       |
| Loss per trip that can no longer be made, if one Bay beach is closed              | About \$18        | \$15.90 to \$20.40         |
| Loss if all twelve Bay beaches were closed all summer                             | \$567.7 million   | \$510.4 to \$649.7 million |
| Gain per trip from one fewer posting day in the month                             | \$0.37            | \$0.00 to \$0.73           |
| Scenario A: loss if Dockweiler is closed for 14 days in July                      | \$6.4 million     | \$5.0 to \$8.0 million     |
| Scenario B: gain if posting days are halved at the four Bay beaches with the most | \$15.0 million    | \$0.1 to \$30.8 million    |
| Scenario C: gain if no Bay beach has over two posting days a month                | \$35.0 million    | \$0.3 to \$73.1 million    |

Table 1. Main results, summer 2024 (June to September), in 2024 dollars

Note: The 95% interval is the range of values consistent with our data, given that we surveyed a sample and not everyone. The per-trip range runs from the lowest to the highest limit for any one Bay beach.

- **The gains from fewer posting days are very uncertain.** The ranges are wide. They run from almost nothing to about twice the best estimate. Our data suggest that people respond to postings but do not pin down how much.

- **About \$18 a trip does not mean all beaches are equal.** It is what a person loses by having to go somewhere else or stay home. Busy beaches lose far more in total: \$72.6 million (95% interval \$59.9 million to \$85.9 million) for a summer at Venice, against \$15.5 million (\$11.2 million to \$21.3 million) at Topanga.

- **Beach-by-beach losses cannot be added up.** Each assumes the other beaches stay open.

- **The value put on travel time matters most.** We use one-third of the hourly wage. At zero, the loss per trip at Santa Monica falls from \$18.30 to \$6.50; at one-half of the wage it rises to \$25.20.

- **These are not health costs.** A posting is a warning, not a case of illness. The figures also leave out visitors from outside the county, children, overnight trips, business income and the value of wildlife and habitat. They should not be multiplied by lifeguard attendance counts.

- **Dollar totals are more likely too high than too low.** The people who answered seem to go to the beach somewhat more than those who did not.

- **The figures describe summer 2024,** before the January 2025 Palisades Fire changed conditions at Will Rogers and Topanga in particular.

#### Contents

[Executive summary [2](#executive-summary)](#executive-summary)

[1 Introduction [4](#introduction)](#introduction)

[1.1 Purpose [4](#purpose)](#purpose)

[1.2 Study area [4](#study-area)](#study-area)

[1.3 Questions and terms [5](#questions-and-terms)](#questions-and-terms)

[2 Survey and data [5](#survey-and-data)](#survey-and-data)

[2.1 Sample design and response [5](#sample-design-and-response)](#sample-design-and-response)

[2.2 Weighting and nonresponse [6](#weighting-and-nonresponse)](#weighting-and-nonresponse)

[2.3 Travel cost [6](#travel-cost)](#travel-cost)

[2.4 Posting data [7](#posting-data)](#posting-data)

[2.5 Trip-taking [7](#trip-taking)](#trip-taking)

[3 Model [8](#model)](#model)

[3.1 The approach in words [8](#the-approach-in-words)](#the-approach-in-words)

[3.2 The model in equations [8](#the-model-in-equations)](#the-model-in-equations)

[3.3 Separating posting days from everything else about a beach [9](#separating-posting-days-from-everything-else-about-a-beach)](#separating-posting-days-from-everything-else-about-a-beach)

[3.4 From choices to dollars [9](#from-choices-to-dollars)](#from-choices-to-dollars)

[4 Results [9](#results)](#results)

[4.1 Model estimates [9](#model-estimates)](#model-estimates)

[4.2 The value of one fewer posting day [10](#the-value-of-one-fewer-posting-day)](#the-value-of-one-fewer-posting-day)

[4.3 Who responds to postings [10](#who-responds-to-postings)](#who-responds-to-postings)

[5 Value of access [11](#value-of-access)](#value-of-access)

[5.1 Each beach [11](#each-beach)](#each-beach)

[5.2 Why every beach comes out near \$18 a trip [11](#why-every-beach-comes-out-near-18-a-trip)](#why-every-beach-comes-out-near-18-a-trip)

[5.3 All Bay beaches together, and why the rows do not add up [12](#all-bay-beaches-together-and-why-the-rows-do-not-add-up)](#all-bay-beaches-together-and-why-the-rows-do-not-add-up)

[6 Scenarios [12](#scenarios)](#scenarios)

[6.1 Scenario A: Dockweiler closed for 14 days in July [13](#scenario-a-dockweiler-closed-for-14-days-in-july)](#scenario-a-dockweiler-closed-for-14-days-in-july)

[6.2 Scenarios B and C: fewer posting days [13](#scenarios-b-and-c-fewer-posting-days)](#scenarios-b-and-c-fewer-posting-days)

[7 Sensitivity and limits [13](#sensitivity-and-limits)](#sensitivity-and-limits)

[7.1 The value of travel time [13](#the-value-of-travel-time)](#the-value-of-travel-time)

[7.2 Other assumptions [14](#other-assumptions)](#other-assumptions)

[7.3 Limits of the study [15](#limits-of-the-study)](#limits-of-the-study)

[7.4 Reading the results after the Palisades Fire [15](#reading-the-results-after-the-palisades-fire)](#reading-the-results-after-the-palisades-fire)

[7.5 How the figures should and should not be used [15](#how-the-figures-should-and-should-not-be-used)](#how-the-figures-should-and-should-not-be-used)

[References [16](#references)](#references)

[Appendix A Full model estimates [17](#appendix-a-full-model-estimates)](#appendix-a-full-model-estimates)

[Appendix B Survey questionnaire [19](#appendix-b-survey-questionnaire)](#appendix-b-survey-questionnaire)

#### 1 Introduction

##### 1.1 Purpose

The Santa Monica Bay Shoreline Authority (the Authority) is a joint powers authority of the County and the cities that border the Bay. It pays for projects that keep polluted runoff off the beaches, mainly diversions that send dry-weather flow from storm drains to the sewer, and for replacing aging outfall structures. It will adopt its 2027–2031 capital plan in autumn 2026. Staff can estimate what projects cost, but they have had no current local figures for what beach users gain when a beach has fewer warnings, or lose when one is closed.

This report supplies those figures. It covers benefits and losses to beach users only. It does not compare them with project costs, which the Authority will do in the capital plan. Section 3 sets out the model for the Technical Advisory Committee. The other sections can be read without it.

##### 1.2 Study area

The Authority’s area runs from Leo Carrillo in the north to Torrance in the south and takes in twelve public beaches (“Bay beaches”). We also include Cabrillo and Long Beach City beaches. They are outside the Authority’s area, but people who use the Bay can go there instead. Figure 1 shows all fourteen.

(picture: Map of the 14 beaches by latitude and longitude. Twelve Bay beaches run from Leo Carrillo in the northwest to Torrance in the south; Cabrillo and Long Beach City lie to the southeast. Larger circles mean more posting days. Santa Monica has the most (54), then Malibu Surfrider (51), Redondo (45) and Cabrillo (45). Zuma has the fewest (3).)

Figure 1. The fourteen beaches, with posting days from June to September 2024 in parentheses. The line joins the Bay beaches in order and is not a surveyed coastline.

##### 1.3 Questions and terms

The report answers five questions. How many day trips do county adults make, and to which beaches (Section 2)? What is one fewer posting day worth to them (Section 4)? What do they lose if one beach, or every Bay beach, is closed (Section 5)? What are the gains and losses in three scenarios agreed with the Authority (Section 6)? How far do the answers depend on our assumptions (Section 7)? Four terms recur:

- **Trip:** one adult’s day trip from home to one of the fourteen beaches, with no night away.

- **Season:** June 1 to September 30, 2024 (122 days). All dollars are 2024 dollars.

- **Posting day:** a day when any sampling station on the beach was posted with a bacteria warning or closed.

- **Trip displaced:** a trip that would have gone to a beach that is now closed. The person goes to another beach or does not go at all.

#### 2 Survey and data

##### 2.1 Sample design and response

Fieldline Survey Research drew a random sample of Los Angeles County home addresses and ran the survey in English and Spanish. There were four waves. Each went to 3,400 new addresses and asked about the calendar month just ended: June, July, August or September 2024. Households received a mailed invitation to a web survey with \$5 enclosed, a paper questionnaire if they had not answered after three weeks, and \$15 on completion. The adult with the next birthday answered. The main question (Q5; see Appendix B) was a table of day trips to each of the fourteen beaches.

Table 2 shows the outcome. We received 2,214 completed questionnaires, a response rate of 18%. We removed 96 with incomplete trip tables, home locations that could not be placed on a map, or inconsistent answers. That leaves 2,118 respondents.

|                             | **June**  | **July**  | **August** | **September** | **Total**   |
|-----------------------------|-----------|-----------|------------|---------------|-------------|
| Addresses mailed            | 3,400     | 3,400     | 3,400      | 3,400         | 13,600      |
| Undeliverable or ineligible | 285       | 295       | 292        | 298           | 1,170       |
| Completed questionnaires    | 556       | 571       | 547        | 540           | 2,214       |
| of which web / paper        | 389 / 167 | 407 / 164 | 391 / 156  | 384 / 156     | 1,571 / 643 |
| Removed in cleaning         | 25        | 24        | 23         | 24            | 96          |
| **Analysis sample**         | **531**   | **547**   | **524**    | **516**       | **2,118**   |
| Response rate (%)           | 17.8      | 18.4      | 17.6       | 17.4          | 17.8        |

Table 2. Survey response by wave

Source: Fieldline Survey Research; project data. Note: Response rate = completed ÷ (mailed − undeliverable − ineligible).

##### 2.2 Weighting and nonresponse

Before weighting, the sample is older, better off and less Hispanic than the county (Table 3). We raked the weights, which means adjusting them step by step until the sample matches Census Bureau totals for age, household income, children at home, ethnicity and region. The weights run from 0.41 to 3.85. They raise the variance of the estimates by about 22% (a design effect of 1.22).

| **Characteristic**                              | **Unweighted** | **Weighted** | **County target** |
|-------------------------------------------------|----------------|--------------|-------------------|
| Age 18–34                                       | 23.5           | 30.5         | 30.5              |
| Age 35–54                                       | 37.1           | 35.0         | 35.0              |
| Age 55 and over                                 | 39.4           | 34.5         | 34.5              |
| Household income under \$60,000                 | 25.7           | 34.5         | 34.5              |
| Household income \$60,000–\$124,999             | 36.4           | 33.5         | 33.5              |
| Household income \$125,000 or more              | 37.9           | 32.0         | 32.0              |
| Child under 12 at home                          | 26.7           | 29.0         | 29.0              |
| Hispanic or Latino                              | 30.5           | 46.0         | 46.0              |
| Usually enters the water (Q8)                   | 41.5           | 42.6         | none              |
| Took at least one beach trip in reference month | 43.4           | 44.0         | none              |

Table 3. Respondents before and after weighting (percent of adults)

Source: Survey. Targets: American Community Survey 2019–2023, adults in households. Note: n = 2,118. Eight regions of the county were also matched. The last two rows were not used in weighting.

With a response rate of 18%, those who answered may differ from those who did not in ways that weighting cannot fix. To check, Fieldline mailed a one-question postcard to 1,200 nonrespondents, and 187 (16%) replied. Of these, 36% had made a beach trip in the reference month, against 43% of our respondents (44% after weighting). The gap is about two standard errors. We made no adjustment for it. It suggests that our trip totals, and every dollar total built on them, are more likely too high than too low. It does not bear on the per-trip values in the same way, because those rest on how people trade cost against beaches, not on how many people go.

##### 2.3 Travel cost

The “price” of a trip is what it costs one adult to make it. For each respondent and each beach we calculate

*TC*_(nj) = (0.286 × *miles*_(nj) + *parking*_(j)) / *adults*_(n) + (1/3) × (*income*_(n) / 2,080) × *hours*_(nj) (1)

where miles and hours are for the round trip. The 28.6 cents a mile covers fuel (18.6 cents) and maintenance and tires (10.0 cents). Vehicle and parking costs are shared among the adults who usually travel together (1.93 on average). Travel time is valued at one-third of the hourly wage, taken as household income divided by 2,080 hours. One-third is the usual convention (Cesario 1976; Parsons 2017), but it is a judgment, and Section 7.1 shows what changes with it. Distances and times come from road network software, from the home block group to the main parking lot, leaving at 10 a.m. on a Saturday. Everyone is treated as driving; 4% said they usually come by bus, bike or on foot.

The average trip taken costs \$32.10: \$6.90 for the vehicle, \$5.50 for parking and \$19.70 for time. Time is about 60% of the total, which is why its value matters so much to the results.

##### 2.4 Posting data

The County posts a warning sign when a water sample exceeds a state bacteria standard (for enterococcus, 104 per 100 mL in a single sample). The beach stays open. The County closes a beach after a sewage release, and water contact is then prohibited. From the County’s ocean water log we counted posting days for each beach and month (Table 4). The Bay beaches had 273 between them in the season, and four of them, Santa Monica, Malibu Surfrider, Redondo and Topanga, had 187 of these. The counts also move from month to month at the same beach: Santa Monica had 8 in August and 19 in July.

|                  |                              | **Posting days, 2024** |         |         |         |            |                     |                        |                                    |
|------------------|------------------------------|------------------------|---------|---------|---------|------------|---------------------|------------------------|------------------------------------|
| **Beach**        | **Parking, summer day (\$)** | **Jun**                | **Jul** | **Aug** | **Sep** | **Season** | **Trips in sample** | **Mean one-way miles** | **Mean travel cost (\$ per trip)** |
| Leo Carrillo     | 12                           | 2                      | 0       | 3       | 1       | 6          | 18                  | 44.7                   | 44.60                              |
| Zuma             | 12                           | 0                      | 1       | 0       | 2       | 3          | 65                  | 40.4                   | 44.10                              |
| Malibu Surfrider | 13                           | 14                     | 9       | 17      | 11      | 51         | 42                  | 30.6                   | 36.30                              |
| Topanga          | 10                           | 11                     | 5       | 8       | 13      | 37         | 60                  | 26.0                   | 33.90                              |
| Will Rogers      | 12                           | 6                      | 9       | 2       | 7       | 24         | 105                 | 21.5                   | 32.00                              |
| Santa Monica     | 12                           | 12                     | 19      | 8       | 15      | 54         | 224                 | 20.0                   | 34.40                              |
| Venice           | 11                           | 3                      | 7       | 1       | 5       | 16         | 272                 | 19.8                   | 32.60                              |
| Dockweiler       | 10                           | 4                      | 2       | 9       | 3       | 18         | 157                 | 19.4                   | 30.60                              |
| Manhattan        | 9                            | 1                      | 3       | 0       | 2       | 6          | 255                 | 18.4                   | 30.90                              |
| Hermosa          | 8                            | 2                      | 0       | 4       | 1       | 7          | 182                 | 20.1                   | 30.70                              |
| Redondo          | 8                            | 13                     | 6       | 10      | 16      | 45         | 126                 | 18.1                   | 29.30                              |
| Torrance         | 8                            | 1                      | 2       | 0       | 3       | 6          | 103                 | 20.1                   | 28.70                              |
| Cabrillo         | 6                            | 10                     | 16      | 12      | 7       | 45         | 52                  | 27.7                   | 32.90                              |
| Long Beach City  | 6                            | 8                      | 4       | 12      | 6       | 30         | 155                 | 21.5                   | 29.20                              |
| **All fourteen** |                              | **87**                 | **83**  | **86**  | **92**  | **348**    | **1,816**           | **21.5**               | **32.10**                          |

Table 4. Beaches in the study

Source: County ocean water log; survey; model results, run v4. Note: Cabrillo and Long Beach City are outside the Authority’s area. Sample trips are unweighted. Miles and cost are weighted means over trips taken.

##### 2.5 Trip-taking

We estimate that county adults made 27.0 million day trips to the fourteen beaches in the season (95% interval 25.5 million to 29.4 million), or about 3.5 per adult. Of these, 23.8 million went to Bay beaches. Venice (3.9 million), Manhattan (3.7 million) and Santa Monica (3.1 million) drew 45% of the Bay total. July was the busiest month: 49% of adults made at least one trip, against 46% in June, 46% in August and 36% in September. The average number of trips per adult was 0.81 in June, 1.11 in July, 0.97 in August and 0.62 in September. The average trip was 21.5 miles and 47 minutes each way. Trips to beaches outside the county were 6% of all day trips reported. They are not in the model, where a day at one of them counts as a day with no trip.

#### 3 Model

##### 3.1 The approach in words

Nobody pays a market price for a beach day, so we infer its value from what people give up to get there. This is the travel cost method (Parsons 2017). Someone who passes a nearby beach to reach a more distant one shows that the second is worth at least the extra cost. A random utility model turns many such choices into numbers. It assumes each person picks the option that is best for them, and treats the part of their reasons we cannot see as random (McFadden 1974). Models of this kind have been used to value beach water quality in Boston (Bockstael et al. 1987), beaches in San Diego County (Lew and Larson 2005) and shoreline trips lost to an oil spill (English et al. 2018).

Our model has two linked choices for each day of the month: whether to take a trip and, if so, to which of the fourteen beaches. This is a repeated nested logit (Morey et al. 1993). “Nested” means that two beaches can be closer substitutes for each other than a beach and staying home. We model both choices because a closure does two things: it moves some trips to other beaches and stops others altogether.

##### 3.2 The model in equations

For person *n*, beach *j* and month *m*, the utility of a trip to beach *j* (its worth to the person, in model units) is

*V*_(njm) = *α*_(j) + *β*_(c) *TC*_(nj) + *β*_(q) *PD*_(jm) (2)

where *α*_(j) is a constant for the beach, *TC*_(nj) is travel cost from equation (1) and *PD*_(jm) is the number of posting days. The utility of taking a trip at all, relative to staying home (set to zero), is

*U*_(nm) = *γ*′*z*_(nm) + *λ* ln \[ Σ_(j) exp(*V*_(njm) / *λ*) \], *j* = 1, …, 14 (3)

where *z*_(nm) holds month, age, income, child at home and whether the person usually enters the water. The nesting parameter *λ* lies between 0 and 1; at 1 there is no nesting. The probability of a trip on a given day, and of beach *j* given a trip, are

*P*_(nm) = exp(*U*_(nm)) / \[1 + exp(*U*_(nm))\] and *P*_(j\|nm) = exp(*V*_(njm) / *λ*) / Σ_(k) exp(*V*_(nkm) / *λ*) (4)

Each person has as many choice occasions as the month has days, *D*_(m) (30 or 31). With *y*_(nj) trips to beach *j*, *Y*_(n) trips in all and survey weight *w*_(n), we choose the coefficients that maximize the weighted log-likelihood

*LL* = Σ_(n) *w*_(n) { Σ_(j) *y*_(nj) ln(*P*_(nm) *P*_(j\|nm)) + (*D*_(m) − *Y*_(n)) ln(1 − *P*_(nm)) } (5)

Standard errors are robust and clustered by respondent. We estimate three versions. **Model 1** covers the choice of beach only (a conditional logit), for people who took trips; it checks the site-choice part. **Model 2** is the full model above and is the one we report. **Model 3** lets the posting effect differ for people who enter the water and people with a child under 12. It shows who is behind the Model 2 average and is not used for the scenarios.

##### 3.3 Separating posting days from everything else about a beach

Beaches differ in many ways we did not measure, and a popular beach can also have many postings. Santa Monica has the most posting days in the Bay and the third most trips. A model that ignored this would confuse the two. We therefore give every beach its own constant *α*_(j) (Murdock 2006), measured relative to Santa Monica. The constants absorb everything about a beach that holds still over the summer: sand, waves, pier, facilities and usual water quality. The month terms in equation (3) absorb changes in beach-going that are common to the whole county.

What is left to estimate *β*_(q) is the change in posting days from month to month at the same beach. In effect the model asks whether people chose a beach less in the months when it had more postings than usual. Two cautions follow. If something else changed at one beach in the same month as its postings, such as an event or a parking closure, the constants cannot remove it. And the posting effect rests on only 56 beach-month counts (14 beaches × 4 months), while our standard errors allow for repeated choices by one person but not for shocks shared by everyone at one beach in one month. The true uncertainty may be larger than we show.

##### 3.4 From choices to dollars

For a change from state 0 to state 1, the value per person per day (Small and Rosen 1981), and the season total, are

*CV*_(nm) = { ln\[1 + exp(*U*¹_(nm))\] − ln\[1 + exp(*U*⁰_(nm))\] } / (−*β*_(c)) (6)

*W* = *N* × Σ_(m) *D*_(m) × mean(*CV*_(nm)) (7)

where the mean in equation (7) is the weighted mean over respondents and *N* is 7.71 million adults. A closed beach is dropped from the sums in equations (3) and (4). Losses are shown as positive numbers. Two special cases help in reading the results:

*WTP*_(q) = *β*_(q) / *β*_(c) and loss per trip displaced ≈ *λ* / (−*β*_(c)) (8)

The first is willingness to pay per trip for one fewer posting day in that month at the beach visited. The second is the limit for closing one beach with a small share of trips. It does not depend on which beach closes, a point we return to in Section 5.2. The 95% intervals come from 1,000 random draws of the Model 2 coefficients (Krinsky and Robb 1986). They cover estimation error only. They do not cover the choice of time value or nonresponse.

#### 4 Results

##### 4.1 Model estimates

Table 5 gives the main coefficients; Appendix A (Table A-1) has the full set. In Model 2 the travel cost coefficient is negative and tightly estimated: people avoid cost. The posting coefficient is also negative. It is significant at the 5% level, but only just (*p* = 0.040). The nesting parameter is 0.663 and significantly below 1 (*t* = 4.91), which supports the nested form. Trips are more frequent in July, at higher incomes and among people who enter the water, and less frequent at age 55 and over.

| **Variable**                            | **Model 1**      | **Model 2 (reported)** | **Model 3**      |
|-----------------------------------------|------------------|------------------------|------------------|
| Travel cost (\$)                        | −0.0579 (0.0034) | −0.0371 (0.0031)       | −0.0371 (0.0031) |
| Posting days in month                   | −0.0209 (0.0099) | −0.0137 (0.0067)       | −0.0007 (0.0079) |
| Posting days × usually enters the water | –                | –                      | −0.0180 (0.0074) |
| Posting days × child under 12 at home   | –                | –                      | −0.0115 (0.0079) |
| Nesting parameter (λ)                   | –                | 0.6629 (0.0686)        | 0.6603 (0.0686)  |
| Beach constants                         | 13               | 13                     | 13               |
| Respondents / trips                     | 919 / 1,816      | 2,118 / 1,816          | 2,118 / 1,816    |
| Log pseudo-likelihood                   | −4,407.7         | −12,409.0              | −12,403.1        |

Table 5. Main model estimates (standard errors in parentheses)

Source: Model results, run v4. Note: Model 1 covers site choice only, so its log-likelihood cannot be compared with the others. Divide Model 2 and 3 coefficients by λ to compare them with Model 1.

Model 1 supports the site-choice part. Divided by *λ*, the Model 2 coefficients are −0.0559 for travel cost and −0.0206 for posting days. Model 1, which uses trip-takers only, gives −0.0579 and −0.0209.

##### 4.2 The value of one fewer posting day

Willingness to pay is **\$0.37 per trip for one fewer posting day in the month at the beach visited** (95% interval \$0.00 to \$0.73). This interval is wide. It runs from less than one cent to about twice the estimate. The data indicate that people respond to postings, but not precisely how much.

The unit matters. The figure is not the cost of a day when a beach is posted. It applies to every trip to that beach in that month. As an illustration, if a beach has 100,000 trips in a month, one fewer posting day in that month is worth about \$37,000, and the interval runs from under \$1,000 to about \$73,000.

##### 4.3 Who responds to postings

Model 3 splits the average (Figure 2; Table A-2). People who enter the water (43% of adults) respond most, at \$0.50 per trip without a young child at home and \$0.81 with one. For people who stay out of the water the intervals include zero. The two added terms are jointly significant (Wald test, *p* = 0.017), though the term for a young child is not significant on its own (*p* = 0.143). All these intervals are wide.

(picture: Dot chart of willingness to pay per trip for one fewer posting day, with 95% intervals. All adults \$0.37 (\$0.00 to \$0.73). Enters water with child under 12, \$0.81 (\$0.36 to \$1.36). Enters water, no child, \$0.50 (\$0.12 to \$0.88). Stays out with child, \$0.33 (minus \$0.14 to \$0.85). Stays out, no child, \$0.02 (minus \$0.38 to \$0.44).)

Figure 2. Willingness to pay per trip for one fewer posting day in the month. Lines show 95% intervals.

#### 5 Value of access

##### 5.1 Each beach

Table 6 and Figure 3 show what county adults would lose if one beach were closed for the whole season while the other thirteen stayed open. The season loss runs from \$5.5 million at Leo Carrillo (95% interval \$3.3 million to \$9.3 million) to \$72.6 million at Venice (\$59.9 million to \$85.9 million). The differences come from how many trips each beach draws. The loss per trip displaced is close to \$18 everywhere.

| **Beach closed**           | **Trips in season (million)** | **Season loss (\$ million)** | **95% interval (\$ million)** | **Loss per trip displaced (\$)** | **95% interval (\$ per trip)** |
|----------------------------|-------------------------------|------------------------------|-------------------------------|----------------------------------|--------------------------------|
| Leo Carrillo               | 0.30                          | \$5.5                        | \$3.3 to \$9.3                | \$18.00                          | \$15.90 to \$19.90             |
| Zuma                       | 0.99                          | \$17.9                       | \$13.1 to \$24.1              | \$18.10                          | \$16.10 to \$20.00             |
| Malibu Surfrider           | 0.69                          | \$12.4                       | \$8.5 to \$18.4               | \$18.00                          | \$16.00 to \$20.00             |
| Topanga                    | 0.86                          | \$15.5                       | \$11.2 to \$21.3              | \$18.00                          | \$16.00 to \$20.00             |
| Will Rogers                | 1.58                          | \$28.7                       | \$22.2 to \$36.5              | \$18.10                          | \$16.10 to \$20.10             |
| Santa Monica               | 3.13                          | \$57.4                       | \$46.2 to \$69.5              | \$18.30                          | \$16.30 to \$20.30             |
| Venice                     | 3.94                          | \$72.6                       | \$59.9 to \$85.9              | \$18.40                          | \$16.40 to \$20.40             |
| Dockweiler                 | 2.31                          | \$42.1                       | \$33.8 to \$51.2              | \$18.20                          | \$16.10 to \$20.10             |
| Manhattan                  | 3.67                          | \$67.4                       | \$54.5 to \$81.0              | \$18.40                          | \$16.40 to \$20.30             |
| Hermosa                    | 2.87                          | \$52.4                       | \$42.4 to \$65.3              | \$18.30                          | \$16.20 to \$20.20             |
| Redondo                    | 1.81                          | \$32.8                       | \$26.1 to \$41.6              | \$18.10                          | \$16.10 to \$20.10             |
| Torrance                   | 1.62                          | \$29.4                       | \$21.9 to \$37.3              | \$18.10                          | \$16.10 to \$20.10             |
| **All twelve Bay beaches** | **23.77**                     | **\$567.7**                  | **\$510.4 to \$649.7**        | **\$23.90**                      | **\$21.70 to \$26.50**         |
| Cabrillo                   | 0.78                          | \$14.0                       | \$10.0 to \$19.4              | \$18.00                          | \$15.90 to \$20.00             |
| Long Beach City            | 2.48                          | \$45.6                       | \$36.1 to \$55.5              | \$18.40                          | \$16.40 to \$20.30             |

Table 6. Loss if a beach is closed all season (2024 dollars)

Source: Model results, run v4. Note: Single-beach rows do not add up to the all-Bay row (Section 5.3), in which Cabrillo and Long Beach City (outside the Authority’s area) stay open.

##### 5.2 Why every beach comes out near \$18 a trip

This does not mean that Venice is worth the same as Topanga. The per-trip figure is not the value of the beach. It is what one person loses when that beach is closed and they have to go to their next choice or do something else. Think of a grocery store that closes for the day. Its customers do not lose the value of their groceries. They lose the difference between that store and the next best one.

With thirteen other beaches open, our model puts that difference at about the same amount whichever beach closes. This comes from the form of the model, which uses one average for how readily people switch: equation (8) gives \$17.90 for any small beach. It is not a finding that all beaches are equally good. The real difference between beaches is in how many people choose them. Venice draws 3.9 million trips a season and Topanga 0.9 million, so closing Venice costs \$72.6 million and closing Topanga \$15.5 million (Figure 3; intervals in Table 6).

(picture: Bar chart of season loss by beach in million 2024 dollars, with 95% intervals: Venice 72.6, Manhattan 67.4, Santa Monica 57.4, Hermosa 52.4, Long Beach City 45.6, Dockweiler 42.1, Redondo 32.8, Torrance 29.4, Will Rogers 28.7, Zuma 17.9, Topanga 15.5, Cabrillo 14.0, Malibu Surfrider 12.4, Leo Carrillo 5.5.)

Figure 3. Season loss if one beach is closed and the other thirteen stay open.

##### 5.3 All Bay beaches together, and why the rows do not add up

If all twelve Bay beaches were closed for the season, county adults would lose \$567.7 million (95% interval \$510.4 million to \$649.7 million), or \$23.90 per trip displaced (\$21.70 to \$26.50). The twelve single-beach losses add up to only \$434.1 million. The all-Bay loss is 31% larger because each single-beach figure assumes the other beaches are there to go to. When they all close, the nearby alternatives go too, and each lost trip hurts more.

The same holds for part of the coast. Adding the figures for a city’s own beaches would understate the loss if they closed together. We have not run the model for any group smaller than all twelve.

#### 6 Scenarios

The three scenarios were agreed with the Authority in November 2025. Table 7 and Figure 4 give the results. All are for one season and for county adults only. The gains in B and C are gross: project costs are not part of this study.

| **Scenario and measure**                                        | **Estimate** | **95% interval**   |
|-----------------------------------------------------------------|--------------|--------------------|
| **A. Dockweiler closed for 14 days in July:** loss (\$ million) | \$6.4        | \$5.0 to \$8.0     |
| Trips displaced (million)                                       | 0.35         | 0.28 to 0.43       |
| of which not taken at all                                       | 0.23         | 0.16 to 0.29       |
| of which moved to another beach                                 | 0.13         | 0.08 to 0.19       |
| Loss per trip displaced (\$)                                    | \$18.20      | \$16.10 to \$20.20 |
| **B. Posting days halved at four beaches:** gain (\$ million)   | \$15.0       | \$0.1 to \$30.8    |
| Added trips, all beaches (million)                              | 0.53         | 0.01 to 1.08       |
| **C. At most two posting days a month:** gain (\$ million)      | \$35.0       | \$0.3 to \$73.1    |
| Added trips, all beaches (million)                              | 1.24         | 0.01 to 2.58       |

Table 7. Scenario results (2024 dollars)

Source: Model results, run v4. Note: The intervals for B and C are wide. Parts may not add to totals because of rounding.

(picture: Bar chart of scenario results in million 2024 dollars with 95% intervals. A, loss 6.4 (5.0 to 8.0). B, gain 15.0 (0.1 to 30.8). C, gain 35.0 (0.3 to 73.1). The intervals for B and C run from almost zero to about twice the estimate.)

Figure 4. Scenario results. The intervals for B and C start close to zero.

##### 6.1 Scenario A: Dockweiler closed for 14 days in July

Fourteen days is close to what a large sewage release would cause. Other beaches stay open and posting days do not change. The loss is \$6.4 million (95% interval \$5.0 million to \$8.0 million). It comes from 0.35 million trips that could not be made to Dockweiler. About 64% of them are not taken at all and 36% move to another beach. The model treats the 14 days like any others in July, so a closure over a holiday weekend could cost more.

##### 6.2 Scenarios B and C: fewer posting days

Scenario B halves posting days in every month at the four Bay beaches with the most: Santa Monica, Malibu Surfrider, Redondo and Topanga. The Bay total falls from 273 to 179.5. The gain is \$15.0 million (95% interval \$0.1 million to \$30.8 million). Scenario C limits every Bay beach to two posting days in any month and leaves months already at or below two as they are. The Bay total falls to 78. The gain is \$35.0 million (95% interval \$0.3 million to \$73.1 million).

**These intervals are wide.** They run from almost nothing to about twice the central figure, so neither central figure should be quoted without its range. B and C overlap, so their gains should not be added together.

#### 7 Sensitivity and limits

##### 7.1 The value of travel time

The wage share used for travel time matters more than any other choice we made. Figure 5 and Table 8 show the model re-run with time valued at zero and at one-half of the wage. At zero, the loss per trip displaced at Santa Monica falls by about two-thirds, from \$18.30 to \$6.50, and willingness to pay for one fewer posting day falls from \$0.37 to \$0.11. At one-half, both rise by a little over a third, to \$25.20 and \$0.51. The season loss for Santa Monica moves from \$57.4 million to \$20.4 million or \$78.8 million. Both are outside the 95% interval for our reported estimate (\$46.2 million to \$69.5 million), because the interval does not cover this choice. The posting values keep their own wide intervals in every run.

(picture: Two bar charts against the value of travel time. Loss per trip displaced at Santa Monica: \$6.50 at zero, \$18.30 at one-third of the wage (reported), \$25.20 at one-half. Willingness to pay per trip for one fewer posting day: \$0.11, \$0.37 and \$0.51.)

Figure 5. Main per-trip results under three values of travel time.


… (the rest is in the original file)

## TAC\_comments\_2026-02-20.docx

[Open the file](output/TAC_comments_2026-02-20.docx) · Word document, 39 KB

#### Technical Advisory Committee comments: beach recreation value study

Santa Monica Bay Shoreline Authority, Agreement SBSA-24-031, Task 5. Comments on the results presentation of 12 February 2026, collected by Walter Nakamura, 20 February 2026.

Consultant: please complete the last two columns and return with the draft report. Give the section of the report where each point is covered.

| **No.** | **Reviewer** | **Comment**                                                                                                                                                     | **Consultant response**                                                                                                                                                                                                                                                                                                                                                                                            | **Report section**                                  |
|---------|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| 1       | PW           | Beaches differ in many ways you did not measure. Please explain, in the report, how you separate the effect of posting days from everything else about a beach. | Agreed. Every beach has its own constant in the model, which absorbs whatever stays the same over the summer: sand, waves, pier, facilities and usual water quality. The posting effect therefore comes from month-to-month changes at the same beach. Section 3.3 also says what this cannot rule out.                                                                                                            | 3.3; run S7 in 7.2                                  |
| 2       | PW           | The value of travel time is a judgment. Show how the main results change with it, in the body of the report and not only in an appendix.                        | Done, in the body of the report. With time valued at zero instead of one-third of the wage, the loss per trip displaced at Santa Monica falls from \$18.30 to \$6.50 and willingness to pay for one fewer posting day from \$0.37 to \$0.11. At one-half of the wage they rise to \$25.20 and \$0.51. The scenarios were not re-run; Section 7.1 says how we expect them to move.                                  | 7.1 (Figure 5, Table 8); also the executive summary |
| 3       | PW           | The interval on the posting result is wide. Say so plainly wherever the dollar benefit of reduced postings is quoted, including the executive summary.          | Agreed. The report says so wherever the benefit is quoted. The gain is \$15.0 million in Scenario B (95% interval \$0.1 million to \$30.8 million) and \$35.0 million in Scenario C (\$0.3 million to \$73.1 million): almost nothing to about twice the estimate. We also report that the posting effect is not significant at the 5% level in three of the seven sensitivity runs.                               | Executive summary; 4.2; 4.3; 6.2; 7.2; 7.5          |
| 4       | JG           | A posting is a warning, not a case of illness. Please do not let readers take these figures as the health cost of poor water quality. State what is left out.   | Agreed. The report says that a posting is a warning and that the figures are not health costs. Medical costs and lost work from illness, local business revenue and ecological value are left out, as are visitors from outside the county, children and overnight trips.                                                                                                                                          | Executive summary; 7.3; 7.5                         |
| 5       | JG           | What was the response rate, and how do you know the people who answered are like the people who did not?                                                        | The response rate was 18% (2,214 completed questionnaires). Those who did not answer seem to go to the beach somewhat less: in a postcard check (187 replies), 36% had been in the month, against 43% of our respondents. We weighted the sample to county totals but did not adjust for this gap, so trip and dollar totals are more likely too high than too low.                                                | 2.1 (Table 2); 2.2 (Table 3)                        |
| 6       | JG           | The survey was done before the Palisades Fire. How should we read the results for Will Rogers and Topanga now?                                                  | Read them as a summer 2024 baseline from before the fire, not as a description of conditions now. The fire changed access, parking and water conditions at both beaches. We have no survey data from after it and made no adjustment, so we cannot say how far current values differ.                                                                                                                              | 7.4; also the executive summary                     |
| 7       | GT           | Every beach seems to come out at about \$18 a trip. Our Council will ask why Venice is worth the same as Topanga. Please explain in words they can follow.      | Venice and Topanga are not worth the same. The \$18 is what one person loses by having to go to their next choice when one beach closes, and the model puts that at about the same amount everywhere. The difference is in how many people go: a season’s closure costs \$72.6 million at Venice (95% interval \$59.9 million to \$85.9 million) and \$15.5 million at Topanga (\$11.2 million to \$21.3 million). | 5.2 (Table 6, Figure 3)                             |
| 8       | GT           | Can we add up the beach-by-beach figures to get a total for our stretch of coast, or for the Bay?                                                               | No. Each beach figure assumes the other beaches stay open, so a sum understates the loss when several close together. For the whole Bay use the all-Bay figure of \$567.7 million (95% interval \$510.4 million to \$649.7 million); the twelve separate figures add up to only \$434.1 million. We have not run the model for part of the coast.                                                                  | 5.3 (Table 6)                                       |
| 9       | GT           | Can city staff multiply the per-trip figure by lifeguard attendance counts to value a closure?                                                                  | No. Lifeguard counts include visitors from outside the county, children and people on overnight trips, and count some people more than once. The per-trip figure is for adult county residents on day trips. It should be used with the resident trip estimates in Table 6.                                                                                                                                        | 7.5 (Table 9); trips in Table 6                     |

PW: Peter Webb (chair). JG: Jordan Green, public health. GT: Gary Taylor, city public works.
