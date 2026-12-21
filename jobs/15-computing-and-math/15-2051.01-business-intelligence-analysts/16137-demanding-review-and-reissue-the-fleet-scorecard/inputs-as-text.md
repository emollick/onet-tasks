# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Branch\_Scorecard\_2026-03.pdf

[Open the file](inputs/Branch_Scorecard_2026-03.pdf) · PDF, 3 KB

```
Hawk Ridge Equipment Rental, Inc.
Branch Scorecard, March 2026
Run 8 April 2026 from RentLedger, D. Kennedy. Excel scorecard, in use since 2019.
Branch
Fleet OEC ($)
OEC on rent ($)
Time utilization
Rank
Rent invoiced ($)
Dollar utilization
Gate (48%)
Duluth
46,207,871
28,234,738
61.1%
2
1,151,260
29.9%
Met
Superior
28,369,891
15,825,832
55.8%
3
640,482
27.1%
Met
Cloquet
15,411,189
7,487,555
48.6%
7
367,469
28.6%
Met
Hibbing
14,922,716
9,532,674
63.9%
1
417,302
33.6%
Met
Grand Rapids
13,742,459
7,183,646
52.3%
5
384,145
33.5%
Met
Ashland
4,644,555
2,295,445
49.4%
6
159,530
41.2%
Met
Brainerd
25,108,639
13,163,596
52.4%
4
523,536
25.0%
Met
Company
148,407,320
83,723,486
56.4%
3,643,724
29.5%
How it is built
Fleet is counted at close on each Friday of the month (6, 13, 20, 27 March) and averaged. Re-rent machines and machines marked sold are left
out.
A machine is on rent from check-out until it is checked back in. Branch is the home branch in RentLedger on the run date.
Dollar utilization is rent invoiced in the month by the branch that wrote the contract, times 12, over average fleet OEC.
```

## FUS\_Business\_Requirements\_v1.1.pdf

[Open the file](inputs/FUS_Business_Requirements_v1.1.pdf) · PDF, 68 KB

```
--- page 1 of 2 ---
Fleet Utilization Scorecard
Business requirements, version 1.1, 12 March 2026
Sponsor: Joyce Hanson, VP Operations. Prepared by: Donna Kennedy, Business Intelligence.
1. Why we are doing this
Hawk Ridge has about $150 million of equipment in seven branches. Each month the branches are measured on 
how much of it is on rent and what it earns. Today this comes from an Excel scorecard that one person runs by 
hand. It shows one month at a time, it cannot be split by class of machine, and managers get it as a PDF a week 
after month end. We want a report that is current every morning, that managers can open themselves, and that 
the branch bonus can run on.
2. Who will use it
Who
What for
Joyce Hanson, VP Operations
6:00 am yard call, every working day. Monthly branch review.
Hector Cook, Fleet Director
Choosing which classes to buy, sell and move between branches. Uses two to three 
years of history.
Sara Lewis, Controller
Agreeing revenue to the ledger.
Vincent Scott, President
Monthly branch bonus.
Branch managers
Running their own branch.
3. Measures
Ref
Measure
What it means
M1
Fleet OEC
Original equipment cost of our own fleet, averaged over the days in the period. Own fleet 
means owned and finance-leased machines. A machine counts from the day it goes into 
service until the day it is sold. Machines down for repair count. Re-rent does not.
M2
Time utilization
The share of fleet OEC that was on rent, over every calendar day in the period. A machine is 
on rent for a day if it is on rent at close of day, midnight local time. It goes on rent when it 
leaves and comes off when the customer calls it off.
M3
Rental revenue
Rent earned in the period on our own fleet. Delivery, damage waiver, environmental, fuel 
and re-rent are left out.
M4
Dollar utilization
Rental revenue, put on a 365-day year, over fleet OEC. It must work for a month, a quarter 
or year to date.
M5
Branch rank
Place of the branch among the seven on time utilization.
While a machine is in transit between branches it belongs to the sending branch until the receiving branch 
checks it in.
All measures can be split by branch, class of machine, day, month and year.
4. Pages
Ref
Page
Content
P1
Scorecard
M1 to M5 for a month, by branch, with the company figure beside the branch figure 
FUS Business Requirements v1.1   Page 1

--- page 2 of 2 ---
Ref
Page
Content
and the trend for the last 13 months.
P2
Fleet by class
M1 to M4 by class, any period.
P3
Cross-branch rentals
Rentals where one branch wrote the contract and another owns the machine. Shows 
the contract, the machine, both branches, days on rent and revenue. Both managers 
need to see these lines.
P4
Morning list
Machines called off and not yet picked up.
5. Who sees what
Joyce, Hector, Sara and Vincent see everything.
A branch manager sees his or her own branch, the company figure, and the branch's rank. A branch manager 
does not see another branch's utilization, revenue or rank. The bonus rests on these figures and the managers 
asked for this themselves. Page P3 is the one exception, for the lines a branch shares.
Branch
Who has branch access
DUL Duluth
Branch manager; assistant branch manager
SUP Superior
Adaeze Shaw
CLQ Cloquet
Branch manager
HIB Hibbing
Branch manager; assistant branch manager
GRR Grand Rapids
Branch manager
ASH Ashland
Adaeze Shaw
BRD Brainerd
Branch manager
6. Timing and history

The report is up by 6:00 am every day, with data to close of the day before.

History starts 1 January 2023. RentLedger holds contracts, transfers and sales back to 2021.

Corrections made in RentLedger show in the report.

Phone layout is wanted for P1 and P4 but can follow later.
7. Tools
RentLedger replica, our Azure SQL database and Power BI Pro. No new licenses.
8. Sign-off
Name
Role
Date
Joyce Hanson
Sponsor
12 Mar 2026
Hector Cook
Fleet
12 Mar 2026
Sara Lewis
Finance
13 Mar 2026
FUS Business Requirements v1.1   Page 2
```

## FUS\_Technical\_Design\_v0.7.docx

[Open the file](inputs/FUS_Technical_Design_v0.7.docx) · Word document, 150 KB

Technical design, BI-TDD-014

| **Item**     | **Detail**                                    |
|--------------|-----------------------------------------------|
| Version      | 0.7, draft for review                         |
| Date         | 17 April 2026                                 |
| Author       | Jacob Cox, BI developer (contract)            |
| Requirements | FUS Business Requirements v1.1, 12 March 2026 |
| Build start  | Monday 27 April 2026                          |

| **Version** | **Date**    | **Change**                                                         |
|-------------|-------------|--------------------------------------------------------------------|
| 0.5         | 2 Apr 2026  | First outline, model and sources                                   |
| 0.6         | 10 Apr 2026 | Added load procedures and measures                                 |
| 0.7         | 17 Apr 2026 | Added sizing after T. Padilla's email of 15 April; security; tests |

#### 1. Scope

This document sets out how the Fleet Utilization Scorecard will be built: the tables in Azure SQL, the procedures that load them, the Power BI model and its measures, security, refresh and testing. It covers pages P1 to P4 of the requirements. Phone layout is out of scope for the first release.

#### 2. Overview

Data moves in four steps each night.

1.  Extract: an Azure Data Factory pipeline reads the RentLedger replica over the VPN into staging tables (schema stg).

2.  Transform: stored procedures load the dimension and fact tables (schema mart).

3.  Refresh: the Power BI model imports the mart tables.

4.  Publish: the report is opened from the Fleet workspace in the Power BI service.

The model is import mode. DirectQuery was ruled out because the Azure SQL tier is small and the morning call needs fast pages.

#### 3. Sources

| **RentLedger table** | **Used for**                                      | **Staging table** | **Load**              |
|----------------------|---------------------------------------------------|-------------------|-----------------------|
| ASSET                | Machine, class, cost, branch, status              | stg.Asset         | Full                  |
| CONTRACT_LINE        | Contract, branch, rate                            | stg.ContractLine  | Changed rows          |
| ASSIGNMENT           | Machine on each contract line, out and back times | stg.Assignment    | Changed rows          |
| INVOICE_LINE         | Amounts billed                                    | stg.InvoiceLine   | New rows by POSTED_TS |
| CUSTOMER             | Customer name                                     | stg.Customer      | Full                  |

#### 4. Data model

(picture)

Figure 1. Star schema. DimCustomer and DimClass are left out of the figure.

##### 4.1 Dimensions

| **Table**   | **Grain**                              | **History** | **Notes**                                                                                                               |
|-------------|----------------------------------------|-------------|-------------------------------------------------------------------------------------------------------------------------|
| DimDate     | One row per calendar day, 2023 to 2028 | None        | Marked as the date table. IsFriday flag.                                                                                |
| DimBranch   | One row per branch (7)                 | None        | ManagerUPN from a seed file kept by BI.                                                                                 |
| DimAsset    | One row per machine                    | Overwrite   | Branch comes from ASSET.CURRENT_BRANCH. Sold machines and returned re-rent are dropped so the machine list stays clean. |
| DimClass    | One row per category class (23)        | Overwrite   |                                                                                                                         |
| DimCustomer | One row per customer                   | Overwrite   |                                                                                                                         |

##### 4.2 FactFleetWeek

Grain: one row per machine per Friday. Each row carries the machine's OEC, and the same OEC again in OnRentOEC if the machine was on rent at close of that Friday.

Daily rows were considered. With about 2,450 machines and 1,200 days since January 2023 that is close to 3 million rows, plus revenue, and the Pro limit is 1 GB a model. Weekly rows bring it down to about 420,000. The present scorecard also counts on Fridays, so managers are used to it.

##### 4.3 FactRentRevenue

Grain: one row per RENT invoice line. Date is the invoice date. ASSIGNMENT is joined on contract and line to bring in the machine. Re-rent is left out by ASSET.OWNERSHIP.

#### 5. Business rules

| **Ref** | **Rule**                                                                                                                       |
|---------|--------------------------------------------------------------------------------------------------------------------------------|
| R1      | Own fleet is OWNERSHIP OWN or LSE. RR is left out of cost and revenue.                                                         |
| R2      | Machines with status DWN stay in fleet OEC.                                                                                    |
| R3      | A machine is on rent from OUT_TS until RETURN_TS. Nobody else can have it until it is back in the yard.                        |
| R4      | Rental revenue is charge code RENT only, invoices and credit memos together.                                                   |
| R5      | Times are held in UTC. They are converted with AT TIME ZONE 'UTC' AT TIME ZONE 'Central Standard Time' before a date is taken. |
| R6      | Revenue belongs to the branch that wrote the contract.                                                                         |
| R7      | Dollar utilization is the revenue of the period times 12, over average fleet OEC.                                              |

#### 6. Load procedures

##### 6.1 Changed rows

The full set of tables is about 841,000 rows, 70 minutes at 12,000 rows a minute, so contracts and assignments are loaded by change. The watermark is the highest MODIFIED_TS read in the last good run, or the highest POSTED_TS for invoice lines.

> -- stg.ContractLine  
> SELECT cl.\*  
> FROM RL.CONTRACT_LINE cl  
> WHERE cl.MODIFIED_TS \> @LastWatermark;  
>   
> -- stg.Assignment  
> SELECT a.\*  
> FROM RL.ASSIGNMENT a  
> JOIN RL.CONTRACT_LINE cl  
> ON cl.CONTRACT_NO = a.CONTRACT_NO AND cl.LINE_NO = a.LINE_NO  
> WHERE cl.MODIFIED_TS \> @LastWatermark;  
>   
> -- stg.InvoiceLine  
> SELECT iv.\*  
> FROM RL.INVOICE_LINE iv  
> WHERE iv.POSTED_TS \> @LastWatermark;

mart.Assignment and mart.ContractLine are kept up to date by MERGE on their keys: matched rows are updated, new rows are inserted.

##### 6.2 mart.usp_Load_DimAsset

> MERGE mart.DimAsset AS t  
> USING (SELECT s.ASSET_NO, s.CAT_CLASS, s.MAKE_MODEL, s.OWNERSHIP, s.OEC,  
> s.IN_SERVICE_DATE, b.BranchKey  
> FROM stg.Asset s  
> JOIN mart.DimBranch b ON b.BranchCode = s.CURRENT_BRANCH  
> WHERE s.STATUS NOT IN ('SLD','RTV')) AS s  
> ON t.AssetNo = s.ASSET_NO  
> WHEN MATCHED THEN UPDATE SET CatClass = s.CAT_CLASS, OEC = s.OEC,  
> BranchKey = s.BranchKey  
> WHEN NOT MATCHED BY TARGET THEN INSERT (...) VALUES (...)  
> WHEN NOT MATCHED BY SOURCE THEN DELETE;

##### 6.3 mart.usp_Load_FactFleetWeek

Runs every night. It rebuilds the last 13 Fridays so that corrections in RentLedger flow through, and leaves older weeks alone.

> DELETE FROM mart.FactFleetWeek  
> WHERE FridayDate \>= DATEADD(WEEK, -13, @RunDate);  
>   
> INSERT mart.FactFleetWeek (FridayDate, AssetKey, BranchKey, OEC, OnRentOEC)  
> SELECT d.\[Date\], da.AssetKey, da.BranchKey, da.OEC,  
> CASE WHEN r.AssetNo IS NULL THEN 0 ELSE da.OEC END  
> FROM mart.DimDate d  
> JOIN mart.DimAsset da ON da.InServiceDate \<= d.\[Date\]  
> AND da.Ownership IN ('OWN','LSE')  
> LEFT JOIN (SELECT DISTINCT d2.\[Date\], a.AssetNo  
> FROM mart.DimDate d2  
> JOIN mart.Assignment a  
> ON a.OutLocal \< DATEADD(DAY, 1, d2.\[Date\])  
> AND (a.ReturnLocal IS NULL  
> OR a.ReturnLocal \>= DATEADD(DAY, 1, d2.\[Date\]))) r  
> ON r.\[Date\] = d.\[Date\] AND r.AssetNo = da.AssetNo  
> WHERE d.IsFriday = 1  
> AND d.\[Date\] \>= DATEADD(WEEK, -13, @RunDate) AND d.\[Date\] \< @RunDate;

##### 6.4 mart.usp_Load_FactRentRevenue

> INSERT mart.FactRentRevenue  
> (InvoiceDate, InvoiceNo, InvLine, AssetKey,  
> ContractBranchKey, AssetBranchKey, Amount)  
> SELECT iv.INVOICE_DATE, iv.INVOICE_NO, iv.INV_LINE, da.AssetKey,  
> cb.BranchKey, da.BranchKey, iv.AMOUNT  
> FROM stg.InvoiceLine iv  
> JOIN mart.ContractLine cl ON cl.ContractNo = iv.CONTRACT_NO  
> AND cl.LineNum = iv.LINE_NO  
> JOIN mart.Assignment a ON a.ContractNo = iv.CONTRACT_NO  
> AND a.LineNum = iv.LINE_NO  
> JOIN mart.DimAsset da ON da.AssetNo = a.AssetNo  
> AND da.Ownership \<\> 'RR'  
> JOIN mart.DimBranch cb ON cb.BranchCode = cl.ContractBranch  
> WHERE iv.CHARGE_CODE = 'RENT';

#### 7. Measures

> Fleet OEC =  
> AVERAGEX ( VALUES ( FactFleetWeek\[FridayDate\] ),  
> CALCULATE ( SUM ( FactFleetWeek\[OEC\] ) ) )  
>   
> Time Util % =  
> DIVIDE ( SUM ( FactFleetWeek\[OnRentOEC\] ), SUM ( FactFleetWeek\[OEC\] ) )  
>   
> Rental Revenue = SUM ( FactRentRevenue\[Amount\] )  
>   
> Dollar Util % = DIVIDE ( \[Rental Revenue\] \* 12, \[Fleet OEC\] )  
>   
> Company Time Util % =  
> CALCULATE ( \[Time Util %\], ALL ( DimBranch ) )  
>   
> Company Dollar Util % =  
> CALCULATE ( \[Dollar Util %\], ALL ( DimBranch ) )  
>   
> Branch Rank =  
> RANKX ( ALL ( DimBranch ), \[Time Util %\], , DESC )  
>   
> Revenue On Our Machines =  
> CALCULATE ( \[Rental Revenue\],  
> USERELATIONSHIP ( FactRentRevenue\[AssetBranchKey\],  
> DimBranch\[BranchKey\] ) )

#### 8. Report pages

| **Page**                | **Visuals**                                                     | **Tables and measures**                                                                                        |
|-------------------------|-----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| P1 Scorecard            | Branch table, company card, 13-month trend                      | Fleet OEC, Time Util %, Rental Revenue, Dollar Util %, Branch Rank, Company Time Util %, Company Dollar Util % |
| P2 Fleet by class       | Matrix by class and month                                       | Same measures by DimClass                                                                                      |
| P3 Cross-branch rentals | Detail table, filtered to rows where the two branch keys differ | FactRentRevenue, Revenue On Our Machines                                                                       |
| P4 Morning list         | Detail table: called off, not returned                          | mart.Assignment where OffRentLocal is filled and ReturnLocal is empty                                          |

#### 9. Security

One role, Branch, is defined on DimBranch. The filter passes to both fact tables through the active relationships.

> DimBranch\[ManagerUPN\] = USERPRINCIPALNAME()

A second role, All, has no filter and is for Joyce Hanson, Hector Cook, Sara Lewis and Vincent Scott.

| **Workspace access** | **Who**                                                |
|----------------------|--------------------------------------------------------|
| Admin                | Jacob Cox, Business Intelligence                       |
| Contributor          | Branch managers, so that they can save their own views |
| Viewer               | Joyce Hanson, Hector Cook, Sara Lewis, Vincent Scott   |

#### 10. Refresh and operations

| **Time** | **Step**                                                   |
|----------|------------------------------------------------------------|
| 4:45 am  | Replica ready. Extract starts.                             |
| 4:55 am  | Extract done (changed rows only). Stored procedures start. |
| 5:07 am  | Power BI refresh starts.                                   |
| 5:20 am  | Report ready.                                              |

If a step fails it is tried once more. If it fails again an email goes to the BI mailbox and the report keeps the data from the day before. The watermark moves forward only after the whole run succeeds. The report shows the time of the last good load.

#### 11. Tests and acceptance

