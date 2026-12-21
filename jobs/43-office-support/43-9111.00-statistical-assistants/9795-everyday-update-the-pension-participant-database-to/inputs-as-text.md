# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTS\_Database\_Procedures.docx

[Open the file](inputs/CTS_Database_Procedures.docx) · Word document, 39 KB

#### CTS Participant Database: Annual Update Procedures

Farragut Benefit Consultants. Client: Chesapeake Tile & Stone Trades Pension Fund (CTS). Maintained by Jean Esposito. Revised June 2025.

##### 1. What the database is for

The database holds one record for every participant, survivor and alternate payee, open or closed, since the May 2019 conversion. The May 1 valuation is run from it. We hold no names or Social Security numbers; everything runs on the Fund number. The Fund and the bank show the number without our "E".

| **Tab**         | **Contents**                                                                                                                                          |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Participants    | One row per record, as of the valuation date.                                                                                                         |
| Service         | One row per person per plan year with hours, from PYE 2016. Earlier years are in the archive, but are included in VestYrs, BenCredits and AccruedBen. |
| Source Register | Every file received and posted.                                                                                                                       |
| Change Log      | Every status change and correction since 2020.                                                                                                        |
| Open Items      | Questions out to the Fund office and their answers.                                                                                                   |
| Recon 2025      | Last year's reconciliation. Add a new tab each year and keep the old one.                                                                             |
| Codes           | Status, payment form and record number codes.                                                                                                         |

##### 2. Plan rules used in posting

| **Rule**        | **Detail**                                                                                                                                                                                         |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Plan year       | May 1 to April 30, named by the year it ends (PYE).                                                                                                                                                |
| Vesting year    | 750 or more hours in the plan year.                                                                                                                                                                |
| Benefit credit  | 0.1 for each full 150 hours, up to 1.0 a year. None in a year under 375 hours.                                                                                                                     |
| Accrued benefit | Monthly. Credit for the year times that year's rate: \$88.00 for PYE 2023 and later.                                                                                                               |
| One-year break  | Fewer than 375 hours in the plan year.                                                                                                                                                             |
| Vested          | 5 vesting years. An active participant is also vested on reaching age 65 if at least five years have passed since EntryDate.                                                                       |
| Forfeiture      | A participant who is not vested forfeits at the fifth consecutive one-year break.                                                                                                                  |
| Participation   | A new employee becomes a participant with the first plan year of 375 or more hours. EntryDate is the first day of that plan year. Until then the Fund office holds the hours and we add no record. |

##### 3. Order of posting

1.  Register the files. Give each the next CTS-year number in order of receipt.

2.  Post the Fund office's corrections first: duplicate numbers, prior-year hours, birth dates. Where prior-year hours change, redo that year's VestYr and BenCredit, the totals on Participants, and the status the person should have had last year.

3.  Post the annual hours. Add up each person's lines from all employers, including reciprocity and adjustment lines, and add one Service row. Update VestYrs, BenCredits and AccruedBen. Compare DOB and sex with ours as you match.

4.  Run the break test on everyone who is A, IN or TV, including those with no hours. Leave out anyone who retired, died or was cashed out in the year. Their status comes from the next step.

5.  Post pensions, survivor and alternate payee records, deaths, cash-outs and other endings.

6.  Bring Open Items and the Change Log up to date, then do the reconciliation.

##### 4. Break test

| **Status now** | **375 hours or more**                              | **Under 375 hours**                             |
|----------------|----------------------------------------------------|-------------------------------------------------|
| A              | Stays A.                                           | TV if vested, otherwise IN with ConsecBreaks 1. |
| IN             | A. ConsecBreaks back to 0; earlier service stands. | Add 1 to ConsecBreaks. At 5, XF.                |
| TV             | A. Earlier service stands.                         | Stays TV.                                       |

##### 5. Field rules

| **Field**             | **Rule**                                                                                                                                                                                                                                              |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| StatusDate            | A: first day of the plan year in which the current run of active years began. IN, TV and XF: last day of the plan year of the break (IN and TV: the first one). R, D, B, AP: date payment began. XD, XC, XE: date of the event. XM: date you post it. |
| ConsecBreaks          | Kept for A (always 0) and IN. Blank for other open statuses.                                                                                                                                                                                          |
| AccruedBen            | Kept for A, IN and TV. Clear it when a pension begins; MonthlyPension takes over.                                                                                                                                                                     |
| Pension fields        | PensionStart, PayForm, MonthlyPension, CertainEnd, SpouseSex and SpouseDOB, from the bank report.                                                                                                                                                     |
| Survivors             | New row, participant's number plus "-B", with LinkID the participant. PayForm SURV, or CERT for the rest of a certain period. VestYrs, BenCredits and AccruedBen stay blank.                                                                          |
| Alternate payees      | The same, with "-Q" and PayForm QDRO.                                                                                                                                                                                                                 |
| Pensioners with hours | Add the Service row with VestYr and BenCredit 0. Nothing else changes. The bank sends any recalculated amount.                                                                                                                                        |
| Duplicate numbers     | Keep the earlier number. Move the Service rows to it and redo its totals. Close the later record as XM with LinkID the number kept. If the later number was never in our database, just post its hours to the number kept.                            |
| LastSource            | RefNo of the last file posted to the record.                                                                                                                                                                                                          |
| Closed records        | Never delete one. Change the status and leave the other fields as they were.                                                                                                                                                                          |

##### 6. Change Log

One line for each new record, each status change, and each correction or change to DOB, sex, prior-year hours, spouse data or a pension in pay. For prior-year hours use the field name "Hours PYE" and the year. Routine annual hours, credits and break counts are not logged; the Service tab is their record. Number from 001 each year.

##### 7. Open Items

If an incoming DOB or sex disagrees with ours and the Fund has not confirmed which is right, leave ours alone and open an item. Open one for anything missing that the valuation needs. Close items with the answer and the RefNo of the file that gave it. Number OI-year-01 onward.

##### 8. Reconciliation

Use last year's layout. Start from last year's count as reported and move each person once, from status last year to status this year. For example, someone who was active last May, retired in August and died in February is one death out of column A.

| **Line**                   | **Use it for**                                                                                         |
|----------------------------|--------------------------------------------------------------------------------------------------------|
| 2 Data corrections         | A status that was wrong last year. Move the person to the right status here, then carry on from there. |
| 3 Duplicate numbers merged | The later number, out of the status it held.                                                           |
| 5 Returned to covered work | IN or TV to A.                                                                                         |
| 6 and 7 Left covered work  | A to TV, A to IN.                                                                                      |
| 11 Died                    | Any open status, including pensioners and survivors. The survivor's new record goes on line 12.        |

