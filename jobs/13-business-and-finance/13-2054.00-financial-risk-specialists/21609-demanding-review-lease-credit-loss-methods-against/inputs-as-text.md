# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Credit\_Loss\_Method\_Statement\_v3.2.docx

[Open the file](inputs/Credit_Loss_Method_Statement_v3.2.docx) · Word document, 40 KB

Craggy Gap Equipment Finance, Inc., Asheville, North Carolina  
Version 3.2, approved by the Credit Committee March 14, 2024; Section 5.4 amended June 18, 2026  
Owner: Bruce Kim, Chief Financial Officer

#### 1. Purpose

This statement sets out how Craggy Gap measures expected credit losses on its leases and how it scores applications. The allowance it produces is reported in our financial statements under ASC 326 and in the quarterly certificate to our bank group. It should be complete enough for someone who has not done the work before to repeat it and get the same answer.

#### 2. The portfolio

We write full-payout leases of 24, 36, 48, 60 or 72 months on business equipment costing \$5,000 to \$390,000. Payments are level and monthly. The lessee owns the equipment for \$1 at the end, so there is no residual value to consider. About 70 percent of the net investment is with lessees in western North Carolina.

A lessee signs one master lease agreement and then adds a schedule for each piece of equipment. Each schedule is a contract with its own number, term and payment. Lessees may buy out a contract early at any time after the sixth payment for the remaining net investment plus a small fee.

#### 3. Definitions

| **Term**           | **Meaning**                                                                                                                                                                                  |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Default            | A contract is in default on the date it is placed on non-accrual, which happens at 90 days past due or earlier if the lessee has filed for bankruptcy or the equipment has been surrendered. |
| Cross-default      | Under clause 14 of the master lease, a default on one schedule is a default on every schedule then open with that lessee. All are placed on non-accrual on the same day.                     |
| Net investment     | The remaining payments discounted at the contract's implicit rate.                                                                                                                           |
| Loss given default | Charge-off less recoveries, as a share of net investment on the default date. Not discounted.                                                                                                |
| Charge-off         | Booked two to eight months after default, once the equipment has been recovered or written off.                                                                                              |

#### 4. Lifetime default rate

##### 4.1 Source

The rate is measured from the lease tape drawn from the servicing system at each quarter end. All contracts on the tape are used, whatever their booking date or current status.

##### 4.2 Calculation

Lifetime default rate = contracts ever in default ÷ contracts on the tape. A contract is ever in default if its status is NAC or COF. The rate is rounded to two decimal places of a percent.

##### 4.3 One rate for the whole portfolio

A single rate is used for all contracts. We have considered separate rates by equipment type and by term, but the number of defaults in each group is small.

##### 4.4 Example

At September 30, 2025 the tape held 2,651 contracts, of which 154 had defaulted. The rate was 5.81 percent.

#### 5. Allowance

##### 5.1 Pool

All contracts with status ACT form one pool. They share the same legal form, security and collection process.

##### 5.2 Formula

Pool allowance = net investment in the pool × lifetime default rate (Section 4) × loss given default (Section 5.4).

##### 5.3 Individually evaluated contracts

Contracts on non-accrual (status NAC) are taken out of the pool. Their allowance is net investment × loss given default, unless an appraisal supports a different figure.

##### 5.4 Loss given default

42 percent. The Credit Committee approved this figure on June 18, 2026 after a separate study of recoveries from 2019 to 2025. It is next due for review in June 2028 and is not part of the annual methods review before then.

##### 5.5 Adjustments

The Chief Financial Officer may propose an adjustment for conditions that the history does not reflect. None is in place at present.

#### 6. Application scorecard

Applications are scored on twelve inputs: guarantor credit score, commercial bureau score, years in business, average bank balance, homeownership, source, new or used, equipment type, industry group, term, cost and application-only status. The weights come from a logistic regression fitted in late 2016 to 1,140 contracts booked from 2012 to mid-2016. The scorecard went live in March 2017 and has not been refitted.

Applications scoring 570 or more are approved within the analyst's authority. Those below 570 go to the Credit Committee or are declined. A declined applicant is sent the reasons for the decision, which are the inputs that cost the most points against the average approved applicant.

The scorecard ranks applications. Its output is not used in the allowance.

#### 7. Responsibilities

| **Who**                 | **What**                                                  |
|-------------------------|-----------------------------------------------------------|
| Chief Financial Officer | Owns this statement, prepares the allowance               |
| Risk analyst            | Maintains the tape, carries out the annual methods review |
| Credit analyst          | Reviews the allowance, keeps the reading log              |
| Credit Committee        | Approves changes of method; chaired by the President      |

#### 8. Changing a method

A change to Section 4, 5 or 6 needs the approval of the Credit Committee. Once approved, the new and old methods are run side by side for two consecutive quarter ends. If the committee is satisfied with the results, the new method takes effect from the following quarter end.

Any method we adopt must be one that our own finance staff can run and that a second person can repeat from the written wording and the tape. Software may be used, but a method must not depend on a supplier to explain its results.

#### 9. Annual methods review

Each November the risk analyst reviews the methods in Sections 4 to 6 against the published literature and reports to the Credit Committee. The report should:

- give a recommendation on each method considered, with the reason and the source relied on

- say what each published result was measured on and whether our portfolio resembles it, including the number of defaults

- show the effect on our own figures before recommending a change

- say what was read in full, what was not, and where the search stopped

Committee members come from sales, operations and finance. The report should be written for them.

#### 10. Versions

| **Version**   | **Date**       | **Change**                                                   |
|---------------|----------------|--------------------------------------------------------------|
| 1.0           | February 2017  | First issue, with the application scorecard                  |
| 2.0           | September 2019 | Lifetime default rate measured from the new servicing system |
| 3.0           | January 2023   | Adoption of ASC 326                                          |
| 3.1           | March 2023     | Single pool; non-accrual contracts evaluated individually    |
| 3.2           | March 2024     | Wording of Sections 8 and 9                                  |
| 3.2 (amended) | June 2026      | Loss given default changed from 45 to 42 percent             |

## FW\_boosted\_trees\_paper.eml

[Open the file](inputs/FW_boosted_trees_paper.eml) · email, 1 KB

```
From: Charles Hart <charles.hart@craggygapfinance.com>
To: Bruce Kim <bruce.kim@craggygapfinance.com>
Cc: Folake Gardner <folake.gardner@craggygapfinance.com>, Kayla Dubois <kayla.dubois@craggygapfinance.com>
Date: Tue, 10 Nov 2026 19:48:12 -0500
Subject: FW: Boosted trees paper

Bruce, Folake,

A friend from my banking days sent me this one and I read it twice over the weekend.
It is about businesses just like ours. They put a machine-learning model up against the
usual scorecard on 38,000 leases and cut defaulted dollars by 22 percent without
turning away any more customers.

Our scorecard is nearly ten years old. If we charged off even a fifth less, that would
pay for a new hire. The authors say the software is free and takes minutes to run.
I would like to see us move to it in the new year, and I'm happy to be the one who
proposes it at the December meeting.

I also looked at the LedgerPeak paper Kayla passed round. If our lifetime default rate
really should be nearer 16 percent than 6, I would rather we heard it from ourselves
than from the bank group.

Thank you both for humoring a retired banker.

Warmly,
Charles

Charles Hart
Director, Craggy Gap Equipment Finance, Inc.
```