| **Ref** | **Test**                                                                         | **Pass**                          |
|---------|----------------------------------------------------------------------------------|-----------------------------------|
| T1      | Row counts in staging against RentLedger for the tables loaded in full           | Equal                             |
| T2      | Time utilization for March 2026 by branch against the Branch Scorecard for March | Within 1.0 point for every branch |
| T3      | Rental revenue for March 2026 by branch against the ledger                       | Within 1%                         |
| T4      | Open the report as Joyce Hanson and check that all seven branches show           | Pass                              |
| T5      | Nightly run finished by 6:00 am, five nights in a row                            | Pass                              |
| T6      | P4 list against the yard list at Duluth                                          | Equal                             |

#### 12. Assumptions

- A1. Any change to a contract, including off-rents, returns and exchanges, updates CONTRACT_LINE.MODIFIED_TS.

- A2. Each contract line has one machine.

- A3. Posted invoice lines are not edited. Corrections come through as credit memos.

- A4. OEC does not change once a machine is in service.

- A5. Branch codes in RentLedger do not change.

#### 13. Open points

| **Ref** | **Point**                                                          | **Owner**     |
|---------|--------------------------------------------------------------------|---------------|
| O1      | Names of branch managers and assistants for the seed file          | Donna Kennedy |
| O2      | Retention: keep facts from 1 January 2023 and drop nothing for now | Jacob Cox     |
| O3      | Feb to April changes to closed months: discuss with Finance        | Donna Kennedy |

#### Appendix A. Table definitions

> CREATE TABLE mart.DimBranch (  
> BranchKey int IDENTITY PRIMARY KEY,  
> BranchCode char(3) NOT NULL UNIQUE,  
> BranchName varchar(40) NOT NULL,  
> StateCode char(2) NOT NULL,  
> ManagerUPN varchar(120) NULL );  
>   
> CREATE TABLE mart.DimAsset (  
> AssetKey int IDENTITY PRIMARY KEY,  
> AssetNo varchar(10) NOT NULL UNIQUE,  
> CatClass char(4) NOT NULL,  
> MakeModel varchar(40) NULL,  
> Ownership char(3) NOT NULL,  
> OEC decimal(12,2) NOT NULL,  
> InServiceDate date NOT NULL,  
> BranchKey int NOT NULL REFERENCES mart.DimBranch );  
>   
> CREATE TABLE mart.ContractLine (  
> ContractNo varchar(12) NOT NULL,  
> LineNum int NOT NULL,  
> ContractBranch char(3) NOT NULL,  
> CustomerNo varchar(10) NOT NULL,  
> CatClass char(4) NOT NULL,  
> RateType char(1) NOT NULL,  
> RateAmt decimal(10,2) NOT NULL,  
> LineStatus char(4) NOT NULL,  
> ModifiedUtc datetime2(0) NOT NULL,  
> PRIMARY KEY (ContractNo, LineNum) );  
>   
> CREATE TABLE mart.Assignment (  
> AssignID int NOT NULL PRIMARY KEY,  
> ContractNo varchar(12) NOT NULL,  
> LineNum int NOT NULL,  
> AssetNo varchar(10) NOT NULL,  
> OutLocal datetime2(0) NOT NULL,  
> OffRentLocal datetime2(0) NULL,  
> ReturnLocal datetime2(0) NULL,  
> AssignReason char(4) NOT NULL );  
>   
> CREATE TABLE mart.FactFleetWeek (  
> FridayDate date NOT NULL,  
> AssetKey int NOT NULL REFERENCES mart.DimAsset,  
> BranchKey int NOT NULL REFERENCES mart.DimBranch,  
> OEC decimal(12,2) NOT NULL,  
> OnRentOEC decimal(12,2) NOT NULL,  
> PRIMARY KEY (FridayDate, AssetKey) );  
>   
> CREATE TABLE mart.FactRentRevenue (  
> RevenueKey bigint IDENTITY PRIMARY KEY,  
> InvoiceDate date NOT NULL,  
> InvoiceNo varchar(12) NOT NULL,  
> InvLine int NOT NULL,  
> AssetKey int NOT NULL REFERENCES mart.DimAsset,  
> ContractBranchKey int NOT NULL REFERENCES mart.DimBranch,  
> AssetBranchKey int NOT NULL REFERENCES mart.DimBranch,  
> Amount decimal(12,2) NOT NULL );

#### Appendix B. Source to target

| **Target**      | **Column**          | **Source**                        | **Rule**                                    |
|-----------------|---------------------|-----------------------------------|---------------------------------------------|
| DimAsset        | AssetNo             | ASSET.ASSET_NO                    | Direct                                      |
| DimAsset        | CatClass            | ASSET.CAT_CLASS                   | Direct                                      |
| DimAsset        | MakeModel           | ASSET.MAKE_MODEL                  | Direct                                      |
| DimAsset        | Ownership           | ASSET.OWNERSHIP                   | Direct                                      |
| DimAsset        | OEC                 | ASSET.OEC                         | Direct                                      |
| DimAsset        | InServiceDate       | ASSET.IN_SERVICE_DATE             | Direct, already a local date                |
| DimAsset        | BranchKey           | ASSET.CURRENT_BRANCH              | Look up DimBranch                           |
| DimClass        | CatClass, ClassDesc | ASSET.CAT_CLASS, CLASS_DESC       | Distinct                                    |
| DimBranch       | ManagerUPN          | Seed file                         | One address per branch                      |
| ContractLine    | ContractBranch      | CONTRACT_LINE.CONTRACT_BRANCH     | Direct                                      |
| ContractLine    | RateType, RateAmt   | CONTRACT_LINE.RATE_TYPE, RATE_AMT | Direct                                      |
| ContractLine    | ModifiedUtc         | CONTRACT_LINE.MODIFIED_TS         | Direct, UTC                                 |
| Assignment      | OutLocal            | ASSIGNMENT.OUT_TS                 | R5                                          |
| Assignment      | OffRentLocal        | ASSIGNMENT.OFF_RENT_TS            | R5. Used on P4 only                         |
| Assignment      | ReturnLocal         | ASSIGNMENT.RETURN_TS              | R5                                          |
| FactFleetWeek   | FridayDate          | DimDate.Date                      | IsFriday = 1                                |
| FactFleetWeek   | BranchKey           | DimAsset.BranchKey                | Direct                                      |
| FactFleetWeek   | OEC                 | DimAsset.OEC                      | Direct                                      |
| FactFleetWeek   | OnRentOEC           | DimAsset.OEC, Assignment          | OEC if on rent at close of day (R3), else 0 |
| FactRentRevenue | InvoiceDate         | INVOICE_LINE.INVOICE_DATE         | Direct                                      |
| FactRentRevenue | AssetKey            | ASSIGNMENT.ASSET_NO               | Join on contract and line                   |
| FactRentRevenue | ContractBranchKey   | CONTRACT_LINE.CONTRACT_BRANCH     | Look up DimBranch                           |
| FactRentRevenue | AssetBranchKey      | DimAsset.BranchKey                | Direct                                      |
| FactRentRevenue | Amount              | INVOICE_LINE.AMOUNT               | RENT only (R4)                              |

## GL\_revenue\_accounts\_2026-03.xlsx

[Open the file](inputs/GL_revenue_accounts_2026-03.xlsx) · Excel workbook, 9 KB

**Sheet: Mar 2026**

| Hawk Ridge Equipment Rental, Inc. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Revenue accounts by branch, period 03/2026 |   |   |   |   |   |   |   |   |   |
| Closed Wed 8 Apr 2026, 5:42 pm. Printed 13 Apr 2026, S. Lewis |   |   |   |   |   |   |   |   |   |
| Account | Description | DUL | SUP | CLQ | HIB | GRR | ASH | BRD | Total |
| 4010 | Rental revenue, own fleet: invoiced | 1,153,022.54 | 640740 | 367960 | 418456 | 385258 | 159530 | 523724 | 3,648,690.42 |
| 4011 | Rental revenue, own fleet: unbilled accrual at month end | 466722 | 247468 | 133883 | 156491 | 121100 | 40228.1 | 172165 | 1,338,057.20 |
| 4012 | Rental revenue, own fleet: reversal of prior month accrual | -428719 | -254298 | -140704 | -194975 | -150286 | -72503.2 | -191306 | -1,432,789.28 |
| 4019 | Rental revenue, own fleet: credits for prior periods | -1762.5 | -258 | -490.71 | -1154.83 | -1112.43 | 0 | -187.5 | -4965.97 |
| 4020 | Re-rent revenue (net of accrual) | 38216.1 | 19833.9 | 16628 | 14148.2 | 7245 | 7163.75 | 20169.3 | 123404 |
| 4110 | Delivery and pickup | 52470 | 33710 | 19850 | 18020 | 18790 | 11155 | 25260 | 179255 |
| 4120 | Damage waiver | 100189 | 52933.8 | 27426.9 | 37871.4 | 35726.1 | 16772.3 | 47618.5 | 318538 |
| 4130 | Environmental fee | 14056.5 | 7311.43 | 4884.29 | 5320.21 | 4702.32 | 1893.06 | 6809.29 | 44977.1 |
| 4140 | Fuel and refuel | 10802.2 | 7916.42 | 4390.1 | 4848.26 | 4269.29 | 2445.12 | 6812.01 | 41483.4 |
|   | Total revenue accounts shown | 1,404,997.46 | 755358 | 433828 | 459026 | 425692 | 166684 | 611064 | 4,256,649.91 |

**Sheet: Basis**

- How these accounts are built
- Branch is the branch that wrote the contract.
- Rent is earned by the day, across the days each invoice line covers (bill from and bill to both included).
- Days out and not yet invoiced are accrued at the line rate divided by the days in the rate: 1 for D, 7 for W, 28 for M.
- The month-end accrual is set on close day from RentLedger as it stands that evening. It is reversed on the 1st.
- Where an invoice had been posted by close day, the invoice amount is used in place of the rate.
- 4019 takes credits posted this month for rent earned in an earlier month. Earlier months are not reopened.
- Re-rent (machines we hire in to fill an order) is kept apart in 4020. It shares the RENT charge code with own fleet in RentLedger.

## RE\_February\_numbers\_moved.eml

[Open the file](inputs/RE_February_numbers_moved.eml) · email, 2 KB

```
From: Vincent Scott <vscott@hawkridge-rental.com>
To: Hector Cook <hcook@hawkridge-rental.com>, Sara Lewis <slewis@hawkridge-rental.com>
Cc: Joyce Hanson <jhanson@hawkridge-rental.com>, Donna Kennedy <dkennedy@hawkridge-rental.com>
Date: Thu, 16 Apr 2026 17:08:00 -0500
Subject: RE: RE: RE: February numbers moved

You are both right and I don't want to referee it. What we paid on stays put. If I open March in August I expect to see the number on the letter.

Donna, please have the new report settle this so we don't have this thread every quarter.

Vincent


From: Sara Lewis
Sent: Thursday, April 16, 2026 3:40 PM
To: Hector Cook; Vincent Scott
Cc: Joyce Hanson; Donna Kennedy
Subject: RE: RE: February numbers moved

I close once. March closed on April 8 and I am not opening it again. When a correction comes in after that, the money goes into the month we find it.

I also need the revenue on this report to agree to my ledger, every month. If it doesn't, I can't put my name to it.

Sara


From: Hector Cook
Sent: Thursday, April 16, 2026 1:15 PM
To: Vincent Scott; Sara Lewis
Cc: Joyce Hanson; Donna Kennedy
Subject: RE: February numbers moved

It moved because the truth moved. Dispatch found machines that had been called off in February and nobody had keyed it. If a machine came off rent on the 12th I want the history to say the 12th.

I have about $9 million of iron to buy and sell this summer and I'm picking classes off this history. I can't do that on numbers we know are wrong.

Hector


From: Vincent Scott
Sent: Thursday, April 16, 2026 10:02 AM
To: Sara Lewis; Hector Cook
Cc: Joyce Hanson; Donna Kennedy
Subject: February numbers moved

I paid Grand Rapids its February bonus at 48.9% time utilization. Yesterday somebody reran February and it says 47.1%. The gate is 48%. Which is it?

Vincent
```

## RE\_nightly\_load\_window.eml

[Open the file](inputs/RE_nightly_load_window.eml) · email, 2 KB

```
From: Tunde Padilla <tpadilla@hawkridge-rental.com>
To: Jacob Cox <jcox@hawkridge-rental.com>
Cc: Donna Kennedy <dkennedy@hawkridge-rental.com>
Date: Wed, 15 Apr 2026 14:22:00 -0500
Subject: RE: nightly load window

Jacob,

Here is what you asked for.

The RentLedger replica is restored each night at the host in Eagan. It is ready to read at 4:45 am, sometimes a few minutes sooner, never later this year. Until then you cannot touch it. It stays up until midnight.

Rows as of last night:

  CONTRACT_LINE    142,300
  ASSIGNMENT       149,100
  INVOICE_LINE     521,600   (growing by about 9,000 a month)
  TRANSFER          11,900
  ASSET              6,350
  CUSTOMER           9,860

Over the VPN we get about 12,000 rows a minute, whichever table it is. I tested it three nights running. Please do not plan on a faster line this year.

The Azure SQL step took 12 minutes in your test and the Power BI refresh took 13. They ran one after the other. I would not count on less.

Joyce's yard call is at 6:00 and she wants the report up by then.

On Sundays nobody is waiting. You can have the replica all day.

The vendor will not turn on change tracking or add triggers for us. I asked twice. What you get is read access to the tables, and you may read any of them in full if you have the minutes.

Power BI is Pro for everyone. That means 1 GB a model. There is no money for Premium or Fabric in this year's budget.

Tunde

Tunde Padilla
IT Manager, Hawk Ridge Equipment Rental
218-555-0146


From: Jacob Cox
Sent: Tuesday, April 14, 2026 4:51 PM
To: Tunde Padilla
Cc: Donna Kennedy
Subject: nightly load window

Tunde, can you send me the table sizes, the time the replica comes up and the speed you see over the VPN? I want to size the nightly load before I send the design out.

Thanks,
Jacob
```

## RentLedger\_data\_guide.xlsx

[Open the file](inputs/RentLedger_data_guide.xlsx) · Excel workbook, 10 KB

**Sheet: About**

- RentLedger 8.2 data guide: rental and fleet tables
- Copy kept by IT, T. Padilla. Last checked against the replica 2 Mar 2026.
- General notes
- 1. All datetime columns are stored in UTC. All date columns are local dates.
- 2. Rent is billed every 28 days in arrears while a line is open, with a final invoice after the machine comes off rent.
- 3. The day the machine goes out is billed. The day it is called off is not. A machine out and off on the same day is billed one day.
- 4. An exchange closes the first machine's ASSIGNMENT row and adds a second row on the same line. The line keeps its number, rate and billing cycle.
- 5. If a customer never takes the machine, the check-out is reversed and its rows come out of CONTRACT\_LINE and ASSIGNMENT.
- 6. Machines are sold from, transferred from and sent out from the yard only, never while on rent.
- 7. MODIFIED\_TS is set by the application. It is not a database timestamp.

**Sheet: Columns**

| Table | Column | Type | Null | Notes |
|---|---|---|---|---|
| ASSET | asset\_no | varchar(10) | N | Unit number on the machine. Key. |
| ASSET | cat\_class | char(4) | N | Category class. See Codes. |
| ASSET | class\_desc | varchar(40) | N | Description of the class. |
| ASSET | make\_model | varchar(40) | Y |   |
| ASSET | serial\_no | varchar(20) | Y |   |
| ASSET | ownership | char(3) | N | OWN, LSE or RR. See Codes. |
| ASSET | oec | decimal(12,2) | N | Original equipment cost. For RR this holds the supplier's replacement value, for insurance. |
| ASSET | in\_service\_date | date | N | First day in the fleet (local). |
| ASSET | current\_branch | char(3) | N | Home branch now. Changes when a transfer is checked in. |
| ASSET | status | char(3) | N | Status now. See Codes. |
| ASSET | disposal\_date | date | Y | Day the machine was sold or went back to its supplier (local). It is out of the fleet from that day. |
| ASSET | modified\_ts | datetime | N | Last change to the row. |
| TRANSFER | transfer\_no | varchar(10) | N | Key. |
| TRANSFER | asset\_no | varchar(10) | N | ASSET. |
| TRANSFER | from\_branch | char(3) | N |   |
| TRANSFER | to\_branch | char(3) | N |   |
| TRANSFER | ship\_ts | datetime | N | Left the sending yard. |
| TRANSFER | receive\_ts | datetime | Y | Checked in at the receiving yard. Null while in transit. |
| CONTRACT\_LINE | contract\_no | varchar(12) | N | Key with line\_no. |
| CONTRACT\_LINE | line\_no | int | N |   |
| CONTRACT\_LINE | contract\_branch | char(3) | N | Branch that wrote the contract. |
| CONTRACT\_LINE | customer\_no | varchar(10) | N | CUSTOMER. |
| CONTRACT\_LINE | po\_ref | varchar(20) | Y | As the customer gives it. |
| CONTRACT\_LINE | jobsite | varchar(40) | Y |   |
| CONTRACT\_LINE | taken\_by | varchar(3) | Y | Counter position, or P for portal. |
| CONTRACT\_LINE | cat\_class | char(4) | N | Class ordered. |
| CONTRACT\_LINE | rate\_type | char(1) | N | D day, W week, M four weeks (28 days). |
| CONTRACT\_LINE | rate\_amt | decimal(10,2) | N | Rate for one rate period. |
| CONTRACT\_LINE | line\_status | char(4) | N | OPEN or CLSD. Closes when the machine is checked in on the contract screen. |
| CONTRACT\_LINE | created\_ts | datetime | N |   |
| CONTRACT\_LINE | modified\_ts | datetime | N | Last time the line was saved on the contract screen. |
| ASSIGNMENT | assign\_id | int | N | Key. One row for each machine put on a line. |
| ASSIGNMENT | contract\_no | varchar(12) | N | CONTRACT\_LINE. |
| ASSIGNMENT | line\_no | int | N | CONTRACT\_LINE. |
| ASSIGNMENT | asset\_no | varchar(10) | N | ASSET. |
| ASSIGNMENT | out\_ts | datetime | N | Machine left on rent. |
| ASSIGNMENT | off\_rent\_ts | datetime | Y | Customer called the machine off. Keyed at the counter, by the customer in the portal, or on the dispatch board. |
| ASSIGNMENT | return\_ts | datetime | Y | Machine checked back in to a yard. |
| ASSIGNMENT | assign\_reason | char(4) | N | NEW, or EXCH for a machine sent to replace another on the same line. |
| ASSIGNMENT | modified\_ts | datetime | N | Row last saved by the contract module. |
| INVOICE\_LINE | invoice\_no | varchar(12) | N | Key with inv\_line. IN- invoice, CM- credit memo. |
| INVOICE\_LINE | inv\_line | int | N |   |
| INVOICE\_LINE | invoice\_date | date | N | Local. |
| INVOICE\_LINE | contract\_no | varchar(12) | N | CONTRACT\_LINE. |
| INVOICE\_LINE | line\_no | int | N | CONTRACT\_LINE. |
| INVOICE\_LINE | charge\_code | varchar(5) | N | See Codes. |
| INVOICE\_LINE | bill\_from | date | N | First day billed, included. |
| INVOICE\_LINE | bill\_to | date | N | Last day billed, included. |
| INVOICE\_LINE | amount | decimal(12,2) | N | Negative on a credit memo. |
| INVOICE\_LINE | posted\_ts | datetime | N | Posted to accounts receivable. Posted lines are never edited or removed. Corrections are made by credit memo. |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| ownership | OWN | Owned |
| ownership | LSE | Finance lease, carried as our own fleet |
| ownership | RR | Re-rent: hired in from another company to fill an order |
| asset status | AVL | Available in the yard |
| asset status | RNT | Out with a customer, or waiting to be picked up |
| asset status | DWN | Down for repair |
| asset status | TRN | In transit between branches |
| asset status | SLD | Sold |
| asset status | RTV | Re-rent machine returned to its supplier |
| charge\_code | RENT | Rent of the machine |
| charge\_code | DEL | Delivery and pickup |
| charge\_code | DW | Damage waiver |
| charge\_code | ENV | Environmental fee |
| charge\_code | FUEL | Fuel and refuel |

