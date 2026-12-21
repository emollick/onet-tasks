# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-14\_participant\_database\_standard.docx

[Open the file](inputs/DS-14_participant_database_standard.docx) · Word document, 40 KB

#### Data Standard DS-14: Pension participant databases

Owner: Andrew Rivera, Data Services, Seattle. Applies to all multiemployer plans in the Merrow & Lindquist participant database.

##### 1. Snapshots

Each database is kept as yearly snapshots named PLAN_Master_YYYY-MM-DD.xlsx. A snapshot shows the plan as it stood at the start of that day. An Annuity Starting Date that falls on the snapshot date counts as in payment on it. Events that take effect after the snapshot date are not posted. Their papers are registered and left pending for the next one.

A closed snapshot is never edited. When something in a closed year proves to have been wrong, the year is restated in the new snapshot and the change is logged as a correction.

##### 2. Tables

The tabs, columns and column order of the prior snapshot are kept. New rows go at the end with the next number in sequence. Rows are not deleted. Extra tabs may be added after RECON where a job calls for them.

| Field                          | Meaning                                                                                                                                                                                                                                                                               |
|--------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PART_ID                        | One number per person for life. Where a person is found under two numbers, the lower PART_ID is kept, with all service on it, and the other row is set to MG with zero service and benefit and the kept number in the change log. The kept row takes the member number SBTS now uses. |
| SBTS_ID                        | Member number used by Salmon Bay Trust Services.                                                                                                                                                                                                                                      |
| EMPLOYER                       | Last contributing employer worked for, under its current number.                                                                                                                                                                                                                      |
| MARITAL, SPOUSE_DOB, MARR_DATE | Present marital position. S, M, W, D or U (not known).                                                                                                                                                                                                                                |
| VEST_YRS, CONSEC_BREAKS        | Years of Vesting Service, and One-Year Breaks in a row up to the snapshot.                                                                                                                                                                                                            |
| ACCR_BEN                       | Monthly accrued benefit payable to this person from Normal Retirement Age, net of any part assigned to someone else. Zero when forfeited, cashed out or merged.                                                                                                                       |
| STATUS_DATE                    | Date the present status took effect. December 31 of the plan year when it follows from hours.                                                                                                                                                                                         |
| SERVICE rows                   | One row per plan year from 2015. Hours as credited, vesting credit (1 or 0), break (1 or 0) and accrual. Use NOTE when hours credited or the break flag do not come straight from employer reports.                                                                                   |
| PAYEE_TYPE                     | P the member, B a beneficiary or survivor, Q an alternate payee.                                                                                                                                                                                                                      |
| MTHLY_AMT                      | Regular monthly amount for this payee on the snapshot date. For a suspended, held or deferred benefit, the amount that would be paid if payments were being made.                                                                                                                     |
| POPUP_AMT                      | Amount the pension goes up to if the contingent annuitant dies first.                                                                                                                                                                                                                 |
| SURV_PCT, SURV_AMT             | Percentage and monthly amount the contingent annuitant would receive if the pensioner died on the snapshot date.                                                                                                                                                                      |
| CONT_SEX, CONT_DOB             | Contingent annuitant under a J form.                                                                                                                                                                                                                                                  |
| ASD, ORIG_ASD                  | Date this payee's benefit began or is due to begin, and the starting date of the pension it came from.                                                                                                                                                                                |
| CERT_END                       | Date of the last guaranteed payment.                                                                                                                                                                                                                                                  |

##### 3. Status codes

| Code   | Meaning                                                                                                                                                                                | Counted |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| AV     | Active, vested. Credited with 501 hours or more in the plan year just ended                                                                                                            | Yes     |
| AN     | Active, not vested. Same test                                                                                                                                                          | Yes     |
| IV     | Vested, 500 hours or fewer in the plan year just ended, not in payment                                                                                                                 | Yes     |
| IN     | Not vested, 500 hours or fewer, service not yet forfeited                                                                                                                              | No      |
| FN     | Service forfeited                                                                                                                                                                      | No      |
| RN     | Pensioner                                                                                                                                                                              | Yes     |
| RD     | Disability pensioner. Moved to RN from the first of the month on or after the 65th birthday                                                                                            | Yes     |
| RS     | Pensioner suspended for covered work                                                                                                                                                   | Yes     |
| BN, BD | Beneficiary or survivor, in payment or deferred. BD is also used for a survivor who is entitled but not yet set up for payment, unless the first payment fell due on the snapshot date | Yes     |
| QN, QD | Alternate payee, in payment or deferred                                                                                                                                                | Yes     |
| DX     | Member deceased                                                                                                                                                                        | No      |
| CO     | Cashed out                                                                                                                                                                             | No      |
| MG     | Merged into another PART_ID                                                                                                                                                            | No      |
| EN     | Benefit row ended                                                                                                                                                                      | No      |

The count is the number of PARTICIPANT rows with a counted status plus the number of BENEFIT rows coded BN, BD, QN or QD. P rows in BENEFIT carry the same status as the member, or EN.

##### 4. Form codes

| Code           | Meaning                           |
|----------------|-----------------------------------|
| L60            | Life, 60 payments guaranteed      |
| J50, J75, J100 | Joint and survivor with pop-up    |
| LIF            | Payee's life only                 |
| CRT            | Balance of guaranteed payments    |
| SHR            | Share of another payee's payments |

##### 5. Posting

Hours are posted by the plan year worked. A new participant is added for anyone with reported hours who is not already in the database. Reports still outstanding are not filled in with estimates. A forfeiture is posted only when the hours for the year are complete.

A death is posted on a certificate or on an audit match in which SSN, name and date of birth all agree. Anything less is a question for the administrator.

Payments shown on the check register are evidence of what was paid. The database carries what is due.

##### 6. Documents

Every paper received goes in the DOCUMENT tab, numbered PLAN-YYYY-NNN in order of the date received, starting again at 001 each calendar year. Disposition is Applied, Pending or Information. Award worksheets for the year are registered as one batch dated December 31.

##### 7. Change log

Hours posting, the general pension increase, new participants and status changes that follow only from hours are logged as one line per batch. Everything else is logged one line per field or per new row, with old value, new value, reason and source document or file. LOG_NO starts again each snapshot with the two digits of the plan year.

##### 8. Status reconciliation

The RECON tab carries the count from one snapshot to the next in the layout of the year before. Corrections to the opening position have their own line and are not mixed in with movements during the year. The closing line agrees to the tables.

## Elliott\_note\_2026-01-23.eml

[Open the file](inputs/Elliott_note_2026-01-23.eml) · email, 1 KB

```
From: Diane Elliott <diane.elliott@merrowlindquist.com>
To: Data Services Seattle <dataservices.sea@merrowlindquist.com>
Cc: Andrew Rivera <andrew.rivera@merrowlindquist.com>
Date: Fri, 23 Jan 2026 16:52:10 -0800
Subject: PSMT 1/1/2026 snapshot

Hi all,

Barbara Yang at Salmon Bay is sending the request for the marine trades snapshot
on Monday. I have told her she will get the workbook back straight from whoever
has it. A few things from my side.

The 1/1/2025 valuation has been signed and filed on a count of 2,013. Please
leave that file alone. If you find anyone whose 1/1/2025 status was wrong, list
them on a tab called PY_CORRECTIONS after RECON: PART_ID, status we had, status
it should have been, and why. I have to decide if it matters for last year's
results, and I can't tell that from a list that has this year's ordinary
movement mixed in.

I value contingent benefits off SURV_AMT and POPUP_AMT, so those two have to be
current, not just the checks.

I am out until February 9. Use your judgment and write down what you decided.

Diane

Diane Elliott, FSA, EA
Principal and Consulting Actuary
Merrow & Lindquist, Seattle
6,200 people in 41 offices
```

## PSMT\_Master\_2025-01-01.xlsx

[Open the file](inputs/PSMT_Master_2025-01-01.xlsx) · Excel workbook, 728 KB

**Sheet: README**

| Puget Sound Marine Trades Pension Trust |   |
|---|---|
| Participant master database |   |
| Snapshot date: January 1, 2025 |   |
| Vintage closed 03/21/2025 by A. Rivera. Used for the 1/1/2025 actuarial valuation. |   |
| Tab | Contents |
| PARTICIPANT | One row per person with a benefit or service in their own right. Key PART\_ID. |
| SERVICE | Hours, vesting credit, break and accrual by plan year. PRE-2015 is a single brought-forward row. |
| BENEFIT | One row per benefit in payment, suspended, deferred to a survivor or alternate payee, or ended. Key BEN\_ID; PART\_ID is the member whose service earned it. |
| EMPLOYER | Contributing employers. |
| DOCUMENT | Register of paper and correspondence received, numbered by year received. |
| CHANGE\_LOG | Individual changes posted since the prior snapshot, then batch postings. |
| RECON | Status reconciliation, prior snapshot to this one. |
| Codes and posting rules: Data Standard DS-14. |   |
| Contents confidential. Names are not carried; NAMEKEY is first four letters of surname, comma, first initial. |   |

**Sheet: PARTICIPANT**