Line 16 must equal the open records on Participants, by status. Pensions in pay must agree with the bank in number and monthly amount. Hours posted to Service plus hours held by the Fund office must equal the hours file.

##### 9. File names and retention

Save the updated database as CTS_Participant_Database\_ followed by the valuation date (YYYY-MM-DD). Never save over last year's. Source files keep the name they arrived with. Keep them until December 31 of the seventh year after the plan year ends. In the Source Register, Records is the number of lines or items in the file, and ControlTotal is the total hours for an hours file.

## CTS\_Fund\_Office\_Letter\_2026-08-05.docx

[Open the file](inputs/CTS_Fund_Office_Letter_2026-08-05.docx) · Word document, 38 KB

**Chesapeake Tile & Stone Trades Pension Fund**

Fund Office, 7416 Ardwick Trade Court, Suite 210, Landover, MD 20785

August 5, 2026

Farragut Benefit Consultants  
Attn: Wei Guzman  
1612 I Street NW, Suite 500  
Washington, DC 20006

Re: Record changes for the plan year ended April 30, 2026

Dear Wei,

Here is our list for the year, to go with the hours file sent on August 4. The hours file has 682 lines and 427,263.0 hours. The numbers below are Fund numbers, as in the hours file. Thank you for the questions from last summer; the answers are included.

##### A. Members with two numbers

| **Item** | **Keep** | **Retire** | **Notes**                                                                                                                              |
|----------|----------|------------|----------------------------------------------------------------------------------------------------------------------------------------|
| 1        | 03021    | 03623      | Same person. A second number was given in error on return to work in 2024. All hours since then were reported under the second number. |
| 2        | 03410    | 03785      | Same person. The second number was assigned in error during the year and appears only in this year's hours file.                       |

##### B. Hours for the year ended April 30, 2025, corrected by payroll audit

| **Item** | **Fund no.** | **Employer audited**       | **Hours reported** | **Correct total hours** |
|----------|--------------|----------------------------|--------------------|-------------------------|
| 3        | 03479        | Dominion Tile Contractors  | 291                | 655                     |
| 4        | 03260        | Dominion Tile Contractors  | 682                | 794                     |
| 5        | 02583        | Dominion Tile Contractors  | 1,088              | 1,262                   |
| 6        | 01811        | Fort Meade Flooring & Tile | 1,313              | 1,509                   |

Both figures are the member's total for the year from all employers. This year's hours file is not affected.

##### C. Birth dates

| **Item** | **Fund no.**   | **Correct birth date** | **Proof**                  |
|----------|----------------|------------------------|----------------------------|
| 7        | 02875          | 10/01/1985             | Birth certificate          |
| 8        | 03049          | 11/06/1983             | Passport                   |
| 9        | 00148          | 07/26/1954             | Birth certificate          |
| 10       | 01164 (spouse) | 10/30/1953             | Spouse's birth certificate |

##### D. Deaths before pension

| **Item** | **Fund no.** | **Date of death** | **Survivor benefit**                    |
|----------|--------------|-------------------|-----------------------------------------|
| 11       | 02265        | 06/16/2025        | Surviving spouse, paid through the bank |
| 12       | 03401        | 11/27/2025        | None payable                            |
| 13       | 01453        | 02/28/2026        | None payable                            |
| 14       | 02177        | 03/01/2026        | Surviving spouse, paid through the bank |

##### E. Lump-sum cash-outs

| **Item** | **Fund no.** | **Date paid** | **Amount**  |
|----------|--------------|---------------|-------------|
| 15       | 03291        | 10/06/2025    | \$7,731.42  |
| 16       | 03344        | 10/24/2025    | \$6,318.59  |
| 17       | 03017        | 02/04/2026    | \$13,230.53 |

These members elected payment in full and have no further benefit.

##### F. Still looking

You asked for the sex of 02379. The enrollment card is missing and we have written to the member. I will let you know.

With thanks for your help,

Timothy Khoury  
Fund Administrator  
tkhoury@ctstradesfund.org

## CTS\_Hours\_PYE2026.csv

[Open the file](inputs/CTS_Hours_PYE2026.csv) · CSV table, 53 KB

