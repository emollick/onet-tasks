# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AMI-DOC-017\_Interval\_Export\_Notes.docx

[Open the file](inputs/AMI-DOC-017_Interval_Export_Notes.docx) · Word document, 39 KB

**AMI Interval Data Export: Record Layout and Service Notes**

AMI-DOC-017, Revision 4, 14 November 2025  
Owner: Steven Hughes, AMI Operations  
Applies to: peak-day and custom interval extracts from the head-end system

#### 1. What the extract contains

One record for each meter and day requested. Values are energy delivered to the customer in kWh. Because each interval is one hour long, the value is also the average demand in kW for the hour.

| Field      | Format     | Content                                                                                                                                                                                       |
|------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SITE_ID    | Text       | Requester's identifier, or meter number if none supplied                                                                                                                                      |
| READ_DATE  | YYYY-MM-DD | Calendar date at the meter                                                                                                                                                                    |
| H01 to H24 | 9.3        | kWh delivered in the hour ending at the stated hour. Meters are set to prevailing local time at the service address and intervals are exported as stamped. The record has no time zone field. |
| STATUS     | Text, 24   | One character for each interval, in order H01 to H24. See Section 2.                                                                                                                          |

#### 2. Interval status

| Code | Meaning                                                                                                                                                                |
|------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A    | Actual. Register value received from the meter and passed validation. A value of 0.000 with status A means the meter reported and no energy was delivered in the hour. |
| E    | Estimated. Gap of one or two hours filled by straight line between the readings on either side.                                                                        |
| M    | Missing. No valid data from the meter and the gap is longer than two hours. The value field is filled with 0.000.                                                      |

Validation runs nightly: meter clock check (tolerance two minutes), sum of intervals against register advance, spike check. Meters in fewer than 0.1 percent of cases fail the clock check and are reset remotely.

#### 3. Monthly energy

Calendar-month energy (KWH01 to KWH12 in the monthly file) is taken from the register at midnight on the first of each month. It does not depend on the interval channel and is complete for every active meter, including months with missing intervals.

#### 4. Meter deployment

Advanced meters by operating district. "Complete" means all but opt-out accounts. There were 212 opt-outs on Rate RS system-wide at 31 October 2025.

| District       | Deployment complete | Hourly recording from |
|----------------|---------------------|-----------------------|
| Liberty        | March 2022          | 1 April 2022          |
| Somerset       | June 2023           | 1 July 2023           |
| Lebanon        | February 2024       | 1 March 2024          |
| Campbellsville | May 2024            | 1 June 2024           |
| Columbia       | July 2024           | 1 August 2024         |
| Jamestown      | September 2024      | 1 October 2024        |
| Munfordville   | October 2024        | 1 November 2024       |

#### 5. Retention

Hourly values are held for eighteen full calendar months after the month in which they were recorded. On the first day of the next month they are reduced to daily totals. The hourly values cannot be recovered after that. A hold on a month of data can be placed by written request to AMI Operations; allow five working days.

#### 6. Custom extracts

Any list of meters and dates still within retention can be requested. One request may name up to 1,500 meters. Usual turnaround is ten working days from receipt of the meter list. There is no internal charge. Requests over 1,500 meters have to be run by the head-end vendor and are scheduled quarterly.

#### 7. Revision history

| Rev. | Date       | Change                                                                  |
|------|------------|-------------------------------------------------------------------------|
| 1    | 04/11/2022 | First issue, Liberty district                                           |
| 2    | 07/05/2023 | Somerset added. Status E limited to two hours                           |
| 3    | 11/04/2024 | All districts in service. Extract limit raised from 500 to 1,500 meters |
| 4    | 11/14/2025 | Opt-out count updated. Retention wording clarified                      |

## Harris\_sample\_expansion.eml

[Open the file](inputs/Harris_sample_expansion.eml) · email, 1 KB

```
From: Terry Harris <tharris@rollingforkpl.com>
To: Grace Carlson <gcarlson@rollingforkpl.com>
Cc: Andrew Willis <awillis@rollingforkpl.com>, Kenneth Novak <knovak@rollingforkpl.com>
Date: Tue, 30 Jun 2026 10:12:00 -0400
Subject: Adding to the residential sample

Grace,

Andrew asked whether we should strengthen the residential sample before
the Attorney General's people start asking about it. I would like to
settle this before the fall work orders are written.

My proposal is to add 140 accounts, ten at each of the fourteen
substations we already use. My people know those feeders, the service
point records there have been walked down, and we would not be opening
up new territory. That takes the sample from 280 to 420. By the usual
square root rule that is close to a fifth off the margin of error in
every month, which ought to put the question to rest.

Cost is about $41,000, nearly all of it crew time to verify service
points and enroll the accounts. We could have them reading by
September 1.

If you see no objection I will put it in the third quarter plan. I would
want a yes or no by the end of July.

Terry Harris
Manager, Metering Services
Rolling Fork Power & Light Company
```

## LR-2023-01\_Sampling\_Plan.docx

[Open the file](inputs/LR-2023-01_Sampling_Plan.docx) · Word document, 39 KB

**Rolling Fork Power & Light Company**

**Residential Load Research Sampling Plan**

Plan no. LR-2023-01  
Prepared by: Delia Hunt, Load Research  
Approved for field work: Terry Harris, Manager, Metering Services  
Issued: 8 September 2023

#### 1. Purpose

The Company needs the demand of the residential class at the hour of the system peak in each month of the next rate case test year. Residential meters do not all record hourly use, so the class demand must be estimated from a sample. This plan sets out how the sample accounts are drawn. The sample is expected to remain in the field through at least calendar 2025.

The accuracy sought is that customary in load research: for each month, an estimate of class demand at the hour of system peak within plus or minus 10 percent at the 90 percent confidence level.

#### 2. Population and frame

The population is every active account on Rate RS, Residential and Farm, as of 31 July 2023: 121,022 accounts served from 81 distribution substations in seven operating districts. The frame was taken from the billing system (extract CIS-4471). Accounts are assigned to a substation by the feeder code on the service point.

Rate RS covers more than occupied dwellings. Farm outbuildings, wells, electric fences and seasonal dwellings with their own meters are billed on the rate and are in the frame. About three accounts in a hundred used no energy in three or more months of the frame year. The substation counts are in file LR-2023-01/F1.

#### 3. Usage strata

Accounts are divided into four strata by average monthly kWh over the twelve months ending July 2023. The boundaries were set by the cumulative square root of frequency rule and rounded.

| Stratum | Average monthly kWh | Accounts | Share  | Accounts per substation |
|---------|---------------------|----------|--------|-------------------------|
| 1       | Under 500           | 16,226   | 13.4%  | 4                       |
| 2       | 500 to 999          | 38,901   | 32.1%  | 5                       |
| 3       | 1,000 to 1,599      | 39,459   | 32.6%  | 5                       |
| 4       | 1,600 and over      | 26,436   | 21.8%  | 6                       |
| Total   |                     | 121,022  | 100.0% | 20                      |

#### 4. Sample size

The 2019 study gave a coefficient of variation of 0.95 for the customer-level ratio of peak-hour demand to monthly energy, after stratification. The number of accounts needed for the accuracy in Section 1 is

n = (1.645 × 0.95 / 0.10)² = 244

An allowance for closed accounts and failed equipment brings the number to 280. The stratum numbers lean toward the larger users because their demands vary more.

#### 5. Selection

##### 5.1 Substations

At the time of writing, advanced meters that record hourly use are in service only in the Liberty and Somerset districts. Elsewhere a portable recorder must be set at each sample meter and visited for repair. Metering Services puts crew travel and set-up at \$4,800 for each substation area worked and \$310 for each recorder. A sample scattered over all 81 substation areas is beyond the budget for the year.

The sample is therefore confined to 14 substations. The substations were listed by district, county and name. Fourteen were taken by systematic selection with probability proportional to the number of Rate RS accounts, using a skip interval of 8,644.43 and a random start of 4,434.

##### 5.2 Accounts

Within each selected substation the accounts in each usage stratum were put in random order. Recorders are to be set at the first four, five, five and six accounts in strata 1 to 4 respectively, 20 to a substation. An account is passed over, and the next in order taken, for any of these reasons:

- the recorder or meter cannot get a dependable communication signal (P-COM);

- the customer declines (P-REF);

- there is no safe access to the meter (P-ACC);

- the account is seasonal, having no use in three or more months of the frame year, so that the equipment would stand idle (P-SEA).

Every account drawn, whether enrolled or passed over, is entered in the selection log, file LR-2023-01/F2, with its frame-year use.

#### 6. Upkeep

Closed accounts are not replaced after 31 December 2023. As advanced meters reach each district the portable recorder is retired and the account is read from the advanced metering system. A site keeps its site number throughout.

#### 7. Estimation

Class demand will be estimated by ratio to class energy. The expansion and the calculation of precision will be documented in the study report for the test year.

## LR-2026-03\_Residential\_Class\_Demand\_Report.pdf

[Open the file](inputs/LR-2026-03_Residential_Class_Demand_Report.pdf) · PDF, 163 KB