**Sheet: Branches**

| Code | Branch | State |
|---|---|---|
| DUL | Duluth | MN |
| SUP | Superior | WI |
| CLQ | Cloquet | MN |
| HIB | Hibbing | MN |
| GRR | Grand Rapids | MN |
| ASH | Ashland | WI |
| BRD | Brainerd | MN |

## RentLedger\_extract\_2026-04-08\_close.xlsx

[Open the file](inputs/RentLedger_extract_2026-04-08_close.xlsx) · Excel workbook, 1.6 MB

**Sheet: README**

| RentLedger extract |   |
|---|---|
| Taken | Wed 8 Apr 2026, 8:00 pm Central, after March was closed |
| Source | RentLedger live database, read-only account, run after hours (schema RL) |
| Requested by | D. Kennedy, BI |
| Run by | T. Padilla, IT |
| Scope | ASSET: everything in fleet at any point since 1 Jan 2026 |
|   | TRANSFER: shipped since 1 Jan 2026 |
|   | CONTRACT\_LINE and ASSIGNMENT: every line with equipment still out on or after 1 Feb 2026 |
|   | INVOICE\_LINE: lines on those contracts posted since 1 Jan 2026 |
| Table | Rows |
| ASSET | 2585 |
| TRANSFER | 218 |
| CONTRACT\_LINE | 5967 |
| ASSIGNMENT | 6242 |
| INVOICE\_LINE | 18702 |
| All \_ts columns are exported as stored. Blank = null. |   |

**Sheet: ASSET**

| asset\_no | cat\_class | class\_desc | make\_model | serial\_no | ownership | oec | in\_service\_date | current\_branch | status | disposal\_date | modified\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100405 | CT09 | Compact track loader | Cat 259D3 | TXV374661 | OWN | 80950 | 2024-08-04 | DUL | AVL |   | 2026-04-06 19:39 |
| 100411 | PC20 | Plate compactor | Bomag BP20 | UPS663985 | OWN | 3165 | 2023-08-12 | DUL | RNT |   | 2026-03-31 16:35 |
| 100412 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | PHW561280 | OWN | 26255 | 2020-09-07 | DUL | SLD | 2026-04-08 | 2026-04-08 21:12 |
| 100418 | LT04 | Light tower LED | Generac MLT6 | CEG260059 | LSE | 11635 | 2024-08-02 | DUL | RNT |   | 2026-02-20 21:33 |
| 100425 | BM60 | Telescopic boom 60 ft | Genie S-65 | GYH367074 | OWN | 133225 | 2018-07-01 | DUL | AVL |   | 2026-03-16 15:17 |
| 100426 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | MYN756004 | OWN | 29650 | 2024-01-20 | DUL | RNT |   | 2026-03-26 16:42 |
| 100430 | TB08 | Trench box 8x20 | Speed Shore | JYG864218 | LSE | 11510 | 2021-09-12 | DUL | RNT |   | 2026-03-06 17:01 |
| 100435 | TB08 | Trench box 8x20 | Efficiency XLAP | NDU813128 | OWN | 12315 | 2024-08-11 | DUL | RNT |   | 2026-01-16 12:44 |
| 100439 | TH10 | Telehandler 10k | JLG 1055 | GGH625433 | OWN | 145670 | 2025-05-21 | DUL | RNT |   | 2026-04-03 17:11 |
| 100444 | TB08 | Trench box 8x20 | Speed Shore | KWW780544 | OWN | 15340 | 2020-02-07 | DUL | AVL |   | 2026-04-02 14:14 |
| 100449 | GH35 | Ground heater | Ground Heaters E3000 | XJN794877 | OWN | 51000 | 2023-05-01 | DUL | RNT |   | 2026-03-20 15:30 |
| 100455 | FL05 | Forklift 5k pneumatic | Toyota 8FGU25 | LDM494900 | OWN | 35620 | 2023-06-10 | DUL | RNT |   | 2026-04-06 15:36 |
| 100463 | GN10 | Generator 100 kW | Cat XQ125 | SGW765166 | OWN | 67510 | 2024-01-07 | DUL | RNT |   | 2026-01-20 17:41 |
| 100471 | LT04 | Light tower LED | Generac MLT6 | FVB478946 | OWN | 12265 | 2020-10-11 | DUL | DWN |   | 2026-03-28 13:05 |
| 100476 | MX35 | Mini excavator 3.5 t | Kubota KX040-4 | CGK529497 | OWN | 55150 | 2023-07-15 | DUL | AVL |   | 2026-04-05 21:09 |
| 100479 | SS07 | Skid steer 70 hp | Case SR240B | YHG450415 | OWN | 56570 | 2022-07-10 | SUP | AVL |   | 2026-03-26 16:29 |
| 100481 | AC18 | Air compressor 185 cfm | Sullair 185 | YXH625093 | OWN | 23435 | 2020-08-25 | DUL | RNT |   | 2026-04-08 15:58 |
| 100483 | TH10 | Telehandler 10k | JLG 1055 | EFD915548 | OWN | 142620 | 2022-04-14 | DUL | RNT |   | 2026-04-06 13:13 |
| 100485 | GN25 | Generator 25 kW | Multiquip DCA25 | BXL619568 | OWN | 23325 | 2018-07-11 | DUL | RNT |   | 2025-12-29 15:04 |
| 100487 | DZ10 | Dozer 100 hp | Cat D3 | XXM964707 | LSE | 184885 | 2020-09-26 | DUL | AVL |   | 2026-04-06 17:35 |
| 100490 | LT04 | Light tower LED | Allmand Night-Lite | YVL405602 | OWN | 12165 | 2020-10-25 | DUL | RNT |   | 2026-03-09 19:40 |
| 100493 | GN10 | Generator 100 kW | Multiquip DCA125 | PWF541169 | OWN | 68330 | 2020-05-25 | DUL | SLD | 2026-03-05 | 2026-03-05 22:12 |
| 100500 | PC20 | Plate compactor | Wacker WP1550 | BTZ194748 | OWN | 3580 | 2022-09-21 | DUL | AVL |   | 2026-04-08 21:14 |
| 100506 | BM45 | Articulating boom 45 ft | JLG 450AJ | NTZ881320 | OWN | 72065 | 2024-06-02 | DUL | RNT |   | 2026-03-18 12:24 |
| 100511 | BM45 | Articulating boom 45 ft | Genie Z-45/25 | MGS528279 | OWN | 84555 | 2024-08-11 | DUL | RNT |   | 2026-04-07 20:32 |
| 100514 | RL48 | Smooth drum roller 48 in | Hamm HD 12 | EXG859632 | OWN | 45570 | 2023-09-13 | DUL | RNT |   | 2026-03-30 16:08 |
| 100516 | TH08 | Telehandler 8k | JLG 8042 | JMG551762 | OWN | 123195 | 2025-02-14 | DUL | AVL |   | 2026-04-02 21:08 |
| 100523 | SL19 | Scissor lift 19 ft electric | Skyjack SJ3219 | SNX940598 | OWN | 16680 | 2024-01-07 | DUL | RNT |   | 2026-04-06 18:11 |
| 100526 | FL05 | Forklift 5k pneumatic | Hyster H50 | VXZ982147 | OWN | 35955 | 2024-10-22 | DUL | RNT |   | 2026-03-23 13:18 |
| 100527 | GH35 | Ground heater | Wacker E3000 | XUX978524 | OWN | 52135 | 2024-10-24 | DUL | RNT |   | 2026-02-24 14:23 |
| 100534 | TH08 | Telehandler 8k | SkyTrak 8042 | SUX120880 | OWN | 117110 | 2023-02-13 | DUL | AVL |   | 2026-04-08 20:01 |
| 100540 | LT04 | Light tower LED | Allmand Night-Lite | FHE930711 | OWN | 12540 | 2023-01-12 | DUL | RNT |   | 2026-03-14 14:45 |
| 100544 | FL05 | Forklift 5k pneumatic | Toyota 8FGU25 | LVF755039 | OWN | 33640 | 2018-08-03 | DUL | RNT |   | 2026-04-08 15:04 |
| 100552 | SL26 | Scissor lift 26 ft electric | Genie GS-2646 | HJM243500 | OWN | 25440 | 2024-02-06 | DUL | RNT |   | 2026-04-03 20:14 |
| 100560 | LT04 | Light tower LED | Allmand Night-Lite | UFK375270 | OWN | 11710 | 2023-10-11 | DUL | AVL |   | 2026-04-08 17:27 |
| 100563 | RL48 | Smooth drum roller 48 in | Bomag BW120 | GSD320374 | OWN | 42505 | 2023-03-13 | DUL | RNT |   | 2026-01-22 15:46 |
| 100570 | SS07 | Skid steer 70 hp | Case SR240B | FUW625614 | OWN | 54090 | 2022-05-09 | DUL | AVL |   | 2026-04-06 21:43 |
| 100575 | TH08 | Telehandler 8k | SkyTrak 8042 | LAW428290 | OWN | 111415 | 2018-08-23 | DUL | RNT |   | 2026-04-03 17:20 |
| 100583 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | MYB963897 | OWN | 24880 | 2022-06-20 | DUL | RNT |   | 2026-03-24 16:35 |
| 100586 | CT09 | Compact track loader | Bobcat T76 | TDN687976 | OWN | 73065 | 2024-05-17 | DUL | RNT |   | 2026-03-12 15:47 |
| 100594 | BM45 | Articulating boom 45 ft | JLG 450AJ | TGT368629 | OWN | 73895 | 2023-05-26 | DUL | AVL |   | 2026-04-07 19:11 |
| 100601 | CT09 | Compact track loader | Kubota SVL75-3 | ZXY614240 | OWN | 74555 | 2021-05-06 | DUL | RNT |   | 2026-04-02 12:28 |
| 100605 | MX80 | Excavator 8 t | Kubota KX080-5 | YSJ920280 | LSE | 113360 | 2025-05-13 | DUL | RNT |   | 2025-12-06 14:28 |
| 100608 | SL19 | Scissor lift 19 ft electric | Genie GS-1930 | ZBR792533 | OWN | 19140 | 2025-04-09 | DUL | AVL |   | 2026-04-03 17:04 |
| 100614 | DZ10 | Dozer 100 hp | Cat D3 | FLM711424 | LSE | 182700 | 2023-02-18 | DUL | RNT |   | 2026-01-26 18:14 |
| 100620 | WP06 | Water pump 6 in diesel | Thompson 6JSCE | GDF365411 | OWN | 38410 | 2025-05-20 | DUL | RNT |   | 2026-03-13 17:21 |
| 100622 | RL48 | Smooth drum roller 48 in | Hamm HD 12 | HTN151754 | OWN | 43170 | 2020-06-13 | DUL | SLD | 2026-03-09 | 2026-03-09 21:12 |
| 100623 | AC18 | Air compressor 185 cfm | Doosan P185 | YZW851910 | OWN | 24515 | 2021-03-10 | SUP | SLD | 2026-02-02 | 2026-02-02 22:12 |
| 100628 | TH10 | Telehandler 10k | JLG 1055 | CJV323764 | OWN | 162740 | 2020-09-16 | DUL | RNT |   | 2026-02-10 17:14 |
| 100636 | AC18 | Air compressor 185 cfm | Doosan P185 | YLY186369 | LSE | 23820 | 2024-05-06 | DUL | RNT |   | 2026-03-10 20:30 |
| 100641 | MX35 | Mini excavator 3.5 t | Bobcat E35 | RBW533220 | OWN | 58030 | 2018-10-23 | DUL | SLD | 2026-03-02 | 2026-03-02 22:12 |
| 100645 | CT09 | Compact track loader | Kubota SVL75-3 | EFJ394321 | OWN | 81530 | 2017-03-09 | DUL | SLD | 2026-03-09 | 2026-03-09 21:12 |
| 100653 | SS07 | Skid steer 70 hp | Bobcat S66 | END589626 | LSE | 57605 | 2023-08-15 | DUL | RNT |   | 2026-04-08 14:49 |
| 100655 | MX35 | Mini excavator 3.5 t | Bobcat E35 | HSW562964 | OWN | 54200 | 2025-04-10 | DUL | AVL |   | 2026-04-08 21:34 |
| 100656 | TH08 | Telehandler 8k | JLG 8042 | PCM953924 | OWN | 110810 | 2025-10-21 | DUL | RNT |   | 2026-03-16 13:54 |
| 100663 | SL26 | Scissor lift 26 ft electric | Genie GS-2646 | BSM965980 | OWN | 26055 | 2022-01-12 | DUL | RNT |   | 2026-03-17 13:11 |
| 100667 | SL19 | Scissor lift 19 ft electric | Genie GS-1930 | YVR522421 | OWN | 16435 | 2016-02-19 | DUL | AVL |   | 2026-04-06 14:39 |
| 100672 | TH10 | Telehandler 10k | JLG 1055 | BMD307950 | OWN | 155670 | 2025-05-03 | DUL | RNT |   | 2026-04-03 15:56 |
| 100673 | SS07 | Skid steer 70 hp | Case SR240B | ZRG286846 | OWN | 50730 | 2017-05-25 | DUL | AVL |   | 2026-03-23 13:27 |

… (2,526 more rows in the original file)

**Sheet: TRANSFER**