| PART\_ID | SBTS\_ID | NAMEKEY | SSN4 | SEX | DOB | ENTRY\_DATE | EMPLOYER | MARITAL | SPOUSE\_DOB | MARR\_DATE | VEST\_YRS | CONSEC\_BREAKS | ACCR\_BEN | STATUS | STATUS\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P00001 | 4041979 | CHAN,M | 1177 | M | 1933-11-06 | 1964-10-01 | 0159 |   | 1928-04-24 | 1954-10-25 | 32 |   | 2112.29 | DX | 2020-08-13 |
| P00003 | 4045840 | HANS,H | 0788 | F | 1931-06-05 | 1965-03-01 | 0201 |   |   |   | 33 |   | 2241.75 | DX | 2015-07-31 |
| P00004 | 4038042 | LOPE,D | 2155 | M | 1937-12-23 | 1965-09-01 | 0112 |   | 1940-06-15 | 1969-05-02 | 32 |   | 2082.04 | DX | 2022-01-01 |
| P00005 | 4012476 | MARQ,M | 3817 | M | 1938-11-16 | 1966-01-01 | 0146 | W |   |   | 33 |   | 2340.88 | RN | 2003-12-01 |
| P00006 | 4033274 | FISH,N | 3759 | F | 1934-12-27 | 1966-02-01 | 0112 | S |   |   | 32 |   | 2173.1 | RN | 2002-12-01 |
| P00007 | 4027799 | GIBS,S | 3126 | M | 1943-09-11 | 1966-08-01 | 0402 | M | 1936-12-11 | 1965-08-17 | 33 |   | 2298.97 | RN | 2000-06-01 |
| P00009 | 4033105 | KELL,N | 7894 | M | 1938-11-20 | 1967-03-01 | 0122 | M | 1936-02-23 | 1959-06-25 | 30 |   | 2088.66 | RN | 2000-03-01 |
| P00011 | 4039580 | CAST,R | 1088 | M | 1936-05-02 | 1967-05-01 | 0258 | M | 1945-05-08 | 1963-01-20 | 32 |   | 2074.78 | RN | 2000-05-01 |
| P00012 | 4011469 | PHAM,C | 3647 | F | 1938-06-20 | 1968-01-01 | 0105 |   |   |   | 32 |   | 2240.8 | DX | 2015-07-05 |
| P00014 | 4012043 | PARK,P | 2190 | M | 1935-07-28 | 1968-11-01 | 0233 |   |   |   | 31 |   | 1981.64 | DX | 2015-06-21 |
| P00015 | 4050288 | FLOR,M | 5590 | F | 1941-04-28 | 1968-11-01 | 0216 |   | 1947-03-24 | 1973-04-09 | 33 |   | 2301.44 | DX | 2010-01-14 |
| P00016 | 4000682 | BERG,L | 5606 | M | 1948-05-25 | 1969-11-01 | 0105 | M | 1946-03-11 | 1984-05-07 | 33 |   | 2142.56 | RN | 2006-03-01 |
| P00017 | 4039319 | GUST,C | 2650 | M | 1935-08-05 | 1970-01-01 | 0105 | M | 1933-02-04 | 1963-02-26 | 29 |   | 2052.41 | RN | 2000-09-01 |
| P00018 | 4023138 | LARS,N | 5105 | M | 1938-01-15 | 1970-06-01 | 0352 | M | 1937-11-25 | 1975-09-25 | 33 |   | 2330.88 | RN | 2003-02-01 |
| P00020 | 4058680 | BERG,E | 2831 | M | 1938-12-18 | 1970-06-01 | 0122 |   | 1940-01-23 | 1972-10-10 | 28 |   | 1955.85 | DX | 2012-06-04 |
| P00022 | 4051426 | HOLM,M | 6284 | F | 1941-05-02 | 1970-10-01 | 0201 | M | 1938-08-21 | 1963-01-26 | 27 |   | 1740.25 | RN | 2001-04-01 |
| P00023 | 4035647 | PHAM,V | 3918 | M | 1937-04-23 | 1970-11-01 | 0339 |   | 1945-02-25 | 1969-07-12 | 28 |   | 2031.25 | DX | 2024-04-03 |
| P00024 | 4021579 | LARS,C | 5925 | M | 1946-03-19 | 1970-12-01 | 0305 | M | 1944-11-28 | 1968-04-19 | 27 |   | 1925.46 | RN | 2001-10-01 |
| P00025 | 4006473 | KNUD,B | 2842 | M | 1945-08-18 | 1971-01-01 | 0339 | M | 1952-03-28 | 1967-09-28 | 33 |   | 2291.41 | RN | 2004-10-01 |
| P00026 | 4045626 | HUGH,B | 2608 | M | 1942-04-15 | 1971-03-01 | 0274 | M | 1939-05-05 | 1967-12-01 | 33 |   | 2150.26 | RN | 2007-05-01 |
| P00027 | 4042296 | JACO,V | 8286 | M | 1933-05-16 | 1971-04-01 | 0105 |   | 1931-09-21 | 1966-12-25 | 26 |   | 1853.07 | DX | 2015-03-06 |
| P00028 | 4036765 | NELS,B | 2522 | M | 1942-04-11 | 1971-05-01 | 0122 | M | 1947-04-21 | 1973-07-23 | 30 |   | 1921.09 | RN | 2005-02-01 |
| P00030 | 4039026 | ROBE,G | 7193 | M | 1940-10-25 | 1971-09-01 | 0122 | M | 1942-06-11 | 1979-11-24 | 28 |   | 2024.33 | RN | 2003-05-01 |
| P00031 | 4006183 | COOP,T | 3677 | M | 1936-04-28 | 1971-11-01 | 0402 |   |   |   | 26 |   | 1690.02 | DX | 2014-09-11 |
| P00032 | 4005049 | ROBE,T | 8292 | M | 1942-11-06 | 1971-12-01 | 0177 | M | 1939-09-22 | 1977-10-18 | 32 |   | 2275.79 | RN | 2007-12-01 |
| P00033 | 4030170 | TORR,E | 4830 | M | 1937-07-06 | 1972-02-01 | 0159 |   |   |   | 29 |   | 2034.43 | DX | 2018-06-25 |
| P00034 | 4058608 | THOR,E | 1893 | F | 1937-10-28 | 1972-12-01 | 0305 |   | 1934-10-23 | 1968-09-06 | 32 |   | 2196.11 | DX | 2011-05-25 |
| P00035 | 4059546 | NORD,S | 8690 | M | 1937-09-08 | 1973-03-01 | 0131 | M | 1933-04-07 | 1960-10-15 | 27 |   | 1850.04 | RN | 2002-10-01 |
| P00036 | 4022706 | CARL,H | 6102 | M | 1945-12-28 | 1973-03-01 | 0305 |   |   |   | 28 |   | 1867.81 | DX | 2019-02-02 |
| P00037 | 4032094 | CARV,G | 6899 | M | 1934-05-04 | 1973-04-01 | 0188 |   |   |   | 25 |   | 1778.54 | DX | 2020-06-24 |
| P00039 | 4017789 | NGUY,C | 0802 | M | 1939-09-08 | 1973-04-01 | 0159 |   | 1947-12-21 | 1960-03-19 | 27 |   | 1887.11 | DX | 2023-10-02 |
| P00040 | 4011851 | WEBE,M | 2775 | M | 1940-11-25 | 1973-04-01 | 0233 |   | 1940-04-07 | 1963-02-07 | 29 |   | 2017.68 | DX | 2013-01-13 |
| P00042 | 4013541 | WHIT,R | 9655 | M | 1941-07-07 | 1973-05-01 | 0122 |   |   |   | 30 |   | 2137.85 | DX | 2019-10-24 |
| P00043 | 4020525 | NELS,R | 3227 | M | 1942-08-27 | 1973-09-01 | 0163 |   |   |   | 29 |   | 1987.41 | DX | 2014-06-01 |
| P00045 | 4023419 | DIAZ,C | 1821 | M | 1940-10-13 | 1973-10-01 | 0188 |   | 1937-03-11 | 1961-11-21 | 26 |   | 1755.14 | DX | 2007-11-23 |
| P00046 | 4016917 | THOR,G | 0626 | M | 1948-01-17 | 1973-11-01 | 0194 | M | 1952-10-10 | 1986-07-18 | 32 |   | 2212.94 | RN | 2006-02-01 |
| P00047 | 4002612 | DELA,C | 7561 | F | 1944-12-23 | 1973-12-01 | 0112 | M | 1940-12-21 | 1981-05-16 | 31 |   | 2186.42 | RN | 2005-06-01 |
| P00048 | 4059207 | NELS,G | 9818 | F | 1938-12-20 | 1974-04-01 | 0112 |   | 1935-03-12 | 1968-01-20 | 26 |   | 1793.23 | DX | 2008-08-18 |
| P00049 | 4035500 | VANC,D | 5111 | M | 1940-09-07 | 1974-06-01 | 0327 | M | 1936-01-20 | 1962-01-14 | 27 |   | 1813.39 | RN | 2005-10-01 |
| P00050 | 4051362 | CHRI,S | 5869 | M | 1935-06-18 | 1974-08-01 | 0159 |   | 1936-10-09 | 1965-02-20 | 28 |   | 1875.24 | DX | 2012-09-08 |
| P00051 | 4060769 | CLAR,P | 3059 | M | 1940-04-06 | 1974-09-01 | 0240 | M | 1938-11-17 | 1979-08-06 | 31 |   | 2094.63 | RN | 2006-06-01 |
| P00052 | 4043905 | WRIG,W | 6254 | M | 1941-06-18 | 1974-10-01 | 0381 | M | 1946-04-28 | 1977-07-04 | 27 |   | 1795.44 | RN | 2005-07-01 |
| P00054 | 4011558 | WILL,L | 0807 | M | 1949-03-22 | 1974-11-01 | 0216 | W |   |   | 33 |   | 2172.71 | RN | 2011-04-01 |
| P00055 | 4007932 | REED,P | 8553 | M | 1933-04-06 | 1974-12-01 | 0402 |   | 1929-07-06 | 1968-11-29 | 25 |   | 1677.87 | DX | 2019-09-29 |
| P00056 | 4007560 | ROSS,R | 2422 | M | 1934-10-11 | 1975-03-01 | 0417 |   | 1937-09-21 | 1972-06-28 | 20 |   | 1392.34 | DX | 2002-10-27 |
| P00057 | 4033625 | REYE,C | 7158 | M | 1955-04-10 | 1975-06-01 | 0122 | M | 1955-02-06 | 1990-08-10 | 31 |   | 2204.97 | RN | 2010-10-01 |
| P00058 | 4036169 | DELA,H | 4998 | M | 1944-09-06 | 1975-07-01 | 0318 |   |   |   | 30 |   | 1951.01 | DX | 2021-05-17 |
| P00060 | 4002529 | BROW,T | 9253 | M | 1942-01-11 | 1975-08-01 | 0146 | M | 1941-10-28 | 1969-10-18 | 30 |   | 2067.24 | RN | 2007-02-01 |
| P00061 | 4013324 | NGUY,P | 6531 | M | 1946-10-19 | 1975-09-01 | 0305 | M | 1946-06-20 | 1969-02-18 | 32 |   | 2262.99 | RN | 2011-11-01 |
| P00062 | 4027694 | NORD,W | 4180 | M | 1934-07-28 | 1975-11-01 | 0159 |   | 1934-02-13 | 1971-01-20 | 22 |   | 1572.4 | DX | 2024-06-26 |
| P00063 | 4016743 | HOLM,S | 8521 | M | 1942-12-24 | 1976-02-01 | 0194 |   | 1942-11-24 | 1978-05-15 | 30 |   | 1905.48 | DX | 2019-11-23 |
| P00064 | 4012494 | CRUZ,V | 6583 | M | 1940-02-24 | 1976-05-01 | 0201 | M | 1940-04-15 | 1976-05-10 | 29 |   | 2020.53 | RN | 2006-07-01 |
| P00065 | 4015536 | MITC,M | 8981 | M | 1942-05-12 | 1976-06-01 | 0417 | M | 1949-11-28 | 1977-02-09 | 30 |   | 2060.67 | RN | 2009-08-01 |
| P00066 | 4027559 | MITC,A | 0105 | M | 1948-12-15 | 1976-08-01 | 0112 | M | 1956-09-12 | 1978-04-30 | 30 |   | 2062.84 | RN | 2010-03-01 |
| P00067 | 4056414 | MCDO,K | 9005 | M | 1938-06-27 | 1976-09-01 | 0105 |   | 1933-08-28 | 1975-02-06 | 21 |   | 1424.8 | DX | 2021-04-28 |
| P00068 | 4030124 | HARR,R | 4325 | M | 1935-10-22 | 1976-12-01 | 0402 |   | 1936-08-28 | 1961-04-03 | 19 |   | 1260.85 | DX | 2022-12-15 |
| P00069 | 4023094 | CHRI,V | 2731 | M | 1942-02-08 | 1976-12-01 | 0339 | S |   |   | 29 |   | 1996.83 | RN | 2005-09-01 |
| P00070 | 4011518 | REED,C | 1966 | M | 1944-03-13 | 1976-12-01 | 0274 | M | 1953-03-05 | 1982-02-06 | 30 |   | 2036.32 | RN | 2007-09-01 |
| P00072 | 4048722 | GARC,H | 2493 | M | 1946-07-28 | 1977-01-01 | 0122 | M | 1952-04-03 | 1982-08-11 | 30 |   | 2117.27 | RN | 2010-05-01 |

… (2,214 more rows and more columns in the original file)

**Sheet: SERVICE**

| PART\_ID | PLAN\_YEAR | HOURS | VEST\_CR | BREAK | ACCRUAL | NOTE |
|---|---|---|---|---|---|---|
| P00001 | PRE-2015 |   | 32 |   | 2112.29 |   |
| P00003 | PRE-2015 |   | 33 |   | 2241.75 |   |
| P00004 | PRE-2015 |   | 32 |   | 2082.04 |   |
| P00005 | PRE-2015 |   | 33 |   | 2340.88 |   |
| P00006 | PRE-2015 |   | 32 |   | 2173.1 |   |
| P00007 | PRE-2015 |   | 33 |   | 2298.97 |   |
| P00009 | PRE-2015 |   | 30 |   | 2088.66 |   |
| P00011 | PRE-2015 |   | 32 |   | 2074.78 |   |
| P00012 | PRE-2015 |   | 32 |   | 2240.8 |   |
| P00014 | PRE-2015 |   | 31 |   | 1981.64 |   |
| P00015 | PRE-2015 |   | 33 |   | 2301.44 |   |
| P00016 | PRE-2015 |   | 33 |   | 2142.56 |   |
| P00017 | PRE-2015 |   | 29 |   | 2052.41 |   |
| P00018 | PRE-2015 |   | 33 |   | 2330.88 |   |
| P00020 | PRE-2015 |   | 28 |   | 1955.85 |   |
| P00022 | PRE-2015 |   | 27 |   | 1740.25 |   |
| P00023 | PRE-2015 |   | 28 |   | 2031.25 |   |
| P00024 | PRE-2015 |   | 27 |   | 1925.46 |   |
| P00025 | PRE-2015 |   | 33 |   | 2291.41 |   |
| P00026 | PRE-2015 |   | 33 |   | 2150.26 |   |
| P00027 | PRE-2015 |   | 26 |   | 1853.07 |   |
| P00028 | PRE-2015 |   | 30 |   | 1921.09 |   |
| P00030 | PRE-2015 |   | 28 |   | 2024.33 |   |
| P00031 | PRE-2015 |   | 26 |   | 1690.02 |   |
| P00032 | PRE-2015 |   | 32 |   | 2275.79 |   |
| P00033 | PRE-2015 |   | 29 |   | 2034.43 |   |
| P00034 | PRE-2015 |   | 32 |   | 2196.11 |   |
| P00035 | PRE-2015 |   | 27 |   | 1850.04 |   |
| P00036 | PRE-2015 |   | 28 |   | 1867.81 |   |
| P00037 | PRE-2015 |   | 25 |   | 1778.54 |   |
| P00039 | PRE-2015 |   | 27 |   | 1887.11 |   |
| P00040 | PRE-2015 |   | 29 |   | 2017.68 |   |
| P00042 | PRE-2015 |   | 30 |   | 2137.85 |   |
| P00043 | PRE-2015 |   | 29 |   | 1987.41 |   |
| P00045 | PRE-2015 |   | 26 |   | 1755.14 |   |
| P00046 | PRE-2015 |   | 32 |   | 2212.94 |   |
| P00047 | PRE-2015 |   | 31 |   | 2186.42 |   |
| P00048 | PRE-2015 |   | 26 |   | 1793.23 |   |
| P00049 | PRE-2015 |   | 27 |   | 1813.39 |   |
| P00050 | PRE-2015 |   | 28 |   | 1875.24 |   |
| P00051 | PRE-2015 |   | 31 |   | 2094.63 |   |
| P00052 | PRE-2015 |   | 27 |   | 1795.44 |   |
| P00054 | PRE-2015 |   | 33 |   | 2172.71 |   |
| P00055 | PRE-2015 |   | 25 |   | 1677.87 |   |
| P00056 | PRE-2015 |   | 20 |   | 1392.34 |   |
| P00057 | PRE-2015 |   | 31 |   | 2204.97 |   |
| P00058 | PRE-2015 |   | 30 |   | 1951.01 |   |
| P00060 | PRE-2015 |   | 30 |   | 2067.24 |   |
| P00061 | PRE-2015 |   | 32 |   | 2262.99 |   |
| P00062 | PRE-2015 |   | 22 |   | 1572.4 |   |
| P00063 | PRE-2015 |   | 30 |   | 1905.48 |   |
| P00064 | PRE-2015 |   | 29 |   | 2020.53 |   |
| P00065 | PRE-2015 |   | 30 |   | 2060.67 |   |
| P00066 | PRE-2015 |   | 30 |   | 2062.84 |   |
| P00067 | PRE-2015 |   | 21 |   | 1424.8 |   |
| P00068 | PRE-2015 |   | 19 |   | 1260.85 |   |
| P00069 | PRE-2015 |   | 29 |   | 1996.83 |   |
| P00070 | PRE-2015 |   | 30 |   | 2036.32 |   |
| P00072 | PRE-2015 |   | 30 |   | 2117.27 |   |

… (15,848 more rows in the original file)

**Sheet: BENEFIT**