```
--- page 1 of 5 ---
Rolling Fork Power & Light Company   LR-2026-03   22 May 2026
Page 1
Residential Class Demand at System Peak
Test Year 2025
Report no. LR-2026-03
Rolling Fork Power & Light Company, Load Research, Liberty, Kentucky
Prepared by Kenneth Novak, Load Research Analyst
22 May 2026. Issued for review ahead of the 2026 general rate application
1. Summary
This report estimates the demand of the residential class (Rate RS, Residential and Farm) at the hour
of the system peak in each month of 2025. The twelve-month average of these demands is 410.6 MW.
The highest is January, at 639.6 MW, and the lowest is October, at 251.3 MW.
The estimates rest on 272 metered accounts. At the 90 percent confidence level the monthly figures
are within plus or minus 6.0 to 7.7 percent, and the twelve-month average is within plus or minus 2.0
percent. Every month meets the load research standard of plus or minus 10 percent at 90 percent
confidence. The figures are recommended for the cost of service study.
2. Sample
The sample was drawn in 2023 under plan LR-2023-01. It has 280 accounts, chosen by usage stratum
from Rate RS customers served by fourteen substations across the service area. Eight accounts closed
before the test year and were not replaced, which leaves 272. All sites were read through the
advanced metering system in 2025, so the portable recorders used in the first months of the study are
no longer in service.
Each site was placed in a usage stratum by its average monthly use. Table 1 shows the population of
each stratum, the number of sites and the resulting expansion factor.
Table 1. Population and sites by usage stratum
Stratum
Average monthly kWh
Population
Sites
Accounts per site
1
Under 500
16,226
53
306.2
2
500 to 999
38,901
78
498.7
3
1,000 to 1,599
39,459
68
580.3
4
1,600 and over
26,436
73
362.1
Total
121,022
272
444.9
As a check on the sample, the expanded average use per customer was compared with billing records.
The sample gives 1,207.5 kWh a month for 2025 and the class average is 1,222.0 kWh, a difference of
1.2 percent. The close agreement shows that the sample is representative of the class.

--- page 2 of 5 ---
Rolling Fork Power & Light Company   LR-2026-03   22 May 2026
Page 2
3. Data
Hourly readings for the twelve monthly peak days were extracted from the advanced metering
system. The date and hour of each monthly peak were supplied by System Operations. For each site
and month the demand was taken as the reading for the hour in which the system peak occurred.
Site-months without a usable reading at that hour were removed. Between 250 and 261 sites
remained in each month.
Calendar-month energy for each site, and class energy for the year, came from the register reads and
from Revenue Accounting report RA-114. Estimated intervals filled by the metering system were
accepted as received.
Figure 1 shows the average hourly demand of the sampled customers on the January and July peak
days. The winter shape has the familiar morning peak and second rise in the evening. The summer
shape builds through the afternoon. Both are similar to those found in the 2019 study.
Figure 1. Average demand per site on the January and July peak days, expanded sample
4. Method
Class demand was estimated with the combined ratio estimator. In each month the expanded
peak-hour demand of the sample is divided by its expanded energy, and the ratio is multiplied by the
metered energy of the class. The ratio method is preferred to the simple mean because demand and
energy are closely related and the energy of the class is known exactly. It also carries the 2023 sample
forward to the 2025 customer count without separate adjustment.
Formulas are in Appendix A. The calculations were run in program rs_cp_2025.sas.

--- page 3 of 5 ---
Rolling Fork Power & Light Company   LR-2026-03   22 May 2026
Page 3
5. Results
Table 2. Residential demand at system peak, 2025, at the customer meter
Month
Peak date
Hour
ending
Class energy,
GWh
Sites
used
Demand,
MW
Relative precision,
± % at 90%
Jan
2025-01-22
8
219.2
258
639.6
6.5
Feb
2025-02-20
8
191.8
258
565.2
6.4
Mar
2025-03-06
8
150.1
254
414.2
6.6
Apr
2025-04-09
8
115.7
256
310.5
6.0
May
2025-05-15
18
117.1
255
284.9
6.8
Jun
2025-06-24
18
147.8
258
381.5
7.4
Jul
2025-07-29
18
176.2
250
441.7
7.7
Aug
2025-08-18
18
169.1
260
410.7
6.8
Sep
2025-09-04
18
132.4
256
354.9
6.9
Oct
2025-10-06
18
110.2
258
251.3
7.6
Nov
2025-11-11
8
128.8
256
375.2
6.8
Dec
2025-12-15
8
182.4
261
498.0
7.3
Table 3. Twelve-month average
Demand, MW
Standard error, MW
Relative precision,
± % at 90%
12-CP average
410.6
5.1
2.0
Figure 2. Residential demand at system peak by month, with 90 percent confidence limits

--- page 4 of 5 ---
Rolling Fork Power & Light Company   LR-2026-03   22 May 2026
Page 4
6. Accuracy
The load research standard calls for an estimate within plus or minus 10 percent at the 90 percent
confidence level. All twelve months meet it. The least precise month is July, at plus or minus 7.7
percent.
Averaging over twelve months reduces the error further. Combining the monthly standard errors
gives a relative precision of plus or minus 2.0 percent for the twelve-month average, the figure used
to allocate production demand cost. In dollar terms the residential allocation is therefore known
closely.
The present sample is of adequate size, and no additional accounts are needed for the 2026
application.
7. Recommendation
The demands in Table 2 and the average in Table 3 are recommended for use in the cost of service
study and for filing with the Public Service Commission.

--- page 5 of 5 ---
Rolling Fork Power & Light Company   LR-2026-03   22 May 2026
Page 5
Appendix A. Formulas
Let h index the usage stratum (1 to 4), i the site and t the month. Nh is the population and nht the
number of sites used in stratum h in month t. The peak-hour demand of a site is yhit, in kW, and its
energy for the month is xhit, in kWh. Xt is the metered energy of the class.
The expansion weight is
wht = Nh / nht
The ratio and the class demand are
Rt = Σh wht Σi yhit / Σh wht Σi xhit      Dt = Rt Xt
With residuals ehit = yhit − Rt xhit and their variance s²ht within the stratum, the variance of the ratio is
V(Rt) = Σh Nh² (1 − nht/Nh) s²ht / nht ÷ [Σh wht Σi xhit]²
Relative precision at 90 percent confidence is 1.645 times the standard error, divided by the estimate.
The variance of the twelve-month average is
V(Davg) = (1/144) Σt V(Dt)
Appendix B. Sites by substation
Sub no.
Substation
County
Enrolled 2023
Active 2025
1105
Greensburg
Green
20
20
1119
Campbellsville West
Taylor
20
18
1205
Cane Valley
Adair
20
20
1219
Center
Metcalfe
20
19
1305
Cumberland City
Clinton
20
20
1331
Russell Springs
Russell
20
20
1407
Junction City
Boyle
20
20
1425
Bradfordsville
Marion
20
20
1501
Dunnville
Casey
20
20
1519
Yosemite
Casey
20
19
1537
Waynesburg
Lincoln
20
18
1701
Bronston
Pulaski
20
20
1725
Somerset Mall
Pulaski
20
19
1737
Livingston
Rockcastle
20
19
Total
280
272
```

## Thibodeaux\_use\_of\_CP\_demands.eml

[Open the file](inputs/Thibodeaux_use_of_CP_demands.eml) · email, 2 KB

```
From: Minh Thibodeaux <mthibodeaux@rollingforkpl.com>
To: Grace Carlson <gcarlson@rollingforkpl.com>
Cc: Diana Ortega <dortega@rollingforkpl.com>
Date: Tue, 07 Jul 2026 16:41:00 -0400
Subject: How the residential demands are used in the cost of service study

Grace,

You asked how the numbers from LR-2026-03 enter the cost of service
study and what rides on them.

The study allocates production demand cost on the average of the twelve
monthly coincident peaks, calendar 2025, all classes stated at the
customer meter. I take the twelve residential figures and their average
from Table 2 of Kenneth's report. The system figures are metered and I
treat them as exact. The 12-CP average for the system is 713.5 MW.

The production demand revenue requirement in the current draft is $214.0
million. Residential cost responsibility is therefore about $0.30
million a year for each 1 MW in the residential 12-CP average. Whatever
does not go to residential goes to the general service and industrial
classes, most of which are metered hourly. I also use the January and
July figures by themselves in the seasonal rate design.

Dates as they stand:

  August 28     cost of service model closed to new inputs
  September 11  testimony to Diana Ortega in final draft
  September 30  application filed with the Public Service Commission

Diana asks me to add that the Commission Staff and the Attorney General
each asked about load research accuracy in our last two cases, and that
the witness will be asked to swear to whatever we print.

Minh Thibodeaux
Senior Analyst, Cost of Service
Rolling Fork Power & Light Company
```

## peak\_day\_intervals\_2025.csv

[Open the file](inputs/peak_day_intervals_2025.csv) · CSV table, 592 KB