| transfer\_no | asset\_no | from\_branch | to\_branch | ship\_ts | receive\_ts |
|---|---|---|---|---|---|
| T26080 | 111314 | BRD | CLQ | 2026-01-01 15:24 | 2026-01-02 19:33 |
| T26081 | 109535 | ASH | SUP | 2026-01-05 19:23 | 2026-01-06 19:24 |
| T26082 | 109934 | ASH | SUP | 2026-01-05 21:01 | 2026-01-07 15:16 |
| T26083 | 109349 | ASH | DUL | 2026-01-06 17:01 | 2026-01-07 17:22 |
| T26084 | 109367 | ASH | SUP | 2026-01-06 21:25 | 2026-01-08 17:44 |
| T26085 | 101545 | DUL | SUP | 2026-01-07 15:11 | 2026-01-09 13:07 |
| T26086 | 106764 | HIB | DUL | 2026-01-07 21:12 | 2026-01-09 19:19 |
| T26087 | 110801 | BRD | CLQ | 2026-01-08 20:49 | 2026-01-09 15:14 |
| T26088 | 106487 | HIB | BRD | 2026-01-09 17:31 | 2026-01-12 21:55 |
| T26089 | 108229 | GRR | BRD | 2026-01-12 15:31 | 2026-01-13 14:51 |
| T26090 | 109584 | ASH | SUP | 2026-01-12 15:51 | 2026-01-14 19:59 |
| T26091 | 108867 | GRR | BRD | 2026-01-12 16:27 | 2026-01-13 16:29 |
| T26092 | 109457 | ASH | SUP | 2026-01-12 18:53 | 2026-01-15 15:04 |
| T26093 | 106671 | HIB | BRD | 2026-01-12 20:23 | 2026-01-15 16:39 |
| T26094 | 105656 | CLQ | DUL | 2026-01-13 14:26 | 2026-01-16 14:22 |
| T26095 | 108765 | GRR | BRD | 2026-01-13 15:37 | 2026-01-14 20:58 |
| T26096 | 108063 | GRR | HIB | 2026-01-13 15:39 | 2026-01-16 17:38 |
| T26097 | 109569 | ASH | SUP | 2026-01-13 20:20 | 2026-01-16 19:17 |
| T26098 | 108845 | GRR | BRD | 2026-01-14 15:26 | 2026-01-19 20:49 |
| T26099 | 106526 | HIB | DUL | 2026-01-14 17:08 | 2026-01-15 18:37 |
| T26100 | 108977 | GRR | BRD | 2026-01-15 14:40 | 2026-01-16 15:16 |
| T26101 | 107510 | HIB | DUL | 2026-01-15 21:40 | 2026-01-16 20:09 |
| T26102 | 108278 | GRR | BRD | 2026-01-16 15:19 | 2026-01-19 21:13 |
| T26103 | 104497 | SUP | DUL | 2026-01-16 19:05 | 2026-01-19 16:13 |
| T26104 | 109561 | ASH | SUP | 2026-01-19 17:50 | 2026-01-20 13:52 |
| T26105 | 108099 | GRR | BRD | 2026-01-19 18:20 | 2026-01-20 15:30 |
| T26106 | 105134 | CLQ | DUL | 2026-01-19 20:46 | 2026-01-20 18:26 |
| T26107 | 109726 | ASH | SUP | 2026-01-20 16:01 | 2026-01-21 14:09 |
| T26108 | 109157 | GRR | BRD | 2026-01-21 18:34 | 2026-01-22 16:55 |
| T26109 | 107772 | HIB | DUL | 2026-01-21 18:40 | 2026-01-22 18:33 |
| T26110 | 104966 | CLQ | DUL | 2026-01-22 14:08 | 2026-01-23 16:47 |
| T26111 | 108063 | HIB | DUL | 2026-01-22 18:02 | 2026-01-26 13:18 |
| T26112 | 109450 | ASH | SUP | 2026-01-22 18:12 | 2026-01-26 16:01 |
| T26113 | 106777 | HIB | DUL | 2026-01-22 21:13 | 2026-01-26 13:24 |
| T26114 | 111429 | BRD | CLQ | 2026-01-22 21:17 | 2026-01-23 20:52 |
| T26115 | 106064 | HIB | DUL | 2026-01-22 21:18 | 2026-01-26 13:52 |
| T26116 | 109331 | ASH | SUP | 2026-01-26 16:54 | 2026-01-27 15:48 |
| T26117 | 110060 | ASH | SUP | 2026-01-28 15:26 | 2026-02-02 18:27 |
| T26118 | 104926 | SUP | DUL | 2026-01-28 15:46 | 2026-01-30 20:38 |
| T26119 | 108809 | HIB | DUL | 2026-01-28 17:22 | 2026-01-29 17:44 |
| T26120 | 109949 | ASH | SUP | 2026-01-28 21:24 | 2026-01-30 18:14 |
| T26121 | 100768 | DUL | SUP | 2026-01-29 18:02 | 2026-02-02 13:08 |
| T26122 | 108407 | GRR | BRD | 2026-01-29 18:43 | 2026-01-30 14:28 |
| T26123 | 111016 | BRD | CLQ | 2026-01-29 21:06 | 2026-01-30 16:45 |
| T26124 | 109340 | ASH | DUL | 2026-01-30 14:53 | 2026-02-02 18:33 |
| T26125 | 109773 | ASH | SUP | 2026-01-30 21:43 | 2026-02-02 18:10 |
| T26126 | 107040 | HIB | DUL | 2026-02-02 14:07 | 2026-02-03 18:33 |
| T26127 | 109277 | ASH | SUP | 2026-02-03 21:01 | 2026-02-04 16:33 |
| T26128 | 106492 | HIB | DUL | 2026-02-04 15:36 | 2026-02-09 14:01 |
| T26129 | 106285 | HIB | DUL | 2026-02-04 20:46 | 2026-02-05 14:44 |
| T26130 | 106311 | HIB | DUL | 2026-02-04 21:21 | 2026-02-09 15:21 |
| T26131 | 106853 | HIB | BRD | 2026-02-06 19:11 | 2026-02-09 20:49 |
| T26132 | 108047 | GRR | HIB | 2026-02-06 19:25 | 2026-02-09 20:43 |
| T26133 | 106866 | HIB | DUL | 2026-02-09 16:36 | 2026-02-10 14:44 |
| T26134 | 109324 | ASH | SUP | 2026-02-10 20:05 | 2026-02-13 14:36 |
| T26135 | 109492 | ASH | DUL | 2026-02-10 20:06 | 2026-02-13 19:24 |
| T26136 | 109505 | ASH | SUP | 2026-02-10 20:53 | 2026-02-13 17:35 |
| T26137 | 111830 | ASH | SUP | 2026-02-12 14:16 | 2026-02-13 16:07 |
| T26138 | 108046 | GRR | BRD | 2026-02-12 15:34 | 2026-02-13 21:47 |

… (159 more rows in the original file)

**Sheet: CONTRACT\_LINE**

| contract\_no | line\_no | contract\_branch | customer\_no | po\_ref | jobsite | taken\_by | cat\_class | rate\_type | rate\_amt | line\_status | created\_ts | modified\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R25-04122 | 1 | HIB | 27306 |   | Virginia | P | BM45 | M | 2410 | CLSD | 2025-11-01 13:34 | 2026-02-16 18:48 |
| R25-04122 | 2 | HIB | 27306 |   | Virginia | P | AC18 | M | 745 | OPEN | 2025-11-01 13:21 | 2026-04-08 12:54 |
| R25-04133 | 1 | CLQ | 20268 |   | Moose Lake | C2 | PC20 | M | 130 | CLSD | 2025-11-03 20:50 | 2026-03-19 14:01 |
| R25-04140 | 3 | CLQ | 24130 | PO 69480 | Carlton | C3 | BM45 | M | 2580 | CLSD | 2025-11-03 16:06 | 2026-02-05 15:07 |
| R25-04148 | 3 | CLQ | 20567 | Job 48556 | Moose Lake | C2 | WP06 | M | 1450 | OPEN | 2025-11-03 13:31 | 2025-11-03 13:31 |
| R25-04166 | 1 | DUL | 28398 | Job 35500 | Esko | C2 | CT09 | M | 3435 | CLSD | 2025-11-03 20:51 | 2026-03-16 15:39 |
| R25-04181 | 2 | SUP | 28316 |   | Poplar | P | GN10 | M | 2205 | OPEN | 2025-11-03 15:51 | 2025-11-03 15:51 |
| R25-04188 | 1 | SUP | 20192 | PO 27796 | Superior | C2 | MX35 | M | 1815 | CLSD | 2025-11-03 20:47 | 2026-02-26 19:45 |
| R25-04198 | 3 | SUP | 24148 | PO 73881 | Superior | P | SL19 | M | 740 | CLSD | 2025-11-03 14:41 | 2026-03-10 19:12 |
| R25-04209 | 1 | HIB | 22371 | Job 43934 | Hibbing | C1 | SS07 | M | 1840 | OPEN | 2025-11-03 18:01 | 2025-11-03 18:01 |
| R25-04216 | 1 | HIB | 21641 |   | Mountain Iron | C2 | SL19 | M | 635 | CLSD | 2025-11-03 18:42 | 2026-02-20 17:04 |
| R25-04226 | 1 | HIB | 22745 |   | Mountain Iron | C3 | DZ10 | M | 5195 | CLSD | 2025-11-03 16:41 | 2026-02-02 17:28 |
| R25-04249 | 1 | BRD | 21010 |   | Crosby | C3 | SL19 | M | 695 | OPEN | 2025-11-03 17:54 | 2025-11-03 17:54 |
| R25-04277 | 1 | DUL | 20063 | 46427 | Two Harbors | C3 | PC20 | M | 115 | OPEN | 2025-11-04 21:34 | 2025-11-04 21:34 |
| R25-04315 | 3 | CLQ | 25444 | Job 32304 | Carlton | P | AC18 | M | 795 | CLSD | 2025-11-04 13:15 | 2026-03-12 14:28 |
| R25-04333 | 2 | SUP | 26208 | Job 7857 | Superior | P | MX80 | M | 3650 | CLSD | 2025-11-04 15:14 | 2026-03-09 17:03 |
| R25-04347 | 1 | HIB | 20561 | PO 62054 | Hibbing | C2 | AC18 | M | 855 | CLSD | 2025-11-04 19:13 | 2026-03-16 19:24 |
| R25-04367 | 1 | BRD | 26706 | Job 36464 | Crosby | C3 | TH10 | M | 5430 | OPEN | 2025-11-04 18:08 | 2025-11-04 18:08 |
| R25-04368 | 1 | BRD | 23688 | PO 28072 | Aitkin | C3 | EX20 | M | 5565 | CLSD | 2025-11-04 14:41 | 2026-02-27 15:07 |
| R25-04379 | 1 | DUL | 26148 |   | Hermantown | C2 | BM45 | M | 2795 | OPEN | 2025-11-05 14:33 | 2025-11-05 14:33 |
| R25-04386 | 3 | DUL | 23587 | 95148 | Esko | C3 | SL19 | M | 585 | CLSD | 2025-11-05 13:55 | 2026-03-05 17:07 |
| R25-04401 | 1 | DUL | 24823 | PO 4518 | Duluth | C1 | CT09 | M | 3180 | CLSD | 2025-11-05 15:30 | 2026-03-09 14:50 |
| R25-04416 | 1 | CLQ | 28521 | 8307 | Moose Lake | C3 | SL19 | M | 740 | CLSD | 2025-11-05 17:56 | 2026-03-02 18:50 |
| R25-04429 | 1 | HIB | 27872 |   | Hibbing | C1 | BM60 | M | 3200 | CLSD | 2025-11-05 12:46 | 2026-03-02 17:40 |
| R25-04446 | 1 | HIB | 21393 | 76632 | Mountain Iron | C3 | SL19 | M | 760 | OPEN | 2025-11-05 17:45 | 2025-11-05 17:45 |
| R25-04454 | 3 | GRR | 22221 |   | Coleraine | C2 | BM45 | M | 2455 | CLSD | 2025-11-05 17:10 | 2026-02-03 20:54 |
| R25-04458 | 1 | GRR | 20211 | Job 84569 | Coleraine | C2 | TH10 | M | 4700 | CLSD | 2025-11-05 17:45 | 2026-02-02 22:53 |
| R25-04461 | 1 | BRD | 29172 | Job 52387 | Brainerd | C3 | MX35 | M | 1770 | CLSD | 2025-11-05 19:04 | 2026-02-02 17:29 |
| R25-04474 | 1 | ASH | 26405 |   | Mellen | C1 | BM45 | M | 2985 | OPEN | 2025-11-05 15:10 | 2026-04-07 01:00 |
| R25-04492 | 1 | DUL | 22005 | 80754 | Hermantown | C3 | MX35 | M | 2215 | CLSD | 2025-11-06 13:43 | 2026-02-20 21:01 |
| R25-04503 | 3 | DUL | 24952 | 4724 | Esko | P | SS07 | M | 1875 | CLSD | 2025-11-06 19:20 | 2026-02-27 16:14 |
| R25-04515 | 1 | CLQ | 22933 |   | Moose Lake | C3 | GH35 | M | 1730 | CLSD | 2025-11-06 18:33 | 2026-02-10 17:18 |
| R25-04520 | 1 | SUP | 24058 |   | Solon Springs | C2 | GN25 | M | 905 | CLSD | 2025-11-06 19:39 | 2026-03-17 17:47 |
| R25-04522 | 2 | SUP | 26838 | PO 23362 | Solon Springs | C1 | WL25 | M | 6045 | CLSD | 2025-11-06 14:17 | 2026-02-19 16:17 |
| R25-04527 | 3 | SUP | 21412 |   | Superior | C2 | CT09 | M | 3150 | CLSD | 2025-11-06 16:55 | 2026-02-13 22:18 |
| R25-04539 | 1 | ASH | 26754 | PO 78497 | Mellen | C3 | WL25 | M | 5715 | CLSD | 2025-11-06 13:59 | 2026-02-16 21:58 |
| R25-04574 | 2 | BRD | 24552 | Job 98864 | Nisswa | P | CT09 | M | 2735 | CLSD | 2025-11-06 16:59 | 2026-02-02 22:03 |
| R25-04662 | 1 | HIB | 26448 | Job 30521 | Chisholm | P | WL25 | M | 6670 | CLSD | 2025-11-07 16:48 | 2026-02-10 19:55 |
| R25-04691 | 1 | GRR | 29364 |   | Cohasset | C1 | CT09 | M | 2495 | CLSD | 2025-11-07 16:48 | 2026-02-13 14:42 |
| R25-04707 | 2 | BRD | 21641 |   | Baxter | C2 | LT04 | M | 490 | OPEN | 2025-11-07 17:57 | 2025-11-07 17:57 |
| R25-04787 | 1 | GRR | 25699 |   | Cohasset | P | GN10 | M | 1820 | CLSD | 2025-11-10 20:11 | 2026-03-05 19:16 |
| R25-04791 | 1 | GRR | 22625 | 19430 | Cohasset | C2 | GH35 | M | 1890 | CLSD | 2025-11-10 16:56 | 2026-02-26 15:10 |
| R25-04813 | 1 | ASH | 25306 | PO 12510 | Bayfield | C1 | DZ10 | M | 5085 | CLSD | 2025-11-10 15:03 | 2026-03-19 15:26 |
| R25-04847 | 1 | SUP | 28398 | PO 66387 | Superior | P | CT09 | M | 3050 | OPEN | 2025-11-11 15:09 | 2025-11-11 15:09 |
| R25-04855 | 2 | CLQ | 25874 | PO 33348 | Scanlon | C3 | BM60 | M | 3775 | CLSD | 2025-11-11 17:54 | 2026-03-23 21:17 |
| R25-04877 | 1 | HIB | 22460 | PO 12548 | Mountain Iron | P | CT09 | M | 2725 | CLSD | 2025-11-11 20:12 | 2026-02-16 15:19 |
| R25-04915 | 1 | DUL | 22514 |   | Hermantown | C1 | TH08 | M | 3325 | CLSD | 2025-11-12 20:04 | 2026-02-06 17:14 |
| R25-04918 | 2 | DUL | 23865 | Job 4287 | Duluth | C3 | BM45 | M | 2845 | CLSD | 2025-11-12 15:35 | 2026-03-17 15:58 |
| R25-04930 | 1 | DUL | 22760 | 6037 | Esko | C1 | MX35 | M | 1470 | CLSD | 2025-11-12 14:48 | 2026-02-23 15:58 |
| R25-04935 | 3 | SUP | 21554 |   | Superior | P | CT09 | M | 2715 | CLSD | 2025-11-12 13:14 | 2026-02-11 17:52 |
| R25-04942 | 1 | CLQ | 27892 |   | Cloquet | P | SS07 | M | 1825 | OPEN | 2025-11-12 21:33 | 2025-11-12 21:33 |
| R25-04953 | 3 | GRR | 24276 | 57125 | Cohasset | C1 | LT04 | M | 575 | CLSD | 2025-11-12 17:39 | 2026-02-17 17:51 |
| R25-04957 | 1 | HIB | 23563 | PO 66135 | Hibbing | C1 | SL19 | M | 750 | CLSD | 2025-11-12 18:11 | 2026-04-01 13:34 |
| R25-04957 | 3 | HIB | 23563 | PO 66135 | Hibbing | C1 | TH10 | M | 5180 | CLSD | 2025-11-12 18:27 | 2026-02-02 19:07 |
| R25-04978 | 1 | DUL | 28434 |   | Proctor | C2 | MX80 | M | 3410 | CLSD | 2025-11-13 21:24 | 2026-02-09 14:16 |
| R25-04980 | 2 | DUL | 22582 | PO 22851 | Esko | C3 | MX35 | M | 1740 | CLSD | 2025-11-13 21:42 | 2026-02-23 21:35 |
| R25-04982 | 2 | DUL | 20887 | 77132 | Proctor | P | GH35 | M | 1920 | CLSD | 2025-11-13 13:16 | 2026-02-16 18:02 |
| R25-04999 | 2 | SUP | 23068 | Job 50745 | Poplar | C2 | SS07 | M | 1775 | CLSD | 2025-11-13 19:55 | 2026-02-05 15:27 |
| R25-05007 | 1 | ASH | 27149 |   | Ashland | C1 | MX80 | M | 3580 | CLSD | 2025-11-13 18:57 | 2026-03-02 22:10 |

… (5,908 more rows in the original file)

**Sheet: ASSIGNMENT**

