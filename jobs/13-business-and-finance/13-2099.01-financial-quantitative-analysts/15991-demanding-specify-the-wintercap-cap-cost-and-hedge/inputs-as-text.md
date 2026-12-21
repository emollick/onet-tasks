# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-02\_Williams\_WinterCap\_model\_use.eml

[Open the file](inputs/2026-03-02_Williams_WinterCap_model_use.eml) · email, 3 KB

```
From: Wanda Williams <wanda.williams@meduxnekeagenergy.example>
To: Charles Lawrence <charles.lawrence@meduxnekeagenergy.example>
Cc: Albert Brown <albert.brown@meduxnekeagenergy.example>, Amanda Cooper <amanda.cooper@meduxnekeagenergy.example>, Noah Okafor <noah.okafor@meduxnekeagenergy.example>
Date: Mon, 02 Mar 2026 16:42:00 -0500
Subject: RE: FW: WinterCap model - what the Committee needs from it

Charles,

Thank you for the update. To be clear about what we will use this model for:

1. On 15 June we announce the cap. The model has to tell us what enrolment fee, and what premium over the expected winter price, covers the expected cost of the cap credits.

2. Albert then has to buy the hedge. He may use listed calls on HO futures (OH) or average price calls (AT), in whole lots of 42,000 gallons, through Penhallow. The custom has been one purchase in the first week of October. His authority runs from 15 June to 30 April, so he can buy earlier or in stages if the specification gives him a rule to follow.

3. The Board has set a limit of $1.5 million on the season's cap credits, net of hedge proceeds, in a 1-in-20 winter. I sign for that number. I want to know how the model will produce it and how far I can lean on it. 2021-22 cost us about $7.0 million in credits and I do not intend to explain a season like that twice.

I am not asking for a fee or a hedge quantity now. I am asking for a design we can approve on 26 March so that Noah can build in April and May.

Amanda's note is below. Please see that the specification deals with it.

Wanda

Wanda Williams
Chief Financial Officer
Meduxnekeag Energy Company
41 Cary Mill Road, Houlton, Maine

-----Original Message-----
From: Amanda Cooper
Sent: Friday, February 27, 2026 11:08 AM
To: Wanda Williams
Subject: Tank monitors for WinterCap

Wanda,

I would like the tank monitors (DR-01 on the request list) to be first call on the model data money. Today we only know what we pump into a tank, not what the house burns. Five hundred monitors on capped accounts would give us true daily consumption, and I have always understood that volume is where our cap estimates go wrong.

There is an operating case as well. Olivia's dispatchers have stretched the October and April routes three years running and the drivers still find tanks nearly full. Then every cold snap they are scrambling to get around everybody. Monitors would end that.

The vendor is holding the price until 31 March. The whole order fits inside the approved amount.

Amanda

Amanda Cooper
Vice President, Operations
```

## 2026-03-03\_Montgomery\_data\_extracts.eml

[Open the file](inputs/2026-03-03_Montgomery_data_extracts.eml) · email, 2 KB

```
From: Sergio Montgomery <sergio.montgomery@meduxnekeagenergy.example>
To: Charles Lawrence <charles.lawrence@meduxnekeagenergy.example>
Cc: Noah Okafor <noah.okafor@meduxnekeagenergy.example>
Date: Tue, 03 Mar 2026 10:17:00 -0500
Subject: WinterCap data extracts and system dates

Charles,

The extracts you asked for are in the project folder. Notes for whoever picks this up:

- Delivery tickets. 600 accounts, drawn yesterday from the active account list in the new billing system. 200 per zone. Full history for each account back to July 2015 came across at conversion. Ask if you want more accounts; we can run the whole active book at any time.

- Closed accounts did not come across at conversion. They sit in the old Cardinal billing system, which is read-only. Cardinal is switched off on 30 June and the backups go to destruction the same week under the retention schedule. There are roughly 19,000 closed residential accounts in it.

- Rack prices. The load table keeps one date column and we store whatever date the feed sends. Until the end of August 2020 the feed was OilDesk. From 1 September 2020 it has been Terminal Price Service. Same terminals, same products. A few K-1 prices are missing at Searsport.

- Posted retail prices come from the pricing screen and are what customers were charged. I have not touched them.

- Futures are as published by the exchange. I have not built a continuous series. Charles, I believe you made your own.

- Enrolment. We load accepted enrolments only. The mailing file is built fresh each June and cleared down in October.

- Developer time. I can give the project 45 developer days between now and 15 June. After that the team is on the propane billing release until November.

Sergio

Sergio Montgomery
Data Services
```

## MS-07\_Model\_Specification\_Standard.pdf