| SITE\_ID | READ\_DATE | H01 | H02 | H03 | H04 | H05 | H06 | H07 | H08 | H09 | H10 | H11 | H12 | H13 | H14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R001 | 2025-01-22 | 0.156 | 0.198 | 0.249 | 0.259 | 0.209 | 0.310 | 0.299 | 0.475 | 0.380 | 0.351 | 0.268 | 0.346 | 0.244 | 0.221 |
| R001 | 2025-02-20 | 0.364 | 0.286 | 0.343 | 0.343 | 0.352 | 0.403 | 0.412 | 0.651 | 0.528 | 0.577 | 0.520 | 0.307 | 0.424 | 0.324 |
| R001 | 2025-03-06 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R001 | 2025-04-09 | 0.167 | 0.113 | 0.199 | 0.142 | 0.133 | 0.224 | 0.288 | 0.382 | 0.373 | 0.258 | 0.240 | 0.158 | 0.175 | 0.208 |
| R001 | 2025-05-15 | 0.112 | 0.090 | 0.112 | 0.074 | 0.099 | 0.071 | 0.100 | 0.105 | 0.111 | 0.117 | 0.123 | 0.133 | 0.190 | 0.164 |
| R001 | 2025-06-24 | 0.214 | 0.273 | 0.185 | 0.197 | 0.169 | 0.164 | 0.178 | 0.190 | 0.193 | 0.234 | 0.233 | 0.288 | 0.398 | 0.309 |
| R001 | 2025-07-29 | 0.082 | 0.084 | 0.077 | 0.104 | 0.069 | 0.068 | 0.080 | 0.120 | 0.108 | 0.108 | 0.119 | 0.143 | 0.106 | 0.201 |
| R001 | 2025-08-18 | 0.166 | 0.132 | 0.121 | 0.106 | 0.095 | 0.123 | 0.135 | 0.162 | 0.146 | 0.223 | 0.162 | 0.199 | 0.227 | 0.271 |
| R001 | 2025-09-04 | 0.117 | 0.118 | 0.086 | 0.093 | 0.123 | 0.086 | 0.089 | 0.072 | 0.086 | 0.107 | 0.130 | 0.137 | 0.196 | 0.127 |
| R001 | 2025-10-06 | 0.115 | 0.094 | 0.082 | 0.054 | 0.106 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R001 | 2025-11-11 | 0.142 | 0.168 | 0.114 | 0.107 | 0.155 | 0.196 | 0.227 | 0.276 | 0.249 | 0.186 | 0.163 | 0.182 | 0.168 | 0.156 |
| R001 | 2025-12-15 | 0.349 | 0.428 | 0.523 | 0.359 | 0.543 | 0.528 | 0.545 | 0.787 | 1.014 | 0.463 | 0.719 | 0.517 | 0.338 | 0.393 |
| R002 | 2025-01-22 | 0.248 | 0.264 | 0.343 | 0.368 | 0.265 | 0.386 | 0.567 | 0.773 | 0.678 | 0.486 | 0.421 | 0.205 | 0.342 | 0.415 |
| R002 | 2025-02-20 | 0.196 | 0.251 | 0.185 | 0.222 | 0.202 | 0.337 | 0.467 | 0.459 | 0.390 | 0.329 | 0.367 | 0.322 | 0.246 | 0.321 |
| R002 | 2025-03-06 | 0.150 | 0.194 | 0.134 | 0.171 | 0.181 | 0.259 | 0.248 | 0.427 | 0.325 | 0.288 | 0.196 | 0.202 | 0.212 | 0.200 |
| R002 | 2025-04-09 | 0.209 | 0.197 | 0.180 | 0.227 | 0.233 | 0.369 | 0.295 | 0.343 | 0.368 | 0.271 | 0.302 | 0.205 | 0.317 | 0.246 |
| R002 | 2025-05-15 | 0.285 | 0.263 | 0.155 | 0.188 | 0.166 | 0.167 | 0.194 | 0.185 | 0.305 | 0.253 | 0.299 | 0.442 | 0.325 | 0.375 |
| R002 | 2025-06-24 | 0.593 | 0.619 | 0.447 | 0.730 | 0.521 | 0.550 | 0.651 | 0.570 | 0.841 | 0.623 | 1.008 | 0.932 | 1.032 | 1.188 |
| R002 | 2025-07-29 | 0.413 | 0.400 | 0.376 | 0.244 | 0.243 | 0.337 | 0.406 | 0.369 | 0.528 | 0.480 | 0.596 | 0.426 | 0.597 | 0.558 |
| R002 | 2025-08-18 | 0.494 | 0.455 | 0.248 | 0.264 | 0.313 | 0.403 | 0.415 | 0.386 | 0.404 | 0.378 | 0.540 | 0.690 | 0.636 | 0.628 |
| R002 | 2025-09-04 | 0.276 | 0.350 | 0.289 | 0.158 | 0.205 | 0.269 | 0.329 | 0.304 | 0.318 | 0.295 | 0.348 | 0.547 | 0.643 | 0.432 |
| R002 | 2025-10-06 | 0.161 | 0.164 | 0.150 | 0.156 | 0.137 | 0.129 | 0.113 | 0.150 | 0.217 | 0.243 | 0.223 | 0.224 | 0.312 | 0.260 |
| R002 | 2025-11-11 | 0.232 | 0.269 | 0.165 | 0.233 | 0.276 | 0.260 | 0.395 | 0.428 | 0.569 | 0.398 | 0.337 | 0.275 | 0.264 | 0.227 |
| R002 | 2025-12-15 | 0.581 | 0.331 | 0.480 | 0.369 | 0.364 | 0.556 | 0.628 | 0.952 | 0.815 | 0.701 | 0.636 | 0.574 | 0.648 | 0.527 |
| R003 | 2025-01-22 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R003 | 2025-02-20 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R003 | 2025-03-06 | 0.066 | 0.054 | 0.061 | 0.075 | 0.077 | 0.091 | 0.088 | 0.144 | 0.111 | 0.106 | 0.102 | 0.102 | 0.090 | 0.064 |
| R003 | 2025-04-09 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R003 | 2025-05-15 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R003 | 2025-06-24 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| R003 | 2025-07-29 | 0.049 | 0.033 | 0.031 | 0.031 | 0.032 | 0.030 | 0.031 | 0.058 | 0.050 | 0.033 | 0.060 | 0.058 | 0.067 | 0.087 |
| R003 | 2025-08-18 | 0.030 | 0.021 | 0.019 | 0.026 | 0.020 | 0.023 | 0.025 | 0.027 | 0.032 | 0.027 | 0.035 | 0.029 | 0.048 | 0.041 |
| R003 | 2025-09-04 | 0.030 | 0.031 | 0.021 | 0.027 | 0.021 | 0.025 | 0.025 | 0.033 | 0.026 | 0.026 | 0.027 | 0.055 | 0.036 | 0.042 |
| R003 | 2025-10-06 | 0.025 | 0.026 | 0.020 | 0.017 | 0.022 | 0.019 | 0.022 | 0.034 | 0.033 | 0.032 | 0.038 | 0.044 | 0.041 | 0.062 |
| R003 | 2025-11-11 | 0.056 | 0.055 | 0.066 | 0.044 | 0.074 | 0.061 | 0.097 | 0.101 | 0.101 | 0.072 | 0.090 | 0.096 | 0.060 | 0.073 |
| R003 | 2025-12-15 | 0.062 | 0.061 | 0.061 | 0.061 | 0.078 | 0.073 | 0.109 | 0.165 | 0.156 | 0.098 | 0.106 | 0.115 | 0.083 | 0.078 |
| R004 | 2025-01-22 | 0.238 | 0.214 | 0.214 | 0.213 | 0.357 | 0.436 | 0.515 | 0.564 | 0.423 | 0.335 | 0.323 | 0.387 | 0.393 | 0.269 |
| R004 | 2025-02-20 | 0.293 | 0.245 | 0.403 | 0.315 | 0.355 | 0.352 | 0.619 | 0.592 | 0.711 | 0.492 | 0.373 | 0.319 | 0.308 | 0.378 |
| R004 | 2025-03-06 | 0.275 | 0.264 | 0.317 | 0.218 | 0.260 | 0.323 | 0.415 | 0.523 | 0.491 | 0.402 | 0.320 | 0.301 | 0.304 | 0.222 |
| R004 | 2025-04-09 | 0.168 | 0.143 | 0.234 | 0.182 | 0.268 | 0.222 | 0.303 | 0.475 | 0.379 | 0.192 | 0.365 | 0.184 | 0.206 | 0.223 |
| R004 | 2025-05-15 | 0.196 | 0.138 | 0.132 | 0.155 | 0.112 | 0.129 | 0.143 | 0.168 | 0.210 | 0.254 | 0.204 | 0.209 | 0.295 | 0.224 |
| R004 | 2025-06-24 | 0.633 | 0.428 | 0.478 | 0.371 | 0.470 | 0.505 | 0.509 | 0.602 | 0.605 | 0.631 | 0.900 | 0.644 | 0.690 | 0.538 |
| R004 | 2025-07-29 | 0.318 | 0.411 | 0.340 | 0.291 | 0.413 | 0.342 | 0.381 | 0.427 | 0.345 | 0.416 | 0.671 | 0.631 | 0.524 | 0.615 |
| R004 | 2025-08-18 | 0.500 | 0.467 | 0.502 | 0.395 | 0.282 | 0.454 | 0.370 | 0.386 | 0.481 | 0.445 | 0.672 | 0.838 | 0.514 | 0.627 |
| R004 | 2025-09-04 | 0.557 | 0.555 | 0.681 | 0.381 | 0.460 | 0.392 | 0.624 | 0.531 | 0.765 | 0.638 | 0.804 | 0.918 | 0.831 | 1.273 |
| R004 | 2025-10-06 | 0.332 | 0.248 | 0.223 | 0.190 | 0.230 | 0.297 | 0.215 | 0.249 | 0.290 | 0.264 | 0.320 | 0.334 | 0.576 | 0.356 |
| R004 | 2025-11-11 | 0.255 | 0.276 | 0.265 | 0.309 | 0.319 | 0.313 | 0.461 | 0.460 | 0.610 | 0.557 | 0.251 | 0.258 | 0.278 | 0.245 |
| R004 | 2025-12-15 | 0.458 | 0.474 | 0.390 | 0.360 | 0.419 | 0.492 | 0.650 | 0.914 | 0.760 | 0.672 | 0.502 | 0.419 | 0.553 | 0.502 |
| R005 | 2025-01-22 | 0.305 | 0.315 | 0.302 | 0.295 | 0.434 | 0.337 | 0.546 | 0.718 | 0.607 | 0.504 | 0.534 | 0.452 | 0.305 | 0.363 |
| R005 | 2025-02-20 | 0.345 | 0.327 | 0.439 | 0.284 | 0.344 | 0.313 | 0.445 | 0.602 | 0.505 | 0.670 | 0.392 | 0.379 | 0.441 | 0.539 |
| R005 | 2025-03-06 | 0.405 | 0.293 | 0.478 | 0.320 | 0.402 | 0.409 | 0.568 | 0.745 | 0.497 | 0.662 | 0.529 | 0.519 | 0.320 | 0.369 |
| R005 | 2025-04-09 | 0.296 | 0.301 | 0.264 | 0.224 | 0.519 | 0.405 | 0.615 | 0.547 | 0.580 | 0.345 | 0.544 | 0.384 | 0.365 | 0.350 |
| R005 | 2025-05-15 | 0.317 | 0.222 | 0.325 | 0.259 | 0.344 | 0.208 | 0.292 | 0.299 | 0.404 | 0.385 | 0.424 | 0.447 | 0.431 | 0.535 |
| R005 | 2025-06-24 | 0.814 | 0.587 | 0.680 | 0.524 | 0.660 | 0.592 | 0.639 | 0.642 | 0.815 | 0.809 | 0.970 | 0.986 | 0.980 | 1.194 |
| R005 | 2025-07-29 | 1.179 | 0.906 | 1.059 | 0.812 | 0.848 | 0.873 | 0.986 | 1.210 | 1.140 | 1.361 | 1.299 | 1.601 | 1.372 | 2.007 |
| R005 | 2025-08-18 | 0.596 | 0.690 | 0.493 | 0.525 | 0.500 | 0.640 | 0.610 | 0.815 | 0.738 | 0.747 | 0.824 | 0.970 | 0.997 | 1.091 |
| R005 | 2025-09-04 | 0.677 | 0.396 | 0.492 | 0.446 | 0.397 | 0.510 | 0.622 | 0.735 | 0.625 | 0.907 | 0.533 | 0.665 | 0.805 | 0.776 |
| R005 | 2025-10-06 | 0.297 | 0.392 | 0.320 | 0.297 | 0.289 | 0.306 | 0.337 | 0.475 | 0.415 | 0.511 | 0.541 | 0.548 | 0.601 | 0.561 |
| R005 | 2025-11-11 | 0.466 | 0.379 | 0.583 | 0.493 | 0.713 | 0.681 | 1.007 | 1.032 | 0.894 | 0.586 | 0.912 | 0.708 | 0.488 | 0.635 |