## LedgerPeak\_template\_Craggy\_Gap.xlsx

[Open the file](inputs/LedgerPeak_template_Craggy_Gap.xlsx) · Excel workbook, 16 KB

**Sheet: Setup**

| LedgerPeak Lifetime PD Template  (trial) |   |   |
|---|---|---|
| Portfolio | Craggy Gap, all contracts on 10/31/2026 tape |   |
| Prepared by | Kayla Dubois, 11/12/2026 |   |
| Accounts loaded | 2950 |   |
| Months observed | booking month to default month, last status month, or October 2026 |   |
| Status | Accounts | LedgerPeak code |
| ACT | 805 | 0 |
| NAC | 12 | 1 |
| COF | 171 | 1 |
| MAT | 918 | 0 |
| EBO | 819 | 0 |
| TUP | 161 | 0 |
| CAS | 13 | 0 |
| SLD | 51 | 0 |
| Total | 2950 |   |
| Lifetime PD at month 72 | 0.1573 |   |

**Sheet: Curve**

| Month | Observed at start of month | Defaults | Censored | Survival | Cumulative PD |
|---|---|---|---|---|---|
| 0 | 2950 | 0 | 27 | 1 | 0 |
| 1 | 2923 | 1 | 16 | 0.9997 | 0.0003 |
| 2 | 2906 | 4 | 32 | 0.9983 | 0.0017 |
| 3 | 2870 | 1 | 26 | 0.9979 | 0.0021 |
| 4 | 2843 | 2 | 14 | 0.9972 | 0.0028 |
| 5 | 2827 | 4 | 24 | 0.9958 | 0.0042 |
| 6 | 2799 | 5 | 33 | 0.994 | 0.006 |
| 7 | 2761 | 4 | 32 | 0.9926 | 0.0074 |
| 8 | 2725 | 5 | 31 | 0.9908 | 0.0092 |
| 9 | 2689 | 5 | 39 | 0.9889 | 0.0111 |
| 10 | 2645 | 6 | 50 | 0.9867 | 0.0133 |
| 11 | 2589 | 8 | 44 | 0.9836 | 0.0164 |
| 12 | 2537 | 7 | 43 | 0.9809 | 0.0191 |
| 13 | 2487 | 4 | 58 | 0.9794 | 0.0206 |
| 14 | 2425 | 3 | 52 | 0.9781 | 0.0219 |
| 15 | 2370 | 8 | 52 | 0.9748 | 0.0252 |
| 16 | 2310 | 6 | 44 | 0.9723 | 0.0277 |
| 17 | 2260 | 4 | 58 | 0.9706 | 0.0294 |
| 18 | 2198 | 8 | 43 | 0.9671 | 0.0329 |
| 19 | 2147 | 5 | 58 | 0.9648 | 0.0352 |
| 20 | 2084 | 3 | 49 | 0.9634 | 0.0366 |
| 21 | 2032 | 12 | 40 | 0.9577 | 0.0423 |
| 22 | 1980 | 2 | 56 | 0.9568 | 0.0432 |
| 23 | 1922 | 2 | 45 | 0.9558 | 0.0442 |
| 24 | 1875 | 1 | 191 | 0.9553 | 0.0447 |
| 25 | 1683 | 4 | 50 | 0.953 | 0.047 |
| 26 | 1629 | 6 | 36 | 0.9495 | 0.0505 |
| 27 | 1587 | 5 | 51 | 0.9465 | 0.0535 |
| 28 | 1531 | 6 | 34 | 0.9428 | 0.0572 |
| 29 | 1491 | 5 | 48 | 0.9396 | 0.0604 |
| 30 | 1438 | 0 | 34 | 0.9396 | 0.0604 |
| 31 | 1404 | 4 | 32 | 0.9369 | 0.0631 |
| 32 | 1368 | 7 | 36 | 0.9321 | 0.0679 |
| 33 | 1325 | 5 | 41 | 0.9286 | 0.0714 |
| 34 | 1279 | 6 | 45 | 0.9243 | 0.0757 |
| 35 | 1228 | 1 | 29 | 0.9235 | 0.0765 |
| 36 | 1198 | 3 | 315 | 0.9212 | 0.0788 |
| 37 | 880 | 2 | 31 | 0.9191 | 0.0809 |
| 38 | 847 | 1 | 31 | 0.918 | 0.082 |
| 39 | 815 | 0 | 43 | 0.918 | 0.082 |
| 40 | 772 | 1 | 20 | 0.9168 | 0.0832 |
| 41 | 751 | 0 | 21 | 0.9168 | 0.0832 |
| 42 | 730 | 2 | 25 | 0.9143 | 0.0857 |
| 43 | 703 | 0 | 15 | 0.9143 | 0.0857 |
| 44 | 688 | 2 | 21 | 0.9117 | 0.0883 |
| 45 | 665 | 2 | 15 | 0.9089 | 0.0911 |
| 46 | 648 | 0 | 20 | 0.9089 | 0.0911 |
| 47 | 628 | 0 | 22 | 0.9089 | 0.0911 |
| 48 | 606 | 1 | 218 | 0.9074 | 0.0926 |
| 49 | 387 | 0 | 13 | 0.9074 | 0.0926 |
| 50 | 374 | 1 | 14 | 0.905 | 0.095 |
| 51 | 359 | 1 | 27 | 0.9025 | 0.0975 |
| 52 | 331 | 0 | 9 | 0.9025 | 0.0975 |
| 53 | 322 | 2 | 5 | 0.8969 | 0.1031 |
| 54 | 315 | 1 | 11 | 0.894 | 0.106 |
| 55 | 303 | 1 | 9 | 0.8911 | 0.1089 |
| 56 | 293 | 0 | 9 | 0.8911 | 0.1089 |
| 57 | 284 | 2 | 10 | 0.8848 | 0.1152 |
| 58 | 272 | 0 | 6 | 0.8848 | 0.1152 |

… (14 more rows in the original file)

(1 chart on this sheet)

## Servicing\_system\_field\_notes.docx

[Open the file](inputs/Servicing_system_field_notes.docx) · Word document, 38 KB

Contract Administration, Craggy Gap Equipment Finance  
Last updated April 8, 2025

These notes are for anyone pulling data from the servicing system. They cover where the records came from, what the status codes mean and how dates are set. Ask us if something is not covered here.

#### 1. History

We moved to the present system on January 1, 2019. Contracts that were open at close of business on December 31, 2018 were loaded with their original booking dates, terms and application data. Contracts on non-accrual and waiting for charge-off counted as open and were loaded too. Contracts that had already ended stayed in the old system, which was retired in 2020. Its backup tapes were tried in 2021 and could not be read.

Everything booked since January 1, 2019 was entered directly and stays on file after it ends.

#### 2. Status codes