| assign\_id | contract\_no | line\_no | asset\_no | out\_ts | off\_rent\_ts | return\_ts | assign\_reason | modified\_ts |
|---|---|---|---|---|---|---|---|---|
| 141987 | R25-04122 | 2 | 107791 | 2025-11-01 13:43 | 2026-04-08 12:53 |   | NEW | 2026-04-08 12:54 |
| 141990 | R25-04122 | 1 | 107572 | 2025-11-01 13:40 | 2026-02-12 00:04 | 2026-02-16 18:46 | NEW | 2026-02-16 18:48 |
| 142040 | R25-04148 | 3 | 110768 | 2025-11-03 13:51 |   |   | NEW | 2025-11-03 13:31 |
| 142069 | R25-04198 | 3 | 104576 | 2025-11-03 14:57 | 2026-03-09 20:45 | 2026-03-10 19:10 | NEW | 2026-03-10 19:12 |
| 142095 | R25-04181 | 2 | 103296 | 2025-11-03 16:05 | 2026-02-15 20:25 | 2026-02-15 23:46 | NEW | 2026-02-15 23:48 |
| 142103 | R25-04140 | 3 | 105375 | 2025-11-03 16:19 | 2026-02-04 20:56 | 2026-02-05 15:05 | NEW | 2026-02-05 15:07 |
| 142124 | R25-04226 | 1 | 107652 | 2025-11-03 16:51 | 2026-01-29 20:56 | 2026-02-02 17:26 | NEW | 2026-02-02 17:28 |
| 142152 | R25-04249 | 1 | 110289 | 2025-11-03 18:06 | 2026-02-20 20:44 | 2026-02-21 15:19 | NEW | 2026-02-21 15:21 |
| 142155 | R25-04209 | 1 | 106081 | 2025-11-03 18:06 | 2026-01-26 19:25 | 2026-01-27 05:42 | NEW | 2026-01-27 05:44 |
| 142168 | R25-04216 | 1 | 106648 | 2025-11-03 18:51 | 2026-02-16 14:29 | 2026-02-20 17:02 | NEW | 2026-02-20 17:04 |
| 142214 | R25-04188 | 1 | 103557 | 2025-11-03 20:56 | 2026-02-24 20:37 | 2026-02-26 19:43 | NEW | 2026-02-26 19:45 |
| 142216 | R25-04133 | 1 | 102581 | 2025-11-03 20:58 | 2026-03-18 21:36 | 2026-03-19 13:59 | NEW | 2026-03-19 14:01 |
| 142217 | R25-04166 | 1 | 102172 | 2025-11-03 20:58 | 2026-03-16 13:35 | 2026-03-16 15:37 | NEW | 2026-03-16 15:39 |
| 142252 | R25-04315 | 3 | 106040 | 2025-11-04 13:23 | 2026-03-11 14:53 | 2026-03-12 14:26 | NEW | 2026-03-12 14:28 |
| 142285 | R25-04368 | 1 | 111119 | 2025-11-04 14:46 | 2026-02-26 18:35 | 2026-02-27 15:05 | NEW | 2026-02-27 15:07 |
| 142299 | R25-04333 | 2 | 104791 | 2025-11-04 15:32 | 2026-03-09 15:42 | 2026-03-09 17:01 | NEW | 2026-03-09 17:03 |
| 142353 | R25-04367 | 1 | 111061 | 2025-11-04 18:15 |   |   | NEW | 2025-11-04 18:08 |
| 142371 | R25-04347 | 1 | 107810 | 2025-11-04 19:19 | 2026-03-12 21:38 | 2026-03-16 19:22 | NEW | 2026-03-16 19:24 |
| 142424 | R25-04277 | 1 | 101722 | 2025-11-04 21:57 |   |   | NEW | 2025-11-04 21:34 |
| 142426 | R25-04429 | 1 | 106105 | 2025-11-05 13:03 | 2026-02-25 18:17 | 2026-03-02 17:38 | NEW | 2026-03-02 17:40 |
| 142445 | R25-04386 | 3 | 101855 | 2025-11-05 14:05 | 2026-03-03 22:32 | 2026-03-05 17:05 | NEW | 2026-03-05 17:07 |
| 142458 | R25-04379 | 1 | 101062 | 2025-11-05 14:50 |   |   | NEW | 2025-11-05 14:33 |
| 142468 | R25-04474 | 1 | 109522 | 2025-11-05 15:30 | 2026-04-07 00:59 |   | NEW | 2026-04-07 01:00 |
| 142475 | R25-04401 | 1 | 103188 | 2025-11-05 15:44 | 2026-03-09 05:07 | 2026-03-09 14:48 | NEW | 2026-03-09 14:50 |
| 142493 | R25-04454 | 3 | 108203 | 2025-11-05 17:18 | 2026-01-26 17:48 | 2026-02-03 20:52 | NEW | 2026-02-03 20:54 |
| 142508 | R25-04458 | 1 | 109207 | 2025-11-05 18:05 | 2026-01-30 19:23 | 2026-02-02 22:51 | NEW | 2026-02-02 22:53 |
| 142509 | R25-04446 | 1 | 107596 | 2025-11-05 17:57 |   |   | NEW | 2025-11-05 17:45 |
| 142514 | R25-04416 | 1 | 105968 | 2025-11-05 18:20 | 2026-02-27 22:00 | 2026-03-02 18:48 | NEW | 2026-03-02 18:50 |
| 142527 | R25-04461 | 1 | 110512 | 2025-11-05 19:24 | 2026-01-29 20:50 | 2026-02-02 17:27 | NEW | 2026-02-02 17:29 |
| 142598 | R25-04492 | 1 | 101796 | 2025-11-06 13:57 | 2026-02-20 13:43 | 2026-02-20 20:59 | NEW | 2026-02-20 21:01 |
| 142608 | R25-04539 | 1 | 110050 | 2025-11-06 14:03 | 2026-02-12 18:59 | 2026-02-16 21:56 | NEW | 2026-02-16 21:58 |
| 142611 | R25-04522 | 2 | 103850 | 2025-11-06 14:35 | 2026-02-17 20:05 | 2026-02-19 16:15 | NEW | 2026-02-19 16:17 |
| 142649 | R25-04527 | 3 | 104533 | 2025-11-06 17:02 | 2026-02-13 17:00 | 2026-02-13 22:16 | NEW | 2026-02-13 22:18 |
| 142650 | R25-04574 | 2 | 110944 | 2025-11-06 17:18 | 2025-12-17 17:43 | 2025-12-18 00:26 | NEW | 2025-12-18 00:28 |
| 142669 | R25-04515 | 1 | 105880 | 2025-11-06 18:45 | 2026-02-10 02:38 | 2026-02-10 17:16 | NEW | 2026-02-10 17:18 |
| 142687 | R25-04503 | 3 | 102898 | 2025-11-06 19:31 | 2026-02-26 18:19 | 2026-02-27 16:12 | NEW | 2026-02-27 16:14 |
| 142699 | R25-04520 | 1 | 103601 | 2025-11-06 19:54 | 2026-03-16 12:41 | 2026-03-17 17:45 | NEW | 2026-03-17 17:47 |
| 142840 | R25-04662 | 1 | 106622 | 2025-11-07 17:06 | 2026-02-10 01:23 | 2026-02-10 19:53 | NEW | 2026-02-10 19:55 |
| 142841 | R25-04691 | 1 | 108781 | 2025-11-07 16:55 | 2026-02-12 17:29 | 2026-02-13 14:40 | NEW | 2026-02-13 14:42 |
| 142861 | R25-04707 | 2 | 111341 | 2025-11-07 18:07 |   |   | NEW | 2025-11-07 17:57 |
| 143005 | R25-04813 | 1 | 111755 | 2025-11-10 15:18 | 2026-03-16 16:49 | 2026-03-19 15:24 | NEW | 2026-03-19 15:26 |
| 143035 | R25-04791 | 1 | 108894 | 2025-11-10 17:19 | 2026-02-23 17:33 | 2026-02-26 15:08 | NEW | 2026-02-26 15:10 |
| 143082 | R25-04787 | 1 | 107620 | 2025-11-10 20:34 | 2026-03-04 04:09 | 2026-03-05 19:14 | NEW | 2026-03-05 19:16 |
| 143150 | R25-04847 | 1 | 104680 | 2025-11-11 15:15 |   |   | NEW | 2025-11-11 15:09 |
| 143185 | R25-04855 | 2 | 105449 | 2025-11-11 18:00 | 2026-03-21 00:24 | 2026-03-23 21:15 | NEW | 2026-03-23 21:17 |
| 143210 | R25-04877 | 1 | 107548 | 2025-11-11 20:23 | 2026-02-11 15:06 | 2026-02-16 15:17 | NEW | 2026-02-16 15:19 |
| 143239 | R25-04935 | 3 | 104136 | 2025-11-12 13:37 | 2026-02-10 22:18 | 2026-02-11 17:50 | NEW | 2026-02-11 17:52 |
| 143253 | R25-04930 | 1 | 106955 | 2025-11-12 15:10 | 2026-02-19 21:02 | 2026-02-23 15:56 | NEW | 2026-02-23 15:58 |
| 143262 | R25-04918 | 2 | 101673 | 2025-11-12 15:40 | 2026-03-16 23:53 | 2026-03-17 15:56 | NEW | 2026-03-17 15:58 |
| 143291 | R25-04953 | 3 | 108718 | 2025-11-12 17:55 | 2026-02-16 14:45 | 2026-02-17 17:49 | NEW | 2026-02-17 17:51 |
| 143298 | R25-04957 | 1 | 106329 | 2025-11-12 18:27 | 2026-03-30 00:01 | 2026-04-01 13:32 | NEW | 2026-04-01 13:34 |
| 143306 | R25-04957 | 3 | 107303 | 2025-11-12 18:33 | 2026-01-28 03:37 | 2026-02-02 19:05 | NEW | 2026-02-02 19:07 |
| 143315 | R25-04915 | 1 | 101400 | 2025-11-12 20:15 | 2026-02-06 00:52 | 2026-02-06 17:12 | NEW | 2026-02-06 17:14 |
| 143330 | R25-04942 | 1 | 105345 | 2025-11-12 21:47 |   |   | NEW | 2025-11-12 21:33 |
| 143334 | R25-04982 | 2 | 102487 | 2025-11-13 13:27 | 2026-02-13 19:29 | 2026-02-16 18:00 | NEW | 2026-02-16 18:02 |
| 143366 | R25-05025 | 1 | 108264 | 2025-11-13 16:05 | 2025-12-31 17:13 | 2026-01-01 14:03 | NEW | 2026-01-01 14:05 |
| 143405 | R25-05040 | 3 | 111035 | 2025-11-13 18:57 | 2026-03-15 14:40 | 2026-03-16 20:21 | NEW | 2026-03-16 20:23 |
| 143417 | R25-05007 | 1 | 103738 | 2025-11-13 19:16 | 2026-03-02 13:57 | 2026-03-02 22:08 | NEW | 2026-03-02 22:10 |
| 143429 | R25-04999 | 2 | 109998 | 2025-11-13 20:06 | 2026-02-04 21:40 | 2026-02-05 15:25 | NEW | 2026-02-05 15:27 |

… (6,183 more rows in the original file)

**Sheet: INVOICE\_LINE**

| invoice\_no | inv\_line | invoice\_date | contract\_no | line\_no | charge\_code | bill\_from | bill\_to | amount | posted\_ts |
|---|---|---|---|---|---|---|---|---|---|
| IN-322406 | 1 | 2026-01-01 | R25-04492 | 1 | RENT | 2025-12-04 | 2025-12-31 | 2215 | 2026-01-02 00:29 |
| IN-322406 | 2 | 2026-01-01 | R25-04492 | 1 | DW | 2025-12-04 | 2025-12-31 | 310.1 | 2026-01-02 00:29 |
| IN-322406 | 3 | 2026-01-01 | R25-04492 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:29 |
| IN-322408 | 1 | 2026-01-01 | R25-04503 | 3 | RENT | 2025-12-04 | 2025-12-31 | 1875 | 2026-01-02 00:16 |
| IN-322408 | 2 | 2026-01-01 | R25-04503 | 3 | ENV | 2025-12-04 | 2025-12-31 | 37.5 | 2026-01-02 00:16 |
| IN-322410 | 1 | 2026-01-01 | R25-04515 | 1 | RENT | 2025-12-04 | 2025-12-31 | 1730 | 2026-01-02 00:32 |
| IN-322410 | 2 | 2026-01-01 | R25-04515 | 1 | DW | 2025-12-04 | 2025-12-31 | 242.2 | 2026-01-02 00:32 |
| IN-322410 | 3 | 2026-01-01 | R25-04515 | 1 | ENV | 2025-12-04 | 2025-12-31 | 34.6 | 2026-01-02 00:32 |
| IN-322411 | 1 | 2026-01-01 | R25-04520 | 1 | RENT | 2025-12-04 | 2025-12-31 | 905 | 2026-01-02 00:14 |
| IN-322411 | 2 | 2026-01-01 | R25-04520 | 1 | DW | 2025-12-04 | 2025-12-31 | 126.7 | 2026-01-02 00:14 |
| IN-322412 | 1 | 2026-01-01 | R25-04522 | 2 | RENT | 2025-12-04 | 2025-12-31 | 6045 | 2026-01-02 00:08 |
| IN-322412 | 2 | 2026-01-01 | R25-04522 | 2 | DW | 2025-12-04 | 2025-12-31 | 846.3 | 2026-01-02 00:08 |
| IN-322412 | 3 | 2026-01-01 | R25-04522 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:08 |
| IN-322413 | 1 | 2026-01-01 | R25-04527 | 3 | RENT | 2025-12-04 | 2025-12-31 | 3150 | 2026-01-02 00:36 |
| IN-322413 | 2 | 2026-01-01 | R25-04527 | 3 | DW | 2025-12-04 | 2025-12-31 | 441 | 2026-01-02 00:36 |
| IN-322413 | 3 | 2026-01-01 | R25-04527 | 3 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:36 |
| IN-322413 | 4 | 2026-01-01 | R25-04527 | 3 | FUEL | 2025-12-31 | 2025-12-31 | 57.28 | 2026-01-02 00:36 |
| IN-322414 | 1 | 2026-01-01 | R25-04539 | 1 | RENT | 2025-12-04 | 2025-12-31 | 5715 | 2026-01-02 00:10 |
| IN-322414 | 2 | 2026-01-01 | R25-04539 | 1 | DW | 2025-12-04 | 2025-12-31 | 800.1 | 2026-01-02 00:10 |
| IN-322418 | 1 | 2026-01-01 | R25-04574 | 2 | RENT | 2025-12-04 | 2025-12-31 | 2735 | 2026-01-02 00:42 |
| IN-322418 | 2 | 2026-01-01 | R25-04574 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:42 |
| IN-322432 | 1 | 2026-01-01 | R25-06154 | 1 | RENT | 2025-12-04 | 2025-12-31 | 4505 | 2026-01-02 00:29 |
| IN-322432 | 2 | 2026-01-01 | R25-06154 | 1 | DW | 2025-12-04 | 2025-12-31 | 630.7 | 2026-01-02 00:29 |
| IN-322432 | 3 | 2026-01-01 | R25-06154 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:29 |
| IN-322432 | 4 | 2026-01-01 | R25-06154 | 1 | DEL | 2025-12-04 | 2025-12-04 | 180 | 2026-01-02 00:29 |
| IN-322434 | 1 | 2026-01-01 | R25-06161 | 4 | RENT | 2025-12-04 | 2025-12-31 | 1870 | 2026-01-02 00:13 |
| IN-322434 | 2 | 2026-01-01 | R25-06161 | 4 | DW | 2025-12-04 | 2025-12-31 | 261.8 | 2026-01-02 00:13 |
| IN-322434 | 3 | 2026-01-01 | R25-06161 | 4 | ENV | 2025-12-04 | 2025-12-31 | 37.4 | 2026-01-02 00:13 |
| IN-322435 | 1 | 2026-01-01 | R25-06164 | 1 | RENT | 2025-12-04 | 2025-12-31 | 3385 | 2026-01-02 00:23 |
| IN-322435 | 2 | 2026-01-01 | R25-06164 | 1 | DW | 2025-12-04 | 2025-12-31 | 473.9 | 2026-01-02 00:23 |
| IN-322435 | 3 | 2026-01-01 | R25-06164 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:23 |
| IN-322435 | 4 | 2026-01-01 | R25-06164 | 1 | DEL | 2025-12-04 | 2025-12-04 | 180 | 2026-01-02 00:23 |
| IN-322436 | 1 | 2026-01-01 | R25-06171 | 1 | RENT | 2025-12-04 | 2025-12-31 | 5030 | 2026-01-02 00:04 |
| IN-322436 | 2 | 2026-01-01 | R25-06171 | 1 | DW | 2025-12-04 | 2025-12-31 | 704.2 | 2026-01-02 00:04 |
| IN-322436 | 3 | 2026-01-01 | R25-06171 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:04 |
| IN-322438 | 1 | 2026-01-01 | R25-06185 | 1 | RENT | 2025-12-04 | 2025-12-31 | 3180 | 2026-01-02 00:02 |
| IN-322438 | 2 | 2026-01-01 | R25-06185 | 1 | DW | 2025-12-04 | 2025-12-31 | 445.2 | 2026-01-02 00:02 |
| IN-322438 | 3 | 2026-01-01 | R25-06185 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:02 |
| IN-322438 | 4 | 2026-01-01 | R25-06185 | 1 | DEL | 2025-12-04 | 2025-12-04 | 145 | 2026-01-02 00:02 |
| IN-322439 | 1 | 2026-01-01 | R25-06186 | 1 | RENT | 2025-12-04 | 2025-12-31 | 740 | 2026-01-02 00:30 |
| IN-322439 | 2 | 2026-01-01 | R25-06186 | 1 | DW | 2025-12-04 | 2025-12-31 | 103.6 | 2026-01-02 00:30 |
| IN-322439 | 3 | 2026-01-01 | R25-06186 | 1 | ENV | 2025-12-04 | 2025-12-31 | 14.8 | 2026-01-02 00:30 |
| IN-322440 | 1 | 2026-01-01 | R25-06188 | 2 | RENT | 2025-12-04 | 2025-12-31 | 2155 | 2026-01-02 00:05 |
| IN-322440 | 2 | 2026-01-01 | R25-06188 | 2 | DW | 2025-12-04 | 2025-12-31 | 301.7 | 2026-01-02 00:05 |
| IN-322440 | 3 | 2026-01-01 | R25-06188 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:05 |
| IN-322441 | 1 | 2026-01-01 | R25-06193 | 1 | RENT | 2025-12-04 | 2025-12-31 | 595 | 2026-01-02 00:24 |
| IN-322441 | 2 | 2026-01-01 | R25-06193 | 1 | ENV | 2025-12-04 | 2025-12-31 | 11.9 | 2026-01-02 00:24 |
| IN-322444 | 1 | 2026-01-01 | R25-06200 | 2 | RENT | 2025-12-04 | 2025-12-31 | 4055 | 2026-01-02 00:11 |
| IN-322444 | 2 | 2026-01-01 | R25-06200 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:11 |
| IN-322527 | 1 | 2026-01-02 | R25-04662 | 1 | RENT | 2025-12-05 | 2026-01-01 | 6670 | 2026-01-03 00:01 |
| IN-322527 | 2 | 2026-01-02 | R25-04662 | 1 | ENV | 2025-12-05 | 2026-01-01 | 38 | 2026-01-03 00:01 |
| IN-322528 | 1 | 2026-01-02 | R25-04691 | 1 | RENT | 2025-12-05 | 2026-01-01 | 2495 | 2026-01-03 00:28 |
| IN-322528 | 2 | 2026-01-02 | R25-04691 | 1 | DW | 2025-12-05 | 2026-01-01 | 349.3 | 2026-01-03 00:28 |
| IN-322528 | 3 | 2026-01-02 | R25-04691 | 1 | ENV | 2025-12-05 | 2026-01-01 | 38 | 2026-01-03 00:28 |
| IN-322530 | 1 | 2026-01-02 | R25-04707 | 2 | RENT | 2025-12-05 | 2026-01-01 | 490 | 2026-01-03 00:49 |
| IN-322530 | 2 | 2026-01-02 | R25-04707 | 2 | DW | 2025-12-05 | 2026-01-01 | 68.6 | 2026-01-03 00:49 |
| IN-322530 | 3 | 2026-01-02 | R25-04707 | 2 | ENV | 2025-12-05 | 2026-01-01 | 9.8 | 2026-01-03 00:49 |
| IN-322539 | 1 | 2026-01-02 | R25-06209 | 1 | RENT | 2025-12-05 | 2026-01-01 | 1725 | 2026-01-03 00:45 |
| IN-322539 | 2 | 2026-01-02 | R25-06209 | 1 | DEL | 2025-12-05 | 2025-12-05 | 95 | 2026-01-03 00:45 |

… (18,643 more rows in the original file)