… (3,205 more rows and more columns in the original file)

## rs\_cp\_2025.sas

[Open the file](inputs/rs_cp_2025.sas) · SAS file, 4 KB

```
/*--------------------------------------------------------------------*/
/* Program : rs_cp_2025.sas                                           */
/* Purpose : Rate RS demand at monthly system peak, calendar 2025     */
/*           Tables 2 and 3 of report LR-2026-03                      */
/* Author  : K. Novak, Load Research                                  */
/* History : 03/02/2026  adapted from rs_cp_2019.sas                  */
/*           04/14/2026  strata from test-year usage                  */
/*           05/18/2026  final run for report                         */
/*--------------------------------------------------------------------*/

libname lr "/data/loadres/rs2025";
%let z = 1.645;

/* 1. System peaks: month, date, hour ending; class energy (kWh)       */

data peaks;
  input month read_date :yymmdd10. peak_he class_kwh;
  format read_date yymmdd10.;
datalines;
 1 2025-01-22  8 219151000
 2 2025-02-20  8 191803000
 3 2025-03-06  8 150081000
 4 2025-04-09  8 115676000
 5 2025-05-15 18 117091000
 6 2025-06-24 18 147807000
 7 2025-07-29 18 176150000
 8 2025-08-18 18 169124000
 9 2025-09-04 18 132423000
10 2025-10-06 18 110207000
11 2025-11-11  8 128778000
12 2025-12-15  8 182422000
;
run;

/* 2. Site energy and usage stratum                                    */

data sites;
  set lr.site_monthly_kwh_2025;
  avgkwh = mean(of kwh01-kwh12);
  if      avgkwh <  500 then stratum = 1;
  else if avgkwh < 1000 then stratum = 2;
  else if avgkwh < 1600 then stratum = 3;
  else                       stratum = 4;
run;

data energy;                       /* one record per site and month    */
  set sites;
  array k{12} kwh01-kwh12;
  do month = 1 to 12;
    kwh = k{month};
    output;
  end;
  keep site_id stratum month kwh;
run;

/* 3. Demand at the peak hour                                          */

proc sql;
  create table iv as
  select a.*, b.month, b.peak_he
  from lr.peak_day_intervals_2025 a, peaks b
  where a.read_date = b.read_date;
quit;

data cp;
  set iv;
  array h{24} h01-h24;
  kw = h{peak_he};
  if kw > 0;                       /* zero = failed read, drop         */
  keep site_id month kw;
run;

/* 4. Expansion weights: population over sample, by stratum            */

data popn;
  input stratum popn @@;
datalines;
1 16226  2 38901  3 39459  4 26436
;
run;

proc sql;
  create table d1 as
  select c.site_id, c.month, c.kw, e.kwh, e.stratum
  from cp c, energy e
  where c.site_id = e.site_id and c.month = e.month;

  create table d2 as
  select d1.*, p.popn, count(*) as n, p.popn / count(*) as w
  from d1, popn p
  where d1.stratum = p.stratum
  group by d1.month, d1.stratum;

/* 5. Combined ratio, kW at peak per kWh of monthly energy             */

  create table ratio as
  select month, sum(w*kw) / sum(w*kwh) as r, sum(w*kwh) as xhat
  from d2
  group by month;

  create table d3 as
  select d2.*, ratio.r, ratio.xhat, d2.kw - ratio.r*d2.kwh as e
  from d2, ratio
  where d2.month = ratio.month;

/* 6. Variance of the ratio, stratified random sampling                */

  create table vh as
  select month, stratum, max(r) as r, max(xhat) as xhat,
         max(popn)**2 * (1 - count(*)/max(popn)) * var(e) / count(*) as vh
  from d3
  group by month, stratum;

  create table se as
  select month, max(r) as r, sqrt(sum(vh)) / max(xhat) as se_r
  from vh
  group by month;

  create table table2 as
  select s.month, p.read_date, p.peak_he,
         s.r * p.class_kwh / 1000     as cp_mw,
         s.se_r * p.class_kwh / 1000  as se_mw,
         100 * &z * s.se_r / s.r      as rel_prec
  from se s, peaks p
  where s.month = p.month
  order by s.month;

/* 7. Twelve-month average                                             */

  create table table3 as
  select mean(cp_mw)                                    as cp12_mw,
         sqrt(sum(se_mw**2)) / 12                       as se12_mw,
         100 * &z * (sqrt(sum(se_mw**2)) / 12) / mean(cp_mw)
                                                        as rel_prec12
  from table2;
quit;

proc print data=table2 noobs; format cp_mw se_mw 8.1 rel_prec 6.1; run;
proc print data=table3 noobs; format cp12_mw se12_mw 8.1 rel_prec12 6.1; run;
```

## site\_monthly\_kwh\_2025.csv

[Open the file](inputs/site_monthly_kwh_2025.csv) · CSV table, 16 KB