| PYE | ER\_NO | ER\_NAME | FUND\_NO | DOB | SEX | FIRST\_MO | LAST\_MO | HOURS |
|---|---|---|---|---|---|---|---|---|
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 00945 | 07/26/1967 | M | 11/2025 | 03/2026 | 795 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 01813 | 11/15/1966 | M | 07/2025 | 01/2026 | 304 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 01859 | 04/10/1973 | M | 09/2025 | 04/2026 | 964 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 01993 | 12/22/1965 | M | 08/2025 | 08/2025 | 144 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02025 | 04/14/1975 | M | 01/2026 | 03/2026 | 423.5 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02120 | 08/09/1977 | M | 02/2026 | 03/2026 | 335 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02289 | 08/21/1986 | M | 06/2025 | 12/2025 | 375 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02309 | 12/02/1979 | M | 11/2025 | 04/2026 | 604 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02359 | 08/20/1984 | M | 05/2025 | 02/2026 | 1333 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02441 | 07/29/1988 | M | 05/2025 | 10/2025 | 569 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02566 | 07/06/1974 | M | 04/2026 | 04/2026 | 172 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02576 | 03/22/1987 | M | 12/2025 | 04/2026 | 912 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02580 | 06/30/1961 | M | 05/2025 | 07/2025 | 459 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02753 | 07/22/1972 | M | 09/2025 | 03/2026 | 817 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02805 | 09/08/1985 | M | 07/2025 | 02/2026 | 962 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02828 | 01/17/1989 | M | 05/2025 | 12/2025 | 1306 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02877 | 07/16/1987 | M | 09/2025 | 03/2026 | 296 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 02923 | 09/12/1972 | M | 09/2025 | 04/2026 | 1513 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03035 | 08/15/1984 | M | 01/2026 | 03/2026 | 496 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03115 | 08/09/1976 | M | 05/2025 | 01/2026 | 410 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03126 | 08/19/1985 | M | 05/2025 | 04/2026 | 2539 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03136 | 08/01/1984 | M | 10/2025 | 04/2026 | 1262 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03179 | 07/16/1991 | F | 10/2025 | 01/2026 | 566 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03262 | 06/11/1991 | M | 09/2025 | 02/2026 | 163 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03313 | 06/05/1992 | M | 06/2025 | 04/2026 | 97 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03366 | 10/28/1986 | M | 02/2026 | 03/2026 | 261 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03397 | 06/21/2000 | M | 06/2025 | 03/2026 | 805 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03421 | 08/30/1986 | M | 09/2025 | 04/2026 | 1288 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03462 | 10/13/1981 | M | 05/2025 | 02/2026 | 1720 |
| 04/30/2026 | 104 | Anacostia Tile &amp; Marble Co | 03636 | 07/08/1993 | M | 01/2026 | 04/2026 | 515 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 00725 | 12/01/1961 | M | 08/2025 | 03/2026 | 96 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 01372 | 08/16/1971 | M | 01/2026 | 03/2026 | 432 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02035 | 05/09/1974 | F | 01/2026 | 04/2026 | 565 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02186 | 07/18/1968 | M | 10/2025 | 04/2026 | 677 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02251 | 03/25/1987 | M | 05/2025 | 12/2025 | 1105 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02289 | 08/21/1986 | M | 03/2026 | 04/2026 | 218 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02596 | 03/30/1976 | M | 12/2025 | 04/2026 | 590 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02809 | 04/06/1982 | M | 07/2025 | 02/2026 | 1372 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02945 | 01/01/1986 | M | 06/2025 | 03/2026 | 1079 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02964 | 09/01/1994 | M | 07/2025 | 03/2026 | 1420 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 02988 | 07/14/1993 | M | 06/2025 | 04/2026 | 960 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03001 | 03/28/1992 | M | 05/2025 | 01/2026 | 349 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03072 | 05/25/1981 | M | 08/2025 | 01/2026 | 494 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03131 | 02/03/1975 | M | 09/2025 | 02/2026 | 887 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03139 | 08/31/1988 | M | 10/2025 | 03/2026 | 666 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03286 | 02/20/1984 | M | 07/2025 | 04/2026 | 1208 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03354 | 07/06/1993 | M | 07/2025 | 02/2026 | 381 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03397 | 06/21/2000 | M | 06/2025 | 09/2025 | 341 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03498 | 11/13/2001 | M | 06/2025 | 04/2026 | 1891 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03705 | 04/03/1999 | F | 05/2025 | 12/2025 | 174 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03756 | 04/13/2006 | M | 06/2025 | 10/2025 | 628 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03757 | 12/23/1995 | M | 08/2025 | 01/2026 | 165 |
| 04/30/2026 | 109 | Belair Stone Setting Inc | 03768 | 04/14/1992 | M | 11/2025 | 04/2026 | 118 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 01080 | 03/22/1962 | M | 07/2025 | 11/2025 | 714 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 01785 | 11/19/1967 | M | 01/2026 | 04/2026 | 673 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 01949 | 04/09/1973 | M | 12/2025 | 04/2026 | 812 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 02120 | 08/09/1977 | M | 10/2025 | 12/2025 | 339 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 02237 | 01/15/1964 | M | 10/2025 | 04/2026 | 740 |
| 04/30/2026 | 112 | Calvert Terrazzo Corp | 02566 | 07/06/1974 | M | 10/2025 | 01/2026 | 217 |

… (623 more rows in the original file)

## CTS\_Participant\_Database\_2025-05-01.xlsx

[Open the file](inputs/CTS_Participant_Database_2025-05-01.xlsx) · Excel workbook, 212 KB

**Sheet: Participants**