| **Code** | **Meaning**                                                                                                           | **Status date**                                            |
|----------|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| ACT      | Active and accruing. Includes contracts up to 89 days past due.                                                       | Blank                                                      |
| NAC      | Non-accrual. Not yet charged off.                                                                                     | Date placed on non-accrual                                 |
| COF      | Charged off.                                                                                                          | Date of charge-off. The non-accrual date stays in DFLT_DT. |
| MAT      | Paid to the end of the term. Title passed for \$1.                                                                    | Scheduled end date                                         |
| EBO      | Early buyout by the lessee.                                                                                           | Payoff date                                                |
| TUP      | Trade-up. Old contract paid off and a new one written for replacement equipment. The new contract has its own number. | Payoff date                                                |
| CAS      | Casualty. Equipment lost or destroyed and the contract paid off by insurance.                                         | Date of insurance payment                                  |
| SLD      | Sold to another lender with servicing. See section 4.                                                                 | Sale date                                                  |

#### 3. Deferrals

After Hurricane Helene in September 2024 we offered lessees in the affected counties three months without payments. The missed payments were added to the end of the contract without extra charge. EXT_MOS shows the months added and MAT_DT already includes them. A contract in deferral was not counted as past due. Defaults that the collector put down to the storm have cause code ST.

#### 4. Contract sale

On June 30, 2022 we sold 51 vehicle contracts to a bank to free up room on our credit line. They were chosen by equipment type and booking date from contracts that were current. Servicing went with them, and we do not receive reports on how they have performed.

#### 5. Known quirks

- COMM_SCORE is blank where the bureau had no file on the business.

- COUNTY is the lessee's billing address at booking, which is not always where the equipment is.

- An MLA number never changes, even if the lessee changes its name.

- Trade-ups before mid-2019 were sometimes keyed as EBO.

## allowance\_2026-10-31.xlsx

[Open the file](inputs/allowance_2026-10-31.xlsx) · Excel workbook, 10 KB

**Sheet: Allowance**

| Craggy Gap Equipment Finance |   |
|---|---|
| Allowance for credit losses, net investment in leases, October 31, 2026 |   |
| Pool (Method Statement 5.1–5.2) |   |
| Contracts in pool (status ACT) | 805 |
| Net investment in pool, \$ | 26,606,112.72 |
| Contracts ever defaulted (COF, NAC) | 183 |
| Contracts on file | 2950 |
| Lifetime default rate (Section 4) | 0.062 |
| Loss given default (Section 5.4) | 0.42 |
| Pool allowance, \$ | 692823 |
| Individually evaluated (Method Statement 5.3) |   |
| Net investment on non-accrual, \$ | 281444 |
| Allowance at 42%, \$ | 118207 |
| Total allowance, \$ | 811030 |
| Total as % of net investment | 0.0302 |
| Prepared: Bruce Kim, 11/05/2026. Reviewed: Kayla Dubois, 11/06/2026. |   |

**Sheet: Non-accrual**

| Contract | Master lease | Non-accrual date | Net investment, \$ |
|---|---|---|---|
| 23-0160 | M-14277 | 2026-08-22 | 4943.38 |
| 23-0284 | M-14578 | 2026-06-09 | 11319.7 |
| 23-0363 | M-14214 | 2026-07-16 | 9806.43 |
| 24-0186 | M-14277 | 2026-08-22 | 25005 |
| 24-0235 | M-14309 | 2026-08-14 | 10286.5 |
| 24-0270 | M-14925 | 2026-06-07 | 10165.8 |
| 24-0325 | M-14309 | 2026-08-14 | 46640.9 |
| 25-0120 | M-15087 | 2026-07-16 | 25100.5 |
| 25-0129 | M-14610 | 2026-06-11 | 26235.4 |
| 25-0286 | M-15357 | 2026-04-23 | 39503.9 |
| 26-0119 | M-14381 | 2026-10-04 | 30800.2 |
| 26-0134 | M-15510 | 2026-10-05 | 41636.6 |
| Total |   |   | 281444 |

**Sheet: Rate history**

| Quarter end | Contracts on file | Ever defaulted | Lifetime default rate |
|---|---|---|---|
| 2024-03-31 | 2217 | 117 | 0.0528 |
| 2024-06-30 | 2293 | 122 | 0.0532 |
| 2024-09-30 | 2356 | 132 | 0.056 |
| 2024-12-31 | 2432 | 134 | 0.0551 |
| 2025-03-31 | 2504 | 143 | 0.0571 |
| 2025-06-30 | 2577 | 147 | 0.057 |
| 2025-09-30 | 2651 | 154 | 0.0581 |
| 2025-12-31 | 2714 | 167 | 0.0615 |
| 2026-03-31 | 2786 | 168 | 0.0603 |
| 2026-06-30 | 2849 | 175 | 0.0614 |
| 2026-09-30 | 2923 | 181 | 0.0619 |

## lease\_tape\_2026-10-31.xlsx

[Open the file](inputs/lease_tape_2026-10-31.xlsx) · Excel workbook, 396 KB

**Sheet: Contracts**