| SITE\_ID | KWH01 | KWH02 | KWH03 | KWH04 | KWH05 | KWH06 | KWH07 | KWH08 | KWH09 | KWH10 | KWH11 | KWH12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R001 | 253 | 234 | 185 | 206 | 183 | 154 | 167 | 164 | 160 | 179 | 155 | 220 |
| R002 | 318 | 305 | 253 | 247 | 296 | 433 | 459 | 414 | 348 | 218 | 230 | 292 |
| R003 | 55 | 56 | 49 | 46 | 44 | 47 | 36 | 47 | 50 | 40 | 47 | 63 |
| R004 | 497 | 435 | 407 | 401 | 415 | 665 | 702 | 646 | 550 | 459 | 520 | 581 |
| R005 | 885 | 801 | 652 | 643 | 712 | 1028 | 1263 | 991 | 934 | 741 | 661 | 877 |
| R006 | 951 | 834 | 786 | 600 | 700 | 1085 | 1165 | 1208 | 950 | 705 | 700 | 891 |
| R007 | 1379 | 1117 | 948 | 724 | 682 | 761 | 931 | 807 | 636 | 603 | 826 | 1261 |
| R008 | 1020 | 716 | 684 | 702 | 691 | 1022 | 1092 | 1057 | 984 | 552 | 789 | 742 |
| R009 | 842 | 660 | 557 | 552 | 684 | 837 | 936 | 976 | 825 | 574 | 521 | 716 |
| R010 | 1723 | 1481 | 1431 | 993 | 1070 | 1477 | 2055 | 1961 | 1439 | 1297 | 1077 | 1323 |
| R011 | 2220 | 1664 | 1178 | 936 | 876 | 1015 | 1394 | 1304 | 1102 | 972 | 1124 | 1791 |
| R012 | 1737 | 1559 | 1456 | 812 | 777 | 1058 | 1110 | 1197 | 1167 | 752 | 974 | 1615 |
| R013 | 2068 | 1878 | 1019 | 890 | 932 | 1275 | 1430 | 1113 | 1299 | 877 | 1095 | 1342 |
| R014 | 1421 | 1092 | 1218 | 1090 | 1059 | 1395 | 1994 | 2009 | 1983 | 1214 | 1072 | 1241 |
| R015 | 1591 | 1524 | 1313 | 1100 | 1395 | 1855 | 2736 | 2003 | 1614 | 1277 | 1406 | 1387 |
| R016 | 4352 | 3553 | 2686 | 2351 | 1771 | 2284 | 2874 | 2530 | 2552 | 2028 | 2782 | 3260 |
| R017 | 2203 | 2137 | 1569 | 1130 | 1160 | 1527 | 1620 | 1671 | 1038 | 1056 | 1506 | 1930 |
| R018 | 4263 | 3018 | 2509 | 2097 | 1720 | 2385 | 2348 | 2208 | 2157 | 1672 | 2141 | 3242 |
| R019 | 3317 | 3361 | 2365 | 1630 | 1818 | 2339 | 2621 | 2567 | 2212 | 1626 | 2307 | 2697 |
| R020 | 2226 | 2002 | 1759 | 1684 | 1653 | 2213 | 2913 | 2865 | 2510 | 1628 | 1715 | 2069 |
| R022 | 540 | 438 | 551 | 410 | 500 | 584 | 704 | 691 | 507 | 408 | 391 | 420 |
| R023 | 408 | 459 | 406 | 435 | 421 | 545 | 782 | 689 | 425 | 346 | 352 | 472 |
| R024 | 526 | 489 | 458 | 452 | 445 | 491 | 647 | 716 | 436 | 429 | 458 | 480 |
| R025 | 915 | 733 | 574 | 411 | 346 | 510 | 414 | 532 | 500 | 366 | 510 | 740 |
| R026 | 1759 | 1494 | 1184 | 929 | 774 | 741 | 1223 | 1243 | 883 | 681 | 827 | 1606 |
| R027 | 670 | 745 | 525 | 527 | 670 | 832 | 1064 | 893 | 615 | 639 | 533 | 857 |
| R028 | 985 | 922 | 914 | 592 | 836 | 1043 | 1177 | 1383 | 1017 | 630 | 742 | 774 |
| R029 | 531 | 439 | 367 | 365 | 444 | 537 | 653 | 725 | 585 | 362 | 390 | 519 |
| R030 | 2148 | 1662 | 1162 | 1017 | 899 | 900 | 1547 | 1338 | 882 | 872 | 1136 | 1585 |
| R031 | 1286 | 1109 | 779 | 574 | 505 | 654 | 791 | 732 | 663 | 543 | 637 | 987 |
| R032 | 3255 | 2582 | 2177 | 1655 | 1499 | 1908 | 2083 | 1937 | 1573 | 1481 | 1556 | 2368 |
| R034 | 804 | 885 | 792 | 565 | 731 | 1120 | 1135 | 1008 | 820 | 666 | 608 | 649 |
| R035 | 1875 | 1651 | 1507 | 1735 | 1869 | 2230 | 3113 | 2765 | 1856 | 1244 | 1356 | 1809 |
| R036 | 4453 | 2944 | 2526 | 1977 | 1667 | 2621 | 2599 | 2718 | 2165 | 1822 | 2056 | 3003 |
| R037 | 5841 | 5656 | 4239 | 2986 | 2400 | 2846 | 3751 | 2937 | 2957 | 2591 | 3310 | 4733 |
| R038 | 3143 | 3328 | 2393 | 1311 | 1450 | 1976 | 2392 | 2410 | 1828 | 1623 | 2641 | 3300 |
| R039 | 1676 | 1346 | 1291 | 1353 | 1208 | 1701 | 1948 | 1975 | 1600 | 967 | 1386 | 1460 |
| R040 | 3231 | 3188 | 2122 | 1680 | 1490 | 1755 | 2195 | 2340 | 1575 | 1404 | 1954 | 2946 |
| R041 | 383 | 393 | 329 | 258 | 305 | 363 | 281 | 280 | 315 | 252 | 302 | 296 |
| R042 | 318 | 293 | 276 | 261 | 231 | 233 | 195 | 237 | 217 | 241 | 282 | 266 |
| R043 | 377 | 314 | 265 | 254 | 198 | 213 | 216 | 245 | 226 | 230 | 238 | 210 |
| R044 | 154 | 166 | 139 | 135 | 114 | 111 | 106 | 107 | 115 | 132 | 128 | 146 |
| R045 | 1219 | 927 | 704 | 529 | 499 | 490 | 622 | 778 | 610 | 492 | 572 | 800 |
| R046 | 1023 | 1134 | 790 | 810 | 920 | 1372 | 1547 | 1375 | 955 | 787 | 899 | 898 |
| R047 | 512 | 444 | 340 | 242 | 239 | 235 | 313 | 337 | 248 | 189 | 278 | 418 |
| R048 | 765 | 675 | 487 | 416 | 408 | 445 | 511 | 456 | 382 | 357 | 462 | 645 |
| R049 | 1893 | 1733 | 1222 | 947 | 772 | 852 | 1242 | 1263 | 846 | 800 | 986 | 1387 |
| R050 | 2248 | 1987 | 1142 | 893 | 855 | 1136 | 1286 | 1238 | 1180 | 817 | 1031 | 1969 |
| R051 | 2125 | 1959 | 1652 | 1172 | 959 | 1220 | 1362 | 1410 | 1259 | 1002 | 1097 | 1812 |
| R052 | 3420 | 2424 | 2047 | 1541 | 1362 | 1776 | 2271 | 2082 | 1444 | 1135 | 1975 | 2461 |
| R053 | 1681 | 1500 | 1139 | 778 | 754 | 854 | 1141 | 893 | 969 | 759 | 928 | 1427 |
| R054 | 2032 | 1530 | 1353 | 964 | 875 | 1058 | 1201 | 1112 | 951 | 801 | 1074 | 1595 |
| R055 | 3181 | 2953 | 2532 | 1484 | 1653 | 1557 | 1933 | 2103 | 1498 | 1627 | 2156 | 3195 |
| R056 | 2477 | 2224 | 1414 | 1047 | 1270 | 1202 | 2010 | 1368 | 1136 | 1025 | 1080 | 1918 |
| R057 | 5844 | 5490 | 3661 | 3061 | 2980 | 2957 | 4588 | 3845 | 2987 | 2780 | 3146 | 5087 |
| R058 | 3745 | 3414 | 2341 | 1464 | 1984 | 1969 | 1919 | 2127 | 1623 | 1065 | 1707 | 3078 |
| R059 | 1756 | 1717 | 1135 | 827 | 765 | 1162 | 1150 | 1304 | 937 | 1018 | 1184 | 1549 |
| R060 | 4402 | 3295 | 3133 | 2075 | 1755 | 2274 | 2683 | 2722 | 2171 | 1644 | 2240 | 3354 |
| R061 | 440 | 481 | 354 | 292 | 379 | 357 | 288 | 290 | 316 | 370 | 380 | 437 |

… (213 more rows in the original file)

## site\_selection\_log.xlsx

[Open the file](inputs/site_selection_log.xlsx) · Excel workbook, 30 KB

**Sheet: Selection Log**