| RecordID | Sex | DOB | EntryDate | Status | StatusDate | VestYrs | BenCredits | ConsecBreaks | AccruedBen | PensionStart | PayForm | MonthlyPension | CertainEnd | SpouseSex | SpouseDOB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E00003-B | F | 1948-08-09 |   | B | 2017-04-01 |   |   |   |   | 2017-04-01 | SURV | 620.1 |   |   |   |
| E00005 | M | 1955-04-16 | 1982-05-01 | R | 2017-09-01 | 31 | 19.2 |   |   | 2017-09-01 | JS50 | 970.92 |   | F | 1954-09-01 |
| E00009 | M | 1941-01-06 | 1979-05-01 | R | 1999-10-01 | 18 | 11.5 |   |   | 1999-10-01 | SLA | 481.39 |   |   |   |
| E00010 | M | 1941-07-28 | 1975-05-01 | R | 2004-06-01 | 19 | 15.1 |   |   | 2004-06-01 | C10 | 749.87 | 2014-06-01 |   |   |
| E00014 | M | 1960-03-05 | 1981-05-01 | R | 2019-06-01 | 38 | 32.7 |   |   | 2019-06-01 | SLA | 1578.15 |   |   |   |
| E00018 | M | 1958-08-20 | 1980-05-01 | R | 2025-05-01 | 7 | 5.7 |   |   | 2025-05-01 | SLA | 296.4 |   |   |   |
| E00023 | F | 1957-03-23 | 1981-05-01 | R | 2013-08-01 | 32 | 24 |   |   | 2013-08-01 | SLA | 880.19 |   |   |   |
| E00024-Q | F | 1931-08-14 |   | AP | 1998-11-01 |   |   |   |   | 1998-11-01 | QDRO | 425.88 |   |   |   |
| E00030 | F | 1927-07-22 | 1975-05-01 | XD | 2021-08-13 | 12 | 8.4 |   |   | 1989-06-01 | C10 | 415.06 | 1999-06-01 |   |   |
| E00032 | M | 1955-07-26 | 1982-05-01 | R | 2018-05-01 | 5 | 3.4 |   |   | 2018-05-01 | JS100 | 146.74 |   | F | 1954-09-14 |
| E00033 | M | 1949-02-09 | 1970-05-01 | R | 2010-08-01 | 23 | 18.3 |   |   | 2010-08-01 | JS50 | 830.75 |   | F | 1951-03-07 |
| E00035 | M | 1941-06-18 | 1964-05-01 | XD | 2020-02-04 | 28 | 22.2 |   |   | 2006-02-01 | JS100 | 958.15 |   | F | 1946-07-03 |
| E00035-B | F | 1946-07-03 |   | B | 2020-03-01 |   |   |   |   | 2020-03-01 | SURV | 958.15 |   |   |   |
| E00036-B | F | 1935-09-09 |   | XD | 2020-01-25 |   |   |   |   | 2014-10-01 | SURV | 222.3 |   |   |   |
| E00040 | M | 1937-12-15 | 1984-05-01 | R | 1999-11-01 | 13 | 9.3 |   |   | 1999-11-01 | JS50 | 433.06 |   | F | 1936-07-23 |
| E00043-B | F | 1989-08-19 |   | XE | 2022-06-01 |   |   |   |   | 2017-10-01 | CERT | 488.75 | 2022-06-01 |   |   |
| E00045 | M | 1960-10-07 | 1981-05-01 | TV | 1990-04-30 | 5 | 3.9 |   | 202.8 |   |   |   |   |   |   |
| E00050 | M | 1957-02-12 | 1981-05-01 | R | 2014-04-01 | 12 | 8 |   |   | 2014-04-01 | JS50 | 265.82 |   | F | 1952-06-13 |
| E00054-B | F | 1943-02-13 |   | B | 2018-06-01 |   |   |   |   | 2018-06-01 | SURV | 343.77 |   |   |   |
| E00060-B | F | 1923-09-20 |   | XD | 2019-10-10 |   |   |   |   | 2014-08-01 | SURV | 802.78 |   |   |   |
| E00062 | M | 1960-08-10 | 1982-05-01 | D | 2012-09-01 | 23 | 15.7 |   |   | 2012-09-01 | C10 | 819.77 | 2022-09-01 |   |   |
| E00064 | M | 1933-03-03 | 1980-05-01 | XD | 2020-01-07 | 21 | 18 |   |   | 2001-03-01 | SLA | 936 |   |   |   |
| E00067-B | F | 1940-08-19 |   | XD | 2022-03-11 |   |   |   |   | 1987-06-01 | SURV | 58.36 |   |   |   |
| E00068 | M | 1953-07-13 | 1974-05-01 | D | 1997-10-01 | 24 | 21.7 |   |   | 1997-10-01 | C10 | 1077.62 | 2007-10-01 |   |   |
| E00071 | M | 1952-11-21 | 1980-05-01 | R | 2014-11-01 | 5 | 4.4 |   |   | 2014-11-01 | C10 | 218.5 | 2024-11-01 |   |   |
| E00073-B | M | 1953-11-13 |   | B | 2014-07-01 |   |   |   |   | 2014-07-01 | SURV | 435.86 |   |   |   |
| E00075-B | F | 1951-03-19 |   | B | 2010-08-01 |   |   |   |   | 2010-08-01 | SURV | 412.24 |   |   |   |
| E00085 | M | 1947-08-04 | 1972-05-01 | XD | 2020-12-11 | 27 | 20.5 |   |   | 2002-09-01 | C10 | 595.55 | 2012-09-01 |   |   |
| E00090 | M | 1931-08-24 | 1960-05-01 | R | 1997-02-01 | 37 | 33.3 |   |   | 1997-02-01 | JS75 | 1497.83 |   | F | 1930-10-18 |
| E00091-B | F | 1956-06-13 |   | B | 2003-05-01 |   |   |   |   | 2003-05-01 | SURV | 161.51 |   |   |   |
| E00094 | M | 1955-02-25 | 1982-05-01 | XD | 2023-03-17 | 9 | 7.9 |   |   | 2020-09-01 | SLA | 410.8 |   |   |   |
| E00097 | M | 1948-11-26 | 1974-05-01 | R | 2012-05-01 | 18 | 11.6 |   |   | 2012-05-01 | JS50 | 542.88 |   | F | 1949-01-19 |
| E00099 | M | 1944-12-12 | 1981-05-01 | R | 2009-07-01 | 7 | 5.3 |   |   | 2009-07-01 | C10 | 263.2 | 2019-07-01 |   |   |
| E00103-B | F | 1951-03-21 |   | B | 2013-01-01 |   |   |   |   | 2013-01-01 | SURV | 536.82 |   |   |   |
| E00107-B | F | 1959-10-25 |   | B | 2011-07-01 |   |   |   |   | 2011-07-01 | SURV | 267.16 |   |   |   |
| E00113-B | F | 1949-10-11 |   | B | 2006-04-01 |   |   |   |   | 2006-04-01 | SURV | 307.53 |   |   |   |
| E00117 | M | 1960-08-02 | 1983-05-01 | TV | 2010-04-30 | 12 | 8.5 |   | 467.2 |   |   |   |   |   |   |
| E00124 | M | 1951-04-18 | 1983-05-01 | R | 2008-05-01 | 22 | 15.4 |   |   | 2008-05-01 | SLA | 584.02 |   |   |   |
| E00134 | M | 1955-08-21 | 1977-05-01 | R | 2016-12-01 | 22 | 15.9 |   |   | 2016-12-01 | JS50 | 714.36 |   | F | 1961-09-29 |
| E00135-B | F | 1936-10-15 |   | XD | 2025-04-02 |   |   |   |   | 2002-08-01 | SURV | 327.6 |   |   |   |
| E00141 | M | 1954-11-09 | 1977-05-01 | R | 2013-01-01 | 20 | 17.8 |   |   | 2013-01-01 | SLA | 712.71 |   |   |   |
| E00143 | M | 1936-03-31 | 1978-05-01 | R | 1992-08-01 | 14 | 12.8 |   |   | 1992-08-01 | JS75 | 382.87 |   | F | 1941-04-03 |
| E00147 | M | 1930-03-17 | 1967-05-01 | XD | 2023-06-10 | 24 | 16.7 |   |   | 1991-08-01 | JS50 | 754.21 |   | F | 1934-04-21 |
| E00147-B | F | 1934-04-21 |   | XD | 2024-10-23 |   |   |   |   | 2023-07-01 | SURV | 377.11 |   |   |   |
| E00148 | M | 1954-07-20 | 1978-05-01 | R | 2015-04-01 | 35 | 22.6 |   |   | 2015-04-01 | SLA | 1149.22 |   |   |   |
| E00153 | M | 1933-10-11 | 1984-05-01 | XD | 2023-12-11 | 19 | 16.8 |   |   | 2003-05-01 | JS50 | 786.24 |   | F | 1936-02-24 |
| E00153-B | F | 1936-02-24 |   | B | 2024-01-01 |   |   |   |   | 2024-01-01 | SURV | 393.12 |   |   |   |
| E00154 | M | 1946-07-19 | 1967-05-01 | XD | 2020-02-08 | 37 | 27.2 |   |   | 2004-08-01 | C10 | 1033.33 | 2014-08-01 |   |   |
| E00157-B | F | 1941-11-20 |   | B | 2011-12-01 |   |   |   |   | 2011-12-01 | SURV | 285.48 |   |   |   |
| E00160-B | F | 1955-05-22 |   | B | 2018-03-01 |   |   |   |   | 2018-03-01 | SURV | 526.27 |   |   |   |
| E00162-B | F | 1934-06-27 |   | XD | 2022-03-27 |   |   |   |   | 2011-04-01 | SURV | 243.36 |   |   |   |
| E00165 | M | 1953-01-13 | 1974-05-01 | R | 2013-03-01 | 18 | 13.6 |   |   | 2013-03-01 | JS75 | 550.9 |   | F | 1960-07-28 |
| E00170 | M | 1943-07-01 | 1971-05-01 | R | 2017-05-01 | 45 | 37.4 |   |   | 2017-05-01 | SLA | 2070.8 |   |   |   |
| E00171-B | F | 1931-04-25 |   | XD | 2019-12-12 |   |   |   |   | 2006-02-01 | SURV | 732.42 |   |   |   |
| E00173 | M | 1959-02-03 | 1980-05-01 | R | 2021-06-01 | 5 | 3.5 |   |   | 2021-06-01 | JS50 | 163.8 |   | F | 1963-07-31 |
| E00175-B | F | 1921-09-07 |   | XD | 2022-03-22 |   |   |   |   | 2014-02-01 | SURV | 320.72 |   |   |   |
| E00179 | F | 1944-02-29 | 1971-05-01 | R | 2005-12-01 | 35 | 24.4 |   |   | 2005-12-01 | SLA | 1262.05 |   |   |   |
| E00183 | M | 1932-03-22 | 1963-05-01 | R | 1987-01-01 | 24 | 16.5 |   |   | 1987-01-01 | JS50 | 440.15 |   | F | 1935-07-29 |
| E00191 | M | 1954-02-19 | 1982-05-01 | R | 2015-08-01 | 8 | 6.8 |   |   | 2015-08-01 | JS50 | 308.69 |   | F | 1960-01-24 |