| BEN\_ID | PART\_ID | PAYEE\_TYPE | SBTS\_ID | SFX | NAMEKEY | SSN4 | SEX | DOB | STATUS | STATUS\_DATE | FORM | ASD | ORIG\_ASD | MTHLY\_AMT | POPUP\_AMT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B00001 | P00097 | P | 4026678 | 00 | LIND,M | 8308 | M | 1935-04-09 | EN | 2014-06-30 | L60 | 1998-02-01 | 1998-02-01 | 1097.05 |   |
| B00002 | P00062 | P | 4027694 | 00 | NORD,W | 4180 | M | 1934-07-28 | EN | 2024-06-26 | J50 | 1998-03-01 | 1998-03-01 | 1277.61 | 1438.75 |
| B00003 | P00020 | P | 4058680 | 00 | BERG,E | 2831 | M | 1938-12-18 | EN | 2012-06-04 | J75 | 1998-05-01 | 1998-05-01 | 1104.98 | 1290.86 |
| B00004 | P00166 | P | 4029837 | 00 | HARR,N | 1232 | M | 1939-08-13 | EN | 2024-11-15 | L60 | 1998-05-01 | 1998-05-01 | 548.83 |   |
| B00005 | P00027 | P | 4042296 | 00 | JACO,V | 8286 | M | 1933-05-16 | EN | 2015-03-06 | J75 | 1998-06-01 | 1998-06-01 | 1599.2 | 1853.07 |
| B00006 | P00003 | P | 4045840 | 00 | HANS,H | 0788 | F | 1931-06-05 | EN | 2015-07-31 | L60 | 1998-07-01 | 1998-07-01 | 2241.75 |   |
| B00007 | P00087 | P | 4008244 | 00 | PETE,G | 8973 | M | 1935-03-09 | EN | 2024-06-20 | L60 | 1998-11-01 | 1998-11-01 | 1243.14 |   |
| B00008 | P00168 | P | 4011291 | 00 | VEGA,P | 6953 | M | 1934-12-11 | EN | 2024-09-25 | J50 | 1999-02-01 | 1999-02-01 | 855.85 | 945.69 |
| B00009 | P00014 | P | 4012043 | 00 | PARK,P | 2190 | M | 1935-07-28 | EN | 2015-06-21 | L60 | 1999-04-01 | 1999-04-01 | 1823.11 |   |
| B00010 | P00004 | P | 4038042 | 00 | LOPE,D | 2155 | M | 1937-12-23 | EN | 2022-01-01 | J75 | 1999-07-01 | 1999-07-01 | 1398.09 | 1644.81 |
| B00011 | P00001 | P | 4041979 | 00 | CHAN,M | 1177 | M | 1933-11-06 | EN | 2020-08-13 | L60 | 1999-08-01 | 1999-08-01 | 2112.29 |   |
| B00012 | P00067 | P | 4056414 | 00 | MCDO,K | 9005 | M | 1938-06-27 | EN | 2021-04-28 | J75 | 1999-09-01 | 1999-09-01 | 943.51 | 1097.1 |
| B00013 | P00068 | P | 4030124 | 00 | HARR,R | 4325 | M | 1935-10-22 | EN | 2022-12-15 | J100 | 1999-10-01 | 1999-10-01 | 959.62 | 1178.89 |
| B00014 | P00055 | P | 4007932 | 00 | REED,P | 8553 | M | 1933-04-06 | EN | 2019-09-29 | J100 | 1999-11-01 | 1999-11-01 | 1384.24 | 1677.87 |
| B00015 | P00056 | P | 4007560 | 00 | ROSS,R | 2422 | M | 1934-10-11 | EN | 2002-10-27 | J50 | 1999-11-01 | 1999-11-01 | 1243.36 | 1392.34 |
| B00016 | P00009 | P | 4033105 | 00 | KELL,N | 7894 | M | 1938-11-20 | RN | 2000-03-01 | J100 | 2000-03-01 | 2000-03-01 | 1330.58 | 1618.71 |
| B00017 | P00011 | P | 4039580 | 00 | CAST,R | 1088 | M | 1936-05-02 | RN | 2000-05-01 | J50 | 2000-05-01 | 2000-05-01 | 1757.57 | 1939.92 |
| B00018 | P00221 | P | 4055727 | 00 | HANS,D | 0011 | M | 1934-12-09 | RN | 2000-05-01 | J50 | 2000-05-01 | 2000-05-01 | 705.69 | 786.72 |
| B00019 | P00007 | P | 4027799 | 00 | GIBS,S | 3126 | M | 1943-09-11 | RN | 2000-06-01 | L60 | 2000-06-01 | 2000-06-01 | 1149.49 |   |
| B00020 | P00228 | P | 4020912 | 00 | CLAR,A | 6651 | M | 1936-02-24 | RN | 2000-07-01 | J50 | 2000-07-01 | 2000-07-01 | 838.7 | 937.1 |
| B00021 | P00031 | P | 4006183 | 00 | COOP,T | 3677 | M | 1936-04-28 | EN | 2014-09-11 | L60 | 2000-08-01 | 2000-08-01 | 1613.97 |   |
| B00022 | P00017 | P | 4039319 | 00 | GUST,C | 2650 | M | 1935-08-05 | RN | 2000-09-01 | J50 | 2000-09-01 | 2000-09-01 | 1867.69 | 2052.41 |
| B00023 | P00257 | P | 4008166 | 00 | MORA,D | 1043 | M | 1937-03-26 | RN | 2000-10-01 | L60 | 2000-10-01 | 2000-10-01 | 937.37 |   |
| B00024 | P00033 | P | 4030170 | 00 | TORR,E | 4830 | M | 1937-07-06 | EN | 2018-06-25 | L60 | 2001-02-01 | 2001-02-01 | 1851.33 |   |
| B00025 | P00244 | P | 4014189 | 00 | DAHL,W | 2277 | M | 1935-04-28 | EN | 2022-11-23 | L60 | 2001-02-01 | 2001-02-01 | 863.79 |   |
| B00026 | P00279 | P | 4050336 | 00 | TORR,C | 3434 | M | 1943-04-28 | EN | 2021-02-10 | L60 | 2001-02-01 | 2001-02-01 | 489.32 |   |
| B00027 | P00022 | P | 4051426 | 00 | HOLM,M | 6284 | F | 1941-05-02 | RN | 2001-04-01 | J75 | 2001-04-01 | 2001-04-01 | 1042.27 | 1200.77 |
| B00028 | P00235 | P | 4026447 | 00 | GREE,A | 3165 | M | 1934-04-22 | EN | 2024-06-19 | J100 | 2001-08-01 | 2001-08-01 | 758.67 | 928.6 |
| B00029 | P00023 | P | 4035647 | 00 | PHAM,V | 3918 | M | 1937-04-23 | EN | 2024-04-03 | J50 | 2001-09-01 | 2001-09-01 | 1760.85 | 1950 |
| B00030 | P00024 | P | 4021579 | 00 | LARS,C | 5925 | M | 1946-03-19 | RN | 2001-10-01 | J50 | 2001-10-01 | 2001-10-01 | 748.47 | 827.95 |
| B00031 | P00037 | P | 4032094 | 00 | CARV,G | 6899 | M | 1934-05-04 | EN | 2020-06-24 | L60 | 2001-10-01 | 2001-10-01 | 1778.54 |   |
| B00032 | P00183 | P | 4040254 | 00 | MITC,W | 7789 | M | 1943-06-20 | RN | 2002-02-01 | J50 | 2002-02-01 | 2002-02-01 | 648.44 | 726.14 |
| B00033 | P00089 | P | 4004349 | 00 | WEBE,E | 1074 | F | 1943-08-19 | EN | 2017-07-31 | J50 | 2002-04-01 | 2002-04-01 | 849.19 | 953.07 |
| B00034 | P00322 | P | 4026185 | 00 | CHEN,H | 7743 | M | 1937-03-22 | RN | 2002-04-01 | J50 | 2002-04-01 | 2002-04-01 | 705.78 | 793.01 |
| B00035 | P00192 | P | 4045836 | 00 | SHAW,P | 4977 | M | 1942-04-17 | EN | 2012-01-16 | J50 | 2002-05-01 | 2002-05-01 | 659.02 | 737.98 |
| B00036 | P00321 | P | 4011995 | 00 | ZIMM,R | 7060 | M | 1938-06-23 | EN | 2003-03-04 | J75 | 2002-06-01 | 2002-06-01 | 744.43 | 875.8 |
| B00037 | P00328 | P | 4007217 | 00 | FLOR,M | 6978 | M | 1938-04-24 | RN | 2002-06-01 | J50 | 2002-06-01 | 2002-06-01 | 624.15 | 697.37 |
| B00038 | P00086 | P | 4056028 | 00 | TAYL,R | 2716 | M | 1934-12-07 | RN | 2002-07-01 | J50 | 2002-07-01 | 2002-07-01 | 1371.44 | 1522.13 |
| B00039 | P00035 | P | 4059546 | 00 | NORD,S | 8690 | M | 1937-09-08 | RN | 2002-10-01 | J50 | 2002-10-01 | 2002-10-01 | 1672.44 | 1850.04 |
| B00040 | P00050 | P | 4051362 | 00 | CHRI,S | 5869 | M | 1935-06-18 | EN | 2012-09-08 | J50 | 2002-10-01 | 2002-10-01 | 1682.09 | 1875.24 |
| B00041 | P00056 | B | 4007560 | 01 | ROSS,G | 2768 | F | 1937-09-21 | BN | 2002-11-01 | LIF | 2002-11-01 | 1999-11-01 | 621.68 |   |
| B00042 | P00380 | P | 4001272 | 00 | LIND,J | 9764 | M | 1940-02-19 | RN | 2002-11-01 | L60 | 2002-11-01 | 2002-11-01 | 724.86 |   |
| B00043 | P00006 | P | 4033274 | 00 | FISH,N | 3759 | F | 1934-12-27 | RN | 2002-12-01 | L60 | 2002-12-01 | 2002-12-01 | 2173.1 |   |
| B00044 | P00040 | P | 4011851 | 00 | WEBE,M | 2775 | M | 1940-11-25 | EN | 2013-01-13 | J50 | 2003-01-01 | 2003-01-01 | 1488.14 | 1664.59 |
| B00045 | P00018 | P | 4023138 | 00 | LARS,N | 5105 | M | 1938-01-15 | RN | 2003-02-01 | J50 | 2003-02-01 | 2003-02-01 | 2109.45 | 2330.88 |
| B00046 | P00094 | P | 4000603 | 00 | GONZ,L | 7909 | M | 1937-04-27 | EN | 2024-01-22 | J50 | 2003-02-01 | 2003-02-01 | 1353.45 | 1512.23 |
| B00047 | P00321 | B | 4011995 | 01 | ZIMM,T | 9204 | F | 1941-01-06 | BN | 2003-04-01 | LIF | 2003-04-01 | 2002-06-01 | 558.32 |   |
| B00048 | P00420 | P | 4014584 | 00 | GOME,T | 7999 | M | 1936-11-04 | EN | 2022-06-27 | L60 | 2003-04-01 | 2003-04-01 | 752.65 |   |
| B00049 | P00030 | P | 4039026 | 00 | ROBE,G | 7193 | M | 1940-10-25 | RN | 2003-05-01 | J50 | 2003-05-01 | 2003-05-01 | 1546.89 | 1720.68 |
| B00050 | P00135 | P | 4057018 | 00 | MCDO,T | 8882 | M | 1935-07-16 | EN | 2007-11-09 | J50 | 2003-05-01 | 2003-05-01 | 1121.56 | 1257.35 |
| B00051 | P00151 | P | 4022760 | 00 | SAND,E | 9647 | M | 1935-08-22 | RN | 2003-06-01 | J50 | 2003-06-01 | 2003-06-01 | 1149.59 | 1285.89 |
| B00052 | P00012 | P | 4011469 | 00 | PHAM,C | 3647 | F | 1938-06-20 | EN | 2015-07-05 | L60 | 2003-07-01 | 2003-07-01 | 2240.8 |   |
| B00053 | P00298 | P | 4021862 | 00 | JOHN,M | 5086 | M | 1942-07-06 | EN | 2024-05-03 | J50 | 2003-07-01 | 2003-07-01 | 543.43 | 598.49 |
| B00054 | P00427 | P | 4015243 | 00 | HOLM,T | 9422 | F | 1938-08-18 | RN | 2003-09-01 | J100 | 2003-09-01 | 2003-09-01 | 628.94 | 767 |
| B00055 | P00005 | P | 4012476 | 00 | MARQ,M | 3817 | M | 1938-11-16 | RN | 2003-12-01 | LIF | 2003-12-01 | 2003-12-01 | 2340.88 |   |
| B00056 | P00045 | P | 4023419 | 00 | DIAZ,C | 1821 | M | 1940-10-13 | EN | 2007-11-23 | J75 | 2003-12-01 | 2003-12-01 | 1354.48 | 1553.3 |
| B00057 | P00144 | P | 4051205 | 00 | HAMI,L | 6335 | M | 1938-11-05 | RN | 2003-12-01 | J75 | 2003-12-01 | 2003-12-01 | 1177.03 | 1356.03 |
| B00058 | P00048 | P | 4059207 | 00 | NELS,G | 9818 | F | 1938-12-20 | EN | 2008-08-18 | J75 | 2004-01-01 | 2004-01-01 | 1563.7 | 1793.23 |
| B00059 | P00232 | P | 4000824 | 00 | IVER,R | 5284 | F | 1943-01-05 | RN | 2004-02-01 | L60 | 2004-02-01 | 2004-02-01 | 885.21 |   |

… (686 more rows and more columns in the original file)

**Sheet: EMPLOYER**

| EMP\_NO | NAME | START\_DATE | END\_DATE | SUCCESSOR | NOTE |
|---|---|---|---|---|---|
| 0098 | Seaview Drydock Corp. | 1988-01-01 | 2013-06-30 |   | Ceased operations |
| 0105 | Ballard Maritime Repair Co. | 1988-01-01 |   |   |   |
| 0112 | Harbor Island Fabricators LLC | 1988-01-01 |   |   |   |
| 0122 | Duwamish Ship Works, Inc. | 1988-01-01 |   |   |   |
| 0131 | Salmon Bay Boiler &amp; Pipe | 1988-01-01 |   |   |   |
| 0146 | Elliott Bay Marine Electric | 1988-01-01 |   |   |   |
| 0150 | Magnolia Marine Pipe | 1988-01-01 | 2019-12-31 | 0131 | Merged into 0131 |
| 0159 | Commencement Bay Yards | 1988-01-01 |   |   |   |
| 0163 | Interbay Rigging &amp; Scaffold | 1988-01-01 |   |   |   |
| 0177 | Everett Waterway Drydock | 1988-01-01 |   |   |   |
| 0188 | Port Gamble Marine Services | 1988-01-01 |   |   |   |
| 0194 | North Sound Coatings LLC | 1988-01-01 |   |   |   |
| 0201 | Fidalgo Shipfitters, Inc. | 1988-01-01 |   |   |   |
| 0216 | Sinclair Inlet Machine | 1988-01-01 |   |   |   |
| 0233 | Lake Union Vessel Outfitters | 1988-01-01 |   |   |   |
| 0240 | West Waterway Marine | 1988-01-01 |   |   |   |
| 0258 | Shilshole Propeller &amp; Shaft | 1988-01-01 |   |   |   |
| 0269 | Blair Waterway Welding | 1988-01-01 |   |   |   |
| 0274 | Anacortes Hull &amp; Deck | 1988-01-01 |   |   |   |
| 0286 | Hylebos Marine Insulation | 1988-01-01 |   |   |   |
| 0305 | Kitsap Joinery &amp; Outfitting | 2011-01-01 |   |   |   |
| 0318 | Cascade Marine Crane | 2006-01-01 |   |   |   |
| 0327 | Bellingham Slipway Co. | 2006-01-01 |   |   |   |
| 0339 | Olympic Tug Maintenance | 2009-01-01 |   |   |   |
| 0352 | Ship Canal Refrigeration | 2004-01-01 |   |   |   |
| 0366 | Port Angeles Boatworks | 2009-01-01 |   |   |   |
| 0381 | Terminal 91 Maintenance | 2006-01-01 |   |   |   |
| 0402 | Whidbey Marine Trades | 2009-01-01 |   |   |   |
| 0417 | Pier 66 Steel Finishing | 2006-01-01 |   |   |   |

**Sheet: DOCUMENT**

| DOC\_NO | RECEIVED | TYPE | SBTS\_ID | DESCRIPTION | DISPOSITION |
|---|---|---|---|---|---|
| PSMT-2024-001 | 2024-01-22 | Certificate log | ALL | Death certificates received by SBTS through 12/31/2023 | Applied |
| PSMT-2024-002 | 2024-02-08 | Death certificate | 4000603 | DOD 01/22/2024 | Applied |
| PSMT-2024-003 | 2024-02-13 | Death certificate | 4046431 | DOD 01/24/2024 | Applied |
| PSMT-2024-004 | 2024-02-24 | Death certificate | 4005525 | DOD 01/23/2024 | Applied |
| PSMT-2024-005 | 2024-02-27 | Trustee resolution | ALL | Expected return and expense rates for 2024, no data effect | Information |
| PSMT-2024-006 | 2024-02-29 | Death certificate | 4003880 | DOD 01/26/2024 | Applied |
| PSMT-2024-007 | 2024-03-24 | Death certificate | 4055041 | DOD 02/22/2024 | Applied |
| PSMT-2024-008 | 2024-04-09 | Hours correction | 4041822 | Hours reported twice for 02/2024, reversed by employer in next report | Applied |
| PSMT-2024-009 | 2024-04-27 | Death certificate | 4054180 | DOD 04/18/2024 | Applied |
| PSMT-2024-010 | 2024-05-04 | Death certificate | 4014695 | DOD 04/05/2024 | Applied |
| PSMT-2024-011 | 2024-05-05 | Death certificate | 4035647 | DOD 04/03/2024 | Applied |
| PSMT-2024-012 | 2024-05-10 | Death certificate | 4059442 | DOD 04/15/2024 | Applied |
| PSMT-2024-013 | 2024-05-13 | Return to work notice | 4038556 | Covered work from 05/01/2024, employer 0177 | Applied |
| PSMT-2024-014 | 2024-05-26 | Death certificate | 4021862 | DOD 05/03/2024 | Applied |
| PSMT-2024-015 | 2024-06-11 | Returned mail | 4002789 | Two checks and annual notice returned, no forwarding address. Payment held from 06/2024 | Pending |
| PSMT-2024-016 | 2024-07-06 | Death certificate | 4008244 | DOD 06/20/2024 | Applied |
| PSMT-2024-017 | 2024-07-22 | Death certificate | 4026447 | DOD 06/19/2024 | Applied |
| PSMT-2024-018 | 2024-07-25 | Death certificate | 4027694 | DOD 06/26/2024 | Applied |
| PSMT-2024-019 | 2024-08-12 | Death certificate | 4011761 | DOD 08/02/2024 | Applied |
| PSMT-2024-020 | 2024-09-13 | Return to work notice | 4030306 | Covered work from 09/01/2024, employer 0112 | Applied |
| PSMT-2024-021 | 2024-09-16 | Death certificate | 4028318 | DOD 09/04/2024 | Applied |
| PSMT-2024-022 | 2024-09-17 | Death certificate | 4048673 | DOD 09/03/2024 | Applied |
| PSMT-2024-023 | 2024-09-24 | Employer notice | ALL | 0274 change of mailing address | Information |
| PSMT-2024-024 | 2024-09-26 | Death certificate | 4022115 | DOD 09/06/2024 | Applied |
| PSMT-2024-025 | 2024-09-28 | Death certificate | 4003979 | DOD 09/12/2024 | Applied |
| PSMT-2024-026 | 2024-10-05 | Death certificate | 4015364 | DOD 09/11/2024 | Applied |
| PSMT-2024-027 | 2024-10-16 | Death certificate | 4011291 | DOD 09/25/2024 | Applied |
| PSMT-2024-028 | 2024-11-09 | Death certificate | 4039643 | DOD 10/14/2024 | Applied |
| PSMT-2024-029 | 2024-11-16 | Death certificate | 4028468 | DOD 11/04/2024 | Applied |
| PSMT-2024-030 | 2024-12-12 | Death certificate | 4029837 | DOD 11/15/2024 | Applied |
| PSMT-2024-031 | 2024-12-17 | Death audit | ALL | Second half 2024 audit, pensioners and beneficiaries only, no new matches | Applied |
| PSMT-2024-032 | 2024-12-27 | Death certificate | 4028997 | DOD 12/18/2024 | Applied |
| PSMT-2024-033 | 2024-12-27 | Death certificate | 4056062 | DOD 12/11/2024 | Applied |
| PSMT-2024-034 | 2024-12-31 | Award file | ALL | 2024 pension award worksheets, one batch | Applied |