| Residential Load Research - Second-Stage Selection Log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Accounts in the order drawn within substation and usage stratum. Updated through 12 January 2026. File ref. LR-2023-01/F2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Sub No. | Substation | Usage stratum | Draw order | Account | Avg monthly kWh, frame year | Months of zero use, frame year | Disposition | Date | Site ID | Status in 2025 | Remarks |
| 1 | 1105 | Greensburg | 1 | 1 | xxxxxx5959 | 488.4 | 0 | P-COM | 2023-09-18 |   |   | Unit would not register |
| 2 | 1105 | Greensburg | 1 | 2 | xxxxxx4218 | 207.1 | 0 | INST | 2023-09-21 | R001 | Active |   |
| 3 | 1105 | Greensburg | 1 | 3 | xxxxxx8210 | 269.3 | 0 | INST | 2023-09-19 | R002 | Active |   |
| 4 | 1105 | Greensburg | 1 | 4 | xxxxxx7646 | 33.9 | 0 | INST | 2023-09-22 | R003 | Active |   |
| 5 | 1105 | Greensburg | 1 | 5 | xxxxxx2176 | 366.5 | 0 | INST | 2023-09-21 | R004 | Active |   |
| 6 | 1105 | Greensburg | 2 | 1 | xxxxxx2840 | 929.5 | 0 | INST | 2023-09-21 | R005 | Active |   |
| 7 | 1105 | Greensburg | 2 | 2 | xxxxxx2447 | 930.8 | 0 | INST | 2023-09-21 | R006 | Active |   |
| 8 | 1105 | Greensburg | 2 | 3 | xxxxxx3330 | 729.7 | 0 | INST | 2023-09-18 | R007 | Active |   |
| 9 | 1105 | Greensburg | 2 | 4 | xxxxxx4492 | 631.5 | 0 | INST | 2023-09-19 | R008 | Active |   |
| 10 | 1105 | Greensburg | 2 | 5 | xxxxxx4062 | 790.9 | 0 | INST | 2023-09-20 | R009 | Active |   |
| 11 | 1105 | Greensburg | 3 | 1 | xxxxxx9974 | 1202.5 | 0 | INST | 2023-09-18 | R010 | Active | Meter behind porch |
| 12 | 1105 | Greensburg | 3 | 2 | xxxxxx4346 | 1262.3 | 0 | P-ACC | 2023-09-20 |   |   | Locked gate |
| 13 | 1105 | Greensburg | 3 | 3 | xxxxxx8307 | 1425 | 0 | INST | 2023-09-18 | R011 | Active |   |
| 14 | 1105 | Greensburg | 3 | 4 | xxxxxx4911 | 1289.2 | 0 | INST | 2023-09-18 | R012 | Active |   |
| 15 | 1105 | Greensburg | 3 | 5 | xxxxxx8469 | 1174.5 | 0 | P-COM | 2023-09-22 |   |   | Signal under threshold 3 tries |
| 16 | 1105 | Greensburg | 3 | 6 | xxxxxx9767 | 1016.9 | 0 | INST | 2023-09-21 | R013 | Active |   |
| 17 | 1105 | Greensburg | 3 | 7 | xxxxxx7683 | 1375.5 | 0 | INST | 2023-09-21 | R014 | Active |   |
| 18 | 1105 | Greensburg | 4 | 1 | xxxxxx2451 | 1682.5 | 0 | INST | 2023-09-20 | R015 | Active |   |
| 19 | 1105 | Greensburg | 4 | 2 | xxxxxx3423 | 2620.5 | 0 | INST | 2023-09-18 | R016 | Active |   |
| 20 | 1105 | Greensburg | 4 | 3 | xxxxxx5246 | 2100.8 | 0 | INST | 2023-09-18 | R017 | Active |   |
| 21 | 1105 | Greensburg | 4 | 4 | xxxxxx8054 | 2034 | 0 | INST | 2023-09-22 | R018 | Active |   |
| 22 | 1105 | Greensburg | 4 | 5 | xxxxxx5409 | 1777.4 | 0 | INST | 2023-09-22 | R019 | Active |   |
| 23 | 1105 | Greensburg | 4 | 6 | xxxxxx6422 | 2303.6 | 0 | INST | 2023-09-18 | R020 | Active |   |
| 24 | 1119 | Campbellsville West | 1 | 1 | xxxxxx9010 | 273 | 7 | P-SEA | 2023-09-22 |   |   | Cabin |
| 25 | 1119 | Campbellsville West | 1 | 2 | xxxxxx6622 | 49.6 | 0 | INST | 2023-09-28 | R021 | Closed | Final billed 04/07/2024 |
| 26 | 1119 | Campbellsville West | 1 | 3 | xxxxxx4329 | 258.9 | 0 | P-REF | 2023-09-22 |   |   |   |
| 27 | 1119 | Campbellsville West | 1 | 4 | xxxxxx9559 | 440.3 | 0 | INST | 2023-09-26 | R022 | Active |   |
| 28 | 1119 | Campbellsville West | 1 | 5 | xxxxxx2934 | 416.8 | 0 | INST | 2023-09-22 | R023 | Active |   |
| 29 | 1119 | Campbellsville West | 1 | 6 | xxxxxx8095 | 413.8 | 3 | P-SEA | 2023-09-27 |   |   | Seasonal - water off |
| 30 | 1119 | Campbellsville West | 1 | 7 | xxxxxx9616 | 450.9 | 0 | INST | 2023-09-25 | R024 | Active |   |
| 31 | 1119 | Campbellsville West | 2 | 1 | xxxxxx3180 | 567.6 | 0 | INST | 2023-09-27 | R025 | Active | Dog |
| 32 | 1119 | Campbellsville West | 2 | 2 | xxxxxx6547 | 972.9 | 0 | INST | 2023-09-27 | R026 | Active |   |
| 33 | 1119 | Campbellsville West | 2 | 3 | xxxxxx1552 | 748.6 | 0 | P-REF | 2023-09-26 |   |   | Owner declined |
| 34 | 1119 | Campbellsville West | 2 | 4 | xxxxxx5201 | 701.6 | 0 | INST | 2023-09-26 | R027 | Active |   |
| 35 | 1119 | Campbellsville West | 2 | 5 | xxxxxx3182 | 683 | 0 | INST | 2023-09-25 | R028 | Active |   |
| 36 | 1119 | Campbellsville West | 2 | 6 | xxxxxx9441 | 710.2 | 0 | INST | 2023-09-28 | R029 | Active |   |
| 37 | 1119 | Campbellsville West | 3 | 1 | xxxxxx3548 | 1306.4 | 0 | P-COM | 2023-09-26 |   |   | Unit would not register |
| 38 | 1119 | Campbellsville West | 3 | 2 | xxxxxx2088 | 1393.9 | 0 | P-COM | 2023-09-27 |   |   |   |
| 39 | 1119 | Campbellsville West | 3 | 3 | xxxxxx2239 | 1188 | 0 | INST | 2023-09-25 | R030 | Active |   |
| 40 | 1119 | Campbellsville West | 3 | 4 | xxxxxx8018 | 1359.2 | 0 | P-COM | 2023-09-26 |   |   | No signal at pole |
| 41 | 1119 | Campbellsville West | 3 | 5 | xxxxxx2836 | 1199.2 | 0 | INST | 2023-09-25 | R031 | Active |   |
| 42 | 1119 | Campbellsville West | 3 | 6 | xxxxxx3019 | 1567.7 | 0 | INST | 2023-09-27 | R032 | Active |   |
| 43 | 1119 | Campbellsville West | 3 | 7 | xxxxxx3279 | 1121.6 | 0 | INST | 2023-09-26 | R033 | Closed | Final billed 02/01/2024 |
| 44 | 1119 | Campbellsville West | 3 | 8 | xxxxxx5213 | 1046.5 | 0 | INST | 2023-09-25 | R034 | Active |   |
| 45 | 1119 | Campbellsville West | 4 | 1 | xxxxxx6759 | 2384 | 0 | INST | 2023-09-22 | R035 | Active |   |
| 46 | 1119 | Campbellsville West | 4 | 2 | xxxxxx7574 | 2295.5 | 0 | INST | 2023-09-22 | R036 | Active |   |
| 47 | 1119 | Campbellsville West | 4 | 3 | xxxxxx1202 | 2734.9 | 0 | INST | 2023-09-26 | R037 | Active |   |
| 48 | 1119 | Campbellsville West | 4 | 4 | xxxxxx1249 | 2193.4 | 0 | INST | 2023-09-22 | R038 | Active |   |
| 49 | 1119 | Campbellsville West | 4 | 5 | xxxxxx8025 | 1909.5 | 0 | INST | 2023-09-27 | R039 | Active |   |
| 50 | 1119 | Campbellsville West | 4 | 6 | xxxxxx2094 | 2269 | 0 | INST | 2023-09-22 | R040 | Active | Meter behind porch |
| 51 | 1205 | Cane Valley | 1 | 1 | xxxxxx4308 | 344.4 | 0 | P-COM | 2023-10-04 |   |   | Unit would not register |
| 52 | 1205 | Cane Valley | 1 | 2 | xxxxxx8102 | 331.9 | 0 | INST | 2023-10-03 | R041 | Active |   |
| 53 | 1205 | Cane Valley | 1 | 3 | xxxxxx1529 | 228.9 | 0 | INST | 2023-09-28 | R042 | Active |   |
| 54 | 1205 | Cane Valley | 1 | 4 | xxxxxx9876 | 169.3 | 2 | P-COM | 2023-09-29 |   |   | No signal at pole |
| 55 | 1205 | Cane Valley | 1 | 5 | xxxxxx8847 | 238.4 | 0 | INST | 2023-10-04 | R043 | Active |   |
| 56 | 1205 | Cane Valley | 1 | 6 | xxxxxx1701 | 155.5 | 2 | P-REF | 2023-10-03 |   |   |   |
| 57 | 1205 | Cane Valley | 1 | 7 | xxxxxx2942 | 250 | 0 | P-REF | 2023-10-03 |   |   | Declined by phone |

… (298 more rows in the original file)

**Sheet: Codes**

| Disposition codes |   |
|---|---|
| INST | Recorder set or meter activated; account enrolled in sample |
| P-COM | Passed over: no dependable communication signal |
| P-REF | Passed over: customer declined |
| P-ACC | Passed over: no safe access to meter |
| P-SEA | Passed over: seasonal (three or more months of zero use in frame year) |
| When an account was passed over, the next in draw order in the same substation and stratum was taken, until the required number was enrolled. |   |

## substation\_frame\_2023.xlsx

[Open the file](inputs/substation_frame_2023.xlsx) · Excel workbook, 12 KB

**Sheet: Frame**