| CONTRACT | MLA | BOOK\_DT | TERM | EXT\_MOS | MAT\_DT | COST | RATE | PMT | EQUIP | NEW\_USED | NAICS | COUNTY | SOURCE | APP\_ONLY | PG\_FICO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13-0233 | M-10753 | 2013-12-23 | 72 | 0 | 2019-12-23 | 46132.8 | 9.11 | 834.09 | VEH | N | 238910 | Haywood | DLR | Y | 714 |
| 14-0102 | M-10799 | 2014-01-04 | 60 | 0 | 2019-01-04 | 32173.9 | 10.68 | 694.42 | VEH | N | 484110 | Buncombe | DLR | N | 658 |
| 14-0103 | M-10798 | 2014-01-06 | 60 | 0 | 2019-01-06 | 24071.6 | 9.92 | 510.5 | VEH | N | 484110 | Sullivan TN | DLR | Y | 721 |
| 14-0104 | M-10474 | 2014-01-09 | 72 | 0 | 2020-01-09 | 244195 | 9.99 | 4522.68 | CON | N | 238910 | McDowell | DIR | N | 672 |
| 14-0106 | M-10443 | 2014-01-10 | 60 | 0 | 2019-01-10 | 49466.6 | 9.62 | 1041.79 | OFF | U | 541330 | Yancey | DLR | Y | 742 |
| 14-0119 | M-10826 | 2014-02-05 | 60 | 0 | 2019-02-05 | 37932.7 | 10.6 | 817.2 | OFF | N | 531210 | Catawba | BRK | Y | 764 |
| 14-0121 | M-10839 | 2014-02-05 | 60 | 0 | 2019-02-05 | 17881 | 8.47 | 366.6 | LAWN | N | 561730 | Burke | DLR | Y | 736 |
| 14-0122 | M-10465 | 2014-02-11 | 60 | 0 | 2019-02-11 | 38723 | 8.44 | 793.34 | VEH | N | 561730 | Greenville SC | DLR | N | 777 |
| 14-0129 | M-10825 | 2014-02-20 | 60 | 0 | 2019-02-20 | 11318.3 | 10.98 | 245.97 | REST | N | 722513 | Buncombe | DLR | Y | 703 |
| 14-0148 | M-10438 | 2014-04-06 | 60 | 0 | 2019-04-06 | 11893.5 | 8.92 | 246.43 | MED | U | 621210 | Burke | DLR | Y | 757 |
| 14-0152 | M-10888 | 2014-04-14 | 60 | 0 | 2019-04-14 | 16623.2 | 9.84 | 351.89 | REST | U | 722511 | Other/out of area | DLR | Y | 676 |
| 14-0156 | M-10641 | 2014-04-23 | 60 | 0 | 2019-04-23 | 20532.9 | 8.39 | 420.18 | BREW | N | 312120 | Greenville SC | DLR | Y | 714 |
| 14-0158 | M-10907 | 2014-05-02 | 72 | 0 | 2020-05-02 | 92176.4 | 10.12 | 1713.23 | WOOD | U | 321113 | Catawba | DLR | N | 700 |
| 14-0159 | M-10889 | 2014-05-04 | 72 | 0 | 2020-05-04 | 128898 | 8.04 | 2262.52 | WOOD | N | 337122 | Burke | DIR | N | 766 |
| 14-0162 | M-10898 | 2014-05-12 | 60 | 0 | 2019-05-12 | 28156 | 9.76 | 594.91 | VEH | N | 484110 | Burke | DLR | Y | 704 |
| 14-0166 | M-10906 | 2014-05-19 | 60 | 0 | 2019-05-19 | 33481.1 | 8.6 | 688.53 | VEH | N | 561730 | Haywood | DLR | Y | 733 |
| 14-0169 | M-10902 | 2014-05-24 | 60 | 0 | 2019-05-24 | 30096.6 | 6.78 | 592.83 | VEH | N | 484110 | Burke | BRK | Y | 767 |
| 14-0176 | M-10934 | 2014-06-11 | 60 | 0 | 2019-06-11 | 25840.2 | 9.43 | 541.81 | MED | U | 621210 | Buncombe | DLR | Y | 700 |
| 14-0181 | M-10960 | 2014-06-16 | 60 | 0 | 2019-06-16 | 26642.2 | 7.77 | 537.28 | CON | U | 236118 | Catawba | DLR | Y | 698 |
| 14-0184 | M-10938 | 2014-06-20 | 60 | 0 | 2019-06-20 | 68951.8 | 8.61 | 1418.31 | OFF | N | 541110 | Greenville SC | DLR | N | 784 |
| 14-0187 | M-10933 | 2014-06-26 | 60 | 0 | 2019-06-26 | 27456.8 | 9.1 | 571.29 | REST | U | 722511 | Catawba | DIR | Y | 671 |
| 14-0198 | M-10740 | 2014-07-08 | 72 | 0 | 2020-07-08 | 111902 | 9.1 | 2022.65 | MED | N | 621210 | Buncombe | DLR | N | 723 |
| 14-0211 | M-10902 | 2014-08-04 | 60 | 0 | 2019-08-04 | 29712.9 | 9.68 | 626.64 | MED | N | 484110 | Burke | BRK | Y | 767 |
| 14-0222 | M-11033 | 2014-08-23 | 72 | 0 | 2020-08-23 | 44470.1 | 9.56 | 814.01 | CON | U | 236118 | Haywood | DLR | N | 735 |
| 14-0231 | M-11042 | 2014-09-09 | 60 | 0 | 2019-09-09 | 25282.6 | 7.5 | 506.61 | VEH | N | 238910 | Buncombe | DLR | Y | 724 |
| 14-0245 | M-10609 | 2014-10-01 | 60 | 0 | 2019-10-01 | 10819.8 | 11.27 | 236.71 | LAWN | N | 111421 | Madison | DIR | Y | 658 |
| 14-0247 | M-11109 | 2014-10-02 | 60 | 0 | 2019-10-02 | 5200 | 7.18 | 103.41 | LAWN | N | 111421 | Burke | DLR | Y | 748 |
| 14-0249 | M-11113 | 2014-10-09 | 60 | 0 | 2019-10-09 | 26142.7 | 8.75 | 539.51 | VEH | N | 238910 | Buncombe | DLR | Y | 716 |
| 14-0254 | M-10956 | 2014-10-14 | 72 | 0 | 2020-10-14 | 38282.3 | 10.51 | 719.1 | REST | U | 722513 | Greenville SC | DLR | N | 694 |
| 14-0257 | M-11118 | 2014-10-18 | 60 | 0 | 2019-10-18 | 17452.8 | 10.29 | 373.32 | VEH | U | 238910 | McDowell | DLR | Y | 653 |
| 14-0263 | M-11078 | 2014-10-26 | 60 | 0 | 2019-10-26 | 49620.1 | 9.46 | 1041.14 | OFF | N | 541330 | Rutherford | DLR | N | 648 |
| 14-0265 | M-11086 | 2014-10-27 | 60 | 0 | 2019-10-27 | 14354.4 | 8.88 | 297.14 | REST | N | 722511 | Buncombe | DIR | Y | 704 |
| 14-0278 | M-10771 | 2014-12-02 | 60 | 0 | 2019-12-02 | 102634 | 12.55 | 2311.67 | CON | N | 238910 | Yancey | DIR | N | 713 |
| 14-0279 | M-11006 | 2014-12-06 | 72 | 0 | 2020-12-06 | 33138 | 11.87 | 645.62 | LAWN | N | 561730 | Buncombe | DLR | Y | 626 |
| 14-0286 | M-10942 | 2014-12-16 | 60 | 0 | 2019-12-16 | 25825.5 | 11.43 | 567.06 | LAWN | N | 111421 | Burke | DIR | Y | 659 |
| 15-0101 | M-11096 | 2015-01-06 | 60 | 0 | 2020-01-06 | 22619.4 | 6.78 | 445.55 | VEH | U | 238910 | Henderson | DLR | Y | 743 |
| 15-0102 | M-11172 | 2015-01-06 | 60 | 0 | 2020-01-06 | 31192 | 8.92 | 646.28 | LAWN | N | 111421 | Catawba | DLR | Y | 720 |
| 15-0105 | M-10456 | 2015-01-11 | 60 | 0 | 2020-01-11 | 32213.9 | 8.93 | 667.61 | LAWN | N | 111421 | Sullivan TN | DLR | Y | 780 |
| 15-0107 | M-11186 | 2015-01-18 | 48 | 0 | 2019-01-18 | 172388 | 10.16 | 4385.47 | CON | N | 236118 | Henderson | DIR | N | 777 |
| 15-0111 | M-10799 | 2015-01-23 | 48 | 0 | 2019-01-23 | 32610 | 10.37 | 832.88 | VEH | N | 484110 | Buncombe | DLR | N | 658 |
| 15-0117 | M-10875 | 2015-02-07 | 60 | 0 | 2020-02-07 | 30773.3 | 7.45 | 615.9 | WOOD | N | 321113 | Greenville SC | DLR | Y | 736 |
| 15-0120 | M-10906 | 2015-02-08 | 48 | 0 | 2019-02-08 | 77539.1 | 8.33 | 1904.99 | VEH | N | 561730 | Haywood | DLR | N | 733 |
| 15-0127 | M-11195 | 2015-02-21 | 60 | 0 | 2020-02-21 | 28804.2 | 11.03 | 626.7 | CON | N | 236118 | Henderson | BRK | Y | 701 |
| 15-0130 | M-11203 | 2015-02-28 | 48 | 0 | 2019-02-28 | 51990.2 | 8.82 | 1289.34 | VEH | N | 484110 | Madison | DLR | Y | 684 |
| 15-0140 | M-11226 | 2015-03-14 | 48 | 0 | 2019-03-14 | 46834.6 | 9.85 | 1184.47 | MED | U | 621111 | Buncombe | DLR | Y | 698 |
| 15-0143 | M-10564 | 2015-03-21 | 60 | 0 | 2020-03-21 | 25089.8 | 9.28 | 524.24 | BREW | N | 312120 | Other/out of area | DLR | Y | 689 |
| 15-0145 | M-10987 | 2015-03-27 | 60 | 0 | 2020-03-27 | 12251.4 | 9.1 | 254.91 | VEH | N | 561730 | Rutherford | DLR | Y | 684 |
| 15-0150 | M-11262 | 2015-04-09 | 60 | 0 | 2020-04-09 | 29627.1 | 9.62 | 623.96 | MED | N | 621210 | Madison | DLR | Y | 699 |
| 15-0154 | M-11244 | 2015-04-15 | 60 | 0 | 2020-04-15 | 39497.1 | 12.62 | 891.01 | REST | N | 722513 | Buncombe | DLR | Y | 616 |
| 15-0155 | M-10794 | 2015-04-16 | 48 | 0 | 2019-04-16 | 95393.4 | 9.69 | 2405.25 | OFF | U | 531210 | Buncombe | DLR | N | 720 |
| 15-0156 | M-11132 | 2015-04-16 | 60 | 0 | 2020-04-16 | 48183.4 | 7.18 | 958.19 | LAWN | N | 561730 | Henderson | DLR | N | 700 |
| 15-0160 | M-11271 | 2015-04-21 | 60 | 0 | 2020-04-21 | 83802.6 | 10.26 | 1791.3 | MED | N | 621210 | Haywood | DLR | N | 714 |
| 15-0161 | M-11249 | 2015-04-22 | 48 | 0 | 2019-04-22 | 103517 | 6.75 | 2466.84 | REST | N | 722513 | Catawba | DLR | N | 761 |
| 15-0162 | M-11275 | 2015-04-24 | 60 | 0 | 2020-04-24 | 47225.7 | 9.84 | 999.69 | WOOD | U | 321918 | Buncombe | DLR | Y | 747 |
| 15-0163 | M-11248 | 2015-04-25 | 48 | 0 | 2019-04-25 | 38658.1 | 10 | 980.47 | CON | U | 236118 | Henderson | DLR | Y | 687 |
| 15-0164 | M-11177 | 2015-04-26 | 72 | 0 | 2021-04-26 | 29025.9 | 8.2 | 511.76 | WOOD | U | 337122 | Buncombe | DLR | Y | 713 |
| 15-0165 | M-11267 | 2015-04-27 | 72 | 0 | 2021-04-27 | 14172.6 | 8.75 | 253.71 | MED | N | 621111 | Buncombe | DIR | Y | 745 |
| 15-0174 | M-11289 | 2015-05-06 | 48 | 0 | 2019-05-06 | 40269.9 | 7.75 | 978.39 | OFF | U | 531210 | Transylvania | DIR | Y | 766 |
| 15-0186 | M-11302 | 2015-05-19 | 72 | 0 | 2021-05-19 | 26969.2 | 7.43 | 465.39 | LAWN | N | 561730 | Rutherford | DLR | Y | 710 |