… (901 more rows and more columns in the original file)

**Sheet: Service**

| RecordID | PlanYearEnd | Hours | VestYr | BenCredit | SourceRef |
|---|---|---|---|---|---|
| E00005 | 2016-04-30 | 801 | 1 | 0.5 | CONV-2019 |
| E00014 | 2016-04-30 | 1710 | 1 | 1 | CONV-2019 |
| E00014 | 2017-04-30 | 1423 | 1 | 0.9 | CONV-2019 |
| E00014 | 2018-04-30 | 1725 | 1 | 1 | CONV-2019 |
| E00014 | 2019-04-30 | 1795.5 | 1 | 1 | CONV-2019 |
| E00014 | 2020-04-30 | 113 | 0 | 0 | CTS-2020-02 |
| E00045 | 2025-04-30 | 176 | 0 | 0 | CTS-2025-02 |
| E00071 | 2018-04-30 | 110 | 0 | 0 | CONV-2019 |
| E00170 | 2016-04-30 | 1408 | 1 | 0.9 | CONV-2019 |
| E00170 | 2017-04-30 | 1292.5 | 1 | 0.8 | CONV-2019 |
| E00210 | 2016-04-30 | 972 | 1 | 0.6 | CONV-2019 |
| E00210 | 2017-04-30 | 750 | 1 | 0.5 | CONV-2019 |
| E00210 | 2018-04-30 | 844 | 1 | 0.5 | CONV-2019 |
| E00210 | 2019-04-30 | 839 | 1 | 0.5 | CONV-2019 |
| E00210 | 2020-04-30 | 829 | 1 | 0.5 | CTS-2020-02 |
| E00210 | 2021-04-30 | 861 | 1 | 0.5 | CTS-2021-02 |
| E00210 | 2022-04-30 | 590 | 0 | 0.3 | CTS-2022-02 |
| E00210 | 2023-04-30 | 778 | 1 | 0.5 | CTS-2023-02 |
| E00220 | 2017-04-30 | 315 | 0 | 0 | CONV-2019 |
| E00252 | 2020-04-30 | 70 | 0 | 0 | CTS-2020-02 |
| E00253 | 2016-04-30 | 1578 | 1 | 1 | CONV-2019 |
| E00253 | 2017-04-30 | 1625 | 1 | 1 | CONV-2019 |
| E00253 | 2018-04-30 | 1079 | 1 | 0.7 | CONV-2019 |
| E00253 | 2019-04-30 | 1207 | 1 | 0.8 | CONV-2019 |
| E00253 | 2020-04-30 | 1696 | 1 | 1 | CTS-2020-02 |
| E00253 | 2021-04-30 | 1576 | 1 | 1 | CTS-2021-02 |
| E00253 | 2022-04-30 | 874.5 | 1 | 0.5 | CTS-2022-02 |
| E00253 | 2023-04-30 | 1297 | 1 | 0.8 | CTS-2023-02 |
| E00253 | 2024-04-30 | 395 | 0 | 0.2 | CTS-2024-02 |
| E00285 | 2020-04-30 | 253 | 0 | 0 | CTS-2020-02 |
| E00338 | 2016-04-30 | 1167 | 1 | 0.7 | CONV-2019 |
| E00338 | 2017-04-30 | 833 | 1 | 0.5 | CONV-2019 |
| E00338 | 2018-04-30 | 1006 | 1 | 0.6 | CONV-2019 |
| E00338 | 2019-04-30 | 1336 | 1 | 0.8 | CONV-2019 |
| E00338 | 2020-04-30 | 1120 | 1 | 0.7 | CTS-2020-02 |
| E00338 | 2021-04-30 | 352 | 0 | 0 | CTS-2021-02 |
| E00396 | 2023-04-30 | 34 | 0 | 0 | CTS-2023-02 |
| E00408 | 2016-04-30 | 513 | 0 | 0.3 | CONV-2019 |
| E00408 | 2022-04-30 | 78 | 0 | 0 | CTS-2022-02 |
| E00420 | 2016-04-30 | 1190 | 1 | 0.7 | CONV-2019 |
| E00420 | 2017-04-30 | 1358 | 1 | 0.9 | CONV-2019 |
| E00420 | 2018-04-30 | 1117.5 | 1 | 0.7 | CONV-2019 |
| E00424 | 2016-04-30 | 1758 | 1 | 1 | CONV-2019 |
| E00424 | 2017-04-30 | 1121 | 1 | 0.7 | CONV-2019 |
| E00424 | 2018-04-30 | 244 | 0 | 0 | CONV-2019 |
| E00449 | 2016-04-30 | 1193 | 1 | 0.7 | CONV-2019 |
| E00449 | 2017-04-30 | 1352 | 1 | 0.9 | CONV-2019 |
| E00449 | 2018-04-30 | 1144 | 1 | 0.7 | CONV-2019 |
| E00449 | 2019-04-30 | 1029 | 1 | 0.6 | CONV-2019 |
| E00474 | 2016-04-30 | 1236 | 1 | 0.8 | CONV-2019 |
| E00479 | 2019-04-30 | 144 | 0 | 0 | CONV-2019 |
| E00491 | 2016-04-30 | 881 | 1 | 0.5 | CONV-2019 |
| E00491 | 2017-04-30 | 630 | 0 | 0.4 | CONV-2019 |
| E00491 | 2018-04-30 | 1145 | 1 | 0.7 | CONV-2019 |
| E00491 | 2019-04-30 | 993 | 1 | 0.6 | CONV-2019 |
| E00491 | 2020-04-30 | 1189 | 1 | 0.7 | CTS-2020-02 |
| E00491 | 2021-04-30 | 860 | 1 | 0.5 | CTS-2021-02 |
| E00491 | 2022-04-30 | 868 | 1 | 0.5 | CTS-2022-02 |
| E00491 | 2023-04-30 | 674 | 0 | 0.4 | CTS-2023-02 |