## RentLedger\_extract\_2026-04-17.xlsx

[Open the file](inputs/RentLedger_extract_2026-04-17.xlsx) · Excel workbook, 1.8 MB

**Sheet: README**

| RentLedger extract |   |
|---|---|
| Taken | Fri 17 Apr 2026, 8:00 pm Central |
| Source | RentLedger live database, read-only account, run after hours (schema RL) |
| Requested by | D. Kennedy, BI |
| Run by | T. Padilla, IT |
| Scope | ASSET: everything in fleet at any point since 1 Jan 2026 |
|   | TRANSFER: shipped since 1 Jan 2026 |
|   | CONTRACT\_LINE and ASSIGNMENT: every line with equipment still out on or after 1 Feb 2026 |
|   | INVOICE\_LINE: lines on those contracts posted since 1 Jan 2026 |
| Table | Rows |
| ASSET | 2587 |
| TRANSFER | 250 |
| CONTRACT\_LINE | 6619 |
| ASSIGNMENT | 6939 |
| INVOICE\_LINE | 21377 |
| All \_ts columns are exported as stored. Blank = null. |   |

**Sheet: ASSET**

| asset\_no | cat\_class | class\_desc | make\_model | serial\_no | ownership | oec | in\_service\_date | current\_branch | status | disposal\_date | modified\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100405 | CT09 | Compact track loader | Cat 259D3 | TXV374661 | OWN | 80950 | 2024-08-04 | DUL | RNT |   | 2026-04-17 15:13 |
| 100411 | PC20 | Plate compactor | Bomag BP20 | UPS663985 | OWN | 3165 | 2023-08-12 | DUL | RNT |   | 2026-03-31 16:35 |
| 100412 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | PHW561280 | OWN | 26255 | 2020-09-07 | DUL | SLD | 2026-04-08 | 2026-04-08 21:12 |
| 100418 | LT04 | Light tower LED | Generac MLT6 | CEG260059 | LSE | 11635 | 2024-08-02 | DUL | AVL |   | 2026-04-14 13:33 |
| 100425 | BM60 | Telescopic boom 60 ft | Genie S-65 | GYH367074 | OWN | 133225 | 2018-07-01 | DUL | RNT |   | 2026-04-17 13:20 |
| 100426 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | MYN756004 | OWN | 29650 | 2024-01-20 | DUL | AVL |   | 2026-04-14 17:20 |
| 100430 | TB08 | Trench box 8x20 | Speed Shore | JYG864218 | LSE | 11510 | 2021-09-12 | DUL | RNT |   | 2026-03-06 17:01 |
| 100435 | TB08 | Trench box 8x20 | Efficiency XLAP | NDU813128 | OWN | 12315 | 2024-08-11 | DUL | RNT |   | 2026-01-16 12:44 |
| 100439 | TH10 | Telehandler 10k | JLG 1055 | GGH625433 | OWN | 145670 | 2025-05-21 | DUL | RNT |   | 2026-04-03 17:11 |
| 100444 | TB08 | Trench box 8x20 | Speed Shore | KWW780544 | OWN | 15340 | 2020-02-07 | DUL | AVL |   | 2026-04-02 14:14 |
| 100449 | GH35 | Ground heater | Ground Heaters E3000 | XJN794877 | OWN | 51000 | 2023-05-01 | DUL | RNT |   | 2026-03-20 15:30 |
| 100455 | FL05 | Forklift 5k pneumatic | Toyota 8FGU25 | LDM494900 | OWN | 35620 | 2023-06-10 | DUL | RNT |   | 2026-04-16 16:08 |
| 100463 | GN10 | Generator 100 kW | Cat XQ125 | SGW765166 | OWN | 67510 | 2024-01-07 | DUL | RNT |   | 2026-01-20 17:41 |
| 100471 | LT04 | Light tower LED | Generac MLT6 | FVB478946 | OWN | 12265 | 2020-10-11 | DUL | AVL |   | 2026-04-11 13:03 |
| 100476 | MX35 | Mini excavator 3.5 t | Kubota KX040-4 | CGK529497 | OWN | 55150 | 2023-07-15 | DUL | RNT |   | 2026-04-14 14:03 |
| 100479 | SS07 | Skid steer 70 hp | Case SR240B | YHG450415 | OWN | 56570 | 2022-07-10 | SUP | AVL |   | 2026-04-17 13:26 |
| 100481 | AC18 | Air compressor 185 cfm | Sullair 185 | YXH625093 | OWN | 23435 | 2020-08-25 | DUL | RNT |   | 2026-04-16 15:45 |
| 100483 | TH10 | Telehandler 10k | JLG 1055 | EFD915548 | OWN | 142620 | 2022-04-14 | DUL | AVL |   | 2026-04-09 19:02 |
| 100485 | GN25 | Generator 25 kW | Multiquip DCA25 | BXL619568 | OWN | 23325 | 2018-07-11 | DUL | AVL |   | 2026-04-15 13:24 |
| 100487 | DZ10 | Dozer 100 hp | Cat D3 | XXM964707 | LSE | 184885 | 2020-09-26 | DUL | RNT |   | 2026-04-17 16:21 |
| 100490 | LT04 | Light tower LED | Allmand Night-Lite | YVL405602 | OWN | 12165 | 2020-10-25 | DUL | RNT |   | 2026-03-09 19:40 |
| 100493 | GN10 | Generator 100 kW | Multiquip DCA125 | PWF541169 | OWN | 68330 | 2020-05-25 | DUL | SLD | 2026-03-05 | 2026-03-05 22:12 |
| 100500 | PC20 | Plate compactor | Wacker WP1550 | BTZ194748 | OWN | 3580 | 2022-09-21 | DUL | AVL |   | 2026-04-17 20:40 |
| 100506 | BM45 | Articulating boom 45 ft | JLG 450AJ | NTZ881320 | OWN | 72065 | 2024-06-02 | DUL | RNT |   | 2026-03-18 12:24 |
| 100511 | BM45 | Articulating boom 45 ft | Genie Z-45/25 | MGS528279 | OWN | 84555 | 2024-08-11 | DUL | RNT |   | 2026-04-15 18:04 |
| 100514 | RL48 | Smooth drum roller 48 in | Hamm HD 12 | EXG859632 | OWN | 45570 | 2023-09-13 | DUL | RNT |   | 2026-03-30 16:08 |
| 100516 | TH08 | Telehandler 8k | JLG 8042 | JMG551762 | OWN | 123195 | 2025-02-14 | DUL | AVL |   | 2026-04-02 21:08 |
| 100523 | SL19 | Scissor lift 19 ft electric | Skyjack SJ3219 | SNX940598 | OWN | 16680 | 2024-01-07 | DUL | RNT |   | 2026-04-06 18:11 |
| 100526 | FL05 | Forklift 5k pneumatic | Hyster H50 | VXZ982147 | OWN | 35955 | 2024-10-22 | DUL | AVL |   | 2026-04-16 15:18 |
| 100527 | GH35 | Ground heater | Wacker E3000 | XUX978524 | OWN | 52135 | 2024-10-24 | DUL | RNT |   | 2026-02-24 14:23 |
| 100534 | TH08 | Telehandler 8k | SkyTrak 8042 | SUX120880 | OWN | 117110 | 2023-02-13 | DUL | AVL |   | 2026-04-08 20:01 |
| 100540 | LT04 | Light tower LED | Allmand Night-Lite | FHE930711 | OWN | 12540 | 2023-01-12 | DUL | AVL |   | 2026-04-10 19:15 |
| 100544 | FL05 | Forklift 5k pneumatic | Toyota 8FGU25 | LVF755039 | OWN | 33640 | 2018-08-03 | DUL | RNT |   | 2026-04-08 15:04 |
| 100552 | SL26 | Scissor lift 26 ft electric | Genie GS-2646 | HJM243500 | OWN | 25440 | 2024-02-06 | DUL | RNT |   | 2026-04-16 18:02 |
| 100560 | LT04 | Light tower LED | Allmand Night-Lite | UFK375270 | OWN | 11710 | 2023-10-11 | DUL | RNT |   | 2026-04-09 12:18 |
| 100563 | RL48 | Smooth drum roller 48 in | Bomag BW120 | GSD320374 | OWN | 42505 | 2023-03-13 | DUL | RNT |   | 2026-01-22 15:46 |
| 100570 | SS07 | Skid steer 70 hp | Case SR240B | FUW625614 | OWN | 54090 | 2022-05-09 | DUL | AVL |   | 2026-04-06 21:43 |
| 100575 | TH08 | Telehandler 8k | SkyTrak 8042 | LAW428290 | OWN | 111415 | 2018-08-23 | DUL | AVL |   | 2026-04-15 19:17 |
| 100583 | SL26 | Scissor lift 26 ft electric | JLG 2646ES | MYB963897 | OWN | 24880 | 2022-06-20 | DUL | RNT |   | 2026-03-24 16:35 |
| 100586 | CT09 | Compact track loader | Bobcat T76 | TDN687976 | OWN | 73065 | 2024-05-17 | DUL | RNT |   | 2026-03-12 15:47 |
| 100594 | BM45 | Articulating boom 45 ft | JLG 450AJ | TGT368629 | OWN | 73895 | 2023-05-26 | DUL | RNT |   | 2026-04-15 18:12 |
| 100601 | CT09 | Compact track loader | Kubota SVL75-3 | ZXY614240 | OWN | 74555 | 2021-05-06 | DUL | AVL |   | 2026-04-14 15:07 |
| 100605 | MX80 | Excavator 8 t | Kubota KX080-5 | YSJ920280 | LSE | 113360 | 2025-05-13 | DUL | AVL |   | 2026-04-13 21:52 |
| 100608 | SL19 | Scissor lift 19 ft electric | Genie GS-1930 | ZBR792533 | OWN | 19140 | 2025-04-09 | DUL | AVL |   | 2026-04-03 17:04 |
| 100614 | DZ10 | Dozer 100 hp | Cat D3 | FLM711424 | LSE | 182700 | 2023-02-18 | DUL | RNT |   | 2026-01-26 18:14 |
| 100620 | WP06 | Water pump 6 in diesel | Thompson 6JSCE | GDF365411 | OWN | 38410 | 2025-05-20 | DUL | RNT |   | 2026-03-13 17:21 |
| 100622 | RL48 | Smooth drum roller 48 in | Hamm HD 12 | HTN151754 | OWN | 43170 | 2020-06-13 | DUL | SLD | 2026-03-09 | 2026-03-09 21:12 |
| 100623 | AC18 | Air compressor 185 cfm | Doosan P185 | YZW851910 | OWN | 24515 | 2021-03-10 | SUP | SLD | 2026-02-02 | 2026-02-02 22:12 |
| 100628 | TH10 | Telehandler 10k | JLG 1055 | CJV323764 | OWN | 162740 | 2020-09-16 | DUL | RNT |   | 2026-02-10 17:14 |
| 100636 | AC18 | Air compressor 185 cfm | Doosan P185 | YLY186369 | LSE | 23820 | 2024-05-06 | DUL | RNT |   | 2026-03-10 20:30 |
| 100641 | MX35 | Mini excavator 3.5 t | Bobcat E35 | RBW533220 | OWN | 58030 | 2018-10-23 | DUL | SLD | 2026-03-02 | 2026-03-02 22:12 |
| 100645 | CT09 | Compact track loader | Kubota SVL75-3 | EFJ394321 | OWN | 81530 | 2017-03-09 | DUL | SLD | 2026-03-09 | 2026-03-09 21:12 |
| 100653 | SS07 | Skid steer 70 hp | Bobcat S66 | END589626 | LSE | 57605 | 2023-08-15 | DUL | RNT |   | 2026-04-16 14:53 |
| 100655 | MX35 | Mini excavator 3.5 t | Bobcat E35 | HSW562964 | OWN | 54200 | 2025-04-10 | DUL | RNT |   | 2026-04-13 19:04 |
| 100656 | TH08 | Telehandler 8k | JLG 8042 | PCM953924 | OWN | 110810 | 2025-10-21 | DUL | AVL |   | 2026-04-13 14:38 |
| 100663 | SL26 | Scissor lift 26 ft electric | Genie GS-2646 | BSM965980 | OWN | 26055 | 2022-01-12 | DUL | RNT |   | 2026-03-17 13:11 |
| 100667 | SL19 | Scissor lift 19 ft electric | Genie GS-1930 | YVR522421 | OWN | 16435 | 2016-02-19 | DUL | RNT |   | 2026-04-17 15:37 |
| 100672 | TH10 | Telehandler 10k | JLG 1055 | BMD307950 | OWN | 155670 | 2025-05-03 | DUL | RNT |   | 2026-04-03 15:56 |
| 100673 | SS07 | Skid steer 70 hp | Case SR240B | ZRG286846 | OWN | 50730 | 2017-05-25 | DUL | RNT |   | 2026-04-17 15:44 |

… (2,528 more rows in the original file)

**Sheet: TRANSFER**

| transfer\_no | asset\_no | from\_branch | to\_branch | ship\_ts | receive\_ts |
|---|---|---|---|---|---|
| T26080 | 111314 | BRD | CLQ | 2026-01-01 15:24 | 2026-01-02 19:33 |
| T26081 | 109535 | ASH | SUP | 2026-01-05 19:23 | 2026-01-06 19:24 |
| T26082 | 109934 | ASH | SUP | 2026-01-05 21:01 | 2026-01-07 15:16 |
| T26083 | 109349 | ASH | DUL | 2026-01-06 17:01 | 2026-01-07 17:22 |
| T26084 | 109367 | ASH | SUP | 2026-01-06 21:25 | 2026-01-08 17:44 |
| T26085 | 101545 | DUL | SUP | 2026-01-07 15:11 | 2026-01-09 13:07 |
| T26086 | 106764 | HIB | DUL | 2026-01-07 21:12 | 2026-01-09 19:19 |
| T26087 | 110801 | BRD | CLQ | 2026-01-08 20:49 | 2026-01-09 15:14 |
| T26088 | 106487 | HIB | BRD | 2026-01-09 17:31 | 2026-01-12 21:55 |
| T26089 | 108229 | GRR | BRD | 2026-01-12 15:31 | 2026-01-13 14:51 |
| T26090 | 109584 | ASH | SUP | 2026-01-12 15:51 | 2026-01-14 19:59 |
| T26091 | 108867 | GRR | BRD | 2026-01-12 16:27 | 2026-01-13 16:29 |
| T26092 | 109457 | ASH | SUP | 2026-01-12 18:53 | 2026-01-15 15:04 |
| T26093 | 106671 | HIB | BRD | 2026-01-12 20:23 | 2026-01-15 16:39 |
| T26094 | 105656 | CLQ | DUL | 2026-01-13 14:26 | 2026-01-16 14:22 |
| T26095 | 108765 | GRR | BRD | 2026-01-13 15:37 | 2026-01-14 20:58 |
| T26096 | 108063 | GRR | HIB | 2026-01-13 15:39 | 2026-01-16 17:38 |
| T26097 | 109569 | ASH | SUP | 2026-01-13 20:20 | 2026-01-16 19:17 |
| T26098 | 108845 | GRR | BRD | 2026-01-14 15:26 | 2026-01-19 20:49 |
| T26099 | 106526 | HIB | DUL | 2026-01-14 17:08 | 2026-01-15 18:37 |
| T26100 | 108977 | GRR | BRD | 2026-01-15 14:40 | 2026-01-16 15:16 |
| T26101 | 107510 | HIB | DUL | 2026-01-15 21:40 | 2026-01-16 20:09 |
| T26102 | 108278 | GRR | BRD | 2026-01-16 15:19 | 2026-01-19 21:13 |
| T26103 | 104497 | SUP | DUL | 2026-01-16 19:05 | 2026-01-19 16:13 |
| T26104 | 109561 | ASH | SUP | 2026-01-19 17:50 | 2026-01-20 13:52 |
| T26105 | 108099 | GRR | BRD | 2026-01-19 18:20 | 2026-01-20 15:30 |
| T26106 | 105134 | CLQ | DUL | 2026-01-19 20:46 | 2026-01-20 18:26 |
| T26107 | 109726 | ASH | SUP | 2026-01-20 16:01 | 2026-01-21 14:09 |
| T26108 | 109157 | GRR | BRD | 2026-01-21 18:34 | 2026-01-22 16:55 |
| T26109 | 107772 | HIB | DUL | 2026-01-21 18:40 | 2026-01-22 18:33 |
| T26110 | 104966 | CLQ | DUL | 2026-01-22 14:08 | 2026-01-23 16:47 |
| T26111 | 108063 | HIB | DUL | 2026-01-22 18:02 | 2026-01-26 13:18 |
| T26112 | 109450 | ASH | SUP | 2026-01-22 18:12 | 2026-01-26 16:01 |
| T26113 | 106777 | HIB | DUL | 2026-01-22 21:13 | 2026-01-26 13:24 |
| T26114 | 111429 | BRD | CLQ | 2026-01-22 21:17 | 2026-01-23 20:52 |
| T26115 | 106064 | HIB | DUL | 2026-01-22 21:18 | 2026-01-26 13:52 |
| T26116 | 109331 | ASH | SUP | 2026-01-26 16:54 | 2026-01-27 15:48 |
| T26117 | 110060 | ASH | SUP | 2026-01-28 15:26 | 2026-02-02 18:27 |
| T26118 | 104926 | SUP | DUL | 2026-01-28 15:46 | 2026-01-30 20:38 |
| T26119 | 108809 | HIB | DUL | 2026-01-28 17:22 | 2026-01-29 17:44 |
| T26120 | 109949 | ASH | SUP | 2026-01-28 21:24 | 2026-01-30 18:14 |
| T26121 | 100768 | DUL | SUP | 2026-01-29 18:02 | 2026-02-02 13:08 |
| T26122 | 108407 | GRR | BRD | 2026-01-29 18:43 | 2026-01-30 14:28 |
| T26123 | 111016 | BRD | CLQ | 2026-01-29 21:06 | 2026-01-30 16:45 |
| T26124 | 109340 | ASH | DUL | 2026-01-30 14:53 | 2026-02-02 18:33 |
| T26125 | 109773 | ASH | SUP | 2026-01-30 21:43 | 2026-02-02 18:10 |
| T26126 | 107040 | HIB | DUL | 2026-02-02 14:07 | 2026-02-03 18:33 |
| T26127 | 109277 | ASH | SUP | 2026-02-03 21:01 | 2026-02-04 16:33 |
| T26128 | 106492 | HIB | DUL | 2026-02-04 15:36 | 2026-02-09 14:01 |
| T26129 | 106285 | HIB | DUL | 2026-02-04 20:46 | 2026-02-05 14:44 |
| T26130 | 106311 | HIB | DUL | 2026-02-04 21:21 | 2026-02-09 15:21 |
| T26131 | 106853 | HIB | BRD | 2026-02-06 19:11 | 2026-02-09 20:49 |
| T26132 | 108047 | GRR | HIB | 2026-02-06 19:25 | 2026-02-09 20:43 |
| T26133 | 106866 | HIB | DUL | 2026-02-09 16:36 | 2026-02-10 14:44 |
| T26134 | 109324 | ASH | SUP | 2026-02-10 20:05 | 2026-02-13 14:36 |
| T26135 | 109492 | ASH | DUL | 2026-02-10 20:06 | 2026-02-13 19:24 |
| T26136 | 109505 | ASH | SUP | 2026-02-10 20:53 | 2026-02-13 17:35 |
| T26137 | 111830 | ASH | SUP | 2026-02-12 14:16 | 2026-02-13 16:07 |
| T26138 | 108046 | GRR | BRD | 2026-02-12 15:34 | 2026-02-13 21:47 |