… (2,891 more rows and more columns in the original file)

**Sheet: Fields**

| Field | Meaning |
|---|---|
| CONTRACT | Contract (schedule) number. First two digits are the booking year. |
| MLA | Master lease agreement number. One per lessee; every schedule the lessee signs sits under it. |
| BOOK\_DT | Booking date |
| TERM | Original term in months |
| EXT\_MOS | Months added to the term by a payment deferral |
| MAT\_DT | Scheduled end date, including any deferral |
| COST | Equipment cost financed |
| RATE | Implicit rate, % per year |
| PMT | Monthly payment, in arrears |
| EQUIP | VEH vehicles and trailers; CON construction; MED medical and dental; REST restaurant; BREW brewing and beverage; WOOD woodworking and sawmill; LAWN landscaping; OFF office and technology |
| NEW\_USED | N new, U used |
| NAICS | Lessee industry code |
| COUNTY | Lessee county |
| SOURCE | DLR dealer; BRK broker; DIR direct |
| APP\_ONLY | Y if approved on the application alone, without financial statements |
| PG\_FICO | Guarantor credit score at application |
| COMM\_SCORE | Commercial bureau score at application, 1–100, higher is better. Blank if no file was found. |
| YRS\_IN\_BUS | Years in business at application |
| AVG\_BANK\_BAL\_K | Average bank balance at application, \$ thousands |
| HOMEOWNER | Guarantor owns a home |
| SCORE | Scorecard points at application. Contracts booked before the scorecard went live in March 2017 were scored afterwards from the application file. |
| STATUS | Status on the file date. Codes are in the servicing system field notes. |
| STATUS\_DT | Date of the status. Blank for ACT. |
| DFLT\_DT | Date placed on non-accrual. Filled for COF and NAC. |
| DFLT\_CAUSE | CF cash flow; FR fraud or misrepresentation; DD death, illness or divorce; ST storm |
| NET\_INV | Net investment on the file date, \$. ACT and NAC only. |
| File date | October 31, 2026 |

## reading/00\_reading\_log.xlsx

[Open the file](inputs/reading/00_reading_log.xlsx) · Excel workbook, 7 KB

**Sheet: Reading log**