**Sheet: CHANGE\_LOG**

| LOG\_NO | TABLE | KEY | FIELD | OLD | NEW | EFF\_DATE | REASON | SOURCE | INIT | POSTED |
|---|---|---|---|---|---|---|---|---|---|---|
| 24-0001 | PARTICIPANT | P00465 | STATUS | AV | RN | 2024-01-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-16 |
| 24-0002 | BENEFIT | B00689 | (new row) |   | J50 2047.00 | 2024-01-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-08 |
| 24-0003 | PARTICIPANT | P00953 | STATUS | AV | RN | 2024-01-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-08 |
| 24-0004 | BENEFIT | B00690 | (new row) |   | J75 1396.29 | 2024-01-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-07 |
| 24-0005 | PARTICIPANT | P00094 | STATUS | RN | DX | 2024-01-22 | DEATH | PSMT-2024-002 | SP | 2025-03-07 |
| 24-0006 | BENEFIT | B00046 | STATUS | RN | EN | 2024-01-22 | DEATH | PSMT-2024-002 | AR | 2025-03-03 |
| 24-0007 | BENEFIT | B00691 | (new row) |   | LIF 676.73 BN | 2024-02-01 | SURVIVOR | PSMT-2024-002 | AR | 2025-03-09 |
| 24-0008 | PARTICIPANT | P00912 | STATUS | RN | DX | 2024-01-23 | DEATH | PSMT-2024-004 | AR | 2025-03-08 |
| 24-0009 | BENEFIT | B00570 | STATUS | RN | EN | 2024-01-23 | DEATH | PSMT-2024-004 | AR | 2025-03-12 |
| 24-0010 | BENEFIT | B00696 | (new row) |   | LIF 1127.61 BN | 2024-02-01 | SURVIVOR | PSMT-2024-004 | SP | 2025-03-09 |
| 24-0011 | PARTICIPANT | P00152 | STATUS | RN | DX | 2024-01-24 | DEATH | PSMT-2024-003 | AR | 2025-03-08 |
| 24-0012 | BENEFIT | B00061 | STATUS | RN | EN | 2024-01-24 | DEATH | PSMT-2024-003 | AR | 2025-03-15 |
| 24-0013 | BENEFIT | B00692 | (new row) |   | LIF 549.71 BN | 2024-02-01 | SURVIVOR | PSMT-2024-003 | SP | 2025-03-03 |
| 24-0014 | PARTICIPANT | P00210 | STATUS | RN | DX | 2024-01-26 | DEATH | PSMT-2024-006 | SP | 2025-03-16 |
| 24-0015 | BENEFIT | B00298 | STATUS | RN | EN | 2024-01-26 | DEATH | PSMT-2024-006 | AR | 2025-03-07 |
| 24-0016 | BENEFIT | B00693 | (new row) |   | LIF 1220.93 BN | 2024-02-01 | SURVIVOR | PSMT-2024-006 | SP | 2025-03-05 |
| 24-0017 | PARTICIPANT | P00340 | STATUS | AV | RN | 2024-02-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-12 |
| 24-0018 | BENEFIT | B00694 | (new row) |   | J100 1979.12 | 2024-02-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-13 |
| 24-0019 | PARTICIPANT | P00770 | STATUS | AV | RN | 2024-02-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-12 |
| 24-0020 | BENEFIT | B00695 | (new row) |   | J50 1821.42 | 2024-02-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-12 |
| 24-0021 | PARTICIPANT | P00969 | STATUS | RN | DX | 2024-02-22 | DEATH | PSMT-2024-007 | SP | 2025-03-13 |
| 24-0022 | BENEFIT | B00433 | STATUS | RN | EN | 2024-02-22 | DEATH | PSMT-2024-007 | AR | 2025-03-18 |
| 24-0023 | BENEFIT | B00699 | (new row) |   | LIF 641.39 BN | 2024-03-01 | SURVIVOR | PSMT-2024-007 | SP | 2025-03-08 |
| 24-0024 | PARTICIPANT | P00295 | STATUS | AV | RN | 2024-03-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-11 |
| 24-0025 | BENEFIT | B00697 | (new row) |   | J100 1890.00 | 2024-03-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-14 |
| 24-0026 | PARTICIPANT | P00556 | STATUS | AV | RN | 2024-03-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-03 |
| 24-0027 | BENEFIT | B00698 | (new row) |   | L60 2154.87 | 2024-03-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-14 |
| 24-0028 | PARTICIPANT | P01161 | STATUS | AV | RN | 2024-03-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-03 |
| 24-0029 | BENEFIT | B00700 | (new row) |   | J50 730.09 | 2024-03-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-04 |
| 24-0030 | PARTICIPANT | P00310 | STATUS | AV | RN | 2024-04-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-09 |
| 24-0031 | BENEFIT | B00701 | (new row) |   | L60 2337.32 | 2024-04-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-10 |
| 24-0032 | PARTICIPANT | P00827 | STATUS | AV | RD | 2024-04-01 | DISAB | PSMT-2024-034 | SP | 2025-03-14 |
| 24-0033 | BENEFIT | B00702 | (new row) |   | L60 1778.98 | 2024-04-01 | DISAB | PSMT-2024-034 | SP | 2025-03-19 |
| 24-0034 | PARTICIPANT | P01350 | STATUS | AV | RD | 2024-04-01 | DISAB | PSMT-2024-034 | SP | 2025-03-17 |
| 24-0035 | BENEFIT | B00703 | (new row) |   | L60 1190.34 | 2024-04-01 | DISAB | PSMT-2024-034 | AR | 2025-03-14 |
| 24-0036 | PARTICIPANT | P01372 | STATUS | AV | RN | 2024-04-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-04 |
| 24-0037 | BENEFIT | B00704 | (new row) |   | J100 956.57 | 2024-04-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-05 |
| 24-0038 | PARTICIPANT | P01746 | STATUS | IV | CO | 2024-04-01 | CASHOUT | PSMT-2024-034 | AR | 2025-03-13 |
| 24-0039 | PARTICIPANT | P00023 | STATUS | RN | DX | 2024-04-03 | DEATH | PSMT-2024-011 | SP | 2025-03-07 |
| 24-0040 | BENEFIT | B00029 | STATUS | RN | EN | 2024-04-03 | DEATH | PSMT-2024-011 | SP | 2025-03-11 |
| 24-0041 | BENEFIT | B00705 | (new row) |   | LIF 880.43 BN | 2024-05-01 | SURVIVOR | PSMT-2024-011 | AR | 2025-03-12 |
| 24-0042 | PARTICIPANT | P00299 | STATUS | RN | DX | 2024-04-05 | DEATH | PSMT-2024-010 | SP | 2025-03-12 |
| 24-0043 | BENEFIT | B00460 | STATUS | RN | EN | 2024-04-05 | DEATH | PSMT-2024-010 | AR | 2025-03-05 |
| 24-0044 | BENEFIT | B00708 | (new row) |   | LIF 753.88 BN | 2024-05-01 | SURVIVOR | PSMT-2024-010 | AR | 2025-03-12 |
| 24-0045 | PARTICIPANT | P00263 | STATUS | RN | DX | 2024-04-15 | DEATH | PSMT-2024-012 | SP | 2025-03-08 |
| 24-0046 | BENEFIT | B00134 | STATUS | RN | EN | 2024-04-15 | DEATH | PSMT-2024-012 | AR | 2025-03-05 |
| 24-0047 | BENEFIT | B00707 | (new row) |   | LIF 548.08 BN | 2024-05-01 | SURVIVOR | PSMT-2024-012 | SP | 2025-03-04 |
| 24-0048 | PARTICIPANT | P00117 | STATUS | RN | DX | 2024-04-18 | DEATH | PSMT-2024-009 | AR | 2025-03-14 |
| 24-0049 | BENEFIT | B00072 | STATUS | RN | EN | 2024-04-18 | DEATH | PSMT-2024-009 | SP | 2025-03-17 |
| 24-0050 | BENEFIT | B00706 | (new row) |   | LIF 557.32 BN | 2024-05-01 | SURVIVOR | PSMT-2024-009 | SP | 2025-03-07 |
| 24-0051 | PARTICIPANT | P00628 | STATUS | AV | RN | 2024-05-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-04 |
| 24-0052 | BENEFIT | B00709 | (new row) |   | J50 1925.13 | 2024-05-01 | RETIRE | PSMT-2024-034 | SP | 2025-03-13 |
| 24-0053 | PARTICIPANT | P00776 | STATUS | AV | RN | 2024-05-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-07 |
| 24-0054 | BENEFIT | B00710 | (new row) |   | J50 1151.39 | 2024-05-01 | RETIRE | PSMT-2024-034 | AR | 2025-03-16 |
| 24-0055 | PARTICIPANT | P01402 | STATUS | RN | RS | 2024-05-01 | REEMPLOY | PSMT-2024-013 | AR | 2025-03-08 |
| 24-0056 | BENEFIT | B00584 | STATUS | RN | RS | 2024-05-01 | REEMPLOY | PSMT-2024-013 | SP | 2025-03-14 |
| 24-0057 | PARTICIPANT | P00298 | STATUS | RN | DX | 2024-05-03 | DEATH | PSMT-2024-014 | AR | 2025-03-04 |
| 24-0058 | BENEFIT | B00053 | STATUS | RN | EN | 2024-05-03 | DEATH | PSMT-2024-014 | SP | 2025-03-12 |
| 24-0059 | BENEFIT | B00711 | (new row) |   | LIF 271.72 BN | 2024-06-01 | SURVIVOR | PSMT-2024-014 | AR | 2025-03-17 |

… (91 more rows in the original file)

**Sheet: RECON**

| Status reconciliation, January 1, 2024 to January 1, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counted: AV AN IV RN RD RS BN BD QN QD. IN and FN are carried in the database but are outside the count. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | AV | AN | IV | RN | RD | RS | BN | BD | QN | QD | COUNT | IN | FN |
| Count at 1/1/2024 | 662 | 340 | 389 | 472 | 33 | 0 | 71 | 3 | 3 | 0 | 1973 | 123 | 60 |
| New entrants |   | 50 |   |   |   |   |   |   |   |   | 50 | 23 |   |
| Became vested | 48 | -48 |   |   |   |   |   |   |   |   |   |   |   |
| Left covered work, vested | -58 |   | 58 |   |   |   |   |   |   |   |   |   |   |
| Left covered work, not vested |   | -42 |   |   |   |   |   |   |   |   | -42 | 42 |   |
| Returned to covered work | 31 | 34 | -28 |   |   |   |   |   |   |   | 37 | -37 |   |
| Service forfeited |   |   |   |   |   |   |   |   |   |   |   | -16 | 16 |
| Retired | -31 |   |   | 31 |   |   |   |   |   |   |   |   |   |
| Disability awards | -4 |   |   |   | 4 |   |   |   |   |   |   |   |   |
| Pension suspended, back at work |   |   |   | -2 |   | 2 |   |   |   |   |   |   |   |
| Disability to normal pension at 65 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deaths | -1 |   |   | -24 |   |   |   |   |   |   | -25 |   |   |
| Survivor benefits added |   |   |   |   |   |   | 21 | 1 |   |   | 22 |   |   |
| Deferred survivor benefits started |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survivor and other benefits ended |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Small benefits cashed out |   |   | -2 |   |   |   |   |   |   |   | -2 |   |   |
| Alternate payees added |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Data corrections |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count at 1/1/2025 | 647 | 334 | 417 | 477 | 37 | 2 | 92 | 4 | 3 | 0 | 2013 | 135 | 76 |

## PSMT\_plan\_provisions\_summary.pdf