| Residential Load Research - First-Stage Frame and Selection |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rate RS active accounts by substation, billing extract of 31 July 2023. Usage strata by average monthly kWh, Aug 2022 - Jul 2023. File ref. LR-2023-01/F1 |   |   |   |   |   |   |   |   |   |   |   |
| Sub No. | Substation | District | County | Stratum 1<br>&lt; 500 | Stratum 2<br>500-999 | Stratum 3<br>1,000-1,599 | Stratum 4<br>1,600 + | Accounts | Cumulative accounts | Selection number | Selected |
| 1101 | Exie | Campbellsville | Green | 159 | 212 | 499 | 765 | 1635 | 1635 |   |   |
| 1105 | Greensburg | Campbellsville | Green | 464 | 1400 | 777 | 274 | 2915 | 4550 | 4434 | X |
| 1107 | Greensburg South | Campbellsville | Green | 215 | 821 | 1000 | 689 | 2725 | 7275 |   |   |
| 1111 | Summersville | Campbellsville | Green | 58 | 110 | 201 | 194 | 563 | 7838 |   |   |
| 1113 | Campbellsville East | Campbellsville | Taylor | 110 | 433 | 582 | 455 | 1580 | 9418 |   |   |
| 1117 | Campbellsville Industrial | Campbellsville | Taylor | 123 | 574 | 710 | 620 | 2027 | 11445 |   |   |
| 1119 | Campbellsville West | Campbellsville | Taylor | 236 | 1068 | 985 | 612 | 2901 | 14346 | 13078.4 | X |
| 1123 | Elk Horn | Campbellsville | Taylor | 124 | 213 | 393 | 512 | 1242 | 15588 |   |   |
| 1125 | Mannsville | Campbellsville | Taylor | 169 | 433 | 518 | 335 | 1455 | 17043 |   |   |
| 1129 | Saloma | Campbellsville | Taylor | 212 | 438 | 380 | 195 | 1225 | 18268 |   |   |
| 1131 | Spurlington | Campbellsville | Taylor | 353 | 657 | 349 | 98 | 1457 | 19725 |   |   |
| 1201 | Breeding | Columbia | Adair | 162 | 369 | 293 | 170 | 994 | 20719 |   |   |
| 1205 | Cane Valley | Columbia | Adair | 180 | 280 | 564 | 592 | 1616 | 22335 | 21722.9 | X |
| 1207 | Columbia East | Columbia | Adair | 172 | 744 | 504 | 196 | 1616 | 23951 |   |   |
| 1211 | Columbia West | Columbia | Adair | 313 | 1253 | 989 | 485 | 3040 | 26991 |   |   |
| 1213 | Glens Fork | Columbia | Adair | 113 | 249 | 385 | 336 | 1083 | 28074 |   |   |
| 1217 | Knifley | Columbia | Adair | 146 | 243 | 489 | 509 | 1387 | 29461 |   |   |
| 1219 | Center | Columbia | Metcalfe | 209 | 468 | 508 | 294 | 1479 | 30940 | 30367.3 | X |
| 1223 | Edmonton | Columbia | Metcalfe | 178 | 748 | 940 | 629 | 2495 | 33435 |   |   |
| 1225 | Knob Lick | Columbia | Metcalfe | 219 | 425 | 486 | 319 | 1449 | 34884 |   |   |
| 1229 | Summer Shade | Columbia | Metcalfe | 187 | 409 | 436 | 273 | 1305 | 36189 |   |   |
| 1301 | Albany | Jamestown | Clinton | 278 | 407 | 362 | 252 | 1299 | 37488 |   |   |
| 1305 | Cumberland City | Jamestown | Clinton | 306 | 519 | 489 | 299 | 1613 | 39101 | 39011.7 | X |
| 1307 | Seventy Six | Jamestown | Clinton | 210 | 275 | 267 | 133 | 885 | 39986 |   |   |
| 1311 | Bakerton | Jamestown | Cumberland | 224 | 328 | 263 | 100 | 915 | 40901 |   |   |
| 1313 | Burkesville | Jamestown | Cumberland | 265 | 349 | 464 | 309 | 1387 | 42288 |   |   |
| 1317 | Marrowbone | Jamestown | Cumberland | 322 | 445 | 483 | 283 | 1533 | 43821 |   |   |
| 1319 | Creelsboro | Jamestown | Russell | 185 | 260 | 396 | 313 | 1154 | 44975 |   |   |
| 1323 | Eli | Jamestown | Russell | 128 | 183 | 200 | 147 | 658 | 45633 |   |   |
| 1325 | Jamestown | Jamestown | Russell | 149 | 291 | 241 | 141 | 822 | 46455 |   |   |
| 1329 | Lake Shore | Jamestown | Russell | 175 | 249 | 313 | 193 | 930 | 47385 |   |   |
| 1331 | Russell Springs | Jamestown | Russell | 234 | 1102 | 1054 | 647 | 3037 | 50422 | 47656.1 | X |
| 1335 | Salem Road | Jamestown | Russell | 358 | 502 | 413 | 184 | 1457 | 51879 |   |   |
| 1401 | Danville Lexington Ave | Lebanon | Boyle | 187 | 756 | 698 | 400 | 2041 | 53920 |   |   |
| 1405 | Danville South | Lebanon | Boyle | 142 | 612 | 597 | 379 | 1730 | 55650 |   |   |
| 1407 | Junction City | Lebanon | Boyle | 110 | 178 | 348 | 445 | 1081 | 56731 | 56300.6 | X |
| 1411 | Parksville | Lebanon | Boyle | 208 | 451 | 456 | 284 | 1399 | 58130 |   |   |
| 1413 | Perryville | Lebanon | Boyle | 238 | 533 | 537 | 273 | 1581 | 59711 |   |   |
| 1417 | Bryantsville | Lebanon | Garrard | 142 | 267 | 234 | 98 | 741 | 60452 |   |   |
| 1419 | Lancaster | Lebanon | Garrard | 281 | 1002 | 833 | 458 | 2574 | 63026 |   |   |
| 1423 | Paint Lick | Lebanon | Garrard | 182 | 304 | 555 | 582 | 1623 | 64649 |   |   |
| 1425 | Bradfordsville | Lebanon | Marion | 70 | 164 | 223 | 144 | 601 | 65250 | 64945 | X |
| 1429 | Gravel Switch | Lebanon | Marion | 147 | 285 | 415 | 347 | 1194 | 66444 |   |   |
| 1431 | Lebanon | Lebanon | Marion | 122 | 724 | 940 | 609 | 2395 | 68839 |   |   |
| 1435 | Lebanon Bypass | Lebanon | Marion | 152 | 728 | 603 | 325 | 1808 | 70647 |   |   |
| 1437 | Loretto | Lebanon | Marion | 217 | 492 | 366 | 160 | 1235 | 71882 |   |   |
| 1441 | Raywick | Lebanon | Marion | 90 | 173 | 184 | 141 | 588 | 72470 |   |   |
| 1501 | Dunnville | Liberty | Casey | 281 | 622 | 552 | 294 | 1749 | 74219 | 73589.4 | X |
| 1505 | Liberty North | Liberty | Casey | 181 | 375 | 527 | 336 | 1419 | 75638 |   |   |
| 1507 | Liberty South | Liberty | Casey | 200 | 419 | 498 | 373 | 1490 | 77128 |   |   |
| 1511 | Middleburg | Liberty | Casey | 209 | 506 | 406 | 235 | 1356 | 78484 |   |   |
| 1513 | Phil | Liberty | Casey | 159 | 348 | 331 | 163 | 1001 | 79485 |   |   |
| 1517 | Windsor | Liberty | Casey | 170 | 448 | 466 | 317 | 1401 | 80886 |   |   |
| 1519 | Yosemite | Liberty | Casey | 204 | 422 | 552 | 344 | 1522 | 82408 | 82233.9 | X |
| 1523 | Crab Orchard | Liberty | Lincoln | 242 | 546 | 557 | 390 | 1735 | 84143 |   |   |
| 1525 | Hustonville | Liberty | Lincoln | 147 | 355 | 225 | 89 | 816 | 84959 |   |   |
| 1529 | Kings Mountain | Liberty | Lincoln | 177 | 313 | 533 | 549 | 1572 | 86531 |   |   |

… (25 more rows in the original file)

**Sheet: Selection**

| First-stage selection worksheet |   |
|---|---|
| Systematic selection, probability proportional to accounts. D. Hunt, 22 August 2023 |   |
| Accounts in frame | 121022 |
| Substations in frame | 81 |
| Substations selected | 14 |
| Skip interval | 8644.43 |
| Random start | 4434 |
| Order of list | District, county, substation name |
| Selections falling twice on one substation | None |

## system\_peaks\_and\_class\_sales\_2025.xlsx

[Open the file](inputs/system_peaks_and_class_sales_2025.xlsx) · Excel workbook, 15 KB

**Sheet: System Peaks**

| System Monthly Peaks, Calendar 2025 |   |   |   |   |
|---|---|---|---|---|
| Source: System Operations, Liberty control center. Peak demand stated at the customer meter (losses removed). Hour ending, Eastern Prevailing Time. |   |   |   |   |
| Month | Peak date | Day | Hour ending (EPT) | System peak, MW |
| Jan | 2025-01-22 | Wed | 8 | 919.9 |
| Feb | 2025-02-20 | Thu | 8 | 853.2 |
| Mar | 2025-03-06 | Thu | 8 | 682.7 |
| Apr | 2025-04-09 | Wed | 8 | 577.3 |
| May | 2025-05-15 | Thu | 18 | 592.2 |
| Jun | 2025-06-24 | Tue | 18 | 721.3 |
| Jul | 2025-07-29 | Tue | 18 | 784.9 |
| Aug | 2025-08-18 | Mon | 18 | 775.7 |
| Sep | 2025-09-04 | Thu | 18 | 674.6 |
| Oct | 2025-10-06 | Mon | 18 | 550 |
| Nov | 2025-11-11 | Tue | 8 | 646.3 |
| Dec | 2025-12-15 | Mon | 8 | 783.9 |
| 12-month average |   |   |   | 713.5 |

**Sheet: Hourly System Load**

| System load on the twelve monthly peak days, MW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hour ending, Eastern Prevailing Time, at the customer meter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | HE01 | HE02 | HE03 | HE04 | HE05 | HE06 | HE07 | HE08 | HE09 | HE10 | HE11 | HE12 | HE13 | HE14 | HE15 |
| 2025-01-22 | 564.3 | 552.2 | 547.4 | 560.6 | 607.3 | 697.1 | 813.7 | 919.9 | 914 | 860.8 | 791.1 | 733.9 | 690.6 | 659.2 | 644.3 |
| 2025-02-20 | 526 | 511.6 | 507.9 | 522.4 | 565.2 | 648.4 | 753.5 | 853.2 | 846.5 | 798.4 | 733.9 | 684.1 | 639.6 | 614.6 | 601 |
| 2025-03-06 | 430 | 418.2 | 416.5 | 426.1 | 462 | 528.7 | 609.8 | 682.7 | 669.1 | 636.1 | 592.2 | 553.4 | 522.3 | 505.8 | 493.7 |
| 2025-04-09 | 370.4 | 361.2 | 358.7 | 368.4 | 397.1 | 452.3 | 517.8 | 577.3 | 562.4 | 533.8 | 500.8 | 473.3 | 451.4 | 436.4 | 426 |
| 2025-05-15 | 357.7 | 340.6 | 323.3 | 319.5 | 329.2 | 355.4 | 398 | 432 | 457.3 | 476.4 | 494.9 | 518 | 535.7 | 558.6 | 571.2 |
| 2025-06-24 | 431.2 | 409.2 | 387.6 | 380.5 | 390.3 | 420.2 | 467.6 | 512.4 | 540.3 | 562.2 | 589.4 | 618.7 | 644.9 | 669.8 | 687.7 |
| 2025-07-29 | 465.8 | 442.3 | 416.4 | 407.1 | 417.5 | 449.7 | 499.9 | 547.7 | 580.4 | 604.2 | 634 | 666.2 | 698.4 | 723.7 | 744.8 |
| 2025-08-18 | 460.2 | 436 | 413.3 | 404.6 | 414.7 | 448 | 497.8 | 545.5 | 573.1 | 602.7 | 628.9 | 662.3 | 691.1 | 715.1 | 736.1 |
| 2025-09-04 | 408.5 | 384.7 | 365.4 | 359.9 | 370.7 | 400.2 | 446.3 | 484.5 | 512 | 529.7 | 560 | 587.1 | 609.5 | 632 | 648.6 |
| 2025-10-06 | 335.7 | 317.8 | 302.5 | 299.6 | 311.3 | 334.5 | 374.4 | 407.6 | 428.2 | 447.8 | 465.2 | 487.7 | 505.5 | 521.2 | 531.6 |
| 2025-11-11 | 408.5 | 399.8 | 396.8 | 406.8 | 440.3 | 503.6 | 578.1 | 646.3 | 630.5 | 599.8 | 560.5 | 526.3 | 497.9 | 481.6 | 470.7 |
| 2025-12-15 | 490.4 | 478.5 | 473.7 | 486 | 526.1 | 600.9 | 697.4 | 783.9 | 777 | 731.8 | 679.3 | 632.7 | 597.2 | 569.7 | 560.6 |