… (3,399 more rows in the original file)

**Sheet: Source Register**

| RefNo | Received | From | Description | FileName | Records | ControlTotal | Posted | By | KeepUntil |
|---|---|---|---|---|---|---|---|---|---|
| CONV-2019 | 2019-08-26 | Farragut (internal) | Conversion from prior database, open records at 05/01/2019 | CTS\_Conversion\_2019-05-01.mdb | 805 |   | 2019-08-30 | JC | Permanent |
| CTS-2020-01 | 2020-07-20 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2019 to 05/01/2020 | PFT\_Payroll\_Changes\_PYE2020.pdf | 46 |   | 2020-08-12 | JC | 2027-12-31 |
| CTS-2020-02 | 2020-08-03 | CTS Fund Office | Annual hours file, PYE 04/30/2020 | CTS\_Hours\_PYE2020.csv | 778 | 424382 | 2020-08-12 | JC | 2027-12-31 |
| CTS-2020-03 | 2020-08-05 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2020-08-05.docx | 4 |   | 2020-08-12 | JC | 2027-12-31 |
| CTS-2021-01 | 2021-07-21 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2020 to 05/01/2021 | PFT\_Payroll\_Changes\_PYE2021.pdf | 27 |   | 2021-08-16 | JC | 2028-12-31 |
| CTS-2021-02 | 2021-08-02 | CTS Fund Office | Annual hours file, PYE 04/30/2021 | CTS\_Hours\_PYE2021.csv | 740 | 430548 | 2021-08-16 | JC | 2028-12-31 |
| CTS-2021-03 | 2021-08-09 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2021-08-09.docx | 3 |   | 2021-08-16 | JC | 2028-12-31 |
| CTS-2022-01 | 2022-07-20 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2021 to 05/01/2022 | PFT\_Payroll\_Changes\_PYE2022.pdf | 28 |   | 2022-08-15 | JC | 2029-12-31 |
| CTS-2022-02 | 2022-08-05 | CTS Fund Office | Annual hours file, PYE 04/30/2022 | CTS\_Hours\_PYE2022.csv | 739 | 425360 | 2022-08-15 | JC | 2029-12-31 |
| CTS-2022-03 | 2022-08-05 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2022-08-05.docx | 5 |   | 2022-08-15 | JC | 2029-12-31 |
| CTS-2023-01 | 2023-07-24 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2022 to 05/01/2023 | PFT\_Payroll\_Changes\_PYE2023.pdf | 21 |   | 2023-08-17 | JC | 2030-12-31 |
| CTS-2023-02 | 2023-08-01 | CTS Fund Office | Annual hours file, PYE 04/30/2023 | CTS\_Hours\_PYE2023.csv | 746 | 424949 | 2023-08-17 | JC | 2030-12-31 |
| CTS-2023-03 | 2023-08-08 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2023-08-08.docx | 4 |   | 2023-08-17 | JC | 2030-12-31 |
| CTS-2024-01 | 2024-07-22 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2023 to 05/01/2024 | PFT\_Payroll\_Changes\_PYE2024.pdf | 38 |   | 2024-08-15 | WG | 2031-12-31 |
| CTS-2024-02 | 2024-08-05 | CTS Fund Office | Annual hours file, PYE 04/30/2024 | CTS\_Hours\_PYE2024.csv | 758 | 415460 | 2024-08-15 | WG | 2031-12-31 |
| CTS-2024-03 | 2024-08-07 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2024-08-07.docx | 6 |   | 2024-08-15 | WG | 2031-12-31 |
| CTS-2025-01 | 2025-07-21 | Potomac Fiduciary Trust | Pension payroll change report, payments 06/01/2024 to 05/01/2025 | PFT\_Payroll\_Changes\_PYE2025.pdf | 42 |   | 2025-08-14 | WG | 2032-12-31 |
| CTS-2025-02 | 2025-08-04 | CTS Fund Office | Annual hours file, PYE 04/30/2025 | CTS\_Hours\_PYE2025.csv | 726 | 416804 | 2025-08-14 | WG | 2032-12-31 |
| CTS-2025-03 | 2025-08-06 | CTS Fund Office | Letter: corrections, deaths before pension, cash-outs | CTS\_Fund\_Office\_Letter\_2025-08-06.docx | 5 |   | 2025-08-14 | WG | 2032-12-31 |

**Sheet: Change Log**

| LogNo | Posted | RecordID | Field | OldValue | NewValue | SourceRef | Note | By |
|---|---|---|---|---|---|---|---|---|
| L2020-001 | 2020-08-12 | E03306 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-002 | 2020-08-12 | E03308 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-003 | 2020-08-12 | E03313 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-004 | 2020-08-12 | E03316 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-005 | 2020-08-12 | E03317 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-006 | 2020-08-12 | E03319 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-007 | 2020-08-12 | E03326 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-008 | 2020-08-12 | E03327 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-009 | 2020-08-12 | E03329 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-010 | 2020-08-12 | E03332 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-011 | 2020-08-12 | E03335 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-012 | 2020-08-12 | E03336 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-013 | 2020-08-12 | E03340 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-014 | 2020-08-12 | E03344 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-015 | 2020-08-12 | E03346 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-016 | 2020-08-12 | E03349 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-017 | 2020-08-12 | E03352 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-018 | 2020-08-12 | E03354 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-019 | 2020-08-12 | E03355 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-020 | 2020-08-12 | E03359 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-021 | 2020-08-12 | E03362 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-022 | 2020-08-12 | E03366 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-023 | 2020-08-12 | E03367 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-024 | 2020-08-12 | E03372 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-025 | 2020-08-12 | E03374 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-026 | 2020-08-12 | E03375 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-027 | 2020-08-12 | E03380 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-028 | 2020-08-12 | E03383 | New record |   | A | CTS-2020-02 | New participant | JC |
| L2020-029 | 2020-08-12 | E00909 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-030 | 2020-08-12 | E01464 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-031 | 2020-08-12 | E01469 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-032 | 2020-08-12 | E01707 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-033 | 2020-08-12 | E01961 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-034 | 2020-08-12 | E02089 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-035 | 2020-08-12 | E02115 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-036 | 2020-08-12 | E02456 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-037 | 2020-08-12 | E02556 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-038 | 2020-08-12 | E02756 | Status | IN | A | CTS-2020-02 | Returned to covered work | JC |
| L2020-039 | 2020-08-12 | E02787 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-040 | 2020-08-12 | E02820 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-041 | 2020-08-12 | E02861 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-042 | 2020-08-12 | E02862 | Status | IN | A | CTS-2020-02 | Returned to covered work | JC |
| L2020-043 | 2020-08-12 | E02865 | Status | A | TV | CTS-2020-02 | One-year break, vested | JC |
| L2020-044 | 2020-08-12 | E02871 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-045 | 2020-08-12 | E02878 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-046 | 2020-08-12 | E02882 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-047 | 2020-08-12 | E02893 | Status | IN | A | CTS-2020-02 | Returned to covered work | JC |
| L2020-048 | 2020-08-12 | E02909 | Status | IN | A | CTS-2020-02 | Returned to covered work | JC |
| L2020-049 | 2020-08-12 | E02912 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-050 | 2020-08-12 | E02916 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-051 | 2020-08-12 | E02934 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-052 | 2020-08-12 | E02939 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-053 | 2020-08-12 | E02961 | Status | IN | XF | CTS-2020-02 | Fifth consecutive one-year break | JC |
| L2020-054 | 2020-08-12 | E02976 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |
| L2020-055 | 2020-08-12 | E03097 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |
| L2020-056 | 2020-08-12 | E03111 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |
| L2020-057 | 2020-08-12 | E03227 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |
| L2020-058 | 2020-08-12 | E03232 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |
| L2020-059 | 2020-08-12 | E03245 | Status | A | IN | CTS-2020-02 | One-year break, not vested | JC |