… (191 more rows in the original file)

**Sheet: CONTRACT\_LINE**

| contract\_no | line\_no | contract\_branch | customer\_no | po\_ref | jobsite | taken\_by | cat\_class | rate\_type | rate\_amt | line\_status | created\_ts | modified\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R25-04122 | 1 | HIB | 27306 |   | Virginia | P | BM45 | M | 2410 | CLSD | 2025-11-01 13:34 | 2026-02-16 18:48 |
| R25-04122 | 2 | HIB | 27306 |   | Virginia | P | AC18 | M | 745 | CLSD | 2025-11-01 13:21 | 2026-04-09 15:25 |
| R25-04133 | 1 | CLQ | 20268 |   | Moose Lake | C2 | PC20 | M | 130 | CLSD | 2025-11-03 20:50 | 2026-03-19 14:01 |
| R25-04140 | 3 | CLQ | 24130 | PO 69480 | Carlton | C3 | BM45 | M | 2580 | CLSD | 2025-11-03 16:06 | 2026-02-05 15:07 |
| R25-04148 | 3 | CLQ | 20567 | Job 48556 | Moose Lake | C2 | WP06 | M | 1450 | OPEN | 2025-11-03 13:31 | 2025-11-03 13:31 |
| R25-04166 | 1 | DUL | 28398 | Job 35500 | Esko | C2 | CT09 | M | 3435 | CLSD | 2025-11-03 20:51 | 2026-03-16 15:39 |
| R25-04181 | 2 | SUP | 28316 |   | Poplar | P | GN10 | M | 2205 | OPEN | 2025-11-03 15:51 | 2025-11-03 15:51 |
| R25-04188 | 1 | SUP | 20192 | PO 27796 | Superior | C2 | MX35 | M | 1815 | CLSD | 2025-11-03 20:47 | 2026-02-26 19:45 |
| R25-04198 | 3 | SUP | 24148 | PO 73881 | Superior | P | SL19 | M | 740 | CLSD | 2025-11-03 14:41 | 2026-03-10 19:12 |
| R25-04209 | 1 | HIB | 22371 | Job 43934 | Hibbing | C1 | SS07 | M | 1840 | OPEN | 2025-11-03 18:01 | 2025-11-03 18:01 |
| R25-04216 | 1 | HIB | 21641 |   | Mountain Iron | C2 | SL19 | M | 635 | CLSD | 2025-11-03 18:42 | 2026-02-20 17:04 |
| R25-04226 | 1 | HIB | 22745 |   | Mountain Iron | C3 | DZ10 | M | 5195 | CLSD | 2025-11-03 16:41 | 2026-02-02 17:28 |
| R25-04249 | 1 | BRD | 21010 |   | Crosby | C3 | SL19 | M | 695 | OPEN | 2025-11-03 17:54 | 2025-11-03 17:54 |
| R25-04277 | 1 | DUL | 20063 | 46427 | Two Harbors | C3 | PC20 | M | 115 | CLSD | 2025-11-04 21:34 | 2026-04-17 14:20 |
| R25-04315 | 3 | CLQ | 25444 | Job 32304 | Carlton | P | AC18 | M | 795 | CLSD | 2025-11-04 13:15 | 2026-03-12 14:28 |
| R25-04333 | 2 | SUP | 26208 | Job 7857 | Superior | P | MX80 | M | 3650 | CLSD | 2025-11-04 15:14 | 2026-03-09 17:03 |
| R25-04347 | 1 | HIB | 20561 | PO 62054 | Hibbing | C2 | AC18 | M | 855 | CLSD | 2025-11-04 19:13 | 2026-03-16 19:24 |
| R25-04367 | 1 | BRD | 26706 | Job 36464 | Crosby | C3 | TH10 | M | 5430 | OPEN | 2025-11-04 18:08 | 2025-11-04 18:08 |
| R25-04368 | 1 | BRD | 23688 | PO 28072 | Aitkin | C3 | EX20 | M | 5565 | CLSD | 2025-11-04 14:41 | 2026-02-27 15:07 |
| R25-04379 | 1 | DUL | 26148 |   | Hermantown | C2 | BM45 | M | 2795 | OPEN | 2025-11-05 14:33 | 2025-11-05 14:33 |
| R25-04386 | 3 | DUL | 23587 | 95148 | Esko | C3 | SL19 | M | 585 | CLSD | 2025-11-05 13:55 | 2026-03-05 17:07 |
| R25-04401 | 1 | DUL | 24823 | PO 4518 | Duluth | C1 | CT09 | M | 3180 | CLSD | 2025-11-05 15:30 | 2026-03-09 14:50 |
| R25-04416 | 1 | CLQ | 28521 | 8307 | Moose Lake | C3 | SL19 | M | 740 | CLSD | 2025-11-05 17:56 | 2026-03-02 18:50 |
| R25-04429 | 1 | HIB | 27872 |   | Hibbing | C1 | BM60 | M | 3200 | CLSD | 2025-11-05 12:46 | 2026-03-02 17:40 |
| R25-04446 | 1 | HIB | 21393 | 76632 | Mountain Iron | C3 | SL19 | M | 760 | OPEN | 2025-11-05 17:45 | 2025-11-05 17:45 |
| R25-04454 | 3 | GRR | 22221 |   | Coleraine | C2 | BM45 | M | 2455 | CLSD | 2025-11-05 17:10 | 2026-02-03 20:54 |
| R25-04458 | 1 | GRR | 20211 | Job 84569 | Coleraine | C2 | TH10 | M | 4700 | CLSD | 2025-11-05 17:45 | 2026-02-02 22:53 |
| R25-04461 | 1 | BRD | 29172 | Job 52387 | Brainerd | C3 | MX35 | M | 1770 | CLSD | 2025-11-05 19:04 | 2026-02-02 17:29 |
| R25-04474 | 1 | ASH | 26405 |   | Mellen | C1 | BM45 | M | 2985 | CLSD | 2025-11-05 15:10 | 2026-04-09 20:39 |
| R25-04492 | 1 | DUL | 22005 | 80754 | Hermantown | C3 | MX35 | M | 2215 | CLSD | 2025-11-06 13:43 | 2026-02-20 21:01 |
| R25-04503 | 3 | DUL | 24952 | 4724 | Esko | P | SS07 | M | 1875 | CLSD | 2025-11-06 19:20 | 2026-02-27 16:14 |
| R25-04515 | 1 | CLQ | 22933 |   | Moose Lake | C3 | GH35 | M | 1730 | CLSD | 2025-11-06 18:33 | 2026-02-10 17:18 |
| R25-04520 | 1 | SUP | 24058 |   | Solon Springs | C2 | GN25 | M | 905 | CLSD | 2025-11-06 19:39 | 2026-03-17 17:47 |
| R25-04522 | 2 | SUP | 26838 | PO 23362 | Solon Springs | C1 | WL25 | M | 6045 | CLSD | 2025-11-06 14:17 | 2026-02-19 16:17 |
| R25-04527 | 3 | SUP | 21412 |   | Superior | C2 | CT09 | M | 3150 | CLSD | 2025-11-06 16:55 | 2026-02-13 22:18 |
| R25-04539 | 1 | ASH | 26754 | PO 78497 | Mellen | C3 | WL25 | M | 5715 | CLSD | 2025-11-06 13:59 | 2026-02-16 21:58 |
| R25-04574 | 2 | BRD | 24552 | Job 98864 | Nisswa | P | CT09 | M | 2735 | CLSD | 2025-11-06 16:59 | 2026-02-02 22:03 |
| R25-04662 | 1 | HIB | 26448 | Job 30521 | Chisholm | P | WL25 | M | 6670 | CLSD | 2025-11-07 16:48 | 2026-02-10 19:55 |
| R25-04691 | 1 | GRR | 29364 |   | Cohasset | C1 | CT09 | M | 2495 | CLSD | 2025-11-07 16:48 | 2026-02-13 14:42 |
| R25-04707 | 2 | BRD | 21641 |   | Baxter | C2 | LT04 | M | 490 | OPEN | 2025-11-07 17:57 | 2025-11-07 17:57 |
| R25-04787 | 1 | GRR | 25699 |   | Cohasset | P | GN10 | M | 1820 | CLSD | 2025-11-10 20:11 | 2026-03-05 19:16 |
| R25-04791 | 1 | GRR | 22625 | 19430 | Cohasset | C2 | GH35 | M | 1890 | CLSD | 2025-11-10 16:56 | 2026-02-26 15:10 |
| R25-04813 | 1 | ASH | 25306 | PO 12510 | Bayfield | C1 | DZ10 | M | 5085 | CLSD | 2025-11-10 15:03 | 2026-03-19 15:26 |
| R25-04847 | 1 | SUP | 28398 | PO 66387 | Superior | P | CT09 | M | 3050 | CLSD | 2025-11-11 15:09 | 2026-04-14 19:21 |
| R25-04855 | 2 | CLQ | 25874 | PO 33348 | Scanlon | C3 | BM60 | M | 3775 | CLSD | 2025-11-11 17:54 | 2026-03-23 21:17 |
| R25-04877 | 1 | HIB | 22460 | PO 12548 | Mountain Iron | P | CT09 | M | 2725 | CLSD | 2025-11-11 20:12 | 2026-02-16 15:19 |
| R25-04915 | 1 | DUL | 22514 |   | Hermantown | C1 | TH08 | M | 3325 | CLSD | 2025-11-12 20:04 | 2026-02-06 17:14 |
| R25-04918 | 2 | DUL | 23865 | Job 4287 | Duluth | C3 | BM45 | M | 2845 | CLSD | 2025-11-12 15:35 | 2026-03-17 15:58 |
| R25-04930 | 1 | DUL | 22760 | 6037 | Esko | C1 | MX35 | M | 1470 | CLSD | 2025-11-12 14:48 | 2026-02-23 15:58 |
| R25-04935 | 3 | SUP | 21554 |   | Superior | P | CT09 | M | 2715 | CLSD | 2025-11-12 13:14 | 2026-02-11 17:52 |
| R25-04942 | 1 | CLQ | 27892 |   | Cloquet | P | SS07 | M | 1825 | OPEN | 2025-11-12 21:33 | 2025-11-12 21:33 |
| R25-04953 | 3 | GRR | 24276 | 57125 | Cohasset | C1 | LT04 | M | 575 | CLSD | 2025-11-12 17:39 | 2026-02-17 17:51 |
| R25-04957 | 1 | HIB | 23563 | PO 66135 | Hibbing | C1 | SL19 | M | 750 | CLSD | 2025-11-12 18:11 | 2026-04-01 13:34 |
| R25-04957 | 3 | HIB | 23563 | PO 66135 | Hibbing | C1 | TH10 | M | 5180 | CLSD | 2025-11-12 18:27 | 2026-02-02 19:07 |
| R25-04978 | 1 | DUL | 28434 |   | Proctor | C2 | MX80 | M | 3410 | CLSD | 2025-11-13 21:24 | 2026-02-09 14:16 |
| R25-04980 | 2 | DUL | 22582 | PO 22851 | Esko | C3 | MX35 | M | 1740 | CLSD | 2025-11-13 21:42 | 2026-02-23 21:35 |
| R25-04982 | 2 | DUL | 20887 | 77132 | Proctor | P | GH35 | M | 1920 | CLSD | 2025-11-13 13:16 | 2026-02-16 18:02 |
| R25-04999 | 2 | SUP | 23068 | Job 50745 | Poplar | C2 | SS07 | M | 1775 | CLSD | 2025-11-13 19:55 | 2026-02-05 15:27 |
| R25-05007 | 1 | ASH | 27149 |   | Ashland | C1 | MX80 | M | 3580 | CLSD | 2025-11-13 18:57 | 2026-03-02 22:10 |

… (6,560 more rows in the original file)

**Sheet: ASSIGNMENT**