[Open the file](inputs/MS-07_Model_Specification_Standard.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Meduxnekeag Energy Company   MS-07
Page 1
MS-07 Standard for Model Specifications
Issued by the Model Risk Committee. Approved 14 November 2023. Chair: Wanda Williams, Chief Financial Officer.
Secretary: Jessica Weber, Internal Audit.
1. Purpose
A model specification is the agreement between the people who will rely on a model and the person who
will build it. It is approved before any code is written. Once approved, the builder works from the
specification alone and the author need not be available.
2. Tiers
Tier 1: models that enter the audited financial statements. Tier 2: models that set customer prices or direct
hedge purchases. Tier 3: all others. The WinterCap model is Tier 2.
3. What a specification contains
3.1 The decisions the model will support, the quantity it estimates, and the date or dates on which it is run.
3.2 Every equation, with each symbol, its unit and its source. Two competent builders working apart should
arrive at the same model.
3.3 For every parameter estimated from data: the starting value, its standard error, the sample window, the
number of observations and the reason for the window.
3.4 The alternatives considered and the evidence on which they were set aside.
3.5 The exact rules by which each input series is dated, joined, cleaned and rolled.
3.6 Known limitations, with the direction of any error and a view of its size in dollars.
4. Limits on Tier 2 models
4.1 A Tier 2 specification carries no more than twelve parameters estimated from Company data. Quoted
market prices and volatilities, contract terms, calendar rules, and constants fixed in advance for a stated
reason do not count toward the twelve. Fixed effects and monthly dummies do count, one for each.
4.2 Where an effect is left out to stay within the limit, the specification says so and gives its likely size.
5. Testing
5.1 Acceptance tests are written into the specification with numerical pass marks before the model is built.
5.2 For each test the specification states how many independent observations it rests on and what size of
error it could and could not detect.
5.3 Test data are held out in a way that reflects how the model will be used.
6. Data to be collected
6.1 Where the model needs data the Company does not hold, the specification names the field, how it will be
recorded, who owns it, the date from which it is needed and the equation it feeds.

--- page 2 of 2 ---
Meduxnekeag Energy Company   MS-07
Page 2
6.2 Requests are ranked. A request that cannot be tied to an equation or a test is not funded from the model
budget.
7. Form
7.1 The specification is a Word document of not more than twelve pages, including tables. Supporting
estimates go in a separate workbook that the Committee can trace from source file to reported figure.
7.2 The first page states what the Committee is asked to approve.
```

## WC-TERMS\_rev9\_WinterCap\_program\_terms.pdf

[Open the file](inputs/WC-TERMS_rev9_WinterCap_program_terms.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Meduxnekeag Energy Company   WC-TERMS rev. 9
Page 1
WinterCap Price Protection: Program Terms
Document WC-TERMS, revision 9, in force from 1 June 2025. Owner: Olivia Dunn, Customer Programs. The 2026-27 offer
will be made on these terms.
1. The program
WinterCap is offered each year to residential heating customers in the Valley, Houlton and Penobscot zones.
An enrolled customer pays the lower of the cap price and the posted price on every delivery made from 1
October to 30 April. There is no minimum purchase and no limit on gallons.
2. Eligibility
The account must be residential, in good standing, and on automatic delivery for the whole of the protection
period. An account that enrols from will-call is moved to automatic delivery before 1 October. Commercial,
municipal and agricultural accounts are not eligible.
3. The cap price
The Company announces one No. 2 heating oil cap for each zone on 15 June, or the next business day. The
same cap is open to every eligible account that enrols on or before 30 September. The Company will not
withdraw or amend the offer during that period.
The K-1 cap is the No. 2 cap plus $0.50 per gallon. The 50/50 blend cap is the No. 2 cap plus $0.25 per
gallon. These differentials have been the same since 2015.
By practice the No. 2 cap has been set $0.25 per gallon above the price the Company expects to post over the
winter, judged from the futures strip on the announcement date.
4. The cap credit
For each delivery the cap credit is gallons delivered multiplied by the amount, if any, by which the posted
price exceeds the cap for the product delivered.
For deliveries from 1 October 2019 the posted price is the one in force on the day of delivery. For the
2015-16 to 2018-19 seasons the posted price was averaged over the calendar month of delivery and the
credit was computed on that average.
5. The posted price
The posted price for a calendar day is the rack price in effect at 12:01 a.m. that day at the terminal serving
the zone, plus the zone margin. Terminals publish at about 6 p.m. on business days, after the futures
settlement. A published price takes effect on the next business day and stays in effect until replaced.
Margins are reset on 1 June each year and are not changed during the season. The K-1 posted price carries a
further $0.04 per gallon for handling. The blend is posted at the average of No. 2 and K-1.

--- page 2 of 2 ---
Meduxnekeag Energy Company   WC-TERMS rev. 9
Page 2
Year from 1 June
Valley
Houlton
Penobscot
2015-16
$0.680
$0.650
$0.620
2016-17
$0.712
$0.682
$0.652
2017-18
$0.744
$0.714
$0.684
2018-19
$0.776
$0.746
$0.716
2019-20
$0.808
$0.778
$0.748
2020-21
$0.840
$0.810
$0.780
2021-22
$0.872
$0.842
$0.812
2022-23
$0.950
$0.920
$0.890
2023-24
$0.970
$0.940
$0.910
2024-25
$0.990
$0.960
$0.930
2025-26
$1.010
$0.980
$0.950
Table 1. Zone margin over rack, No. 2 heating oil, dollars per gallon.
6. Enrolment
Offer letters are mailed in the second week of June to all eligible accounts. Customers enrol by post, by
telephone or at a branch. A reminder postcard goes out in the first week of September. The enrolment fee is
charged per account at enrolment and is not refundable. Fees by season are in the program history
workbook.
Enrolment is counted in the week the fee is taken. Weekly counts are circulated each Friday during the offer
period.
7. Products supplied
Indoor tanks receive No. 2 heating oil. Outdoor tanks receive either K-1 all year or the 50/50 blend from
about 10 November to 31 March and No. 2 otherwise, according to the burner. The product code is printed
on every delivery ticket.
8. Cancellation and moves
A customer may cancel at any time. Deliveries after cancellation are at the posted price. If the property is
sold the cap does not pass to the buyer.
9. Revision history
Rev. 7, June 2019: credit moved from monthly average to day-of-delivery price (Section 4). Rev. 8, June
2022: fee schedule removed to the history workbook. Rev. 9, June 2025: zone names only.
```

## WinterCap\_model\_spec\_draft\_v0.3.docx

[Open the file](inputs/WinterCap_model_spec_draft_v0.3.docx) · Word document, 37 KB

#### WinterCap Cap Cost and Hedge Model

Working draft v0.3. Charles Lawrence, Treasury Analytics. 24 February 2026. Not yet submitted to the Committee.

##### 1. Purpose

The model gives the expected cap credits for a season and the number of HO calls needed to cover them. It is run once a season, on 1 October, when enrolment has closed and the enrolled count is known.

##### 2. Structure

Expected credits = expected capped gallons × value of a call on HO. Gallons and price are estimated separately and multiplied together month by month. Gallons delivered in a month are matched to the HO contract of the same name, so January gallons use HOF.

The strike for each month is the No. 2 cap less zone margin less average basis. K-1 and blend gallons are converted to No. 2 at par.

##### 3. Gallons

Monthly delivered gallons per active account, by zone, regressed on heating degree days and other terms. 125 months and three zones, 375 observations, October 2015 to February 2026, capped and standard accounts together.

| Term                                     | Coefficient                    |
|------------------------------------------|--------------------------------|
| Degree days (65 F base), month           | 0.0688                         |
| Degree days squared, per 10,000          | 0.0771                         |
| Trend, per month                         | -0.2047                        |
| Log of posted price                      | -7.71 (elasticity about -0.11) |
| Month dummies (11) and zone dummies (2)  | not shown                      |
| R-squared                                | 0.96                           |
| R-squared, random 20% of months held out | 0.95                           |

A version with degree days alone reached a lower fit, so the full set is proposed. The fit is strong enough that I see little to gain from further work on volume beyond what tank monitors would add.

##### 4. Price

Option value from Black (1976). Volatility is the annualized standard deviation of daily log changes in the front-month HO series over the last ten years, 33.3%. Basis is the average difference between Bangor No. 2 rack and front-month HO over June 2015 to February 2026.

##### 5. Hedge ratio

Daily changes in the Bangor No. 2 rack price were regressed on daily changes in front-month HO, June 2015 to February 2026. The slope is 0.755 (standard error 0.014, 2,702 days, R-squared 0.54). Hedge lots = 0.755 × expected capped gallons ÷ 42,000. This agrees with the 75% coverage that Albert has used in past seasons.

##### 6. Validation

Hold out a random 20% of zone-months. Accept if R-squared on the held-out months is above 0.90. For the Board limit, count the seasons in which credits net of hedges exceeded the modeled 1-in-20 figure and accept if there are none or one.

##### 7. Data wanted

DR-01, tank monitors, \$78,000. DR-05, option settlement history, \$22,000. Together \$100,000 and 16 developer days.

##### 8. Open points

Whether to add a wind term. Whether the fee should vary by zone. Albert has asked for the output by contract month in lots.

## branch\_weather\_daily.csv

[Open the file](inputs/branch_weather_daily.csv) · CSV table, 212 KB

| date | valley\_tmax\_f | valley\_tmin\_f | houlton\_tmax\_f | houlton\_tmin\_f | penobscot\_tmax\_f | penobscot\_tmin\_f |
|---|---|---|---|---|---|---|
| 2005-07-01 | 70 | 54 | 73 | 58 | 73 | 62 |
| 2005-07-02 | 69 | 60 | 77 | 48 | 76 | 53 |
| 2005-07-03 | 73 | 55 | 73 | 54 | 79 | 54 |
| 2005-07-04 | 76 | 55 | 71 | 53 | 76 | 54 |
| 2005-07-05 | 75 | 52 | 76 | 50 | 78 | 58 |
| 2005-07-06 | 72 | 56 | 72 | 57 | 78 | 50 |
| 2005-07-07 | 75 | 56 | 71 | 57 | 78 | 58 |
| 2005-07-08 | 68 | 59 | 71 | 57 | 66 | 60 |
| 2005-07-09 | 74 | 52 | 71 | 53 | 77 | 54 |
| 2005-07-10 | 73 | 54 | 75 | 64 | 76 | 56 |
| 2005-07-11 | 73 | 54 | 74 | 53 | 77 | 55 |
| 2005-07-12 | 74 | 54 | 77 | 51 | 77 | 57 |
| 2005-07-13 | 73 | 57 | 74 | 56 | 77 | 62 |
| 2005-07-14 | 79 | 53 | 70 | 54 | 77 | 59 |
| 2005-07-15 | 76 | 54 | 79 | 60 | 76 | 58 |
| 2005-07-16 | 78 | 48 | 72 | 55 | 77 | 54 |
| 2005-07-17 | 74 | 53 | 68 | 60 | 78 | 53 |
| 2005-07-18 | 70 | 60 | 73 | 62 | 75 | 57 |
| 2005-07-19 | 74 | 62 | 82 | 51 | 78 | 59 |
| 2005-07-20 | 76 | 54 | 75 | 55 | 82 | 60 |
| 2005-07-21 | 75 | 57 | 72 | 61 | 82 | 58 |
| 2005-07-22 | 76 | 62 | 80 | 58 | 80 | 58 |
| 2005-07-23 | 70 | 57 | 78 | 58 | 78 | 64 |
| 2005-07-24 | 75 | 52 | 73 | 59 | 79 | 57 |
| 2005-07-25 | 75 | 55 | 74 | 57 | 78 | 56 |
| 2005-07-26 | 76 | 57 | 72 | 57 | 76 | 56 |
| 2005-07-27 | 72 | 55 | 78 | 53 | 79 | 57 |
| 2005-07-28 | 73 | 59 | 72 | 63 | 73 | 59 |
| 2005-07-29 | 72 | 58 | 85 | 51 | 80 | 61 |
| 2005-07-30 | 66 | 55 | 67 | 57 | 73 | 56 |
| 2005-07-31 | 73 | 51 | 73 | 55 | 81 | 55 |
| 2005-08-01 | 66 | 60 | 69 | 57 | 81 | 54 |
| 2005-08-02 | 77 | 60 | 81 | 59 | 80 | 58 |
| 2005-08-03 | 82 | 57 | 77 | 57 | 81 | 60 |
| 2005-08-04 | 77 | 55 | 79 | 57 | 82 | 62 |
| 2005-08-05 | 77 | 60 | 81 | 61 | 85 | 59 |
| 2005-08-06 | 75 | 56 | 78 | 55 | 81 | 56 |
| 2005-08-07 | 76 | 57 | 77 | 58 | 75 | 62 |
| 2005-08-08 | 78 | 54 | 72 | 57 | 82 | 54 |
| 2005-08-09 | 74 | 55 | 73 | 56 | 78 | 58 |
| 2005-08-10 | 73 | 54 | 77 | 59 | 77 | 60 |
| 2005-08-11 | 76 | 57 | 76 | 55 | 74 | 64 |
| 2005-08-12 | 73 | 53 | 76 | 56 | 77 | 56 |
| 2005-08-13 | 75 | 49 | 74 | 52 | 73 | 57 |
| 2005-08-14 | 66 | 57 | 66 | 57 | 80 | 54 |
| 2005-08-15 | 73 | 55 | 72 | 53 | 75 | 60 |
| 2005-08-16 | 76 | 54 | 69 | 52 | 79 | 55 |
| 2005-08-17 | 71 | 54 | 75 | 51 | 76 | 56 |
| 2005-08-18 | 79 | 54 | 77 | 56 | 79 | 61 |
| 2005-08-19 | 79 | 52 | 76 | 52 | 77 | 57 |
| 2005-08-20 | 67 | 52 | 71 | 52 | 69 | 58 |
| 2005-08-21 | 72 | 54 | 78 | 48 | 74 | 59 |
| 2005-08-22 | 76 | 56 | 72 | 53 | 76 | 62 |
| 2005-08-23 | 69 | 57 | 75 | 52 | 80 | 54 |
| 2005-08-24 | 67 | 55 | 70 | 52 | 76 | 61 |
| 2005-08-25 | 73 | 48 | 70 | 52 | 68 | 56 |
| 2005-08-26 | 65 | 49 | 67 | 50 | 74 | 47 |
| 2005-08-27 | 74 | 49 | 74 | 50 | 68 | 52 |
| 2005-08-28 | 71 | 49 | 72 | 55 | 72 | 57 |

… (7,489 more rows in the original file)

## broker\_option\_indications\_20260227.xlsx

[Open the file](inputs/broker_option_indications_20260227.xlsx) · Excel workbook, 6 KB

**Sheet: Indications**

| Penhallow Commodity Partners LLC |   |   |   |   |   |
|---|---|---|---|---|---|
| Indicative HO option levels for Meduxnekeag Energy Company |   |   |   |   |   |
| Ref. PCP-26-0311   As of close 27 February 2026   Indications only, not firm. Lot 42,000 gal. |   |   |   |   |   |
| American options on HO futures (OH) | Futures settle | Option expiry | ATM vol % | Call vol, strike +10% | Call vol, strike +20% |
| HOU26 | 2.3835 | 2026-08-26 | 33.6 | 35.2 | 37.3 |
| HOV26 | 2.3886 | 2026-09-25 | 32.9 | 34.5 | 36.6 |
| HOX26 | 2.3992 | 2026-10-27 | 32.2 | 33.8 | 35.9 |
| HOZ26 | 2.4083 | 2026-11-24 | 31.7 | 33.3 | 35.4 |
| HOF27 | 2.4151 | 2026-12-28 | 31.1 | 32.7 | 34.8 |
| HOG27 | 2.4095 | 2027-01-26 | 30.5 | 32.1 | 34.2 |
| HOH27 | 2.3823 | 2027-02-23 | 29.9 | 31.5 | 33.6 |
| HOJ27 | 2.3561 | 2027-03-25 | 29.1 | 30.7 | 32.8 |
| HOK27 | 2.3359 | 2027-04-27 | 28.6 | 30.2 | 32.3 |
| Average price options (AT), calendar month | Swap level | Last averaging day | ATM vol % | Call vol, strike +10% | Call vol, strike +20% |
| Oct-26 | 2.3992 | 2026-10-30 | 31.7 | 33.2 | 35.1 |
| Nov-26 | 2.4083 | 2026-11-30 | 31.2 | 32.7 | 34.6 |
| Dec-26 | 2.4151 | 2026-12-31 | 30.2 | 31.7 | 33.6 |
| Jan-27 | 2.4095 | 2027-01-29 | 29.8 | 31.3 | 33.2 |
| Feb-27 | 2.3823 | 2027-02-26 | 29.1 | 30.6 | 32.5 |
| Mar-27 | 2.3561 | 2027-03-31 | 28.5 | 30 | 31.9 |
| Apr-27 | 2.3359 | 2027-04-30 | 27.9 | 29.4 | 31.3 |
| Vols quoted on the futures (OH) and on the monthly average (AT). Size on request; typical clip 25 to 100 lots. Strikes beyond +20% quoted on request. |   |   |   |   |   |

## data\_requests\_project\_26-114.xlsx

[Open the file](inputs/data_requests_project_26-114.xlsx) · Excel workbook, 7 KB

**Sheet: Requests**

| WinterCap model: data requests received |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Approved envelope, project 26-114: \$115,000. Developer time: 45 days to 15 June 2026. Costs are first-year, all in. No carry-over from other budgets. |   |   |   |   |   |   |
| ref | request | proposed by | cost\_usd | developer\_days | earliest\_live | proposer note |
| DR-01 | Cellular tank monitors on 500 capped accounts, daily level readings | Amanda Cooper | 78000 | 12 | 1 Sep 2026 | True household burn instead of delivered gallons. Hardware \$118 each plus install and data plan. Quote held to 31 March. |
| DR-02 | Offer and response log: every account offered, date, channel, accepted or declined, date of response | Olivia Dunn | 14000 | 11 | 15 Jun 2026 | Branches would log telephone and counter declines as well. Non-responders closed out on 30 September. |
| DR-03 | Four added questions at enrolment: tank indoors or outdoors, other heating in the home, type, year installed | Olivia Dunn | 9500 | 5 | 15 Jun 2026 | Asked of everyone who enrols. Printing, call script and two screen fields. |
| DR-04 | Rack feed: store publication time and effective date as separate fields | Sergio Montgomery | 3000 | 3 | 1 May 2026 | Table change and loader change. |
| DR-05 | Purchase of exchange settlement history for HO options | Albert Brown | 22000 | 4 | On order | Vendor archive runs from 2006. Price list unchanged for two years. |
| DR-06 | Daily winter offers for K-1 and No. 2 from three wholesale suppliers, with volume available and allocation status | Albert Brown | 18000 | 6 | 1 Nov 2026 | Suppliers quote by telephone and text, good for the day. Part-time clerk November to March plus entry screen. Screen must be built before 15 June. |
| DR-07 | Hourly gridded weather for the service area | Noah Okafor | 19000 | 6 | On order | Provider archive starts in 1980. |
| DR-08 | Competitor retail price survey by zone | Amanda Cooper | 26000 | 3 | 1 Jul 2026 | The State publishes a weekly average price. This would show prices by dealer. |
| DR-09 | Smart thermostat panel, 150 volunteer households | Amanda Cooper | 41000 | 9 | 1 Oct 2026 | Indoor temperature and burner run time. |
| DR-10 | Extract of closed residential accounts from Cardinal: tickets, program flag, open and close dates | Sergio Montgomery | 8500 | 8 | Any time while system is up | About 19,000 accounts. Needs a contractor who knows the old file layout. |
| DR-11 | Full ticket extract for all active accounts | Sergio Montgomery | 6000 | 9 | Any time | Replaces the 600-account sample. |

## delivery\_tickets\_sample.csv

[Open the file](inputs/delivery_tickets_sample.csv) · CSV table, 1.5 MB

| ticket\_no | account\_no | zone | delivery\_date | product | gallons | program | delivery\_type |
|---|---|---|---|---|---|---|---|
| 4010118 | 152222 | PENOBSCOT | 2015-07-02 | HO2 | 157.1 | STD | AUTO |
| 4010397 | 164117 | PENOBSCOT | 2015-07-02 | K1 | 161.8 | STD | AUTO |
| 4010612 | 130587 | VALLEY | 2015-07-04 | HO2 | 159.3 | STD | AUTO |
| 4010783 | 142971 | PENOBSCOT | 2015-07-06 | HO2 | 153.2 | STD | AUTO |
| 4011005 | 178299 | VALLEY | 2015-07-08 | HO2 | 136.8 | STD | AUTO |
| 4011216 | 108499 | HOULTON | 2015-07-13 | HO2 | 146.6 | STD | AUTO |
| 4011457 | 119877 | VALLEY | 2015-07-14 | K1 | 175.0 | STD | WILL |
| 4011835 | 173281 | VALLEY | 2015-07-14 | HO2 | 159.6 | STD | AUTO |
| 4011928 | 144579 | HOULTON | 2015-07-16 | HO2 | 150.0 | STD | WILL |
| 4012257 | 146812 | HOULTON | 2015-07-17 | HO2 | 162.4 | STD | AUTO |
| 4012388 | 159622 | HOULTON | 2015-07-18 | HO2 | 167.2 | STD | AUTO |
| 4012717 | 152195 | PENOBSCOT | 2015-07-18 | HO2 | 155.8 | STD | AUTO |
| 4013158 | 160249 | PENOBSCOT | 2015-07-18 | HO2 | 146.8 | STD | AUTO |
| 4013373 | 181176 | VALLEY | 2015-07-21 | HO2 | 172.1 | STD | AUTO |
| 4013444 | 111170 | HOULTON | 2015-07-25 | HO2 | 159.9 | STD | AUTO |
| 4013999 | 110413 | PENOBSCOT | 2015-07-27 | HO2 | 154.1 | STD | AUTO |
| 4014243 | 130353 | PENOBSCOT | 2015-07-27 | HO2 | 150.0 | STD | WILL |
| 4014523 | 119549 | HOULTON | 2015-07-28 | K1 | 150.0 | STD | WILL |
| 4014554 | 166965 | PENOBSCOT | 2015-07-28 | HO2 | 152.7 | STD | AUTO |
| 4015128 | 170747 | PENOBSCOT | 2015-07-28 | HO2 | 160.3 | STD | AUTO |
| 4015409 | 149147 | HOULTON | 2015-07-31 | HO2 | 100.0 | STD | WILL |
| 4015836 | 170741 | HOULTON | 2015-07-31 | HO2 | 150.7 | STD | AUTO |
| 4015913 | 153820 | VALLEY | 2015-07-31 | HO2 | 150.0 | STD | WILL |
| 4016145 | 112840 | HOULTON | 2015-08-05 | HO2 | 151.7 | STD | AUTO |
| 4016194 | 153316 | HOULTON | 2015-08-05 | HO2 | 156.2 | STD | AUTO |
| 4016600 | 111271 | HOULTON | 2015-08-06 | HO2 | 172.2 | STD | AUTO |
| 4017072 | 112403 | PENOBSCOT | 2015-08-06 | HO2 | 150.0 | STD | WILL |
| 4017285 | 140739 | PENOBSCOT | 2015-08-06 | HO2 | 181.2 | STD | AUTO |
| 4017427 | 113490 | HOULTON | 2015-08-10 | K1 | 144.9 | STD | AUTO |
| 4017485 | 153416 | HOULTON | 2015-08-10 | HO2 | 148.8 | STD | AUTO |
| 4017957 | 166860 | HOULTON | 2015-08-10 | HO2 | 157.5 | STD | AUTO |
| 4018498 | 102127 | VALLEY | 2015-08-10 | HO2 | 175.7 | STD | AUTO |
| 4018674 | 151531 | VALLEY | 2015-08-10 | HO2 | 158.6 | STD | AUTO |
| 4018941 | 160244 | HOULTON | 2015-08-11 | HO2 | 171.7 | STD | AUTO |
| 4019407 | 188451 | PENOBSCOT | 2015-08-12 | HO2 | 165.0 | STD | AUTO |
| 4019662 | 179464 | HOULTON | 2015-08-14 | HO2 | 142.7 | STD | AUTO |
| 4019933 | 167988 | HOULTON | 2015-08-17 | HO2 | 125.0 | STD | WILL |
| 4020415 | 139775 | PENOBSCOT | 2015-08-17 | HO2 | 100.0 | STD | WILL |
| 4020810 | 143595 | HOULTON | 2015-08-19 | HO2 | 139.8 | STD | AUTO |
| 4021232 | 176735 | HOULTON | 2015-08-21 | HO2 | 150.0 | STD | WILL |
| 4021793 | 183868 | HOULTON | 2015-08-21 | K1 | 175.0 | STD | WILL |
| 4022264 | 176396 | PENOBSCOT | 2015-08-21 | HO2 | 171.4 | STD | AUTO |
| 4022407 | 175577 | VALLEY | 2015-08-21 | K1 | 150.0 | STD | WILL |
| 4022786 | 183640 | HOULTON | 2015-08-22 | HO2 | 131.7 | STD | AUTO |
| 4023159 | 102365 | PENOBSCOT | 2015-08-22 | HO2 | 180.9 | STD | AUTO |
| 4023247 | 123482 | PENOBSCOT | 2015-08-24 | HO2 | 150.0 | STD | WILL |
| 4023322 | 130745 | PENOBSCOT | 2015-08-24 | HO2 | 170.4 | STD | AUTO |
| 4023757 | 169519 | PENOBSCOT | 2015-08-24 | HO2 | 180.4 | STD | AUTO |
| 4024040 | 136188 | VALLEY | 2015-08-24 | HO2 | 175.0 | STD | WILL |
| 4024604 | 160303 | VALLEY | 2015-08-24 | HO2 | 153.2 | STD | AUTO |
| 4024722 | 139929 | HOULTON | 2015-08-26 | HO2 | 175.8 | STD | AUTO |
| 4025112 | 133747 | PENOBSCOT | 2015-08-26 | HO2 | 150.0 | STD | WILL |
| 4025559 | 106650 | VALLEY | 2015-08-26 | HO2 | 150.0 | STD | WILL |
| 4025598 | 115127 | VALLEY | 2015-08-26 | HO2 | 163.1 | STD | AUTO |
| 4025686 | 138222 | HOULTON | 2015-08-27 | HO2 | 150.0 | STD | WILL |
| 4025886 | 166957 | HOULTON | 2015-08-27 | HO2 | 153.7 | STD | AUTO |
| 4026158 | 187222 | HOULTON | 2015-08-27 | HO2 | 100.0 | STD | WILL |
| 4026334 | 116041 | PENOBSCOT | 2015-08-28 | HO2 | 186.6 | STD | AUTO |
| 4026403 | 124626 | VALLEY | 2015-08-28 | HO2 | 160.9 | STD | AUTO |

… (28,400 more rows in the original file)

## ho\_futures\_settlements.csv

[Open the file](inputs/ho_futures_settlements.csv) · CSV table, 950 KB

| trade\_date | contract | settle |
|---|---|---|
| 2015-06-01 | HON15 | 1.8601 |
| 2015-06-01 | HOQ15 | 1.8930 |
| 2015-06-01 | HOU15 | 1.9254 |
| 2015-06-01 | HOV15 | 1.9462 |
| 2015-06-01 | HOX15 | 1.9688 |
| 2015-06-01 | HOZ15 | 1.9953 |
| 2015-06-01 | HOF16 | 2.0200 |
| 2015-06-01 | HOG16 | 2.0215 |
| 2015-06-01 | HOH16 | 2.0197 |
| 2015-06-01 | HOJ16 | 2.0067 |
| 2015-06-01 | HOK16 | 2.0067 |
| 2015-06-01 | HOM16 | 2.0214 |
| 2015-06-01 | HON16 | 2.0427 |
| 2015-06-01 | HOQ16 | 2.0634 |
| 2015-06-01 | HOU16 | 2.0899 |
| 2015-06-02 | HON15 | 1.8590 |
| 2015-06-02 | HOQ15 | 1.8908 |
| 2015-06-02 | HOU15 | 1.9250 |
| 2015-06-02 | HOV15 | 1.9447 |
| 2015-06-02 | HOX15 | 1.9685 |
| 2015-06-02 | HOZ15 | 1.9939 |
| 2015-06-02 | HOF16 | 2.0151 |
| 2015-06-02 | HOG16 | 2.0210 |
| 2015-06-02 | HOH16 | 2.0198 |
| 2015-06-02 | HOJ16 | 2.0039 |
| 2015-06-02 | HOK16 | 2.0070 |
| 2015-06-02 | HOM16 | 2.0235 |
| 2015-06-02 | HON16 | 2.0401 |
| 2015-06-02 | HOQ16 | 2.0644 |
| 2015-06-02 | HOU16 | 2.0869 |
| 2015-06-03 | HON15 | 1.8712 |
| 2015-06-03 | HOQ15 | 1.9016 |
| 2015-06-03 | HOU15 | 1.9355 |
| 2015-06-03 | HOV15 | 1.9562 |
| 2015-06-03 | HOX15 | 1.9744 |
| 2015-06-03 | HOZ15 | 2.0021 |
| 2015-06-03 | HOF16 | 2.0289 |
| 2015-06-03 | HOG16 | 2.0332 |
| 2015-06-03 | HOH16 | 2.0238 |
| 2015-06-03 | HOJ16 | 2.0151 |
| 2015-06-03 | HOK16 | 2.0142 |
| 2015-06-03 | HOM16 | 2.0293 |
| 2015-06-03 | HON16 | 2.0451 |
| 2015-06-03 | HOQ16 | 2.0675 |
| 2015-06-03 | HOU16 | 2.0937 |
| 2015-06-04 | HON15 | 1.9043 |
| 2015-06-04 | HOQ15 | 1.9334 |
| 2015-06-04 | HOU15 | 1.9660 |
| 2015-06-04 | HOV15 | 1.9844 |
| 2015-06-04 | HOX15 | 2.0031 |
| 2015-06-04 | HOZ15 | 2.0306 |
| 2015-06-04 | HOF16 | 2.0505 |
| 2015-06-04 | HOG16 | 2.0560 |
| 2015-06-04 | HOH16 | 2.0464 |
| 2015-06-04 | HOJ16 | 2.0354 |
| 2015-06-04 | HOK16 | 2.0334 |
| 2015-06-04 | HOM16 | 2.0483 |
| 2015-06-04 | HON16 | 2.0645 |
| 2015-06-04 | HOQ16 | 2.0847 |

… (40,486 more rows in the original file)

## rack\_and\_posted\_prices.xlsx

[Open the file](inputs/rack_and_posted_prices.xlsx) · Excel workbook, 272 KB

**Sheet: Rack**

| date | bangor\_ho2 | bangor\_k1 | searsport\_ho2 | searsport\_k1 |
|---|---|---|---|---|
| 2015-06-01 | 1.82 | 2.3688 | 1.7996 | 2.3474 |
| 2015-06-02 | 1.817 | 2.3785 | 1.795 | 2.3529 |
| 2015-06-03 | 1.804 | 2.3806 | 1.7815 | 2.347 |
| 2015-06-04 | 1.8143 | 2.395 | 1.7941 | 2.37 |
| 2015-06-05 | 1.8473 | 2.434 | 1.8271 | 2.4068 |
| 2015-06-08 | 1.8137 | 2.4061 | 1.7982 | 2.3749 |
| 2015-06-09 | 1.8216 | 2.4196 | 1.8035 | 2.3931 |
| 2015-06-10 | 1.816 | 2.3765 | 1.7947 | 2.3476 |
| 2015-06-11 | 1.7753 | 2.3546 | 1.7563 | 2.3245 |
| 2015-06-12 | 1.8022 | 2.3602 | 1.7844 | 2.3297 |
| 2015-06-15 | 1.7924 | 2.3617 | 1.7789 | 2.3282 |
| 2015-06-16 | 1.7506 | 2.3442 | 1.7376 | 2.3117 |
| 2015-06-17 | 1.7517 | 2.313 | 1.7307 | 2.2904 |
| 2015-06-18 | 1.728 | 2.2633 | 1.7089 | 2.2359 |
| 2015-06-19 | 1.7277 | 2.2516 | 1.7091 | 2.2366 |
| 2015-06-22 | 1.7593 | 2.2922 | 1.7437 | 2.2691 |
| 2015-06-23 | 1.7746 | 2.3015 | 1.7597 | 2.2709 |
| 2015-06-24 | 1.689 | 2.229 | 1.6701 | 2.2061 |
| 2015-06-25 | 1.6898 | 2.2141 | 1.6767 | 2.1862 |
| 2015-06-26 | 1.6853 | 2.2272 | 1.6686 | 2.2054 |
| 2015-06-29 | 1.7298 | 2.2866 | 1.7127 | 2.2577 |
| 2015-06-30 | 1.7333 | 2.3227 | 1.7151 | 2.2965 |
| 2015-07-01 | 1.7392 | 2.2928 | 1.7249 | 2.2629 |
| 2015-07-02 | 1.7001 | 2.2255 | 1.685 | 2.1968 |
| 2015-07-06 | 1.6867 | 2.218 | 1.67 | 2.1923 |
| 2015-07-07 | 1.6456 | 2.1982 | 1.6337 | 2.168 |
| 2015-07-08 | 1.6669 | 2.2377 | 1.6521 | 2.2108 |
| 2015-07-09 | 1.6562 | 2.2127 | 1.6425 | 2.1889 |
| 2015-07-10 | 1.6755 | 2.2369 | 1.659 | 2.2066 |
| 2015-07-13 | 1.6302 | 2.2005 | 1.6154 | 2.1623 |
| 2015-07-14 | 1.6187 | 2.1556 | 1.6025 | 2.1204 |
| 2015-07-15 | 1.6433 | 2.1892 | 1.6255 | 2.1593 |
| 2015-07-16 | 1.6211 | 2.1633 | 1.601 | 2.1407 |
| 2015-07-17 | 1.646 | 2.1951 | 1.6236 | 2.1652 |
| 2015-07-20 | 1.6877 | 2.2369 | 1.6667 | 2.2099 |
| 2015-07-21 | 1.7177 | 2.282 | 1.7012 | 2.2574 |
| 2015-07-22 | 1.7261 | 2.2807 | 1.7051 | 2.2509 |
| 2015-07-23 | 1.6763 | 2.2035 | 1.6638 | 2.1835 |
| 2015-07-24 | 1.6986 | 2.2158 | 1.6758 | 2.1908 |
| 2015-07-27 | 1.6869 | 2.2127 | 1.6701 | 2.1849 |
| 2015-07-28 | 1.6916 | 2.2127 | 1.6752 | 2.1816 |
| 2015-07-29 | 1.6505 | 2.1611 | 1.6339 | 2.142 |
| 2015-07-30 | 1.6755 | 2.1917 | 1.6607 | 2.1596 |
| 2015-07-31 | 1.6575 | 2.2054 | 1.6435 | 2.1768 |
| 2015-08-03 | 1.6607 | 2.2044 | 1.6408 | 2.1761 |
| 2015-08-04 | 1.6927 | 2.2401 | 1.6793 | 2.2107 |
| 2015-08-05 | 1.7219 | 2.2611 | 1.6998 | 2.2273 |
| 2015-08-06 | 1.6976 | 2.2606 | 1.6851 | 2.2333 |
| 2015-08-07 | 1.6774 | 2.2253 | 1.6574 | 2.1983 |
| 2015-08-10 | 1.7119 | 2.2662 | 1.6976 | 2.2348 |
| 2015-08-11 | 1.6829 | 2.2355 | 1.6632 | 2.2063 |
| 2015-08-12 | 1.6846 | 2.2317 | 1.6611 | 2.2004 |
| 2015-08-13 | 1.6726 | 2.2072 | 1.6509 | 2.1821 |
| 2015-08-14 | 1.6676 | 2.216 | 1.6531 | 2.1826 |
| 2015-08-17 | 1.6473 | 2.1806 | 1.6244 | 2.1527 |
| 2015-08-18 | 1.6121 | 2.165 | 1.5984 | 2.1421 |
| 2015-08-19 | 1.6109 | 2.1675 | 1.5988 | 2.1417 |
| 2015-08-20 | 1.6064 | 2.1633 | 1.5896 | 2.1342 |
| 2015-08-21 | 1.5322 | 2.096 | 1.5188 | 2.0704 |

… (2,644 more rows in the original file)

**Sheet: Posted\_retail**

| date | valley\_ho2 | valley\_bld5050 | valley\_k1 | houlton\_ho2 | houlton\_bld5050 | houlton\_k1 | penobscot\_ho2 | penobscot\_bld5050 | penobscot\_k1 |
|---|---|---|---|---|---|---|---|---|---|
| 2015-06-01 | 2.5 | 2.794 | 3.089 | 2.47 | 2.764 | 3.059 | 2.42 | 2.714 | 3.007 |
| 2015-06-02 | 2.497 | 2.798 | 3.098 | 2.467 | 2.768 | 3.068 | 2.415 | 2.714 | 3.013 |
| 2015-06-03 | 2.484 | 2.792 | 3.101 | 2.454 | 2.762 | 3.071 | 2.402 | 2.705 | 3.007 |
| 2015-06-04 | 2.494 | 2.804 | 3.115 | 2.464 | 2.774 | 3.085 | 2.414 | 2.722 | 3.03 |
| 2015-06-05 | 2.527 | 2.84 | 3.154 | 2.497 | 2.81 | 3.124 | 2.447 | 2.757 | 3.067 |
| 2015-06-06 | 2.527 | 2.84 | 3.154 | 2.497 | 2.81 | 3.124 | 2.447 | 2.757 | 3.067 |
| 2015-06-07 | 2.527 | 2.84 | 3.154 | 2.497 | 2.81 | 3.124 | 2.447 | 2.757 | 3.067 |
| 2015-06-08 | 2.494 | 2.81 | 3.126 | 2.464 | 2.78 | 3.096 | 2.418 | 2.726 | 3.035 |
| 2015-06-09 | 2.502 | 2.821 | 3.14 | 2.472 | 2.791 | 3.11 | 2.424 | 2.738 | 3.053 |
| 2015-06-10 | 2.496 | 2.796 | 3.096 | 2.466 | 2.766 | 3.066 | 2.415 | 2.712 | 3.008 |
| 2015-06-11 | 2.455 | 2.765 | 3.075 | 2.425 | 2.735 | 3.045 | 2.376 | 2.68 | 2.984 |
| 2015-06-12 | 2.482 | 2.781 | 3.08 | 2.452 | 2.751 | 3.05 | 2.404 | 2.697 | 2.99 |
| 2015-06-13 | 2.482 | 2.781 | 3.08 | 2.452 | 2.751 | 3.05 | 2.404 | 2.697 | 2.99 |
| 2015-06-14 | 2.482 | 2.781 | 3.08 | 2.452 | 2.751 | 3.05 | 2.404 | 2.697 | 2.99 |
| 2015-06-15 | 2.472 | 2.777 | 3.082 | 2.442 | 2.747 | 3.052 | 2.399 | 2.694 | 2.988 |
| 2015-06-16 | 2.431 | 2.748 | 3.064 | 2.401 | 2.718 | 3.034 | 2.358 | 2.665 | 2.972 |
| 2015-06-17 | 2.432 | 2.732 | 3.033 | 2.402 | 2.702 | 3.003 | 2.351 | 2.65 | 2.95 |
| 2015-06-18 | 2.408 | 2.696 | 2.983 | 2.378 | 2.665 | 2.953 | 2.329 | 2.612 | 2.896 |
| 2015-06-19 | 2.408 | 2.69 | 2.972 | 2.378 | 2.66 | 2.942 | 2.329 | 2.613 | 2.897 |
| 2015-06-20 | 2.408 | 2.69 | 2.972 | 2.378 | 2.66 | 2.942 | 2.329 | 2.613 | 2.897 |
| 2015-06-21 | 2.408 | 2.69 | 2.972 | 2.378 | 2.66 | 2.942 | 2.329 | 2.613 | 2.897 |
| 2015-06-22 | 2.439 | 2.726 | 3.012 | 2.409 | 2.696 | 2.982 | 2.364 | 2.646 | 2.929 |
| 2015-06-23 | 2.455 | 2.738 | 3.021 | 2.425 | 2.708 | 2.992 | 2.38 | 2.656 | 2.931 |
| 2015-06-24 | 2.369 | 2.659 | 2.949 | 2.339 | 2.629 | 2.919 | 2.29 | 2.578 | 2.866 |
| 2015-06-25 | 2.37 | 2.652 | 2.934 | 2.34 | 2.622 | 2.904 | 2.297 | 2.572 | 2.846 |
| 2015-06-26 | 2.365 | 2.656 | 2.947 | 2.335 | 2.626 | 2.917 | 2.289 | 2.577 | 2.865 |
| 2015-06-27 | 2.365 | 2.656 | 2.947 | 2.335 | 2.626 | 2.917 | 2.289 | 2.577 | 2.865 |
| 2015-06-28 | 2.365 | 2.656 | 2.947 | 2.335 | 2.626 | 2.917 | 2.289 | 2.577 | 2.865 |
| 2015-06-29 | 2.41 | 2.708 | 3.007 | 2.38 | 2.678 | 2.977 | 2.333 | 2.626 | 2.918 |
| 2015-06-30 | 2.413 | 2.728 | 3.043 | 2.383 | 2.698 | 3.013 | 2.335 | 2.646 | 2.956 |
| 2015-07-01 | 2.419 | 2.716 | 3.013 | 2.389 | 2.686 | 2.983 | 2.345 | 2.634 | 2.923 |
| 2015-07-02 | 2.38 | 2.663 | 2.946 | 2.35 | 2.633 | 2.915 | 2.305 | 2.581 | 2.857 |
| 2015-07-03 | 2.38 | 2.663 | 2.946 | 2.35 | 2.633 | 2.915 | 2.305 | 2.581 | 2.857 |
| 2015-07-04 | 2.38 | 2.663 | 2.946 | 2.35 | 2.633 | 2.915 | 2.305 | 2.581 | 2.857 |
| 2015-07-05 | 2.38 | 2.663 | 2.946 | 2.35 | 2.633 | 2.915 | 2.305 | 2.581 | 2.857 |
| 2015-07-06 | 2.367 | 2.652 | 2.938 | 2.337 | 2.622 | 2.908 | 2.29 | 2.571 | 2.852 |
| 2015-07-07 | 2.326 | 2.622 | 2.918 | 2.296 | 2.592 | 2.888 | 2.254 | 2.541 | 2.828 |
| 2015-07-08 | 2.347 | 2.652 | 2.958 | 2.317 | 2.622 | 2.928 | 2.272 | 2.572 | 2.871 |
| 2015-07-09 | 2.336 | 2.634 | 2.933 | 2.306 | 2.604 | 2.903 | 2.262 | 2.556 | 2.849 |
| 2015-07-10 | 2.356 | 2.656 | 2.957 | 2.326 | 2.626 | 2.927 | 2.279 | 2.573 | 2.867 |
| 2015-07-11 | 2.356 | 2.656 | 2.957 | 2.326 | 2.626 | 2.927 | 2.279 | 2.573 | 2.867 |
| 2015-07-12 | 2.356 | 2.656 | 2.957 | 2.326 | 2.626 | 2.927 | 2.279 | 2.573 | 2.867 |
| 2015-07-13 | 2.31 | 2.615 | 2.92 | 2.28 | 2.585 | 2.89 | 2.235 | 2.528 | 2.822 |
| 2015-07-14 | 2.299 | 2.588 | 2.876 | 2.269 | 2.558 | 2.846 | 2.222 | 2.501 | 2.78 |
| 2015-07-15 | 2.323 | 2.616 | 2.909 | 2.293 | 2.586 | 2.879 | 2.246 | 2.532 | 2.819 |
| 2015-07-16 | 2.301 | 2.592 | 2.883 | 2.271 | 2.562 | 2.853 | 2.221 | 2.511 | 2.801 |
| 2015-07-17 | 2.326 | 2.62 | 2.915 | 2.296 | 2.59 | 2.885 | 2.244 | 2.535 | 2.825 |
| 2015-07-18 | 2.326 | 2.62 | 2.915 | 2.296 | 2.59 | 2.885 | 2.244 | 2.535 | 2.825 |
| 2015-07-19 | 2.326 | 2.62 | 2.915 | 2.296 | 2.59 | 2.885 | 2.244 | 2.535 | 2.825 |
| 2015-07-20 | 2.368 | 2.662 | 2.957 | 2.338 | 2.633 | 2.927 | 2.287 | 2.578 | 2.87 |
| 2015-07-21 | 2.398 | 2.7 | 3.002 | 2.368 | 2.67 | 2.972 | 2.321 | 2.619 | 2.917 |
| 2015-07-22 | 2.406 | 2.704 | 3.001 | 2.376 | 2.673 | 2.971 | 2.325 | 2.618 | 2.911 |
| 2015-07-23 | 2.356 | 2.64 | 2.923 | 2.326 | 2.61 | 2.894 | 2.284 | 2.564 | 2.844 |
| 2015-07-24 | 2.379 | 2.657 | 2.936 | 2.349 | 2.628 | 2.906 | 2.296 | 2.574 | 2.851 |
| 2015-07-25 | 2.379 | 2.657 | 2.936 | 2.349 | 2.628 | 2.906 | 2.296 | 2.574 | 2.851 |
| 2015-07-26 | 2.379 | 2.657 | 2.936 | 2.349 | 2.628 | 2.906 | 2.296 | 2.574 | 2.851 |
| 2015-07-27 | 2.367 | 2.65 | 2.933 | 2.337 | 2.62 | 2.903 | 2.29 | 2.568 | 2.845 |
| 2015-07-28 | 2.372 | 2.652 | 2.933 | 2.342 | 2.622 | 2.903 | 2.295 | 2.568 | 2.842 |
| 2015-07-29 | 2.33 | 2.606 | 2.881 | 2.3 | 2.576 | 2.851 | 2.254 | 2.528 | 2.802 |

… (3,867 more rows in the original file)

## wintercap\_program\_history.xlsx

[Open the file](inputs/wintercap_program_history.xlsx) · Excel workbook, 12 KB

**Sheet: Season\_history**

| season | announced | cap\_valley | cap\_houlton | cap\_penobscot | enrolment\_fee | eligible\_accounts | enrolled\_valley | enrolled\_houlton | enrolled\_penobscot | enrolled\_total | capped\_gallons | cap\_credits\_usd | ho\_calls\_bought | calls\_purchased\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015-16 | 2015-06-15 | 2.834 | 2.804 | 2.754 | 79 | 41800 | 2065 | 2612 | 5356 | 10033 | 6882100 | 0 | 115 | 2015-10-05 |
| 2016-17 | 2016-06-15 | 2.519 | 2.489 | 2.444 | 79 | 42300 | 2508 | 3408 | 6907 | 12823 | 8491400 | 1800 | 135 | 2016-10-06 |
| 2017-18 | 2017-06-15 | 2.519 | 2.489 | 2.439 | 89 | 43100 | 3200 | 4240 | 8633 | 16073 | 11954500 | 1884500 | 220 | 2017-10-02 |
| 2018-19 | 2018-06-15 | 3.094 | 3.064 | 3.014 | 99 | 43900 | 2892 | 3608 | 7498 | 13998 | 9406200 | 81600 | 159 | 2018-10-03 |
| 2019-20 | 2019-06-17 | 2.949 | 2.919 | 2.874 | 99 | 44600 | 2948 | 3748 | 8038 | 14734 | 11239700 | 7700 | 195 | 2019-10-02 |
| 2020-21 | 2020-06-15 | 2.384 | 2.354 | 2.309 | 99 | 45200 | 3572 | 4653 | 9882 | 18107 | 11582000 | 2070000 | 191 | 2020-10-06 |
| 2021-22 | 2021-06-15 | 3.179 | 3.149 | 3.099 | 109 | 46100 | 3429 | 4350 | 8754 | 16533 | 9689500 | 7028800 | 165 | 2021-10-06 |
| 2022-23 | 2022-06-15 | 4.839 | 4.809 | 4.764 | 149 | 46900 | 2882 | 3562 | 7747 | 14191 | 7403300 | 0 | 128 | 2022-10-04 |
| 2023-24 | 2023-06-15 | 3.694 | 3.664 | 3.614 | 139 | 47300 | 4645 | 6073 | 12688 | 23406 | 11280200 | 841600 | 176 | 2023-10-03 |
| 2024-25 | 2024-06-17 | 3.999 | 3.969 | 3.924 | 139 | 47000 | 2116 | 2678 | 5876 | 10670 | 5591900 | 0 | 100 | 2024-10-01 |
| 2025-26 | 2025-06-16 | 3.789 | 3.759 | 3.714 | 139 | 46600 | 2541 | 3471 | 6975 | 12987 | 5462100 | 9200 | 123 | 2025-10-06 |
| 2025-26 is season to date, deliveries through 28 February 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Caps shown are for No. 2 heating oil. K-1 and 50/50 caps follow Section 3 of the program terms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Capped gallons and credits are program totals from the billing ledger. Calls bought are NYMEX HO calls, 42,000 gal each. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weekly\_enrolment**

| season | week\_ending | new\_enrolments |
|---|---|---|
| 2015-16 | 2015-06-19 | 1425 |
| 2015-16 | 2015-06-26 | 1365 |
| 2015-16 | 2015-07-03 | 1174 |
| 2015-16 | 2015-07-10 | 622 |
| 2015-16 | 2015-07-17 | 543 |
| 2015-16 | 2015-07-24 | 361 |
| 2015-16 | 2015-07-31 | 390 |
| 2015-16 | 2015-08-07 | 428 |
| 2015-16 | 2015-08-14 | 320 |
| 2015-16 | 2015-08-21 | 328 |
| 2015-16 | 2015-08-28 | 316 |
| 2015-16 | 2015-09-04 | 417 |
| 2015-16 | 2015-09-11 | 345 |
| 2015-16 | 2015-09-18 | 411 |
| 2015-16 | 2015-09-25 | 802 |
| 2015-16 | 2015-09-30 | 786 |
| 2016-17 | 2016-06-17 | 1686 |
| 2016-17 | 2016-06-24 | 1516 |
| 2016-17 | 2016-07-01 | 1322 |
| 2016-17 | 2016-07-08 | 970 |
| 2016-17 | 2016-07-15 | 594 |
| 2016-17 | 2016-07-22 | 423 |
| 2016-17 | 2016-07-29 | 434 |
| 2016-17 | 2016-08-05 | 335 |
| 2016-17 | 2016-08-12 | 362 |
| 2016-17 | 2016-08-19 | 354 |
| 2016-17 | 2016-08-26 | 529 |
| 2016-17 | 2016-09-02 | 522 |
| 2016-17 | 2016-09-09 | 586 |
| 2016-17 | 2016-09-16 | 599 |
| 2016-17 | 2016-09-23 | 1156 |
| 2016-17 | 2016-09-30 | 1435 |
| 2017-18 | 2017-06-16 | 1576 |
| 2017-18 | 2017-06-23 | 1685 |
| 2017-18 | 2017-06-30 | 1375 |
| 2017-18 | 2017-07-07 | 878 |
| 2017-18 | 2017-07-14 | 715 |
| 2017-18 | 2017-07-21 | 551 |
| 2017-18 | 2017-07-28 | 453 |
| 2017-18 | 2017-08-04 | 412 |
| 2017-18 | 2017-08-11 | 470 |
| 2017-18 | 2017-08-18 | 623 |
| 2017-18 | 2017-08-25 | 756 |
| 2017-18 | 2017-09-01 | 731 |
| 2017-18 | 2017-09-08 | 778 |
| 2017-18 | 2017-09-15 | 1303 |
| 2017-18 | 2017-09-22 | 1847 |
| 2017-18 | 2017-09-29 | 1920 |
| 2018-19 | 2018-06-15 | 1432 |
| 2018-19 | 2018-06-22 | 1401 |
| 2018-19 | 2018-06-29 | 1283 |
| 2018-19 | 2018-07-06 | 899 |
| 2018-19 | 2018-07-13 | 664 |
| 2018-19 | 2018-07-20 | 667 |
| 2018-19 | 2018-07-27 | 444 |
| 2018-19 | 2018-08-03 | 476 |
| 2018-19 | 2018-08-10 | 472 |
| 2018-19 | 2018-08-17 | 580 |
| 2018-19 | 2018-08-24 | 597 |

… (114 more rows in the original file)

**Sheet: Field\_notes**

| file / field | description |
|---|---|
| delivery\_tickets\_sample.csv | Ticket-level sample for 600 accounts, 1 July 2015 to 28 February 2026. Drawn 2 March 2026 from the active account list, 200 accounts per zone at random. |
| program | CAP = delivered under WinterCap in that season. STD = all other deliveries, including summer deliveries to enrolled accounts. |
| delivery\_type | AUTO = automatic delivery; tank filled on each visit. WILL = customer calls and orders a quantity. |
| product | HO2 = No. 2 heating oil. K1 = kerosene. BLD5050 = half No. 2, half K-1, supplied to outdoor tanks in the cold months. |
| gallons | Metered and temperature corrected to 60 F. |
| rack\_and\_posted\_prices.xlsx / Rack | Daily terminal rack price, \$/gal, as loaded from the subscribed feed. VALLEY and HOULTON lift at Bangor; PENOBSCOT lifts at Searsport. |
| Posted\_retail | Posted price in force on each calendar day, \$/gal, by zone and product. |
| ho\_futures\_settlements.csv | NYMEX NY Harbor ULSD (HO) daily settlements, fifteen nearest contracts. Contract code is the delivery month: HOF26 = January 2026. |
| branch\_weather\_daily.csv | Daily maximum and minimum temperature (F) at the Madawaska, Houlton and Bangor branches. Blank where the station was down. |
| Weekly\_enrolment | Accounts enrolled in the week ending on the date shown. First and last weeks may be short. |