… (507 more rows in the original file)

**Sheet: Open Items**

| ItemNo | Opened | RecordID | Question | SentTo | Status | Closed | Answer | SourceRef |
|---|---|---|---|---|---|---|---|---|
| OI-2020-01 | 2020-08-12 | E02307 | DOB on hours file is 05/23/1966; ours is 05/23/1965. Which is right? | Fund office | Closed | 2021-08-16 | 05/23/1966 confirmed | CTS-2021-03 |
| OI-2021-01 | 2021-08-16 | E03362 | DOB on hours file is 11/06/1990; ours is 06/11/1990. Which is right? | Fund office | Closed | 2022-08-15 | 11/06/1990 confirmed | CTS-2022-03 |
| OI-2021-02 | 2021-08-16 | E03434 | DOB on hours file is 01/17/1997; ours is 01/17/1996. Which is right? | Fund office | Closed | 2022-08-15 | 01/17/1997 confirmed | CTS-2022-03 |
| OI-2022-01 | 2022-08-15 | E01768 | DOB on hours file is 06/11/1973; ours is 11/06/1973. Which is right? | Fund office | Closed | 2023-08-17 | 06/11/1973 confirmed | CTS-2023-03 |
| OI-2023-01 | 2023-08-17 | E03060 | DOB on hours file is 01/07/1989; ours is 07/01/1989. Which is right? | Fund office | Closed | 2024-08-15 | 01/07/1989 confirmed | CTS-2024-03 |
| OI-2023-02 | 2023-08-17 | E02025 | DOB on hours file is 04/14/1975; ours is 04/14/1965. Which is right? | Fund office | Closed | 2024-08-15 | 04/14/1975 confirmed | CTS-2024-03 |
| OI-2024-01 | 2024-08-15 | E02453 | DOB on hours file is 06/02/1983; ours is 02/06/1983. Which is right? | Fund office | Closed | 2025-08-14 | 06/02/1983 confirmed | CTS-2025-03 |
| OI-2025-01 | 2025-08-14 | E02875 | DOB on hours file is 10/01/1985; ours is 01/10/1985. Which is right? | Fund office | Open |   |   |   |
| OI-2025-02 | 2025-08-14 | E03623 | New this year with same DOB and sex as E03021. Same person? | Fund office | Open |   |   |   |
| OI-2025-03 | 2025-08-14 | E01164 | Joint-and-survivor pension but no spouse DOB on file. | Fund office | Open |   |   |   |
| OI-2025-04 | 2025-08-14 | E02379 | Sex missing from record. | Fund office | Open |   |   |   |

**Sheet: Recon 2025**

| Chesapeake Tile &amp; Stone Trades Pension Fund |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Participant reconciliation, 05/01/2024 to 05/01/2025 |   |   |   |   |   |   |   |   |   |
| Line | Change | A | IN | TV | R | D | B | AP | Total |
| 1 | Count at 05/01/2024 | 313 | 45 | 123 | 235 | 23 | 67 | 3 | 809 |
| 2 | Data corrections | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | Duplicate numbers merged | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | New participants | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 24 |
| 5 | Returned to covered work | 4 | -4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | Left covered work, vested | -11 | 0 | 11 | 0 | 0 | 0 | 0 | 0 |
| 7 | Left covered work, not vested | -10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | Forfeited (fifth consecutive break) | 0 | -12 | 0 | 0 | 0 | 0 | 0 | -12 |
| 9 | Retired | -6 | 0 | -13 | 19 | 0 | 0 | 0 | 0 |
| 10 | Disability pension awarded | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | Died | 0 | 0 | -2 | -9 | -1 | -6 | 0 | -18 |
| 12 | New survivors | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 7 |
| 13 | New alternate payees | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | Lump-sum cash-outs | 0 | 0 | -2 | 0 | 0 | 0 | 0 | -2 |
| 15 | Certain period ended | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | Count at 05/01/2025 | 314 | 39 | 117 | 245 | 22 | 68 | 3 | 808 |
|   | Tie-outs | Our file | Source | Difference |   |   |   |   |   |
|   | Open records on Participants, 05/01/2025 | 808 | 808 | 0 |   |   |   |   |   |
|   | Pensions in pay, number (bank report) | 338 | 338 | 0 |   |   |   |   |   |
|   | Pensions in pay, monthly amount (bank report) | 230955 | 230955 | 0 |   |   |   |   |   |
|   | Hours posted to Service, PYE 04/30/2025 | 414582 |   |   |   |   |   |   |   |
|   | Hours held, 11 people under 375 and not yet participants | 2221 |   |   |   |   |   |   |   |
|   | Total hours (hours file) | 416804 | 416804 | 0 |   |   |   |   |   |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| Status | A | Active participant |
| Status | IN | Inactive, not vested (1 to 4 consecutive breaks) |
| Status | TV | Terminated vested, pension not started |
| Status | R | Retired, pension in pay |
| Status | D | Disability pensioner (stays D for life) |
| Status | B | Survivor or beneficiary in pay |
| Status | AP | Alternate payee in pay under a QDRO |
| Status | XD | Closed: died |
| Status | XF | Closed: forfeited |
| Status | XC | Closed: lump-sum cash-out |
| Status | XE | Closed: certain period ended |
| Status | XM | Closed: duplicate number, merged into LinkID |
| PayForm | SLA | Single life annuity |
| PayForm | JS50 | Joint and 50% survivor |
| PayForm | JS75 | Joint and 75% survivor |
| PayForm | JS100 | Joint and 100% survivor |
| PayForm | C10 | Life with 10 years certain |
| PayForm | SURV | Survivor annuity for life |
| PayForm | CERT | Rest of a 10-year certain period |
| PayForm | QDRO | Alternate payee share |
| RecordID | E + 5 digits | Participant; the digits are the Fund number |
| RecordID | …-B | Survivor or beneficiary of that participant |
| RecordID | …-Q | Alternate payee of that participant |