| No. | Reference | Topic | Read? | What it says, in my words | First thought for us |
|---|---|---|---|---|---|
| 1 | Armstrong, S. and Sims, S. (2026). Boosted trees for small-ticket lease default. Working Paper 26-07. | Scorecard | Full text in pack | Boosted trees get AUC 0.874 against 0.741 for logistic on 38,614 leases. 22% fewer defaulted dollars at the same approval rate. | Charles is keen. Closest thing I found to our business. |
| 2 | LedgerPeak Analytics (2026). Lifetime PD in an afternoon. White paper LP-114. | Lifetime default | Full text in pack | Replace the simple count with a Kaplan–Meier curve. Comes with an Excel template. | I tried the template. 15.7% at month 72. |
| 3 | Green, M. and Adams, L. (2023). Default and early buyout as competing outcomes in equipment leases. Review of Asset-Based Credit, 31(2), 118–119. | Lifetime default | Full text in pack | Early buyouts have to be handled separately or lifetime default is overstated. 13.3% falls to 11.4% for their lessor. | Seems to disagree with LedgerPeak. Not sure who is right. |
| 4 | Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from incomplete observations. J. American Statistical Association, 53, 457–481. | Lifetime default | Abstract only | The original survival curve paper. | Background |
| 5 | Fine, J. P. and Gray, R. J. (1999). A proportional hazards model for the subdistribution of a competing risk. J. American Statistical Association, 94, 496–509. | Lifetime default | Abstract only | Regression for competing risks. The ratios tell you how much a factor raises or lowers the default rate among contracts that are still on the books. | If we add factors, use this one. In Green and Adams Table 3 it makes bank balance a strong protector (0.83), so maybe a higher minimum balance? |
| 6 | Banasik, J., Crook, J. N. and Thomas, L. C. (1999). Not if but when will borrowers default. J. Operational Research Society, 50, 1185–1190. | Lifetime default | Abstract only | Survival methods compare well with logistic regression on personal loans, and say when as well as whether. | Background |
| 7 | Stepanova, M. and Thomas, L. (2002). Survival analysis methods for personal loan data. Operations Research, 50, 277–289. | Lifetime default | Abstract only | Cox model applied to personal loans, for both default and early repayment. | Background |
| 8 | Shumway, T. (2001). Forecasting bankruptcy more accurately: a simple hazard model. J. Business, 74, 101–124. | Lifetime default | Abstract only | Models that use one snapshot per firm are biased. A hazard model uses every firm-year. | About listed companies, so probably not us |
| 9 | Lessmann, S., Baesens, B., Seow, H.-V. and Thomas, L. C. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring. European J. Operational Research, 247, 124–136. | Scorecard | Abstract only | Compares 41 classifiers on 8 credit data sets. Several beat logistic regression. | Supports Armstrong and Sims |
| 10 | Chawla, N. V. et al. (2002). SMOTE: Synthetic minority over-sampling technique. J. Artificial Intelligence Research, 16, 321–357. | Scorecard | Abstract only | Makes extra default records by interpolating between real ones. | Would get round our small number of defaults |
| 11 | Peduzzi, P. et al. (1996). A simulation study of the number of events per variable in logistic regression analysis. J. Clinical Epidemiology, 49, 1373–1379. | Scorecard | Abstract only | Want at least 10 events for every variable in the model. | We have 183 defaults and 12 scorecard inputs, so more than 15 each. We clear the bar for a new model. |
| 12 | DeLong, E. R. et al. (1988). Comparing the areas under two or more correlated ROC curves. Biometrics, 44, 837–845. | Testing | Abstract only | Test for whether one AUC is really higher than another on the same accounts. | Use if we compare scorecards |
| 13 | Hand, D. J. (2009). Measuring classifier performance: a coherent alternative to the area under the ROC curve. Machine Learning, 77, 103–123. | Testing | Abstract only | Argues AUC has a flaw and proposes the H-measure. | Background |

## reading/01\_Armstrong\_Sims\_2026\_boosted\_trees.pdf

[Open the file](inputs/reading/01_Armstrong_Sims_2026_boosted_trees.pdf) · PDF, 144 KB

```
--- page 1 of 4 ---
1
Working Paper 26-07
Boosted Trees for Small-Ticket Lease Default:
Evidence from 38,614 Contracts
Sven Armstrong and Stephanie Sims
Working Paper 26-07  ·  This version: August 2026
Comments welcome. Not yet peer reviewed.
Abstract
Application scorecards in equipment leasing still rest on logistic regression. Using 38,614
small-ticket contracts from a national bank-owned lessor, we show that gradient-boosted trees,
combined with synthetic oversampling of the minority class, raise the area under the ROC curve
from 0.741 to 0.874. At the lessor's existing approval rate, that improvement corresponds to 22 per
cent fewer defaulted dollars. The gain is present in every ticket-size band. We conclude that
lessors who continue to rely on logistic scorecards are leaving a material reduction in credit losses
on the table.
Keywords: credit scoring, machine learning, gradient boosting, class imbalance, equipment finance
1. Introduction
Small-ticket equipment leases are decided quickly, often in minutes and usually from an application, a
guarantor credit file and a commercial bureau score. The models behind those decisions have changed
little in thirty years. A typical scorecard is a logistic regression on ten to fifteen inputs, binned by hand
and reweighted every few years. Meanwhile, a large literature on consumer and corporate lending
reports that ensembles of decision trees rank risk better than logistic regression (Lessmann et al., 2015),
and off-the-shelf software has made such models easy to fit.
Equipment leasing has been slow to follow. One reason is data. Few lessors hold enough defaulted
contracts to train a flexible model, and those that do rarely share them. We were given access to the
booked portfolio of a national lessor that writes through dealers, brokers and bank branches in 46 states.
The portfolio is large enough to compare methods directly and, we believe, broad enough for the results
to be of interest to lessors of all sizes.
Our contribution is threefold. We provide the first large-sample comparison of boosted trees and logistic
regression for small-ticket leases. We show that class imbalance, long regarded as an obstacle, can be
dealt with by synthetic oversampling. And we translate the statistical gain into dollars by holding the
approval rate fixed.
2. Data
The sample consists of all contracts of $5,000 to $250,000 booked between January 2019 and December
2023: 38,614 contracts written to 17,902 lessees. Contracts are followed for 24 months from booking. A
contract is a defaulter if it reaches 60 days past due at any time in that window, whether or not it later
cures. By this definition 2,731 contracts (7.1 per cent) default. Table 1 describes the sample.

--- page 2 of 4 ---
2
Working Paper 26-07
Table 1. Sample description
Non-defaulters
Defaulters
All
Contracts
35,883
2,731
38,614
Mean equipment cost ($)
52,310
47,880
51,997
Mean term (months)
49.2
51.6
49.4
Mean guarantor bureau score
721
688
719
Median years in business
9.0
5.1
8.6
Broker-sourced (%)
21.4
34.9
22.4
Used equipment (%)
27.0
36.2
27.7
Contract-level records supplied by the lessor. Applications that were declined or approved but not booked are not in the file.
Thirty-one variables are available for each contract. They come from the application, the two bureau
files pulled at approval, the equipment record, and the lessor's servicing ledger. Table 2 lists them by
source. Missing values are filled with the median and flagged.
Table 2. Candidate variables by source
Source
No. Variables
Application
9 Cost, term, down payment, years in business, entity type, industry, state, new or used,
transaction channel
Guarantor bureau file
6 Score, revolving utilization, inquiries, oldest trade, derogatories, home ownership
Commercial bureau file
6 Score, trade count, high credit, slow-pay share, liens, months on file
Equipment record
3 Asset class, vendor tenure, vendor loss history
Servicing ledger
7 Worst days past due in months 1–6, number of late fees in months 1–6, payment-date
changes, autopay status, insurance lapses, address changes, calls logged
3. Method
We compare three classifiers. The benchmark is a logistic regression with stepwise selection, which
keeps 14 variables. The second is a random forest (Breiman, 2001) of 500 trees. The third is a
gradient-boosted ensemble (Friedman, 2001) with a maximum depth of five, a learning rate of 0.03 and
early stopping.
Because only one contract in fourteen defaults, a classifier fitted to the raw file tends to favour the
majority class. We therefore apply the synthetic minority oversampling technique (Chawla et al., 2002),
which creates new minority records by interpolating between a defaulter and its nearest defaulting
neighbours, until the two classes are equal in number. The balanced file of 71,766 records was then
divided at random into ten folds. Each model is trained on nine folds and scored on the tenth, and the
results are averaged. The logistic benchmark, which is less sensitive to imbalance, is fitted to the
original file with the same ten-fold design.
Performance is measured by the area under the ROC curve (AUC), the Kolmogorov–Smirnov statistic
and the H-measure (Hand, 2009). Differences in AUC are tested by the method of DeLong et al. (1988).

--- page 3 of 4 ---
3
Working Paper 26-07
4. Results
Table 3. Ten-fold cross-validated performance
Model
AUC
KS
H-measure
Bad rate at 80% approval
Logistic regression
0.741
0.362
0.214
4.3%
Random forest
0.806
0.458
0.318
3.6%
Boosted trees
0.874
0.581
0.447
2.9%
The difference in AUC between boosted trees and logistic regression is 0.133 (p < 0.001).
Table 3 gives the main result. Boosted trees reach an AUC of 0.874 against 0.741 for logistic regression.
Figure 1 shows that the improvement holds at every operating point. Weighted by net investment and
holding approvals at 80 per cent, the boosted model would have avoided 22 per cent of defaulted dollars
relative to the scorecard.
Figure 1. ROC curves, ten-fold cross-validation
Table 4 ranks the variables by their contribution to the boosted model. Early payment behaviour
dominates. Guarantor score and years in business, which lead most scorecards, rank fourth and sixth.
Table 4. Ten most important variables, boosted trees (share of total gain)
Variable
Share Variable
Share
Worst days past due, months 1–6
31.2% Years in business
5.0%
Late fees, months 1–6
14.7% Slow-pay share
4.4%
Payment-date changes
8.9% Transaction channel
3.8%
Guarantor score
7.6% Vendor loss history
3.5%
Commercial score
5.8% Revolving utilization
2.9%
4.1 Predicted and observed default rates
Table 5 groups contracts in the original file by predicted probability from the boosted model. The
ordering is strong. The level of the predicted probabilities reflects the balanced training file, so we
suggest reading the output as a ranking.

--- page 4 of 4 ---
4
Working Paper 26-07
Table 5. Predicted and observed 24-month default rate, by fifth of predicted risk
Fifth
1 (lowest)
2
3
4
5 (highest)
All
Mean predicted
4.1%
11.8%
22.5%
37.9%
68.4%
28.9%
Observed
0.5%
1.4%
3.0%
6.6%
23.9%
7.1%
5. Robustness
We repeated the comparison in several ways. Replacing the 24-month window with 18 or 30 months
changes neither the ordering nor the size of the gain. Excluding vehicles, which have their own bureau
products, lowers all three AUCs by about 0.01. The gain is positive in each of five ticket-size bands, and
largest (0.151) below $25,000.
Following a comment at a conference presentation of an earlier draft, we also refitted both models on
contracts booked to December 2022 using only the 24 variables that do not come from the servicing
ledger, without oversampling, and scored the 6,208 contracts (421 defaulters) booked in 2023. The
boosted model has an AUC of 0.752 and the logistic model 0.744; the standard error of the difference is
0.009. We attribute the smaller gap to the unusual conditions of 2023 and to the shorter training period.
6. Discussion and conclusion
Boosted trees rank small-ticket lease applicants substantially better than the logistic scorecards in
general use. The software is free, training takes minutes, and the inputs are already on file at most
lessors. Class imbalance is not a barrier once synthetic oversampling is used. We see no reason for
lessors, large or small, to delay.
Some limits should be noted. Our sample comes from one lessor. Declined applications are not
observed. We have not studied how adverse-action reasons would be drawn from a boosted model, and
leave this to future work.
References
Breiman, L. (2001). Random forests. Machine Learning, 45, 5–32.
Chawla, N. V., Bowyer, K. W., Hall, L. O. and Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority
over-sampling technique. Journal of Artificial Intelligence Research, 16, 321–357.
DeLong, E. R., DeLong, D. M. and Clarke-Pearson, D. L. (1988). Comparing the areas under two or more
correlated receiver operating characteristic curves: a nonparametric approach. Biometrics, 44, 837–845.
Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. Annals of Statistics, 29,
1189–1232.
Hand, D. J. (2009). Measuring classifier performance: a coherent alternative to the area under the ROC curve.
Machine Learning, 77, 103–123.
Lessmann, S., Baesens, B., Seow, H.-V. and Thomas, L. C. (2015). Benchmarking state-of-the-art classification
algorithms for credit scoring: an update of research. European Journal of Operational Research, 247, 124–136.
```