| assign\_id | contract\_no | line\_no | asset\_no | out\_ts | off\_rent\_ts | return\_ts | assign\_reason | modified\_ts |
|---|---|---|---|---|---|---|---|---|
| 141987 | R25-04122 | 2 | 107791 | 2025-11-01 13:43 | 2026-04-08 12:53 | 2026-04-09 15:23 | NEW | 2026-04-09 15:25 |
| 141990 | R25-04122 | 1 | 107572 | 2025-11-01 13:40 | 2026-02-12 00:04 | 2026-02-16 18:46 | NEW | 2026-02-16 18:48 |
| 142040 | R25-04148 | 3 | 110768 | 2025-11-03 13:51 |   |   | NEW | 2025-11-03 13:31 |
| 142069 | R25-04198 | 3 | 104576 | 2025-11-03 14:57 | 2026-03-09 20:45 | 2026-03-10 19:10 | NEW | 2026-03-10 19:12 |
| 142095 | R25-04181 | 2 | 103296 | 2025-11-03 16:05 | 2026-02-15 20:25 | 2026-02-15 23:46 | NEW | 2026-02-15 23:48 |
| 142103 | R25-04140 | 3 | 105375 | 2025-11-03 16:19 | 2026-02-04 20:56 | 2026-02-05 15:05 | NEW | 2026-02-05 15:07 |
| 142124 | R25-04226 | 1 | 107652 | 2025-11-03 16:51 | 2026-01-29 20:56 | 2026-02-02 17:26 | NEW | 2026-02-02 17:28 |
| 142152 | R25-04249 | 1 | 110289 | 2025-11-03 18:06 | 2026-02-20 20:44 | 2026-02-21 15:19 | NEW | 2026-02-21 15:21 |
| 142155 | R25-04209 | 1 | 106081 | 2025-11-03 18:06 | 2026-01-26 19:25 | 2026-01-27 05:42 | NEW | 2026-01-27 05:44 |
| 142168 | R25-04216 | 1 | 106648 | 2025-11-03 18:51 | 2026-02-16 14:29 | 2026-02-20 17:02 | NEW | 2026-02-20 17:04 |
| 142214 | R25-04188 | 1 | 103557 | 2025-11-03 20:56 | 2026-02-24 20:37 | 2026-02-26 19:43 | NEW | 2026-02-26 19:45 |
| 142216 | R25-04133 | 1 | 102581 | 2025-11-03 20:58 | 2026-03-18 21:36 | 2026-03-19 13:59 | NEW | 2026-03-19 14:01 |
| 142217 | R25-04166 | 1 | 102172 | 2025-11-03 20:58 | 2026-03-16 13:35 | 2026-03-16 15:37 | NEW | 2026-03-16 15:39 |
| 142252 | R25-04315 | 3 | 106040 | 2025-11-04 13:23 | 2026-03-11 14:53 | 2026-03-12 14:26 | NEW | 2026-03-12 14:28 |
| 142285 | R25-04368 | 1 | 111119 | 2025-11-04 14:46 | 2026-02-26 18:35 | 2026-02-27 15:05 | NEW | 2026-02-27 15:07 |
| 142299 | R25-04333 | 2 | 104791 | 2025-11-04 15:32 | 2026-03-09 15:42 | 2026-03-09 17:01 | NEW | 2026-03-09 17:03 |
| 142353 | R25-04367 | 1 | 111061 | 2025-11-04 18:15 |   |   | NEW | 2025-11-04 18:08 |
| 142371 | R25-04347 | 1 | 107810 | 2025-11-04 19:19 | 2026-03-12 21:38 | 2026-03-16 19:22 | NEW | 2026-03-16 19:24 |
| 142424 | R25-04277 | 1 | 101722 | 2025-11-04 21:57 | 2026-04-15 13:35 | 2026-04-17 14:18 | NEW | 2026-04-17 14:20 |
| 142426 | R25-04429 | 1 | 106105 | 2025-11-05 13:03 | 2026-02-25 18:17 | 2026-03-02 17:38 | NEW | 2026-03-02 17:40 |
| 142445 | R25-04386 | 3 | 101855 | 2025-11-05 14:05 | 2026-03-03 22:32 | 2026-03-05 17:05 | NEW | 2026-03-05 17:07 |
| 142458 | R25-04379 | 1 | 101062 | 2025-11-05 14:50 |   |   | NEW | 2025-11-05 14:33 |
| 142468 | R25-04474 | 1 | 109522 | 2025-11-05 15:30 | 2026-04-07 00:59 | 2026-04-09 20:37 | NEW | 2026-04-09 20:39 |
| 142475 | R25-04401 | 1 | 103188 | 2025-11-05 15:44 | 2026-03-09 05:07 | 2026-03-09 14:48 | NEW | 2026-03-09 14:50 |
| 142493 | R25-04454 | 3 | 108203 | 2025-11-05 17:18 | 2026-01-26 17:48 | 2026-02-03 20:52 | NEW | 2026-02-03 20:54 |
| 142508 | R25-04458 | 1 | 109207 | 2025-11-05 18:05 | 2026-01-30 19:23 | 2026-02-02 22:51 | NEW | 2026-02-02 22:53 |
| 142509 | R25-04446 | 1 | 107596 | 2025-11-05 17:57 |   |   | NEW | 2025-11-05 17:45 |
| 142514 | R25-04416 | 1 | 105968 | 2025-11-05 18:20 | 2026-02-27 22:00 | 2026-03-02 18:48 | NEW | 2026-03-02 18:50 |
| 142527 | R25-04461 | 1 | 110512 | 2025-11-05 19:24 | 2026-01-29 20:50 | 2026-02-02 17:27 | NEW | 2026-02-02 17:29 |
| 142598 | R25-04492 | 1 | 101796 | 2025-11-06 13:57 | 2026-02-20 13:43 | 2026-02-20 20:59 | NEW | 2026-02-20 21:01 |
| 142608 | R25-04539 | 1 | 110050 | 2025-11-06 14:03 | 2026-02-12 18:59 | 2026-02-16 21:56 | NEW | 2026-02-16 21:58 |
| 142611 | R25-04522 | 2 | 103850 | 2025-11-06 14:35 | 2026-02-17 20:05 | 2026-02-19 16:15 | NEW | 2026-02-19 16:17 |
| 142649 | R25-04527 | 3 | 104533 | 2025-11-06 17:02 | 2026-02-13 17:00 | 2026-02-13 22:16 | NEW | 2026-02-13 22:18 |
| 142650 | R25-04574 | 2 | 110944 | 2025-11-06 17:18 | 2025-12-17 17:43 | 2025-12-18 00:26 | NEW | 2025-12-18 00:28 |
| 142669 | R25-04515 | 1 | 105880 | 2025-11-06 18:45 | 2026-02-10 02:38 | 2026-02-10 17:16 | NEW | 2026-02-10 17:18 |
| 142687 | R25-04503 | 3 | 102898 | 2025-11-06 19:31 | 2026-02-26 18:19 | 2026-02-27 16:12 | NEW | 2026-02-27 16:14 |
| 142699 | R25-04520 | 1 | 103601 | 2025-11-06 19:54 | 2026-03-16 12:41 | 2026-03-17 17:45 | NEW | 2026-03-17 17:47 |
| 142840 | R25-04662 | 1 | 106622 | 2025-11-07 17:06 | 2026-02-10 01:23 | 2026-02-10 19:53 | NEW | 2026-02-10 19:55 |
| 142841 | R25-04691 | 1 | 108781 | 2025-11-07 16:55 | 2026-02-12 17:29 | 2026-02-13 14:40 | NEW | 2026-02-13 14:42 |
| 142861 | R25-04707 | 2 | 111341 | 2025-11-07 18:07 |   |   | NEW | 2025-11-07 17:57 |
| 143005 | R25-04813 | 1 | 111755 | 2025-11-10 15:18 | 2026-03-16 16:49 | 2026-03-19 15:24 | NEW | 2026-03-19 15:26 |
| 143035 | R25-04791 | 1 | 108894 | 2025-11-10 17:19 | 2026-02-23 17:33 | 2026-02-26 15:08 | NEW | 2026-02-26 15:10 |
| 143082 | R25-04787 | 1 | 107620 | 2025-11-10 20:34 | 2026-03-04 04:09 | 2026-03-05 19:14 | NEW | 2026-03-05 19:16 |
| 143150 | R25-04847 | 1 | 104680 | 2025-11-11 15:15 | 2026-04-13 18:06 | 2026-04-14 19:19 | NEW | 2026-04-14 19:21 |
| 143185 | R25-04855 | 2 | 105449 | 2025-11-11 18:00 | 2026-03-21 00:24 | 2026-03-23 21:15 | NEW | 2026-03-23 21:17 |
| 143210 | R25-04877 | 1 | 107548 | 2025-11-11 20:23 | 2026-02-11 15:06 | 2026-02-16 15:17 | NEW | 2026-02-16 15:19 |
| 143239 | R25-04935 | 3 | 104136 | 2025-11-12 13:37 | 2026-02-10 22:18 | 2026-02-11 17:50 | NEW | 2026-02-11 17:52 |
| 143253 | R25-04930 | 1 | 106955 | 2025-11-12 15:10 | 2026-02-19 21:02 | 2026-02-23 15:56 | NEW | 2026-02-23 15:58 |
| 143262 | R25-04918 | 2 | 101673 | 2025-11-12 15:40 | 2026-03-16 23:53 | 2026-03-17 15:56 | NEW | 2026-03-17 15:58 |
| 143291 | R25-04953 | 3 | 108718 | 2025-11-12 17:55 | 2026-02-16 14:45 | 2026-02-17 17:49 | NEW | 2026-02-17 17:51 |
| 143298 | R25-04957 | 1 | 106329 | 2025-11-12 18:27 | 2026-03-30 00:01 | 2026-04-01 13:32 | NEW | 2026-04-01 13:34 |
| 143306 | R25-04957 | 3 | 107303 | 2025-11-12 18:33 | 2026-01-28 03:37 | 2026-02-02 19:05 | NEW | 2026-02-02 19:07 |
| 143315 | R25-04915 | 1 | 101400 | 2025-11-12 20:15 | 2026-02-06 00:52 | 2026-02-06 17:12 | NEW | 2026-02-06 17:14 |
| 143330 | R25-04942 | 1 | 105345 | 2025-11-12 21:47 |   |   | NEW | 2025-11-12 21:33 |
| 143334 | R25-04982 | 2 | 102487 | 2025-11-13 13:27 | 2026-02-13 19:29 | 2026-02-16 18:00 | NEW | 2026-02-16 18:02 |
| 143366 | R25-05025 | 1 | 108264 | 2025-11-13 16:05 | 2025-12-31 17:13 | 2026-01-01 14:03 | NEW | 2026-01-01 14:05 |
| 143405 | R25-05040 | 3 | 111035 | 2025-11-13 18:57 | 2026-03-15 14:40 | 2026-03-16 20:21 | NEW | 2026-03-16 20:23 |
| 143417 | R25-05007 | 1 | 103738 | 2025-11-13 19:16 | 2026-03-02 13:57 | 2026-03-02 22:08 | NEW | 2026-03-02 22:10 |
| 143429 | R25-04999 | 2 | 109998 | 2025-11-13 20:06 | 2026-02-04 21:40 | 2026-02-05 15:25 | NEW | 2026-02-05 15:27 |

… (6,880 more rows in the original file)

**Sheet: INVOICE\_LINE**

| invoice\_no | inv\_line | invoice\_date | contract\_no | line\_no | charge\_code | bill\_from | bill\_to | amount | posted\_ts |
|---|---|---|---|---|---|---|---|---|---|
| IN-322406 | 1 | 2026-01-01 | R25-04492 | 1 | RENT | 2025-12-04 | 2025-12-31 | 2215 | 2026-01-02 00:29 |
| IN-322406 | 2 | 2026-01-01 | R25-04492 | 1 | DW | 2025-12-04 | 2025-12-31 | 310.1 | 2026-01-02 00:29 |
| IN-322406 | 3 | 2026-01-01 | R25-04492 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:29 |
| IN-322408 | 1 | 2026-01-01 | R25-04503 | 3 | RENT | 2025-12-04 | 2025-12-31 | 1875 | 2026-01-02 00:16 |
| IN-322408 | 2 | 2026-01-01 | R25-04503 | 3 | ENV | 2025-12-04 | 2025-12-31 | 37.5 | 2026-01-02 00:16 |
| IN-322410 | 1 | 2026-01-01 | R25-04515 | 1 | RENT | 2025-12-04 | 2025-12-31 | 1730 | 2026-01-02 00:32 |
| IN-322410 | 2 | 2026-01-01 | R25-04515 | 1 | DW | 2025-12-04 | 2025-12-31 | 242.2 | 2026-01-02 00:32 |
| IN-322410 | 3 | 2026-01-01 | R25-04515 | 1 | ENV | 2025-12-04 | 2025-12-31 | 34.6 | 2026-01-02 00:32 |
| IN-322411 | 1 | 2026-01-01 | R25-04520 | 1 | RENT | 2025-12-04 | 2025-12-31 | 905 | 2026-01-02 00:14 |
| IN-322411 | 2 | 2026-01-01 | R25-04520 | 1 | DW | 2025-12-04 | 2025-12-31 | 126.7 | 2026-01-02 00:14 |
| IN-322412 | 1 | 2026-01-01 | R25-04522 | 2 | RENT | 2025-12-04 | 2025-12-31 | 6045 | 2026-01-02 00:08 |
| IN-322412 | 2 | 2026-01-01 | R25-04522 | 2 | DW | 2025-12-04 | 2025-12-31 | 846.3 | 2026-01-02 00:08 |
| IN-322412 | 3 | 2026-01-01 | R25-04522 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:08 |
| IN-322413 | 1 | 2026-01-01 | R25-04527 | 3 | RENT | 2025-12-04 | 2025-12-31 | 3150 | 2026-01-02 00:36 |
| IN-322413 | 2 | 2026-01-01 | R25-04527 | 3 | DW | 2025-12-04 | 2025-12-31 | 441 | 2026-01-02 00:36 |
| IN-322413 | 3 | 2026-01-01 | R25-04527 | 3 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:36 |
| IN-322413 | 4 | 2026-01-01 | R25-04527 | 3 | FUEL | 2025-12-31 | 2025-12-31 | 57.28 | 2026-01-02 00:36 |
| IN-322414 | 1 | 2026-01-01 | R25-04539 | 1 | RENT | 2025-12-04 | 2025-12-31 | 5715 | 2026-01-02 00:10 |
| IN-322414 | 2 | 2026-01-01 | R25-04539 | 1 | DW | 2025-12-04 | 2025-12-31 | 800.1 | 2026-01-02 00:10 |
| IN-322418 | 1 | 2026-01-01 | R25-04574 | 2 | RENT | 2025-12-04 | 2025-12-31 | 2735 | 2026-01-02 00:42 |
| IN-322418 | 2 | 2026-01-01 | R25-04574 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:42 |
| IN-322432 | 1 | 2026-01-01 | R25-06154 | 1 | RENT | 2025-12-04 | 2025-12-31 | 4505 | 2026-01-02 00:29 |
| IN-322432 | 2 | 2026-01-01 | R25-06154 | 1 | DW | 2025-12-04 | 2025-12-31 | 630.7 | 2026-01-02 00:29 |
| IN-322432 | 3 | 2026-01-01 | R25-06154 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:29 |
| IN-322432 | 4 | 2026-01-01 | R25-06154 | 1 | DEL | 2025-12-04 | 2025-12-04 | 180 | 2026-01-02 00:29 |
| IN-322434 | 1 | 2026-01-01 | R25-06161 | 4 | RENT | 2025-12-04 | 2025-12-31 | 1870 | 2026-01-02 00:13 |
| IN-322434 | 2 | 2026-01-01 | R25-06161 | 4 | DW | 2025-12-04 | 2025-12-31 | 261.8 | 2026-01-02 00:13 |
| IN-322434 | 3 | 2026-01-01 | R25-06161 | 4 | ENV | 2025-12-04 | 2025-12-31 | 37.4 | 2026-01-02 00:13 |
| IN-322435 | 1 | 2026-01-01 | R25-06164 | 1 | RENT | 2025-12-04 | 2025-12-31 | 3385 | 2026-01-02 00:23 |
| IN-322435 | 2 | 2026-01-01 | R25-06164 | 1 | DW | 2025-12-04 | 2025-12-31 | 473.9 | 2026-01-02 00:23 |
| IN-322435 | 3 | 2026-01-01 | R25-06164 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:23 |
| IN-322435 | 4 | 2026-01-01 | R25-06164 | 1 | DEL | 2025-12-04 | 2025-12-04 | 180 | 2026-01-02 00:23 |
| IN-322436 | 1 | 2026-01-01 | R25-06171 | 1 | RENT | 2025-12-04 | 2025-12-31 | 5030 | 2026-01-02 00:04 |
| IN-322436 | 2 | 2026-01-01 | R25-06171 | 1 | DW | 2025-12-04 | 2025-12-31 | 704.2 | 2026-01-02 00:04 |
| IN-322436 | 3 | 2026-01-01 | R25-06171 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:04 |
| IN-322438 | 1 | 2026-01-01 | R25-06185 | 1 | RENT | 2025-12-04 | 2025-12-31 | 3180 | 2026-01-02 00:02 |
| IN-322438 | 2 | 2026-01-01 | R25-06185 | 1 | DW | 2025-12-04 | 2025-12-31 | 445.2 | 2026-01-02 00:02 |
| IN-322438 | 3 | 2026-01-01 | R25-06185 | 1 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:02 |
| IN-322438 | 4 | 2026-01-01 | R25-06185 | 1 | DEL | 2025-12-04 | 2025-12-04 | 145 | 2026-01-02 00:02 |
| IN-322439 | 1 | 2026-01-01 | R25-06186 | 1 | RENT | 2025-12-04 | 2025-12-31 | 740 | 2026-01-02 00:30 |
| IN-322439 | 2 | 2026-01-01 | R25-06186 | 1 | DW | 2025-12-04 | 2025-12-31 | 103.6 | 2026-01-02 00:30 |
| IN-322439 | 3 | 2026-01-01 | R25-06186 | 1 | ENV | 2025-12-04 | 2025-12-31 | 14.8 | 2026-01-02 00:30 |
| IN-322440 | 1 | 2026-01-01 | R25-06188 | 2 | RENT | 2025-12-04 | 2025-12-31 | 2155 | 2026-01-02 00:05 |
| IN-322440 | 2 | 2026-01-01 | R25-06188 | 2 | DW | 2025-12-04 | 2025-12-31 | 301.7 | 2026-01-02 00:05 |
| IN-322440 | 3 | 2026-01-01 | R25-06188 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:05 |
| IN-322441 | 1 | 2026-01-01 | R25-06193 | 1 | RENT | 2025-12-04 | 2025-12-31 | 595 | 2026-01-02 00:24 |
| IN-322441 | 2 | 2026-01-01 | R25-06193 | 1 | ENV | 2025-12-04 | 2025-12-31 | 11.9 | 2026-01-02 00:24 |
| IN-322444 | 1 | 2026-01-01 | R25-06200 | 2 | RENT | 2025-12-04 | 2025-12-31 | 4055 | 2026-01-02 00:11 |
| IN-322444 | 2 | 2026-01-01 | R25-06200 | 2 | ENV | 2025-12-04 | 2025-12-31 | 38 | 2026-01-02 00:11 |
| IN-322527 | 1 | 2026-01-02 | R25-04662 | 1 | RENT | 2025-12-05 | 2026-01-01 | 6670 | 2026-01-03 00:01 |
| IN-322527 | 2 | 2026-01-02 | R25-04662 | 1 | ENV | 2025-12-05 | 2026-01-01 | 38 | 2026-01-03 00:01 |
| IN-322528 | 1 | 2026-01-02 | R25-04691 | 1 | RENT | 2025-12-05 | 2026-01-01 | 2495 | 2026-01-03 00:28 |
| IN-322528 | 2 | 2026-01-02 | R25-04691 | 1 | DW | 2025-12-05 | 2026-01-01 | 349.3 | 2026-01-03 00:28 |
| IN-322528 | 3 | 2026-01-02 | R25-04691 | 1 | ENV | 2025-12-05 | 2026-01-01 | 38 | 2026-01-03 00:28 |
| IN-322530 | 1 | 2026-01-02 | R25-04707 | 2 | RENT | 2025-12-05 | 2026-01-01 | 490 | 2026-01-03 00:49 |
| IN-322530 | 2 | 2026-01-02 | R25-04707 | 2 | DW | 2025-12-05 | 2026-01-01 | 68.6 | 2026-01-03 00:49 |
| IN-322530 | 3 | 2026-01-02 | R25-04707 | 2 | ENV | 2025-12-05 | 2026-01-01 | 9.8 | 2026-01-03 00:49 |
| IN-322539 | 1 | 2026-01-02 | R25-06209 | 1 | RENT | 2025-12-05 | 2026-01-01 | 1725 | 2026-01-03 00:45 |
| IN-322539 | 2 | 2026-01-02 | R25-06209 | 1 | DEL | 2025-12-05 | 2025-12-05 | 95 | 2026-01-03 00:45 |

… (21,318 more rows in the original file)

## Workshop\_notes\_2026-03-26.docx

[Open the file](inputs/Workshop_notes_2026-03-26.docx) · Word document, 38 KB

#### Scorecard design workshop, 26 March 2026

Garfield Avenue, upstairs room, 1:00 to 2:45. Joyce Hanson, Hector Cook, Sara Lewis, Adaeze Shaw, Jacob Cox, Donna Kennedy. Vincent Scott for the last half hour. Notes: Donna.

##### Machines that work for another branch

About one rental in ten is written by one branch on a machine that belongs to another. Adaeze sees it most. Duluth writes a lot of work on her booms.

Hector: if Duluth writes the contract on a Superior boom, it is still Superior's boom doing the work. Its cost is sitting on Superior's side the whole time. He wants to know whether each yard's iron pays for itself.

Joyce: fine, but the Duluth counter sold it, and she wants to see what each counter writes too. Sara's ledger is kept by the branch that wrote the contract and that will not change.

Adaeze: when one of her machines is on a Duluth contract she has to phone Duluth to find out where it is. She wants that page for both sides. She has had Ashland as well as Superior since January and needs to see the two together and apart.

##### Revenue

Sara: revenue means what was earned in the month. We bill every 28 days in arrears, so what goes out the door in March is partly February. She accrues what is out and not yet billed.

Swaps: when a machine breaks down on a job and we send another, the line runs on at the same rate. Agreed that each day's rent belongs to the machine on the job at close of that day. If the machine went out and came off on the same day, it belongs to that machine.

##### Down machines

Adaeze asked whether machines in the shop could come out of the count. Joyce and Hector said no. If it is down it is still our money.

##### Bonus

Vincent: the gate stays at 48% time utilization for the month. He set it in January from last year's scorecards, when a decent branch ran a few points over. April will be the first month paid from the new report. The letters go out after Sara closes.

##### Technical

- Jacob is worried about the size of the model if we keep every machine for every day.

- Jacob will ask Tunde about the load window.

- Managers would like to save their own views. Jacob to look at it.

- Jacob to send the design out mid April. Build starts Monday 27 April. First live month is April, so it has to be running for the May close.