## PFT\_Payroll\_Changes\_PYE2026.pdf

[Open the file](inputs/PFT_Payroll_Changes_PYE2026.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Potomac Fiduciary Trust Company  |  Benefit Payment Services  |  Plan account 60-4471-02
Page 1
Potomac Fiduciary Trust Company
Pension payroll change report
Plan: Chesapeake Tile & Stone Trades Pension Fund    Account 60-4471-02
Payments dated 06/01/2025 to 05/01/2026    Run date 07/20/2026
Prepared by Priya Clark, Benefit Payment Services, for Farragut Benefit Consultants and the Fund Office
1. Summary
Payees
Monthly amount
In pay, payment of 05/01/2025
338
230,955.31
Pensions added (section 2)
18
15,257.95
Alternate payee added (section 3)
1
240.17
Survivor benefits added (section 4)
8
3,368.96
Ended by death (section 5)
(19)
(14,511.72)
Certain period ended (section 6)
(2)
(2,240.63)
Changes in amount (section 7)
(208.49)
In pay, payment of 05/01/2026
344
232,861.55
2. Pensions added
Member no.
Birth date
Effective
Type
Form
Monthly
Certain to
Spouse sex
Spouse birth date
02549
09/27/1974
07/01/2025
Disability
J&S 50%
947.52
M
11/05/1971
01646
02/26/1962
08/01/2025
Normal
J&S 50%
1,508.40
F
03/18/1965
01688
01/12/1971
08/01/2025
Early
Single life
874.90
01747
05/05/1960
08/01/2025
Normal
Life, 10 yr certain
382.38
08/01/2035
00752
05/07/1963
09/01/2025
Normal
Single life
1,139.60
02580
06/30/1961
09/01/2025
Normal
Single life
940.40
00522
05/19/1962
11/01/2025
Normal
J&S 50%
1,040.04
F
02/26/1963
01548
07/15/1962
11/01/2025
Normal
Single life
369.20
01744
12/03/1966
11/01/2025
Early
Single life
464.88
01993
12/22/1965
11/01/2025
Early
Single life
1,142.75
00710
08/28/1962
12/01/2025
Normal
Single life
187.20
01479
11/26/1960
12/01/2025
Normal
J&S 50%
829.08
F
03/16/1958
02816
08/05/1990
01/01/2026
Disability
J&S 50%
743.40
F
08/07/1989
00949
11/20/1958
02/01/2026
Normal
Single life
208.00

--- page 2 of 3 ---
Potomac Fiduciary Trust Company  |  Benefit Payment Services  |  Plan account 60-4471-02
Page 2
Member no.
Birth date
Effective
Type
Form
Monthly
Certain to
Spouse sex
Spouse birth date
00045
10/07/1960
04/01/2026
Normal
J&S 50%
182.52
F
11/12/1961
01520
10/30/1961
04/01/2026
Normal
J&S 50%
1,731.96
F
10/25/1961
01711
08/14/1961
05/01/2026
Normal
J&S 50%
1,533.96
F
05/22/1952
02202
03/21/1974
05/01/2026
Disability
J&S 50%
1,031.76
F
03/23/1980
Total
15,257.95
3. Alternate payee added (QDRO)
Member no.
Payee birth date
Payee sex
Effective
Monthly
01443
10/25/1950
F
11/01/2025
240.17
Payable for the alternate payee's life. The member's pension was reduced by the same amount on the same date; see section 7.
4. Survivor benefits added
Member no.
Payee birth date
Payee sex
Effective
Type
Monthly
Certain to
02265
pending
F
07/01/2025
Survivor annuity
291.69
00418
08/02/1940
F
08/01/2025
Survivor annuity
227.03
02457
03/22/1963
F
08/01/2025
Survivor annuity
823.03
01599
01/16/1951
F
10/01/2025
Survivor annuity
116.06
00313
10/03/1927
F
01/01/2026
Survivor annuity
528.84
01646
03/18/1965
F
03/01/2026
Survivor annuity
754.20
02177
09/27/1979
F
04/01/2026
Survivor annuity
223.83
01799
04/02/1955
F
05/01/2026
Survivor annuity
404.28
Total
3,368.96
Pending: payment released on the marriage certificate; proof of birth date to follow from the Fund Office.
5. Ended by death
Member no.
Payee
Date of death
Monthly amount ended
Survivor benefit
00170
Member
05/16/2025
2,070.80
None
00333
Member
05/20/2025
651.72
None
00318
Survivor
05/26/2025
300.55
None
00418
Member
07/14/2025
454.05
Yes, section 4
02457
Member
07/16/2025
823.03
Yes, section 4
01599
Member
09/21/2025
232.11
Yes, section 4
00330
Member
09/22/2025
519.48
None

--- page 3 of 3 ---
Potomac Fiduciary Trust Company  |  Benefit Payment Services  |  Plan account 60-4471-02
Page 3
Member no.
Payee
Date of death
Monthly amount ended
Survivor benefit
01192
Member
11/07/2025
618.98
None
00631
Member
12/10/2025
187.20
None
00313
Member
12/29/2025
1,057.68
Yes, section 4
00220
Member
01/15/2026
1,034.80
None
00416
Member
01/22/2026
858.00
None
01646
Member
02/17/2026
1,508.40
Yes, section 4
01028
Survivor
03/07/2026
276.05
None
00107
Survivor
03/11/2026
267.16
None
01024
Member
03/27/2026
1,339.60
None
00435
Member
03/30/2026
1,067.69
None
01799
Member
04/29/2026
808.56
Yes, section 4
00073
Survivor
04/30/2026
435.86
None
6. Certain period ended
Member no.
Payee
Ended
Monthly amount ended
00704
Survivor
11/01/2025
1,604.78
00920
Survivor
03/01/2026
635.85
7. Changes in amount
Member no.
Effective
From
To
Reason
01443
11/01/2025
800.56
560.39
QDRO, share paid to alternate payee
00824
09/01/2025
1,052.06
1,083.74
Pension recalculated for late hours
```