## reading/02\_LedgerPeak\_lifetime\_PD\_white\_paper.pdf

[Open the file](inputs/reading/02_LedgerPeak_lifetime_PD_white_paper.pdf) · PDF, 102 KB

```
--- page 1 of 2 ---
LedgerPeak Analytics
White paper LP-114  |  May 2026
© 2026 LedgerPeak Analytics
1
Lifetime PD in an afternoon
How survival curves replace the static default rate for small lenders and lessors
Carl Mason, Director of Credit Modeling
The problem with counting
Ask a small lender for its lifetime default rate and you will usually get a simple count: defaults to date,
divided by accounts booked to date. It is easy to explain and wrong for a simple reason. Many of those
accounts are still open. An account booked three months ago has had three months in which to default,
yet it carries the same weight in the denominator as one that has run its full course. The faster you are
growing, the more the simple count flatters you.
Under the current expected credit loss standard (ASC 326), an allowance must cover losses over the
remaining life of the asset. A default rate that is too low goes straight through to an allowance that is too
low.
The fix has been around since 1958
Medical researchers face the same question whenever a trial ends before every patient has recovered or
died. Their answer is the Kaplan–Meier estimator (Kaplan and Meier, 1958). Accounts are lined up by
months since booking. In each month, defaults are divided by the number of accounts still being
observed. The survival probabilities are multiplied together, and one minus the result is the cumulative
default rate.
The beauty of the method is that accounts need not be followed to the end. An account that stops being
observed is simply censored: it counts in the denominator for as long as it was there and then drops out.
No information is thrown away, and none is invented.
Setting up your file
You need one row per account and three dates: booking, default (if any) and the date the account left the
book or the date of the file. Then assign each account one of two outcomes.
Outcome
Accounts
Code
Event
Default by your own definition
1
Censored
Everything else: still open, paid at maturity, paid early, traded up,
sold, insurance settlement
0
Clients often ask whether early payoffs need special handling. They do not. An account that pays off in
month 20 has told you everything it can about the first 20 months and nothing about month 21 onward.
Treating it as censored is the neutral choice.
Worked example
A Midwestern lessor with 1,904 contracts and 112 defaults had been using a simple rate of 5.9 per cent.
Roughly 40 per cent of its contracts were still open and a further third had been bought out early. The
LedgerPeak curve gave a lifetime PD at month 72 of 12.4 per cent, more than twice the rate in use
(Figure 1).

--- page 2 of 2 ---
LedgerPeak Analytics
White paper LP-114  |  May 2026
© 2026 LedgerPeak Analytics
2
Figure 1. Simple rate and survival-curve lifetime PD, client example
From curve to allowance
Once you have the curve, the last step is short. Read off the cumulative default rate at your longest
contract term and use it in place of the old rate:
Allowance = outstanding balance × lifetime PD × loss given default
For the lessor above, the allowance rose from $571,000 to $1.2 million. Its auditors welcomed the
change, and its bank group raised no objection.
Why lenders choose LedgerPeak
•  Excel template, no statistical software to learn
•  Curves by product, vendor, region or risk grade
•  Quarterly refresh in under an hour
•  Used by more than 40 community lenders and independent lessors
The template is free for a 60-day trial. An annual license with support is $18,500. To arrange a call, reply
to the message that brought you this paper.
Reference
Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from incomplete observations. Journal of the American Statistical
Association, 53, 457–481.
```