[Open the file](inputs/PSMT_plan_provisions_summary.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Page 1
Puget Sound Marine Trades Pension Trust
Summary of plan provisions used in the actuarial valuation
Merrow & Lindquist. In effect January 1, 2025, before Amendment No. 12
1. Plan Year
The calendar year.
2. Participation
A person becomes a participant on the first day of the month in which he or she first works in covered
employment.
3. Hours of Service
An Hour of Service is an hour for which the employee is paid by a contributing employer for work in
covered employment. Hours belong to the period in which they were worked, whenever they are
reported or paid for.
4. Vesting
A Year of Vesting Service is a Plan Year with 1,000 or more Hours of Service. There is no part credit. A
participant is vested after five Years of Vesting Service.
5. Breaks in service
A One-Year Break is a Plan Year with 500 or fewer Hours of Service. A participant who is not vested
and has five One-Year Breaks in a row has a Permanent Break at the end of the fifth year. All earlier
vesting service and accrued benefit are then lost and do not come back if he or she returns to work.
6. Accrued benefit
A monthly amount payable from Normal Retirement Age for life. For each Plan Year with 250 or more
Hours of Service, the accrual is the hours worked times the rate per 1,000 hours in force when they
were worked. Years with fewer than 250 hours earn no accrual. Each year's accrual is rounded to the
cent.
Hours worked in
Rate per 1,000 hours
2015 through 2019
$55.00
2020 through 2024
$61.00
Accruals for service before 2015 are carried forward as one amount.
7. Retirement
Normal Retirement Age is the later of age 65 and the fifth anniversary of participation.
Early retirement is open from age 55 to participants with ten Years of Vesting Service. The accrued
benefit is reduced by one half of one percent for each month by which the Annuity Starting Date comes
before the first of the month on or after the 65th birthday.
Disability pensions are open to vested participants and are not reduced for age.
8. Forms of payment
Pensions are paid on the first of each month.

--- page 2 of 2 ---
Page 2
Form
Payment
L60
Life annuity with 60 monthly payments guaranteed from the Annuity Starting Date.
If the pensioner dies before 60 payments have been made, the rest go to the
named beneficiary. Normal form for single participants.
J50, J75, J100
Reduced amount for the pensioner's life. After the pensioner's death, 50, 75 or
100 percent of the reduced amount is paid to the contingent annuitant for life. If
the contingent annuitant dies first, the pension goes up from the next month to the
amount that would have been paid as a life annuity (the pop-up amount), with
nothing payable after the pensioner's death. J50 is the normal form for married
participants.
9. Death before retirement
If a vested participant dies before payments begin, the surviving spouse receives 50 percent of the
accrued benefit for life, without reduction for age or form. The couple must have been married for at
least one year at the date of death. Payments begin on the later of the first of the month after the death
and the first of the month on or after the date the participant would have reached the earliest age at
which he or she could have retired under section 7, based on service at death. There is no other benefit
on death before retirement.
10. Work after retirement
The pension is suspended for each month before age 65 in which a pensioner works 40 hours or more
in covered employment. Hours worked are added to the service record, and any added accrual is paid
when the pension is next calculated.
11. Small benefits
A vested benefit with a present value of $7,000 or less may be paid in one sum after covered work
ends. The payment settles all benefits from the Plan.
12. About this summary
This is a condensed summary prepared for valuation work. It does not set out every case in which the
Plan Document or federal law credits service or protects a benefit. Those govern if there is a difference.
```

## SBTS\_hours\_reported\_2025.csv

[Open the file](inputs/SBTS_hours_reported_2025.csv) · CSV table, 498 KB

| BATCH | REPORT\_MONTH | EMP\_NO | MEMBER\_NO | WORK\_MONTH | HOURS | TYPE |
|---|---|---|---|---|---|---|
| H25001 | 2025-02 | 0105 | 4000264 | 2025-01 | 129 | REG |
| H25001 | 2025-02 | 0105 | 4003853 | 2025-01 | 107 | REG |
| H25001 | 2025-02 | 0105 | 4003884 | 2025-01 | 136 | REG |
| H25001 | 2025-02 | 0105 | 4004017 | 2025-01 | 153 | REG |
| H25001 | 2025-02 | 0105 | 4004847 | 2025-01 | 94 | REG |
| H25001 | 2025-02 | 0105 | 4005206 | 2025-01 | 118 | REG |
| H25001 | 2025-02 | 0105 | 4011784 | 2025-01 | 79 | REG |
| H25001 | 2025-02 | 0105 | 4011984 | 2025-01 | 154 | REG |
| H25001 | 2025-02 | 0105 | 4015079 | 2025-01 | 145 | REG |
| H25001 | 2025-02 | 0105 | 4016877 | 2025-01 | 119 | REG |
| H25001 | 2025-02 | 0105 | 4017861 | 2025-01 | 159 | REG |
| H25001 | 2025-02 | 0105 | 4019359 | 2025-01 | 93 | REG |
| H25001 | 2025-02 | 0105 | 4021101 | 2025-01 | 155 | REG |
| H25001 | 2025-02 | 0105 | 4021983 | 2025-01 | 123 | REG |
| H25001 | 2025-02 | 0105 | 4022180 | 2025-01 | 122 | REG |
| H25001 | 2025-02 | 0105 | 4022724 | 2025-01 | 137 | REG |
| H25001 | 2025-02 | 0105 | 4022821 | 2025-01 | 93 | REG |
| H25001 | 2025-02 | 0105 | 4024696 | 2025-01 | 95 | REG |
| H25001 | 2025-02 | 0105 | 4025217 | 2025-01 | 132 | REG |
| H25001 | 2025-02 | 0105 | 4025914 | 2025-01 | 117 | REG |
| H25001 | 2025-02 | 0105 | 4026063 | 2025-01 | 126 | REG |
| H25001 | 2025-02 | 0105 | 4026440 | 2025-01 | 123 | REG |
| H25001 | 2025-02 | 0105 | 4027321 | 2025-01 | 81 | REG |
| H25001 | 2025-02 | 0105 | 4028890 | 2025-01 | 86 | REG |
| H25001 | 2025-02 | 0105 | 4031342 | 2025-01 | 133 | REG |
| H25001 | 2025-02 | 0105 | 4032670 | 2025-01 | 125 | REG |
| H25001 | 2025-02 | 0105 | 4034308 | 2025-01 | 131 | REG |
| H25001 | 2025-02 | 0105 | 4034386 | 2025-01 | 106 | REG |
| H25001 | 2025-02 | 0105 | 4034452 | 2025-01 | 114 | REG |
| H25001 | 2025-02 | 0105 | 4035353 | 2025-01 | 172 | REG |
| H25001 | 2025-02 | 0105 | 4036039 | 2025-01 | 102 | REG |
| H25001 | 2025-02 | 0105 | 4036696 | 2025-01 | 129 | REG |
| H25001 | 2025-02 | 0105 | 4037076 | 2025-01 | 155 | REG |
| H25001 | 2025-02 | 0105 | 4037492 | 2025-01 | 147 | REG |
| H25001 | 2025-02 | 0105 | 4038068 | 2025-01 | 154 | REG |
| H25001 | 2025-02 | 0105 | 4038235 | 2025-01 | 85 | REG |
| H25001 | 2025-02 | 0105 | 4038951 | 2025-01 | 145 | REG |
| H25001 | 2025-02 | 0105 | 4039030 | 2025-01 | 137 | REG |
| H25001 | 2025-02 | 0105 | 4039589 | 2025-01 | 230 | REG |
| H25001 | 2025-02 | 0105 | 4040204 | 2025-01 | 100 | REG |
| H25001 | 2025-02 | 0105 | 4044088 | 2025-01 | 174 | REG |
| H25001 | 2025-02 | 0105 | 4044404 | 2025-01 | 159 | REG |
| H25001 | 2025-02 | 0105 | 4044767 | 2025-01 | 134 | REG |
| H25001 | 2025-02 | 0105 | 4044827 | 2025-01 | 124 | REG |
| H25001 | 2025-02 | 0105 | 4045086 | 2025-01 | 100 | REG |
| H25001 | 2025-02 | 0105 | 4046190 | 2025-01 | 84 | REG |
| H25001 | 2025-02 | 0105 | 4047238 | 2025-01 | 176 | REG |
| H25001 | 2025-02 | 0105 | 4047248 | 2025-01 | 153 | REG |
| H25001 | 2025-02 | 0105 | 4047251 | 2025-01 | 158 | REG |
| H25001 | 2025-02 | 0105 | 4049385 | 2025-01 | 160 | REG |
| H25001 | 2025-02 | 0105 | 4050210 | 2025-01 | 89 | REG |
| H25001 | 2025-02 | 0105 | 4051669 | 2025-01 | 135 | REG |
| H25001 | 2025-02 | 0105 | 4051774 | 2025-01 | 135 | REG |
| H25001 | 2025-02 | 0105 | 4053589 | 2025-01 | 90 | REG |
| H25001 | 2025-02 | 0105 | 4055599 | 2025-01 | 164 | REG |
| H25001 | 2025-02 | 0105 | 4056443 | 2025-01 | 125 | REG |
| H25001 | 2025-02 | 0105 | 4057616 | 2025-01 | 102 | REG |
| H25001 | 2025-02 | 0105 | 4058081 | 2025-01 | 201 | REG |
| H25001 | 2025-02 | 0105 | 4059469 | 2025-01 | 173 | REG |

… (11,326 more rows in the original file)

## SBTS\_listing\_2026-01-01.xlsx

[Open the file](inputs/SBTS_listing_2026-01-01.xlsx) · Excel workbook, 141 KB

**Sheet: Summary**

| Salmon Bay Trust Services |   |   |
|---|---|---|
| Puget Sound Marine Trades Pension Trust |   |   |
| Participant listing as of January 1, 2026 |   |   |
| Run 01/22/2026 14:08   Operator YW |   |   |
| Code | Meaning | People |
| ACT-V | Active, 5 or more years. Any hours reported for 2025 | 678 |
| ACT-N | Active, under 5 years. Any hours reported for 2025 | 381 |
| TV | Terminated with 5 or more years, no 2025 hours | 382 |
| PEN | Pensioner | 491 |
| DIS | Disability pensioner | 41 |
| BEN | Beneficiary | 102 |
| AP | Alternate payee | 4 |
|   | Total participants | 2079 |

**Sheet: Listing**

| MEMBER\_NO | SFX | NAMEKEY | SSN4 | SEX | DOB | CODE | LAST\_EMP | YRS | MONTHLY | SPOUSE\_DOB | FIRST\_WORKED | MARITAL |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4000165 | 00 | BERG,J | 7070 | M | 1956-12-27 | PEN |   | 33 | 1857.39 | 1957-04-03 | 1986-03-01 | M |
| 4000183 | 00 | MOOR,W | 0694 | M | 1970-05-14 | TV | 0188 | 11 |   |   | 2005-11-01 | S |
| 4000220 | 00 | WAGN,A | 4355 | M | 1957-06-24 | PEN |   | 23 | 1211.55 | 1960-12-16 | 1996-03-01 | M |
| 4000264 | 00 | GUST,L | 4158 | M | 1995-07-15 | ACT-V | 0105 | 8 |   | 2001-05-28 | 2016-05-01 | M |
| 4000275 | 00 | LUND,W | 7015 | M | 1954-04-20 | PEN |   | 32 | 2074.42 | 1950-09-23 | 1985-11-01 | M |
| 4000312 | 00 | RUIZ,E | 4985 | M | 1962-02-04 | PEN |   | 24 | 1308.89 | 1964-02-19 | 1996-12-01 | M |
| 4000316 | 00 | WAGN,L | 6652 | M | 1985-06-19 | ACT-N | 0122 | 3 |   |   | 2022-08-01 | S |
| 4000328 | 00 | VEGA,T | 6873 | M | 1998-11-22 | ACT-N | 0194 | 3 |   |   | 2022-09-01 | S |
| 4000364 | 00 | CHRI,A | 8183 | M | 1970-02-01 | ACT-V | 0201 | 16 |   | 1975-06-19 | 2009-07-01 | M |
| 4000426 | 00 | TAYL,E | 6428 | M | 2001-08-17 | ACT-N | 0131 | 3 |   |   | 2022-07-01 | S |
| 4000433 | 00 | KOWA,L | 9833 | M | 1963-08-27 | PEN |   | 14 | 586.73 | 1971-07-24 | 2003-06-01 | M |
| 4000482 | 00 | PERE,E | 5443 | M | 1972-01-21 | TV | 0233 | 9 |   | 1980-08-29 | 2006-02-01 | M |
| 4000496 | 00 | MITC,T | 7036 | M | 1950-02-16 | PEN |   | 26 | 1672.91 | 1954-02-07 | 1986-02-01 | M |
| 4000502 | 00 | NORD,L | 4165 | M | 1956-10-10 | PEN |   | 19 | 1485.56 |   | 1999-08-01 | W |
| 4000523 | 00 | HERN,M | 6685 | M | 1967-08-18 | TV | 0339 | 8 |   | 1973-12-14 | 2000-11-01 | M |
| 4000544 | 00 | DAHL,G | 4354 | M | 1985-03-05 | ACT-V | 0274 | 6 |   |   | 2018-06-01 | S |
| 4000571 | 00 | DAVI,D | 3126 | M | 1988-02-26 | ACT-V | 0216 | 7 |   | 1994-07-03 | 2018-04-01 | M |
| 4000584 | 00 | CHAN,T | 0219 | M | 1975-07-28 | TV | 0402 | 9 |   |   | 2010-04-01 | S |
| 4000603 | 01 | GONZ,G | 6198 | F | 1939-12-01 | BEN |   |   | 690.26 |   |   |   |
| 4000623 | 00 | HAMI,M | 1727 | M | 1954-02-26 | PEN |   | 29 | 1559.5 | 1962-06-07 | 1985-05-01 | M |
| 4000682 | 00 | BERG,L | 5606 | M | 1948-05-25 | PEN |   | 33 | 1113.76 | 1946-03-11 | 1969-11-01 | M |
| 4000706 | 00 | SVEN,B | 3376 | M | 1951-07-21 | PEN |   | 21 | 1041.62 | 1956-09-09 | 1989-04-01 | M |
| 4000752 | 00 | VANC,N | 3824 | M | 1997-07-03 | ACT-V | 0177 | 8 |   | 1998-10-12 | 2017-12-01 | M |
| 4000770 | 00 | CHRI,A | 2161 | M | 1990-01-22 | TV | 0122 | 5 |   | 1994-12-30 | 2017-10-01 | M |
| 4000780 | 00 | FOST,P | 5987 | M | 1984-08-15 | ACT-V | 0188 | 8 |   | 1980-09-29 | 2015-10-01 | M |
| 4000794 | 00 | KOWA,A | 0056 | F | 1957-06-06 | PEN |   | 14 | 401.36 | 1952-12-18 | 1996-01-01 | M |
| 4000815 | 00 | WRIG,M | 7577 | M | 1986-04-17 | ACT-N | 0233 | 2 |   | 1987-09-01 | 2024-04-01 | M |
| 4000822 | 00 | MEYE,V | 7457 | M | 1988-10-03 | ACT-V | 0188 | 8 |   |   | 2016-10-01 | S |
| 4000881 | 01 | SIMO,C | 7929 | F | 1960-10-01 | BEN |   |   | 611.6 |   |   |   |
| 4000945 | 00 | KNUD,B | 0078 | F | 1982-04-04 | ACT-V | 0327 | 10 |   | 1990-04-07 | 2013-04-01 | M |
| 4001025 | 01 | GONZ,A | 3330 | M | 1944-11-09 | BEN |   |   | 1010.06 |   |   |   |
| 4001038 | 00 | PHAM,M | 5337 | M | 1990-12-06 | ACT-V | 0146 | 5 |   | 1989-06-27 | 2021-05-01 | M |
| 4001051 | 00 | KNUD,E | 0885 | M | 1949-07-09 | PEN |   | 27 | 805.17 | 1955-05-16 | 1977-06-01 | M |
| 4001096 | 00 | PERE,R | 6114 | M | 1956-10-06 | PEN |   | 32 | 2337.32 |   | 1988-02-01 | S |
| 4001121 | 00 | SVEN,C | 1670 | M | 1950-05-07 | PEN |   | 18 | 451.05 | 1955-09-02 | 1986-02-01 | M |
| 4001126 | 00 | SAND,T | 1911 | M | 1989-10-27 | ACT-V | 0233 | 13 |   |   | 2013-12-01 | S |
| 4001133 | 00 | LEWI,C | 1438 | F | 1987-07-22 | ACT-V | 0240 | 10 |   | 1988-05-31 | 2014-10-01 | M |
| 4001189 | 00 | DIAZ,C | 3583 | M | 1971-08-25 | ACT-V | 0188 | 14 |   | 1978-07-25 | 2010-06-01 | M |
| 4001190 | 00 | GONZ,J | 3996 | M | 1954-06-19 | PEN |   | 15 | 1026.13 | 1951-04-10 | 2000-07-01 | M |
| 4001194 | 00 | KELL,C | 7430 | M | 1999-12-19 | ACT-N | 0233 | 2 |   |   | 2022-06-01 | S |
| 4001204 | 00 | NGUY,H | 6798 | M | 2001-04-25 | ACT-N | 0163 | 0 |   |   | 2023-08-01 | S |
| 4001225 | 00 | GREE,V | 7139 | M | 1995-06-16 | ACT-V | 0258 | 7 |   |   | 2017-10-01 | S |
| 4001255 | 01 | LARS,A | 5811 | F | 1952-07-06 | BEN |   |   | 641.57 |   |   |   |
| 4001265 | 01 | SIMO,P | 1895 | M | 1946-03-13 | BEN |   |   | 693.31 |   |   |   |
| 4001267 | 00 | KNUD,N | 3924 | M | 1956-04-06 | PEN |   | 12 | 612.44 | 1959-10-23 | 2004-04-01 | M |
| 4001272 | 00 | LIND,J | 9764 | M | 1940-02-19 | PEN |   | 12 | 739.36 | 1937-11-24 | 1990-01-01 | M |
| 4001289 | 00 | NORD,W | 2061 | M | 1994-05-13 | ACT-N | 0188 | 4 |   |   | 2020-06-01 | S |
| 4001291 | 00 | CARV,T | 3379 | M | 1971-02-24 | ACT-V | 0159 | 22 |   | 1964-12-27 | 2000-02-01 | M |
| 4001401 | 00 | FISH,P | 0024 | F | 1969-10-23 | TV | 0105 | 5 |   | 1969-06-21 | 1996-07-01 | M |
| 4001473 | 00 | COLL,J | 7737 | M | 1992-12-06 | ACT-N | 0122 | 3 |   |   | 2021-12-01 | S |
| 4001499 | 00 | GIBS,T | 9587 | M | 1947-09-11 | PEN |   | 20 | 1146.66 | 1962-08-30 | 1987-12-01 | M |
| 4001509 | 00 | SVEN,S | 5422 | M | 1981-01-06 | TV | 0163 | 8 |   | 1981-10-22 | 2008-04-01 | M |
| 4001525 | 00 | SAND,T | 8719 | M | 1976-10-16 | TV | 0122 | 8 |   |   | 2016-04-01 | S |
| 4001533 | 00 | STEV,D | 1717 | F | 1970-08-21 | TV | 0163 | 9 |   | 1978-03-27 | 1996-08-01 | M |
| 4001551 | 00 | TAYL,L | 8563 | M | 1972-03-16 | ACT-V | 0131 | 12 |   | 1976-05-03 | 2011-12-01 | M |
| 4001581 | 00 | DAVI,E | 0542 | M | 1952-10-12 | PEN |   | 33 | 1911.5 | 1952-07-28 | 1983-03-01 | M |
| 4001603 | 00 | FISH,A | 5323 | M | 1956-10-16 | PEN |   | 20 | 1294.62 | 1955-05-12 | 1999-03-01 | M |
| 4001673 | 00 | VARG,E | 7002 | M | 1978-06-12 | TV | 0305 | 10 |   | 1982-06-22 | 2011-10-01 | M |
| 4001758 | 00 | GUST,H | 4993 | M | 1971-01-15 | ACT-V | 0163 | 21 |   | 1965-10-27 | 1999-05-01 | M |

… (2,020 more rows in the original file)

## SBTS\_pension\_checks\_2025-01\_to\_2026-01.csv

[Open the file](inputs/SBTS_pension_checks_2025-01_to_2026-01.csv) · CSV table, 474 KB

| CHECK\_DATE | MEMBER\_NO | SFX | PAYEE\_KEY | PAY\_CODE | GROSS | METHOD | ITEM\_NO |
|---|---|---|---|---|---|---|---|
| 01/01/2025 | 4000165 | 00 | BERG,J | REG | 1857.39 | EFT | 8814208 |
| 01/01/2025 | 4000220 | 00 | WAGN,A | REG | 1211.55 | EFT | 8814209 |
| 01/01/2025 | 4000275 | 00 | LUND,W | REG | 2074.42 | EFT | 8814210 |
| 01/01/2025 | 4000312 | 00 | RUIZ,E | REG | 1308.89 | EFT | 8814211 |
| 01/01/2025 | 4000433 | 00 | KOWA,L | REG | 586.73 | EFT | 8814212 |
| 01/01/2025 | 4000496 | 00 | MITC,T | REG | 1672.91 | EFT | 8814213 |
| 01/01/2025 | 4000502 | 00 | NORD,L | REG | 1485.56 | EFT | 8814214 |
| 01/01/2025 | 4000603 | 01 | GONZ,G | REG | 676.73 | EFT | 8814215 |
| 01/01/2025 | 4000623 | 00 | HAMI,M | REG | 1559.50 | EFT | 8814216 |
| 01/01/2025 | 4000682 | 00 | BERG,L | REG | 1091.92 | EFT | 8814217 |
| 01/01/2025 | 4000706 | 00 | SVEN,B | REG | 1021.20 | CHK | 8814218 |
| 01/01/2025 | 4000794 | 00 | KOWA,A | REG | 393.49 | EFT | 8814219 |
| 01/01/2025 | 4000824 | 00 | IVER,R | REG | 885.21 | CHK | 8814220 |
| 01/01/2025 | 4000881 | 01 | SIMO,C | REG | 611.60 | CHK | 8814221 |
| 01/01/2025 | 4001025 | 01 | GONZ,A | REG | 990.25 | EFT | 8814222 |
| 01/01/2025 | 4001051 | 00 | KNUD,E | REG | 789.38 | EFT | 8814223 |
| 01/01/2025 | 4001096 | 00 | PERE,R | REG | 2337.32 | EFT | 8814224 |
| 01/01/2025 | 4001121 | 00 | SVEN,C | REG | 442.21 | CHK | 8814225 |
| 01/01/2025 | 4001190 | 00 | GONZ,J | REG | 1026.13 | EFT | 8814226 |
| 01/01/2025 | 4001255 | 01 | LARS,A | REG | 628.99 | EFT | 8814227 |
| 01/01/2025 | 4001265 | 01 | SIMO,P | REG | 679.72 | EFT | 8814228 |
| 01/01/2025 | 4001267 | 00 | KNUD,N | REG | 612.44 | EFT | 8814229 |
| 01/01/2025 | 4001272 | 00 | LIND,J | REG | 724.86 | EFT | 8814230 |
| 01/01/2025 | 4001499 | 00 | GIBS,T | REG | 1124.18 | EFT | 8814231 |
| 01/01/2025 | 4001581 | 00 | DAVI,E | REG | 1911.50 | EFT | 8814232 |
| 01/01/2025 | 4001603 | 00 | FISH,A | REG | 1294.62 | EFT | 8814233 |
| 01/01/2025 | 4001762 | 00 | KIMB,J | REG | 1925.13 | EFT | 8814234 |
| 01/01/2025 | 4001786 | 00 | RAMI,B | REG | 641.01 | EFT | 8814235 |
| 01/01/2025 | 4001795 | 00 | JENK,K | REG | 783.77 | EFT | 8814236 |
| 01/01/2025 | 4001864 | 00 | SULL,J | REG | 590.35 | CHK | 8814237 |
| 01/01/2025 | 4002046 | 00 | POWE,D | REG | 1297.35 | CHK | 8814238 |
| 01/01/2025 | 4002113 | 00 | KOWA,G | REG | 876.66 | EFT | 8814239 |
| 01/01/2025 | 4002150 | 00 | CHRI,L | REG | 1610.24 | EFT | 8814240 |
| 01/01/2025 | 4002332 | 00 | PHAM,S | REG | 628.34 | EFT | 8814241 |
| 01/01/2025 | 4002354 | 00 | SVEN,G | REG | 770.62 | EFT | 8814242 |
| 01/01/2025 | 4002394 | 00 | VANC,A | REG | 1778.98 | EFT | 8814243 |
| 01/01/2025 | 4002419 | 00 | CAST,J | REG | 1272.45 | EFT | 8814244 |
| 01/01/2025 | 4002529 | 00 | BROW,T | REG | 1856.38 | EFT | 8814245 |
| 01/01/2025 | 4002612 | 00 | DELA,C | REG | 1445.66 | EFT | 8814246 |
| 01/01/2025 | 4002772 | 00 | POWE,P | REG | 1942.32 | CHK | 8814247 |
| 01/01/2025 | 4002914 | 00 | BJOR,P | REG | 1908.02 | EFT | 8814248 |
| 01/01/2025 | 4003020 | 00 | KNUD,G | REG | 531.05 | EFT | 8814249 |
| 01/01/2025 | 4003270 | 01 | GONZ,M | REG | 469.41 | EFT | 8814250 |
| 01/01/2025 | 4003298 | 00 | GONZ,V | REG | 1581.27 | EFT | 8814251 |
| 01/01/2025 | 4003777 | 00 | STEV,V | REG | 1052.59 | EFT | 8814252 |
| 01/01/2025 | 4003777 | 02 | STEV,G | REG | 701.73 | EFT | 8814253 |
| 01/01/2025 | 4003810 | 00 | KIMB,N | REG | 1220.63 | EFT | 8814254 |
| 01/01/2025 | 4003880 | 01 | VARG,R | REG | 1220.93 | EFT | 8814255 |
| 01/01/2025 | 4004020 | 00 | TRAN,G | REG | 1430.70 | CHK | 8814256 |
| 01/01/2025 | 4004023 | 00 | ANDE,W | REG | 987.84 | EFT | 8814257 |
| 01/01/2025 | 4004068 | 00 | KELL,M | REG | 1046.46 | CHK | 8814258 |
| 01/01/2025 | 4004216 | 00 | HUGH,K | REG | 542.55 | CHK | 8814259 |
| 01/01/2025 | 4004307 | 00 | RUIZ,S | REG | 1684.18 | EFT | 8814260 |
| 01/01/2025 | 4004318 | 00 | WRIG,M | REG | 1995.55 | EFT | 8814261 |
| 01/01/2025 | 4004349 | 01 | WEBE,A | REG | 424.60 | EFT | 8814262 |
| 01/01/2025 | 4004368 | 00 | CARL,H | REG | 1667.11 | EFT | 8814263 |
| 01/01/2025 | 4004447 | 00 | ROBE,C | REG | 998.22 | EFT | 8814264 |
| 01/01/2025 | 4004702 | 00 | LUND,B | REG | 615.27 | EFT | 8814265 |
| 01/01/2025 | 4004729 | 00 | BJOR,A | REG | 1786.78 | EFT | 8814266 |

… (8,668 more rows in the original file)

## SBTS\_scanned\_papers\_2025.pdf

[Open the file](inputs/SBTS_scanned_papers_2025.pdf) · PDF, 30 KB

```
--- page 1 of 25 ---
Port Gamble Marine Services
Employer 0188
March 7, 2025
Salmon Bay Trust Services
Contributions
Our year-end payroll review found hours from the last quarter of 2024 that never made it onto the
monthly reports. They are listed below by the month worked. Payment went out with the March report.
Please post them.
Member no.
Work month
Hours
4000822
12/2024
25
4007691
12/2024
82
4008938
12/2024
89
4021280
12/2024
88
4021336
10/2024
85
4022372
10/2024
74
4022372
11/2024
81
4022372
12/2024
59
4045756
12/2024
35
4053776
11/2024
82
4053776
12/2024
71
Total
771
Payroll Office
SBTS SCAN S25-0041   RECEIVED 03/11/2025

--- page 2 of 25 ---
Salmon Bay Trust Services
Mail room return slip
Member no.: 4035491
Pieces returned: 2 (check stub mailings dated 02/01/2025 and 03/01/2025)
Postal endorsement: ATTEMPTED NOT KNOWN, UNABLE TO FORWARD
Phone on file: disconnected 03/26/2025
Email on file: none
Handwritten on slip: "stop 4/1 check til we hear. YW"
SBTS SCAN S25-0107   RECEIVED 03/28/2025

--- page 3 of 25 ---
Elliott Bay Marine Electric
Human Resources
April 2, 2025
Re: Member 4044069
You asked why we show no hours for this member in March. Her last shift was Friday, February 28.
She has been on leave since Monday, March 3, for the birth of her child on March 9, and plans to be out
for the rest of 2025. Her regular schedule with us is five eight-hour shifts a week, and her place is being
held.
A copy of the birth record is enclosed for your file.
HR Department
SBTS SCAN S25-0119   RECEIVED 04/04/2025

--- page 4 of 25 ---
Samir Pruitt, Attorney at Law
Counsel to the Puget Sound Marine Trades Pension Trust, Seattle
April 22, 2025
Re: Member 4013121, domestic relations order
The order below was entered by King County Superior Court on March 31, 2025. I have reviewed it
and it is qualified. Please put it into effect with the May 1, 2025 payment.
Samir Pruitt
Excerpt from order
3. Participant is receiving a monthly pension from the Plan, which began July 1, 2016. The marriage of
the parties was dissolved on January 17, 2025. Alternate Payee is the spouse who joined in Participant's
election of that form of pension.
4. The Plan shall pay to Alternate Payee thirty-five percent (35%) of each monthly payment that would
otherwise be made to Participant, beginning with the payment due May 1, 2025.
5. Payments under paragraph 4 are made out of Participant's payments and only while those payments
are being made.
6. Alternate Payee: date of birth 12/23/1952. Identifying numbers have been supplied under separate
cover.
7. Nothing in this Order changes the form of pension in effect.
SBTS SCAN S25-0133   RECEIVED 04/23/2025

--- page 5 of 25 ---
Commencement Bay Yards
Employer 0159, Tacoma
May 2, 2025
Contributions Department:
We have found that 160 hours for April 2024 went in under member 4002123. The hours were worked
by member 4003612. Time cards are attached. We have put a correction through on this month's report,
160 off one and 160 on the other. No money is due either way.
Accounts Payable
SBTS SCAN S25-0148   RECEIVED 05/06/2025

--- page 6 of 25 ---
West Waterway Marine
Employer 0240
June 10, 2025
Re: your member number 4045430
Enclosed is a copy of this man's Social Security card. The last four are 4471. We had 4417 on his hiring
form in 2021 and have reported him that way since. He says he also has a pension number with you
from when he started out at Interbay Rigging & Scaffold in 2017, and that he was working at both
shops for part of 2021.
Please fix your records.
Payroll
SBTS SCAN S25-0190   RECEIVED 06/12/2025

--- page 7 of 25 ---
Puget Sound Marine Trades Pension Trust
Amendment No. 12 to the Pension Plan
Adopted by the Board of Trustees on May 20, 2025.
1. Benefit accrual. For Hours of Service worked on and after January 1, 2025, the monthly accrual
under Section 5.2 is $66.00 for each 1,000 hours. The rate for hours worked before that date is not
changed.
2. Increase for pensioners. Effective with the payment due July 1, 2025, the monthly amount payable
to each Pensioner, Beneficiary and Alternate Payee is increased by two percent (2.0%) where the
benefit in payment rests on an original Annuity Starting Date of December 31, 2014 or earlier. The
increase applies to the benefit under the form of payment in effect.
3. All other provisions of the Plan continue without change.
Alice Hawkins, Chair
Aaron Martin, Secretary
SBTS SCAN S25-0196   RECEIVED 06/16/2025

--- page 8 of 25 ---
Duwamish Ship Works, Inc.
Employer 0122
June 26, 2025
To the Trust office:
Duwamish Ship Works acquired the assets and crew of Pier 66 Steel Finishing (your employer 0417).
From July 1, 2025 everyone who was working there is on our payroll and covered by our agreement. It
will take us until the October report to move them onto our forms, so July, August and September hours
will still come to you under 0417. Please treat those as ours.
Pier 66 Steel Finishing has stopped trading. Nothing further will be worked under that number.
Controller
SBTS SCAN S25-0214   RECEIVED 06/30/2025

--- page 9 of 25 ---
Salmon Bay Trust Services
Member inquiry form
Member no.: 4042231
Taken by: JT Date: 07/21/2025
Hurt his back at Blair Waterway Welding on 1/23/25, surgery in March. State is paying
him time loss every two weeks. No pay from the employer since the injury. Last worked
enough hours in 2020. He asks if the time on state time loss can count so that he
does not lose what he has. Told him it would be looked at with the year-end work.
SBTS SCAN S25-0231   RECEIVED 07/21/2025

--- page 10 of 25 ---
August 11, 2025
Trust office,
I have decided not to retire this summer after all. Please cancel my application and do not send the
August check. I am staying on at Fidalgo Shipfitters. I will apply again when I am ready.
Member 4034184
SBTS SCAN S25-0262   RECEIVED 08/14/2025

--- page 11 of 25 ---
Everett Waterway Drydock
Employer 0177, Everett
September 4, 2025
Re: Member 4016264, return from active duty
This member left us on August 31, 2023 to go on active duty with the Navy and was back at his old job
on September 2, 2025. We had notice before he left. He gave us his separation papers on his first day
back, and the details are copied below. Our personnel manager has checked his reemployment rights
and he is entitled to them.
Please make sure his pension is right. Send us a bill for whatever contributions are due for the time he
was away.
Entered active duty: 09/01/2023
Separated: 08/29/2025
Character of service: Honorable
Returned to covered work: 09/02/2025
SBTS SCAN S25-0288   RECEIVED 09/08/2025

--- page 12 of 25 ---
Salmon Bay Trust Services
Contribution history, printed 09/08/2025 at request of employer 0177
Member 4016264 Employer 0177
Work month
Hours
09/2022
152
10/2022
160
11/2022
141
12/2022
133
01/2023
148
02/2023
139
03/2023
158
04/2023
151
05/2023
146
06/2023
155
07/2023
144
08/2023
149
Total
1776
No hours reported 09/2023 through 08/2025.
SBTS SCAN S25-0288   RECEIVED 09/08/2025

--- page 13 of 25 ---
Orders extract
Supplied by member's family
Member no.: 4033184
Component: Army National Guard, Title 10 active duty
Report date: 06/06/2022
Original end date: 06/05/2024
Extended to: 09/30/2025
Extended to: 09/30/2026
Employer at call-up: Sinclair Inlet Machine (0216)
Cover note: "He is still in and means to come back to the shop when he is done.
Please keep this with his pension file."
SBTS SCAN S25-0301   RECEIVED 09/22/2025

--- page 14 of 25 ---
Harbor Ledger Verification Services
Death audit, third quarter 2025
Client: Salmon Bay Trust Services, Puget Sound Marine Trades Pension Trust
Run date: 10/14/2025
Records submitted: pensioners, beneficiaries and, for the first time, terminated vested members
Member no.
SSN
Name
DOB
Reported date of death
State
4000824
Y
Y
Y
06/03/2025
WA
4005883
Y
Y
Y
07/02/2025
WA
4013927
Y
N
N
08/30/2025
NV
4016714
Y
Y
Y
07/22/2025
OR
4017243
Y
Y
Y
07/05/2025
WA
4020912
Y
Y
Y
08/15/2025
WA
4023138
Y
Y
Y
09/09/2025
WA
4025240
Y
Y
Y
08/15/2025
WA
4038893
Y
Y
Y
09/10/2025
WA
4039700
Y
Y
Y
11/19/2023
ID
4054806
Y
Y
Y
09/14/2025
OR
Y means the item on your record agrees with the item on the death record. N means that it does not.
Records submitted and not listed had no match.
SBTS SCAN S25-0322   RECEIVED 10/16/2025

--- page 15 of 25 ---
October 22, 2025
To the pension office
I was divorced in 2023 and I remarried on September 20 of this year. My new wife's date of birth is
March 8, 1967. Please take my first wife off my pension and put my new wife on it so that she gets the
half if I go first. A copy of the marriage certificate is enclosed. There was nothing about the pension in
the divorce papers.
Member 4051659
SBTS SCAN S25-0330   RECEIVED 10/27/2025

--- page 16 of 25 ---
Samir Pruitt, Attorney at Law
Counsel to the Puget Sound Marine Trades Pension Trust, Seattle
November 14, 2025
Re: Member 4011840, domestic relations order
This order was entered by Snohomish County Superior Court on October 6, 2025. It is qualified as of
the date of this letter. Nothing is payable now, as neither party has reached the age at which payments
can start.
Samir Pruitt
Excerpt from order
4. There is assigned to Alternate Payee, as her separate interest, fifty percent (50%) of the monthly
benefit accrued by Participant as of December 31, 2023, stated as a life annuity payable from Normal
Retirement Age.
5. Alternate Payee may begin payments at any time on or after Participant's earliest retirement age,
whether or not Participant has retired, in any form the Plan offers for her own lifetime. The Plan shall
adjust the amount at that time for her age and the form chosen.
6. The balance of the benefit, with all benefit accrued after December 31, 2023, belongs to Participant.
The death of either party does not affect the interest of the other.
7. Alternate Payee: NAMEKEY WONG,S, last four 2901, female, date of birth 10/19/1975.
SBTS SCAN S25-0361   RECEIVED 11/17/2025

--- page 17 of 25 ---
Puget Sound Marine Trades Pension Trust
Resolution of the Board of Trustees, November 13, 2025
Resolved, that a single supplemental payment of $300.00 be made in December 2025 to each Pensioner
and Beneficiary receiving a monthly payment on December 1, 2025. The payment does not form part of
any monthly benefit and the Trustees make no promise of a like payment in any later year.
Alice Hawkins, Chair
SBTS SCAN S25-0364   RECEIVED 11/18/2025

--- page 18 of 25 ---
Harbor Ledger Verification Services
Death audit, fourth quarter 2025
Client: Salmon Bay Trust Services, Puget Sound Marine Trades Pension Trust
Run date: 12/08/2025
Records submitted: pensioners, beneficiaries and terminated vested members
Member no.
SSN
Name
DOB
Reported date of death
State
4013927
Y
N
N
08/30/2025
NV
4021097
Y
Y
Y
10/11/2025
WA
4033000
Y
Y
Y
11/08/2025
OR
4036809
Y
Y
Y
10/08/2025
WA
4053373
Y
Y
Y
10/09/2025
WA
Y means the item on your record agrees with the item on the death record. N means that it does not.
Records submitted and not listed had no match.
SBTS SCAN S25-0389   RECEIVED 12/10/2025

--- page 19 of 25 ---
Salmon Bay Trust Services
Certificate of life and entitlement
Member no.: 4013927
I certify that I am the person named on the records of the Trust under this number and that I am living. I
have not had my November or December check.
Signed by the member
State of Nevada, County of Clark. Signed and sworn before me on December 2, 2025 by the person
named above, who proved identity by driver license with matching name and date of birth. Notary
Public, commission expires 06/30/2028.
SBTS SCAN S25-0392   RECEIVED 12/05/2025

--- page 20 of 25 ---
Law Office of Petitioner's Counsel
Everett, Washington
December 10, 2025
Re: your member 4032609
I represent the wife in a dissolution filed this fall. Enclosed is the order we intend to present to the
court, for the Plan's comments before we do so. It would give her one half of the pension earned to date.
The signature blocks are blank. Trial is set for April 2026.
Please tell me whether the wording would be acceptable to the Plan.
[Enclosure, first page]
SUPERIOR COURT OF WASHINGTON, COUNTY OF SNOHOMISH. (Proposed) QUALIFIED
DOMESTIC RELATIONS ORDER. Presented by: ____________. Entered this ___ day of
__________, 2026. Judge: ____________
SBTS SCAN S25-0398   RECEIVED 12/12/2025

--- page 21 of 25 ---
Salmon Bay Trust Services
Notice of death
Member no.: 4059183
Date of death: 12/18/2025
Reported by: daughter, by phone 01/08/2026. Certificate received 01/09/2026
Spouse living: yes, same address
Last check: 01/01/2026, paid by EFT
SBTS SCAN S26-0006   RECEIVED 01/09/2026

--- page 22 of 25 ---
Salmon Bay Trust Services
Notice of death
Member no.: 4014002
Date of death: 01/05/2026
Reported by: wife, in person 01/12/2026 with certificate
Spouse living: yes
Last check: 01/01/2026
SBTS SCAN S26-0011   RECEIVED 01/12/2026

--- page 23 of 25 ---
Salmon Bay Trust Services
Notice of death
Member no.: 4001567
Date of death: 01/09/2026
Reported by: employer 0177. Certificate from family 01/15/2026
Spouse living: yes
Not in payment
SBTS SCAN S26-0013   RECEIVED 01/15/2026

--- page 24 of 25 ---
Salmon Bay Trust Services
Death certificates received for deaths from 01/01/2025, printed 01/16/2026
Member no.
Person
Date of death
Certificate in
4026788
Member
01/11/2025
01/22/2025
4035500
Member
01/07/2025
01/26/2025
4002113
Member
01/20/2025
01/31/2025
4036765
Member
02/04/2025
02/18/2025
4056393
Member
02/14/2025
03/05/2025
4041175
Member
03/08/2025
04/03/2025
4055704
Member
03/14/2025
04/16/2025
4029665
Member
03/20/2025
04/19/2025
4048152
Member
04/08/2025
04/24/2025
4034186
Member
04/10/2025
05/06/2025
4039699
Beneficiary
04/15/2025
05/12/2025
4020588
Spouse of member
05/11/2025
05/27/2025
4049299
Member
05/02/2025
06/04/2025
4042832
Member
05/31/2025
06/13/2025
4059929
Member
05/20/2025
06/14/2025
4000824
Member
06/03/2025
06/22/2025
4010896
Member
06/06/2025
07/09/2025
4043124
Beneficiary
06/18/2025
07/11/2025
4003777
Member
06/17/2025
07/15/2025
4005883
Member
07/02/2025
07/25/2025
4017243
Member
07/05/2025
07/30/2025
4016714
Member
07/22/2025
07/30/2025
4037389
Member
07/09/2025
08/05/2025
4058792
Beneficiary
07/24/2025
08/10/2025
4059207
Beneficiary
07/14/2025
08/15/2025
4020912
Member
08/15/2025
08/25/2025
4012747
Member
08/09/2025
09/01/2025
4045802
Member
08/21/2025
09/13/2025
4025240
Member
08/15/2025
09/16/2025
4023138
Member
09/09/2025
10/07/2025
4054806
Member
09/14/2025
10/07/2025
4038893
Member
09/10/2025
10/10/2025
4053373
Member
10/09/2025
10/22/2025
4040406
Member
10/04/2025
10/28/2025
4052799
Beneficiary
10/07/2025
10/29/2025
4036809
Member
10/08/2025
11/06/2025
SBTS SCAN S26-0017   RECEIVED 01/16/2026

--- page 25 of 25 ---
Member no.
Person
Date of death
Certificate in
4052661
Beneficiary
10/27/2025
11/09/2025
4033000
Member
11/08/2025
12/09/2025
4048673
Beneficiary
11/19/2025
12/10/2025
4059183
Member
12/18/2025
01/09/2026
4014002
Member
01/05/2026
01/12/2026
4001567
Member
01/09/2026
01/15/2026
SBTS SCAN S26-0017   RECEIVED 01/16/2026
```

## SBTS\_status\_log\_2025.xlsx

[Open the file](inputs/SBTS_status_log_2025.xlsx) · Excel workbook, 23 KB

**Sheet: Events**

| EVENT\_NO | KEYED | MEMBER\_NO | SFX | EVENT | EFF\_DATE | DETAIL | BY | REF |
|---|---|---|---|---|---|---|---|---|
| E2501 | 2025-01-06 | 4001864 | 00 | ADDR | 2025-01-06 | Change received | YW |   |
| E2502 | 2025-01-06 | 4023904 | 00 | ADDR | 2025-01-06 | Per USPS notice | YW |   |
| E2503 | 2025-01-14 | 4052825 | 00 | BANK | 2025-01-14 | Change received | JT |   |
| E2504 | 2025-01-14 | 4059469 | 00 | RETIRE | 2025-02-01 | App complete, award approved | YW | AWARD |
| E2505 | 2025-01-16 | 4028434 | 00 | BANK | 2025-01-16 | Per USPS notice | JT |   |
| E2506 | 2025-01-18 | 4036093 | 00 | MARR | 2025-01-05 | Married. Spouse DOB 12/20/1986 | JT |   |
| E2507 | 2025-01-19 | 4026788 | 00 | DEATH | 2025-01-11 | Pension stopped | YW | CERT |
| E2508 | 2025-01-19 | 4048722 | 00 | ADDR | 2025-01-19 | Per USPS notice | JT |   |
| E2509 | 2025-01-20 | 4044767 | 00 | RETIRE | 2025-02-01 | Award approved | JT | AWARD |
| E2510 | 2025-01-21 | 4013588 | 00 | ADDR | 2025-01-21 | Change by phone, form to follow | JT |   |
| E2511 | 2025-01-23 | 4033130 | 00 | RETIRE | 2025-02-01 | App complete, award approved | YW | AWARD |
| E2512 | 2025-01-25 | 4039251 | 00 | ADDR | 2025-01-25 | Per USPS notice | YW |   |
| E2513 | 2025-01-26 | 4002612 | 00 | ADDR | 2025-01-26 | Per USPS notice | YW |   |
| E2514 | 2025-01-26 | 4004771 | 00 | PHONE | 2025-01-26 | Change by phone, form to follow | JT |   |
| E2515 | 2025-01-26 | 4009452 | 00 | RETIRE | 2025-02-01 | Award processed | JT | AWARD |
| E2516 | 2025-01-26 | 4035500 | 00 | DEATH | 2025-01-07 | J&amp;S 50. Spouse set up | JT | CERT |
| E2517 | 2025-01-27 | 4029588 | 00 | ADDR | 2025-01-27 | Change by phone, form to follow | YW |   |
| E2518 | 2025-01-27 | 4046634 | 00 | PHONE | 2025-01-27 | Change by phone, form to follow | JT |   |
| E2519 | 2025-01-30 | 4002113 | 00 | DEATH | 2025-01-20 | J&amp;S 100. Spouse set up | JT | CERT |
| E2520 | 2025-02-03 | 4040406 | 00 | MARR | 2025-01-18 | Married. Wife DOB 06/21/1988 | YW |   |
| E2521 | 2025-02-04 | 4011009 | 00 | ADDR | 2025-02-04 | Per USPS notice | YW |   |
| E2522 | 2025-02-09 | 4040971 | 00 | ADDR | 2025-02-09 | Change received | YW |   |
| E2523 | 2025-02-11 | 4037446 | 00 | ADDR | 2025-02-11 | Change by phone, form to follow | JT |   |
| E2524 | 2025-02-12 | 4028400 | 00 | BANK | 2025-02-12 | Change by phone, form to follow | YW |   |
| E2525 | 2025-02-14 | 4026813 | 00 | RETIRE | 2025-03-01 | App complete, award approved | JT | AWARD |
| E2526 | 2025-02-16 | 4007330 | 00 | BANK | 2025-02-16 | Per form | JT |   |
| E2527 | 2025-02-16 | 4022912 | 00 | DIV | 2025-01-27 | Divorce final, no order received | YW |   |
| E2528 | 2025-02-16 | 4036765 | 00 | DEATH | 2025-02-04 | J&amp;S 50. Spouse set up | JT | CERT |
| E2529 | 2025-02-16 | 4038675 | 00 | RETIRE | 2025-03-01 | App complete, award approved | YW | AWARD |
| E2530 | 2025-02-19 | 4038633 | 00 | RETIRE | 2025-03-01 | App complete, award approved | JT | AWARD |
| E2531 | 2025-02-20 | 4003140 | 00 | PHONE | 2025-02-20 | Change received | JT |   |
| E2532 | 2025-02-22 | 4003030 | 00 | BANK | 2025-02-22 | Per form | YW |   |
| E2533 | 2025-02-23 | 4024238 | 00 | RETIRE | 2025-03-01 | Award processed | YW | AWARD |
| E2534 | 2025-03-02 | 4009569 | 00 | PHONE | 2025-03-02 | Change by phone, form to follow | YW |   |
| E2535 | 2025-03-04 | 4056393 | 00 | DEATH | 2025-02-14 | Pension stopped | YW | CERT |
| E2536 | 2025-03-04 | 4058074 | 00 | PHONE | 2025-03-04 | Change received | YW |   |
| E2537 | 2025-03-10 | 4020582 | 00 | DOBCORR | 2025-03-10 | DOB was 12/04/1974, should be 01/04/1975 per birth certificate | JT |   |
| E2538 | 2025-03-10 | 4046288 | 00 | MARR | 2025-02-13 | Married. Spouse DOB 02/02/1984 | JT |   |
| E2539 | 2025-03-11 | 4061026 | 00 | ADDR | 2025-03-11 | Change received | JT |   |
| E2540 | 2025-03-14 | 4056152 | 00 | ADDR | 2025-03-14 | Change by phone, form to follow | YW |   |
| E2541 | 2025-03-16 | 4006893 | 00 | RETIRE | 2025-04-01 | Award processed | YW | AWARD |
| E2542 | 2025-03-16 | 4029628 | 00 | RETIRE | 2025-04-01 | Award processed | YW | AWARD |
| E2543 | 2025-03-18 | 4047220 | 00 | ADDR | 2025-03-18 | Change by phone, form to follow | JT |   |
| E2544 | 2025-03-21 | 4061524 | 00 | CASHOUT | 2025-04-01 | Small benefit paid in one sum, 5,208.48 | YW |   |
| E2545 | 2025-03-22 | 4005079 | 00 | RETIRE | 2025-04-01 | App complete, award approved | JT | AWARD |
| E2546 | 2025-03-22 | 4009878 | 00 | DIV | 2025-03-02 | Divorce final, no order received | YW |   |
| E2547 | 2025-03-22 | 4019583 | 00 | CASHOUT | 2025-04-01 | Small benefit paid in one sum, 4,689.86 | YW |   |
| E2548 | 2025-03-23 | 4023347 | 00 | RETIRE | 2025-04-01 | App complete, award approved | JT | AWARD |
| E2549 | 2025-03-23 | 4057616 | 00 | DISAB | 2025-04-01 | Award processed | JT | AWARD |
| E2550 | 2025-03-26 | 4016527 | 00 | ADDR | 2025-03-26 | Change received | YW |   |
| E2551 | 2025-03-27 | 4006255 | 00 | RETIRE | 2025-04-01 | App complete, award approved | YW | AWARD |
| E2552 | 2025-03-29 | 4041175 | 00 | DEATH | 2025-03-08 | Pension stopped | JT | CERT |
| E2553 | 2025-04-02 | 4035491 | 00 | HOLD | 2025-04-01 | 02/01 and 03/01 mailings came back, phone disconnected. Checks stopped. Presume deceased, taken off listing | YW | S25-0107 |
| E2554 | 2025-04-02 | 4037071 | 00 | SSNCORR | 2025-04-02 | Last four was 1165, should be 1156 per card | YW |   |
| E2555 | 2025-04-03 | 4043218 | 00 | DIV | 2025-03-14 | Divorce final, no order received | JT |   |
| E2556 | 2025-04-04 | 4044069 | 00 | LEAVE | 2025-03-03 | On leave, see letter | JT | S25-0119 |
| E2557 | 2025-04-04 | 4055677 | 00 | BANK | 2025-04-04 | Per form | YW |   |
| E2558 | 2025-04-06 | 4006582 | 00 | BANK | 2025-04-06 | Per USPS notice | JT |   |
| E2559 | 2025-04-08 | 4009452 | 00 | BANK | 2025-04-08 | Per form | JT |   |

… (176 more rows in the original file)

**Sheet: Awards**

| MEMBER\_NO | NAMEKEY | TYPE | ASD | FORM | LIFE\_AMT | MONTHLY | SPOUSE\_SEX | SPOUSE\_DOB | FIRST\_CHECK | BY |
|---|---|---|---|---|---|---|---|---|---|---|
| 4009452 | DAHL,T | Pension | 2025-02-01 | L60 | 2346.36 | 2346.36 |   |   | 2025-02-01 | JT |
| 4033130 | NELS,D | Pension | 2025-02-01 | J50 | 1318.59 | 1189.37 | F | 1965-02-23 | 2025-02-01 | JT |
| 4044767 | SMIT,T | Pension | 2025-02-01 | L60 | 1110.7 | 1110.7 |   |   | 2025-02-01 | JT |
| 4059469 | CHEN,G | Pension | 2025-02-01 | J50 | 1133.05 | 1008.41 | F | 1967-12-23 | 2025-02-01 | JT |
| 4024238 | ANDE,W | Pension | 2025-03-01 | J75 | 1638.44 | 1410.7 | F | 1961-07-11 | 2025-03-01 | JT |
| 4026813 | HAMI,T | Pension | 2025-03-01 | L60 | 1909.26 | 1909.26 |   |   | 2025-03-01 | JT |
| 4038633 | TRAN,S | Pension | 2025-03-01 | J75 | 1457.75 | 1258.04 | F | 1960-08-21 | 2025-03-01 | JT |
| 4038675 | SVEN,M | Pension | 2025-03-01 | J50 | 1321.4 | 1194.55 | F | 1969-12-04 | 2025-03-01 | JT |
| 4005079 | ORTI,W | Pension | 2025-04-01 | L60 | 1393.69 | 1393.69 |   |   | 2025-04-01 | JT |
| 4006255 | HAMI,H | Pension | 2025-04-01 | L60 | 730.85 | 730.85 |   |   | 2025-04-01 | JT |
| 4006893 | DAVI,B | Pension | 2025-04-01 | L60 | 1705.91 | 1705.91 |   |   | 2025-04-01 | JT |
| 4023347 | REED,V | Pension | 2025-04-01 | J50 | 1443 | 1300.14 | F | 1966-05-09 | 2025-04-01 | JT |
| 4029628 | KIMB,S | Pension | 2025-04-01 | J50 | 1698.82 | 1522.14 | F | 1962-06-22 | 2025-04-01 | JT |
| 4057616 | SORE,L | Disability | 2025-04-01 | J100 | 1269.51 | 1038.46 | F | 1984-08-02 | 2025-04-01 | JT |
| 4012585 | LARS,S | Pension | 2025-05-01 | J75 | 578.1 | 496.59 | F | 1966-04-06 | 2025-05-01 | JT |
| 4035178 | COLL,G | Pension | 2025-05-01 | L60 | 1763.2 | 1763.2 |   |   | 2025-05-01 | JT |
| 4041963 | HERN,G | Pension | 2025-05-01 | L60 | 1101.84 | 1101.84 |   |   | 2025-05-01 | JT |
| 4036604 | CARV,B | Pension | 2025-06-01 | L60 | 872.53 | 872.53 |   |   | 2025-10-01 | JT |
| 4050480 | VANC,L | Pension | 2025-06-01 | L60 | 1571.49 | 1571.49 |   |   | 2025-06-01 | JT |
| 4008138 | LUND,E | Disability | 2025-07-01 | L60 | 1719.94 | 1719.94 |   |   | 2025-07-01 | JT |
| 4008328 | CARL,P | Pension | 2025-07-01 | L60 | 1170.1 | 1170.1 |   |   | 2025-07-01 | JT |
| 4011847 | ROSS,M | Pension | 2025-07-01 | J100 | 843.17 | 694.77 | F | 1967-06-15 | 2025-07-01 | JT |
| 4018625 | EVAN,N | Disability | 2025-07-01 | L60 | 929.66 | 929.66 |   |   | 2025-07-01 | JT |
| 4044062 | SMIT,W | Pension | 2025-07-01 | J100 | 1658.57 | 1376.61 | F | 1963-11-23 | 2025-07-01 | JT |
| 4006414 | PHAM,P | Pension | 2025-08-01 | L60 | 1926.79 | 1926.79 |   |   | 2025-08-01 | JT |
| 4006498 | WHIT,M | Pension | 2025-08-01 | L60 | 1075.76 | 1075.76 |   |   | 2025-10-01 | JT |
| 4025475 | BROW,V | Pension | 2025-08-01 | L60 | 1334.02 | 1334.02 |   |   | 2025-08-01 | JT |
| 4028434 | LIND,C | Pension | 2025-08-01 | L60 | 1548.29 | 1548.29 |   |   | 2025-08-01 | JT |
| 4030483 | WAGN,T | Pension | 2025-08-01 | J100 | 1341.4 | 1116.04 | M | 1961-06-24 | 2025-08-01 | JT |
| 4034184 | RAMI,E | Pension | 2025-08-01 | J50 | 1899.3 | 1715.07 | F | 1965-01-17 | 2025-08-01 | JT |
| 4035038 | WALK,B | Disability | 2025-08-01 | L60 | 938.04 | 938.04 |   |   | 2025-08-01 | JT |
| 4024539 | FISH,T | Pension | 2025-09-01 | J50 | 1788.55 | 1607.91 | F | 1964-06-15 | 2025-09-01 | JT |
| 4036198 | MAGN,G | Pension | 2025-09-01 | L60 | 1852.7 | 1852.7 |   |   | 2025-09-01 | JT |
| 4038681 | PERE,E | Pension | 2025-09-01 | L60 | 622.57 | 622.57 |   |   | 2025-09-01 | JT |
| 4031526 | PERE,P | Pension | 2025-10-01 | L60 | 1605.61 | 1605.61 |   |   | 2025-10-01 | JT |
| 4039648 | RUIZ,D | Pension | 2025-10-01 | L60 | 1165.27 | 1165.27 |   |   | 2025-10-01 | JT |
| 4048900 | WRIG,W | Pension | 2025-10-01 | L60 | 1644.14 | 1644.14 |   |   | 2025-10-01 | JT |
| 4060749 | EVAN,G | Pension | 2025-10-01 | J50 | 1062.42 | 945.55 | F | 1970-10-21 | 2025-10-01 | JT |
| 4004017 | KIMB,C | Pension | 2025-11-01 | J100 | 2397.75 | 1949.37 | F | 1962-04-23 | 2025-11-01 | JT |
| 4010783 | HOLM,K | Pension | 2025-11-01 | L60 | 894.74 | 894.74 |   |   | 2025-11-01 | JT |
| 4027196 | LOPE,A | Pension | 2025-11-01 | L60 | 1700.7 | 1700.7 |   |   | 2025-11-01 | JT |
| 4004914 | LOPE,C | Pension | 2025-12-01 | L60 | 2136.85 | 2136.85 |   |   | 2025-12-01 | JT |
| 4015024 | PERE,M | Pension | 2025-12-01 | L60 | 726.03 | 726.03 |   |   | 2025-12-01 | JT |
| 4047006 | SULL,M | Pension | 2025-12-01 | L60 | 2192.07 | 2192.07 |   |   | 2025-12-01 | JT |
| 4050486 | DIAZ,P | Pension | 2025-12-01 | J50 | 1366.41 | 1218.84 | F | 1962-01-28 | 2025-12-01 | JT |
| 4058074 | CHEN,S | Pension | 2025-12-01 | J50 | 1340.43 | 1215.77 | F | 1969-08-26 | 2025-12-01 | JT |
| 4060131 | REYE,A | Pension | 2025-12-01 | J75 | 1775.02 | 1537.17 | F | 1960-12-13 | 2025-12-01 | JT |
| 4009118 | LARS,L | Pension | 2026-01-01 | J50 | 660.55 | 587.89 | F | 1960-03-04 | 2026-01-01 | JT |
| 4015214 | FOST,L | Pension | 2026-01-01 | J50 | 1474.8 | 1322.9 | F | 1965-08-20 | 2026-01-01 | JT |
| 4032623 | MCDO,D | Pension | 2026-01-01 | L60 | 1399.49 | 1399.49 |   |   | 2026-01-01 | JT |
| 4048845 | LIND,L | Pension | 2026-01-01 | J50 | 1398.24 | 1264.01 | F | 1972-11-01 | 2026-01-01 | JT |
| 4011610 | MILL,N | Pension | 2026-02-01 | L60 | 1933.52 | 1933.52 |   |   | 2026-02-01 | JT |
| 4028689 | QUIN,M | Pension | 2026-02-01 | J50 | 1455.95 | 1310.36 | M | 1968-05-06 | 2026-02-01 | JT |
| 4036133 | LARS,D | Pension | 2026-03-01 | J50 | 1564.25 | 1407.83 | F | 1967-06-05 | 2026-03-01 | JT |

**Sheet: Survivors set up**

| DECEASED\_NO | DOD | PAID\_UNDER\_NO | SFX | NAMEKEY | SSN4 | SEX | DOB | RELATION | MONTHLY | FIRST\_CHECK |
|---|---|---|---|---|---|---|---|---|---|---|
| 4002113 | 2025-01-20 | 4002113 | 01 | KOWA,N | 4308 | F | 1947-03-28 | Spouse | 876.66 | 2025-02-01 |
| 4035500 | 2025-01-07 | 4035500 | 01 | VANC,K | 5100 | F | 1936-01-20 | Spouse | 821.47 | 2025-02-01 |
| 4036765 | 2025-02-04 | 4036765 | 01 | NELS,A | 8654 | F | 1947-04-21 | Spouse | 752.77 | 2025-03-01 |
| 4029665 | 2025-03-20 | 4029665 | 01 | VANC,B | 6294 | F | 1955-03-13 | Spouse | 365.74 | 2025-04-01 |
| 4055704 | 2025-03-14 | 4055704 | 01 | COLL,P | 3551 | M | 1984-02-11 | Son | 964.96 | 2025-04-01 |
| 4042832 | 2025-05-31 | 4042832 | 01 | RUIZ,M | 6646 | F | 1950-09-05 | Spouse | 1110.91 | 2025-06-01 |
| 4059929 | 2025-05-20 | 4018005 | 01 | GREE,R | 9520 | F | 1966-08-13 | Spouse | 435.63 | 2025-06-01 |
| 4003777 | 2025-06-17 | 4003777 | 01 | STEV,C | 3698 | F | 1950-07-18 | Spouse | 894.7 | 2025-07-01 |
| 4005883 | 2025-07-02 | 4005883 | 01 | NGUY,W | 1345 | F | 1953-09-12 | Spouse | 1649.54 | 2025-08-01 |
| 4017243 | 2025-07-05 | 4017243 | 01 | GOME,R | 0439 | F | 1938-06-12 | Spouse | 411.05 | 2025-08-01 |
| 4020912 | 2025-08-15 | 4020912 | 01 | CLAR,H | 7587 | F | 1942-02-11 | Spouse | 427.74 | 2025-09-01 |
| 4025240 | 2025-08-15 | 4025240 | 01 | DAHL,R | 9608 | F | 1953-03-26 | Spouse | 455.01 | 2025-09-01 |
| 4045802 | 2025-08-21 | 4045802 | 01 | GREE,A | 0798 | F | 1990-11-03 | Daughter | 882.52 | 2025-09-01 |
| 4023138 | 2025-09-09 | 4023138 | 01 | LARS,N | 2055 | F | 1937-11-25 | Spouse | 1075.82 | 2025-10-01 |
| 4038893 | 2025-09-10 | 4038893 | 01 | LOPE,C | 1654 | F | 1955-10-06 | Spouse | 490.57 | 2025-10-01 |