… (more columns in the original file)

**Sheet: Rate RS 2025**

| Rate RS (Residential and Farm) customers and calendar-month energy, 2025 |   |   |
|---|---|---|
| Source: Revenue Accounting, report RA-114, run 02/09/2026 |   |   |
| Month | Active customers | Energy, kWh |
| Jan | 124531 | 219151000 |
| Feb | 124713 | 191803000 |
| Mar | 124894 | 150081000 |
| Apr | 125076 | 115676000 |
| May | 125257 | 117091000 |
| Jun | 125439 | 147807000 |
| Jul | 125620 | 176150000 |
| Aug | 125802 | 169124000 |
| Sep | 125983 | 132423000 |
| Oct | 126165 | 110207000 |
| Nov | 126346 | 128778000 |
| Dec | 126528 | 182422000 |
| Total / avg | 125530 | 1840713000 |

**Sheet: Substation Telemetry**

| Substation delivered load, sample substations, MW |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: System Operations historian, all classes of service. Hour ending, Eastern Prevailing Time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Sub No. | Substation | HE01 | HE02 | HE03 | HE04 | HE05 | HE06 | HE07 | HE08 | HE09 | HE10 | HE11 | HE12 | HE13 |
| 2025-01-22 | 1105 | Greensburg | 7.74 | 7.52 | 7.46 | 7.4 | 7.51 | 8.35 | 9.6 | 11.08 | 12.43 | 11.61 | 10.91 | 10.28 | 9.58 |
| 2025-01-22 | 1119 | Campbellsville West | 10.95 | 10.32 | 10.21 | 10.69 | 11.94 | 14.18 | 16.62 | 19.03 | 17.78 | 16.42 | 15.2 | 13.68 | 12.89 |
| 2025-01-22 | 1205 | Cane Valley | 8.16 | 7.79 | 7.69 | 7.74 | 8.02 | 8.89 | 10.58 | 12.77 | 14.19 | 13.92 | 12.56 | 11.21 | 10.16 |
| 2025-01-22 | 1219 | Center | 7.08 | 6.73 | 6.63 | 6.45 | 6.79 | 7.64 | 8.97 | 10.7 | 12.36 | 12.39 | 10.88 | 9.78 | 8.64 |
| 2025-01-22 | 1305 | Cumberland City | 5.41 | 5.24 | 4.97 | 5.09 | 5.15 | 5.8 | 6.73 | 7.75 | 8.81 | 8.23 | 7.51 | 6.99 | 6.52 |
| 2025-01-22 | 1331 | Russell Springs | 12.65 | 12.76 | 12.15 | 12.32 | 12.78 | 13.95 | 16.33 | 19.19 | 21.5 | 19.9 | 18.72 | 17.11 | 16.01 |
| 2025-01-22 | 1407 | Junction City | 5.26 | 5.09 | 5 | 5.22 | 5.75 | 6.88 | 8.14 | 9.34 | 8.78 | 7.94 | 7.28 | 6.63 | 6.33 |
| 2025-01-22 | 1425 | Bradfordsville | 2.74 | 2.7 | 2.68 | 2.87 | 3.13 | 3.74 | 4.39 | 5.07 | 4.94 | 4.33 | 3.94 | 3.68 | 3.29 |
| 2025-01-22 | 1501 | Dunnville | 5.41 | 5.23 | 5.26 | 5.42 | 5.98 | 7 | 8.21 | 9.17 | 8.6 | 8.1 | 7.46 | 6.97 | 6.45 |
| 2025-01-22 | 1519 | Yosemite | 6.08 | 5.85 | 5.98 | 6.18 | 6.78 | 7.78 | 9.29 | 10.55 | 10.19 | 8.96 | 8.37 | 7.91 | 7.31 |
| 2025-01-22 | 1537 | Waynesburg | 4.45 | 4.42 | 4.31 | 4.55 | 4.96 | 5.94 | 7.08 | 7.95 | 7.59 | 6.99 | 6.29 | 5.86 | 5.46 |
| 2025-01-22 | 1701 | Bronston | 5.64 | 5.45 | 5.33 | 5.7 | 6.16 | 7.45 | 8.72 | 9.89 | 9.34 | 8.63 | 7.71 | 7.35 | 6.55 |
| 2025-01-22 | 1725 | Somerset Mall | 9.26 | 9.03 | 8.97 | 9.21 | 10.04 | 11.43 | 13.31 | 14.69 | 14.04 | 12.92 | 12.26 | 11.65 | 11.03 |
| 2025-01-22 | 1737 | Livingston | 3.81 | 3.67 | 3.7 | 3.78 | 4.14 | 5 | 6.01 | 6.96 | 6.64 | 5.89 | 5.3 | 4.87 | 4.58 |
| 2025-07-29 | 1105 | Greensburg | 6.81 | 6.63 | 6.04 | 5.82 | 5.65 | 5.96 | 6.41 | 7.25 | 7.85 | 8.12 | 8.45 | 9.12 | 9.43 |
| 2025-07-29 | 1119 | Campbellsville West | 8.16 | 7.32 | 7.1 | 6.86 | 6.97 | 7.56 | 8.51 | 9.38 | 9.8 | 10.32 | 11.08 | 11.71 | 12.37 |
| 2025-07-29 | 1205 | Cane Valley | 4.93 | 4.76 | 4.45 | 4.13 | 4.06 | 4.23 | 4.41 | 5.11 | 5.47 | 5.65 | 6.13 | 6.31 | 6.81 |
| 2025-07-29 | 1219 | Center | 4.45 | 4.34 | 4 | 3.69 | 3.56 | 3.66 | 3.91 | 4.4 | 4.86 | 5.08 | 5.32 | 5.8 | 6.12 |
| 2025-07-29 | 1305 | Cumberland City | 3.46 | 3.38 | 3.07 | 2.92 | 2.86 | 2.9 | 3.18 | 3.62 | 3.87 | 4.08 | 4.27 | 4.56 | 4.8 |
| 2025-07-29 | 1331 | Russell Springs | 10.32 | 10.01 | 8.94 | 8.55 | 8.33 | 8.57 | 9.25 | 10.19 | 11.25 | 11.62 | 12.28 | 13.16 | 14.13 |
| 2025-07-29 | 1407 | Junction City | 2.9 | 2.67 | 2.45 | 2.37 | 2.4 | 2.62 | 2.94 | 3.21 | 3.35 | 3.51 | 3.84 | 4.09 | 4.38 |
| 2025-07-29 | 1425 | Bradfordsville | 1.94 | 1.76 | 1.64 | 1.57 | 1.63 | 1.72 | 1.98 | 2.13 | 2.19 | 2.33 | 2.49 | 2.68 | 2.87 |
| 2025-07-29 | 1501 | Dunnville | 3.68 | 3.36 | 3.14 | 3.11 | 3.11 | 3.43 | 3.91 | 4.17 | 4.4 | 4.61 | 4.94 | 5.19 | 5.53 |
| 2025-07-29 | 1519 | Yosemite | 3.96 | 3.65 | 3.32 | 3.34 | 3.49 | 3.68 | 4.29 | 4.62 | 4.7 | 4.99 | 5.35 | 5.61 | 5.96 |
| 2025-07-29 | 1537 | Waynesburg | 3.15 | 2.73 | 2.61 | 2.52 | 2.54 | 2.8 | 3.13 | 3.43 | 3.52 | 3.82 | 4.06 | 4.32 | 4.76 |
| 2025-07-29 | 1701 | Bronston | 3.69 | 3.35 | 3.11 | 2.97 | 3.02 | 3.23 | 3.7 | 4.01 | 4.26 | 4.44 | 4.73 | 5.22 | 5.54 |
| 2025-07-29 | 1725 | Somerset Mall | 7.68 | 7.17 | 6.76 | 6.77 | 6.98 | 7.56 | 8.55 | 9.19 | 9.54 | 10.01 | 10.74 | 11.18 | 11.82 |
| 2025-07-29 | 1737 | Livingston | 3.05 | 2.85 | 2.71 | 2.64 | 2.71 | 2.95 | 3.36 | 3.62 | 3.81 | 3.9 | 4.22 | 4.43 | 4.7 |

… (more columns in the original file)