## reading/03\_Green\_Adams\_2023\_default\_and\_early\_buyout.pdf

[Open the file](inputs/reading/03_Green_Adams_2023_default_and_early_buyout.pdf) · PDF, 118 KB

```
--- page 1 of 2 ---
Review of Asset-Based Credit, vol. 31, no. 2 (2023), pp. 118–119
118
Default and Early Buyout as Competing Outcomes
in Equipment Leases
Maria Green and Larry Adams
Received March 2022; accepted January 2023
Abstract. Lessors often estimate lifetime default from survival curves in which contracts bought out early are
treated as censored. Using 6,412 contracts from an independent lessor, we show that this practice overstates
cumulative default because a contract that has been bought out can no longer default. At 60 months the conventional
curve gives 13.3 per cent and the cumulative incidence function 11.4 per cent. The gap widens with age and is
largest where buyouts are most frequent. We also estimate how application characteristics relate to each outcome
and find that some of them act mainly by changing the rate of early buyout.
1. Introduction
Time-to-default models have been used in credit risk for
more than two decades (Banasik et al., 1999; Stepanova and
Thomas, 2002). Their appeal is plain. They use contracts that
are still open, they say when default happens as well as
whether, and they connect naturally to expected loss over the
life of a contract.
Equipment leases raise a difficulty that most applications
pass over. Contracts end for reasons other than default. A
growing business replaces its machine after three years and
asks for a buyout quote. Another trades up to a larger unit and
the old contract is closed. In the portfolio studied here, more
than three and a half times as many contracts ended in early
buyout as in default.
The usual approach treats buyouts as censored. The
Kaplan–Meier estimator then answers a hypothetical
question: how many contracts would default if early buyout
did not exist? A lessor setting a loss allowance needs the
answer to a different question: how many contracts will
default, given that many will be bought out first? This paper
measures the gap between those two answers.
2. Data
The data are the full contract history of an independent
lessor of construction, landscaping and material-handling
equipment. The lessor offers a single standard product, a
60-month full-payout lease. We use all 6,412 contracts
booked from January 2012 to December 2019 and follow
each from its booking month to default, buyout, the end of its
term or December 2020, whichever comes first. The lessor's
servicing records begin in 2009, so every contract in the
sample is observed from its first month.
Default is the first date a contract is placed on non-accrual,
which the lessor does at 90 days past due. Early buyout
includes payoffs at the lessee's request, trade-ups and
total-loss insurance settlements. Table 1 shows how the
contracts ended.
Table 1. Contract outcomes to December 2020
Outcome
Contracts
Share, %
Default
656
10.2
Early buyout
2,398
37.4
Reached month 60
1,267
19.8
Open at end of study
2,091
32.6
All
6,412
100.0
3. Method
Let T be the number of months from booking to the first
event and D the type of event, with D = 1 for default and D =
2 for early buyout. The cumulative incidence of default is the
probability that default occurs by month t as the first event.
We estimate it with the standard nonparametric estimator for
competing risks. Contracts open at the end of the study, and
contracts that reach month 60, are censored.
For comparison we compute one minus the Kaplan–Meier
estimate with buyouts treated as censored. The two coincide
only if no contract is bought out before the last default.
To relate application characteristics to outcomes we fit the
proportional subdistribution hazards model of Fine and Gray
(1999). Cause-specific Cox models are reported alongside.
Standard errors allow for repeated contracts with the same
lessee.
4. Results
4.1 Cumulative default
Table 2. Estimated cumulative default, per cent
Month
At risk
1 – KM
Cumulative
incidence
Buyout
12
6,092
2.9
2.9
3.2
24
4,406
8.5
8.0
14.7
36
2,959
11.1
10.1
28.4
48
2,016
12.6
11.0
39.1
60
1,296
13.3
11.4
48.7
Buyout is the cumulative incidence of early buyout.

--- page 2 of 2 ---
Green and Adams
119
Figure 1. Cumulative default by two estimators
Table 2 and Figure 1 compare the two estimates. They are
close in the first year, when few contracts are bought out. By
month 36 the conventional estimate is 11.1 per cent against
10.1 per cent, and by month 60 it is 13.3 against 11.4. The
overstatement at 60 months is 17 per cent of the correct
figure.
Both curves rise fastest between months 9 and 30. Default
is rare in the first few months, when lessees have only just
passed a credit check, and becomes rare again once a contract
has been paid down and the equipment is worth more than the
balance.
The size of the gap depends on how often contracts are
bought out. Among construction contracts, where half are
bought out by month 45, the overstatement is 24 per cent.
Among material-handling contracts, where buyouts are fewer,
it is 11 per cent.
4.2 Application characteristics
Table 3. Hazard ratios for application characteristics
Fine–Gray,
default
Cause-specific,
default
Cause-specific,
buyout
Guarantor score
(+40 points)
0.71 (.03)
0.69 (.03)
1.08 (.02)
Years in business
(doubling)
0.84 (.03)
0.82 (.03)
1.05 (.02)
Bank balance
(doubling)
0.83 (.02)
0.97 (.03)
1.46 (.02)
Broker-sourced
1.58 (.14)
1.36 (.12)
0.71 (.04)
Used equipment
1.21 (.11)
1.19 (.11)
0.97 (.04)
Standard errors in brackets, clustered by lessee. 6,412 contracts; 656 defaults
among 538 lessees.
Table 3 reports the regression results. Guarantor score and
years in business have similar ratios in the first two columns.
Bank balance does not. Its subdistribution hazard ratio is
0.83, and its cause-specific ratio for default is 0.97 and not
distinguishable from one. Lessees with large balances buy out
much sooner. The broker effect is also larger in the first
column than in the second, because brokered contracts are
bought out less often.
5. Discussion
The results have a direct bearing on loss allowances. A
lessor that reads its lifetime default rate from a conventional
survival curve will reserve for defaults that cannot occur. The
correction is simple and needs no data beyond what is
required for the conventional curve: the date and the type of
each contract's ending.
We recommend the cumulative incidence function to any
lessor with a material share of early buyouts. For models with
application characteristics, the Fine–Gray model gives
predicted cumulative default directly, which makes it
convenient for applied work.
Our data have limits. They cover one lessor and one
product. The period ends in 2020 and includes the payment
holidays granted that spring. A contract that received a
holiday was not placed on non-accrual during it, and a few
defaults may therefore be recorded late.
References
Banasik, J., Crook, J. N. and Thomas, L. C. (1999). Not if but when
will borrowers default. Journal of the Operational Research
Society, 50, 1185–1190.
Fine, J. P. and Gray, R. J. (1999). A proportional hazards model for
the subdistribution of a competing risk. Journal of the American
Statistical Association, 94, 496–509.
Kaplan, E. L. and Meier, P. (1958). Nonparametric estimation from
incomplete observations. Journal of the American Statistical
Association, 53, 457–481.
Stepanova, M. and Thomas, L. (2002). Survival analysis methods for
personal loan data. Operations Research, 50, 277–289.
```
