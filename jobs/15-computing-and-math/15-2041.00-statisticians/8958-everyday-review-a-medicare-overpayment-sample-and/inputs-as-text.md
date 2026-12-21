# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Goldberg\_email\_2026-01-12.eml

[Open the file](inputs/Goldberg_email_2026-01-12.eml) · email, 2 KB

```
From: Dwight Goldberg <dgoldberg@castnerhealthlaw.com>
To: Judith Howard <jhoward@rionortestat.com>
Cc: Maria Simpson <msimpson@vallealtohh.com>
Date: Mon, 12 Jan 2026 16:47:08 -0700
Subject: Valle Alto Home Health / TBIP HH-25-0417 - statistical review

Judith,

Thanks for taking this on. Background: Trinity Basin Integrity Partners
reviewed 90 home health claims for Valle Alto (Maria Simpson,
administrator, copied) and extrapolated to two years of claims. The MAC's
demand letter is dated December 29, 2025 and asks for $1,278,308. I will
file the redetermination request by January 28 so that recoupment does not
start, and I want your report attached as an exhibit.

What I need the report to answer:

1. Was this a proper probability sample, and can TBIP's selection be
reproduced from what they gave us?
2. Is the $1,278,308 calculated correctly? If not, what is the right
figure, and how much does each problem account for?
3. Is there anything else in the design, the precision or the
documentation that the reviewer ought to know about, and how much weight
would you put on it?

Please be straight about what TBIP did properly. I would sooner hear it
from you than from their statistician, and I don't want to argue a point
that won't hold up.

I'm handling the clinical side separately with a nurse consultant, so for
your purposes take TBIP's allowed amount on each claim as given. Some of
those denials may be reversed later. When that happens I'll need the
number rerun quickly, so please set up the spreadsheet so that changing a
claim's allowed amount carries through to the result.

The people reading this at the MAC are not statisticians. Plain language
in the body, please, with the math where someone can check it.

TBIP's production is attached: methodology, universe, frame, findings and
their program output. Their cover letter confirms that this is the
complete statistical file. Beneficiary numbers are already masked.

Dwight

Dwight Goldberg
Castner Health Law PLLC
El Paso, Texas
```

## HH-25-0417\_extrapolation\_listing.txt

[Open the file](inputs/HH-25-0417_extrapolation_listing.txt) · text, 2 KB

```
                              TRINITY BASIN INTEGRITY PARTNERS                              
                      STRATIFIED DIFFERENCE / MEAN-PER-UNIT APPRAISAL                       
                       Case HH-25-0417   Valle Alto Home Health, Inc.                       
        Run 11:02 Thursday, November 6, 2025   Program STRATEST.SAS   Analyst L. FOX        

Analysis variable : OVERPAYMENT
Sampling unit     : claim (30-day period)
Input             : FINDINGS (90 obs), NSTRATA (3 obs)

 STRATUM       N     n  NONZERO        MEAN     STD DEV        EST TOTAL      STD ERROR
--------------------------------------------------------------------------------------------
       1     893    30       10    254.7463    442.7034       227,488.48      70,955.05
       2   1,423    30       14    619.5900    751.0093       881,676.57     193,046.84
       3     574    30       15    821.4837   1133.3156       471,531.62     115,623.38
--------------------------------------------------------------------------------------------
   TOTAL   2,890    90       39                             1,580,696.67     235,945.90

Finite population correction applied : YES
Variance divisor                    : n-1
Reference distribution               : normal

CONFIDENCE LEVEL (TWO-SIDED)           Z       LOWER LIMIT       UPPER LIMIT   PRECISION
80 PERCENT                        1.2816      1,278,308.41      1,883,084.93      19.13%
90 PERCENT                        1.6449      1,192,589.26      1,968,804.08      24.55%
95 PERCENT                        1.9600      1,118,242.71      2,043,150.63      29.26%

SAMPLE OVERPAYMENT (ACTUAL)                   50,874.60
SAMPLE PAID                                  146,636.25
POINT ESTIMATE                             1,580,696.67
ONE-SIDED 90 PERCENT LOWER LIMIT           1,278,308.41

                                       END OF LISTING                                       
```

## HH-25-0417\_sample\_findings.xlsx

[Open the file](inputs/HH-25-0417_sample_findings.xlsx) · Excel workbook, 17 KB

**Sheet: Findings**

| SAMPLE\_ID | STRATUM | FRAME\_SEQ | DCN | BENE\_ID | FROM\_DT | THRU\_DT | HIPPS\_BILLED | HIPPS\_REVIEW | PAID\_AMT | ALLOWED\_AMT | OVERPAYMENT | REASON | REVIEWER | REVIEW\_DT | NOTES |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1-01 | 1 | 2592 | 22433856563107TXR | B2245 | 2024-10-21 | 2024-11-19 | 3LB11 | 3LB11 | 350.37 | 350.37 | 0 | NF | JM | 2025-06-12 | Documentation supports services as billed. Late entry note accepted. |
| 1-02 | 1 | 2063 | 22422056087207TXR | B5309 | 2024-07-03 | 2024-08-01 | 3LB11 | 3LB11 | 204.96 | 204.96 | 0 | NF | KT | 2025-06-12 | Documentation supports services as billed. |
| 1-03 | 1 | 254 | 22313055090307TXR | B9844 | 2023-03-13 | 2023-04-06 | 3IA11 | 3IA11 | 1085.37 | 1085.37 | 0 | NF | KT | 2025-06-10 | Documentation supports services as billed. Late entry note accepted. |
| 1-04 | 1 | 1948 | 22419459615607TXR | B1486 | 2024-06-06 | 2024-07-05 | 3CA11 | 3CA11 | 1221.23 | 1221.23 | 0 | NF | KT | 2025-06-12 | Documentation supports services as billed. Late entry note accepted. |
| 1-05 | 1 | 188 | 22310757551307TXR | B1742 | 2023-03-04 | 2023-04-02 | 3HA31 | 3HA31 | 1298.49 | 1298.49 | 0 | NF | JM | 2025-06-10 | Supported as billed. |
| 1-06 | 1 | 844 | 22328859951207TXR | B2142 | 2023-09-07 | 2023-10-06 | 3IA21 |   | 1142.56 | 0 | 1142.56 | F2F | KT | 2025-06-17 | Face-to-face encounter dated 104 days before start of care; outside required window. |
| 1-07 | 1 | 1037 | 22333857442807TXR | B4046 | 2023-10-22 | 2023-11-20 | 3AA11 | 3AA11 | 1118.34 | 1118.34 | 0 | NF | JM | 2025-06-20 | Documentation supports services as billed. |
| 1-08 | 1 | 2231 | 22426156058907TXR | B9262 | 2024-07-16 | 2024-08-14 | 3BA11 | 3BA11 | 1243.49 | 1243.49 | 0 | NF | KT | 2025-06-18 | No findings. |
| 1-09 | 1 | 2032 | 22421450267307TXR | B9897 | 2024-06-15 | 2024-07-14 | 3DB11 | 3DB11 | 1295.32 | 1295.32 | 0 | NF | KT | 2025-06-19 | Documentation supports services as billed. |
| 1-10 | 1 | 11 | 22302758375607TXR | B2515 | 2022-12-28 | 2023-01-06 | 3IA11 |   | 1085.37 | 0 | 1085.37 | HMB | KT | 2025-06-17 | Notes for wk 2-4 state pt attends adult day activity 3x/wk, no taxing effort documented. |
| 1-11 | 1 | 532 | 22321555016107TXR | B5113 | 2023-06-12 | 2023-07-11 | 3LA11 |   | 1041.58 | 0 | 1041.58 | SKN | JM | 2025-06-27 | Skilled need not supported; stable chronic condition, teaching repeated from prior periods. |
| 1-12 | 1 | 412 | 22317954964207TXR | B9875 | 2023-05-30 | 2023-06-22 | 3DA11 | 3DA11 | 1074.38 | 427.42 | 646.96 | VIS | JM | 2025-06-23 | Aide and PT visits without signed notes disallowed; period falls below LUPA threshold and repriced per visit. |
| 1-13 | 1 | 2078 | 22422552164807TXR | B1420 | 2024-06-23 | 2024-07-22 | 3GA11 | 3GA11 | 288.42 | 288.42 | 0 | NF | LN | 2025-06-24 | No findings. |
| 1-14 | 1 | 1055 | 22334250423607TXR | B5045 | 2023-10-27 | 2023-11-25 | 3CA21 | 3CA21 | 1269.47 | 1269.47 | 0 | NF | KT | 2025-06-23 | Documentation supports services as billed. Late entry note accepted. |
| 1-15 | 1 | 2548 | 22433054249707TXR | B3072 | 2024-10-15 | 2024-11-13 | 3CA21 |   | 1285.58 | 0 | 1285.58 | HMB | LN | 2025-06-27 | Homebound status not supported. Visit notes show patient driving self to appointments. |
| 1-16 | 1 | 2780 | 22502458080707TXR | B7470 | 2024-11-25 | 2024-12-24 | 3KA11 |   | 1121.41 | 0 | 1121.41 | HMB | LN | 2025-06-30 | Record does not describe taxing effort to leave home; homebound criteria not met. |
| 1-17 | 1 | 1632 | 22412157973307TXR | B5375 | 2024-03-14 | 2024-04-12 | 3CA11 | 3CA11 | 1221.23 | 438.6 | 782.63 | VIS | JM | 2025-06-30 | Aide and PT visits without signed notes disallowed; period falls below LUPA threshold and repriced per visit. |
| 1-18 | 1 | 2373 | 22429450939007TXR | B1183 | 2024-09-04 | 2024-10-03 | 3LB11 | 3LB11 | 1255.67 | 1255.67 | 0 | NF | JM | 2025-07-03 | Documentation supports services as billed. |
| 1-19 | 1 | 230 | 22312258617507TXR | B4388 | 2023-03-16 | 2023-04-14 | 3FA21 | 3FA21 | 1211.77 | 1211.77 | 0 | NF | JM | 2025-07-02 | Documentation supports services as billed. Late entry note accepted. |
| 1-20 | 1 | 1738 | 22414954264307TXR | B7021 | 2024-03-30 | 2024-04-25 | 3KB11 | 3KB11 | 355.15 | 355.15 | 0 | NF | KT | 2025-06-30 | Documentation supports services as billed. |
| 1-21 | 1 | 559 | 22322257596207TXR | B8164 | 2023-07-28 | 2023-08-06 | 3JC21 | 3JC21 | 427.42 | 427.42 | 0 | NF | KT | 2025-07-10 | Supported as billed. |
| 1-22 | 1 | 265 | 22313555221207TXR | B3241 | 2023-04-23 | 2023-05-10 | 3AB11 | 3AB11 | 64.91 | 64.91 | 0 | NF | LN | 2025-07-08 | No findings. |
| 1-23 | 1 | 2459 | 22431250663607TXR | B9262 | 2024-09-14 | 2024-10-13 | 3BA11 | 3BA11 | 1243.49 | 1243.49 | 0 | NF | KT | 2025-07-08 | No findings. Homebound status and skilled need supported. |
| 1-24 | 1 | 217 | 22311758686607TXR | B9480 | 2023-03-26 | 2023-04-24 | 3HC31 | 3HC31 | 479.83 | 479.83 | 0 | NF | LN | 2025-07-11 | No findings. Homebound status and skilled need supported. |
| 1-25 | 1 | 2153 | 22424254617307TXR | B1412 | 2024-07-21 | 2024-08-02 | 2JA31 |   | 276.47 | 0 | 276.47 | SKN | KT | 2025-07-18 | Skilled need not supported; stable chronic condition, teaching repeated from prior periods. |
| 1-26 | 1 | 382 | 22316959027807TXR | B8098 | 2023-04-29 | 2023-05-28 | 3KA11 | 3KA11 | 1107.35 | 1107.35 | 0 | NF | KT | 2025-07-16 | Supported as billed. |
| 1-27 | 1 | 1170 | 22400659695807TXR | B9140 | 2023-11-29 | 2023-12-28 | 3BA11 | 3BA11 | 1227.91 | 1227.91 | 0 | NF | KT | 2025-07-15 | No findings. |
| 1-28 | 1 | 856 | 22329251388207TXR | B9005 | 2023-08-20 | 2023-09-15 | 3HB11 | 3HA11 | 1266.03 | 1063.39 | 202.64 | FUN | KT | 2025-07-15 | Functional impairment level recoded per clinician narrative. |
| 1-29 | 1 | 538 | 22321754055707TXR | B4980 | 2023-06-15 | 2023-07-14 | 3IA21 | 3IA11 | 1142.56 | 1085.37 | 57.19 | COM | LN | 2025-07-16 | Secondary dx not supported in record; comorbidity adjustment removed. |
| 1-30 | 1 | 2212 | 22425753059807TXR | B4640 | 2024-08-07 | 2024-09-05 | 2IC11 | 2IC11 | 438.6 | 438.6 | 0 | NF | KT | 2025-07-22 | Documentation supports services as billed. Late entry note accepted. |
| 2-01 | 2 | 2356 | 22429052491207TXR | B5555 | 2024-09-05 | 2024-10-04 | 3HC31 |   | 1800.37 | 0 | 1800.37 | SKN | KT | 2025-07-23 | Observation &amp; assessment beyond 3 wks w/o change in condition. Not skilled. |
| 2-02 | 2 | 2110 | 22423251696507TXR | B5118 | 2024-07-18 | 2024-08-07 | 3CC21 | 3CC21 | 1760.02 | 426.65 | 1333.37 | VIS | LN | 2025-07-24 | Aide and PT visits without signed notes disallowed; period falls below LUPA threshold and repriced per visit. |
| 2-03 | 2 | 819 | 22328359396207TXR | B9607 | 2023-08-22 | 2023-09-20 | 1GB11 | 1GB11 | 1892.53 | 1892.53 | 0 | NF | LN | 2025-07-21 | Supported as billed. |
| 2-04 | 2 | 2340 | 22428657583207TXR | B9563 | 2024-09-04 | 2024-10-03 | 3BB11 |   | 1480.37 | 0 | 1480.37 | POC | JM | 2025-07-22 | Plan of care signed by physician after final claim was billed. |
| 2-05 | 2 | 2084 | 22422558766507TXR | B1557 | 2024-07-05 | 2024-08-03 | 3IB31 | 3IB31 | 1597.76 | 438.6 | 1159.16 | VIS | KT | 2025-07-29 | Aide and PT visits without signed notes disallowed; period falls below LUPA threshold and repriced per visit. |
| 2-06 | 2 | 1466 | 22408154638007TXR | B2023 | 2024-01-25 | 2024-02-23 | 3LB21 | 3LC21 | 1321.76 | 1520.02 | 0 | UPC | KT | 2025-08-01 | Functional level supported by record is higher than billed. HIPPS recoded upward. |
| 2-07 | 2 | 1315 | 22404658886107TXR | B7030 | 2024-01-05 | 2024-01-24 | 3BB21 | 3BB21 | 1558.28 | 1558.28 | 0 | NF | KT | 2025-08-01 | Documentation supports services as billed. Late entry note accepted. |
| 2-08 | 2 | 1730 | 22414756788807TXR | B6281 | 2024-04-11 | 2024-05-04 | 3CB21 |   | 1530.45 | 0 | 1530.45 | SKN | KT | 2025-08-01 | Observation &amp; assessment beyond 3 wks w/o change in condition. Not skilled. |
| 2-10 | 2 | 1763 | 22415356231607TXR | B5045 | 2024-04-24 | 2024-05-23 | 3CB21 | 3CB21 | 1530.45 | 1530.45 | 0 | NF | KT | 2025-07-28 | No findings. Homebound status and skilled need supported. |
| 2-11 | 2 | 148 | 22309156310607TXR | B9882 | 2023-02-06 | 2023-02-28 | 3CC11 |   | 1651.07 | 0 | 1651.07 | POC | KT | 2025-08-07 | Plan of care signed by physician after final claim was billed. |
| 2-12 | 2 | 875 | 22329756756007TXR | B2419 | 2023-09-19 | 2023-10-18 | 3AB31 | 3AB31 | 1625.65 | 1625.65 | 0 | NF | KT | 2025-08-04 | No findings. |
| 2-13 | 2 | 1068 | 22334651532607TXR | B3669 | 2023-11-16 | 2023-11-26 | 3HC11 |   | 1455.97 | 0 | 1455.97 | F2F | KT | 2025-08-06 | Face-to-face encounter dated 104 days before start of care; outside required window. |
| 2-14 | 2 | 1497 | 22408958485007TXR | B8274 | 2024-02-05 | 2024-03-05 | 1DB11 | 1DB11 | 1878.29 | 1878.29 | 0 | NF | JM | 2025-08-05 | No findings. Homebound status and skilled need supported. |
| 2-15 | 2 | 575 | 22322759108207TXR | B9836 | 2023-07-20 | 2023-08-06 | 3KC31 |   | 1851.14 | 0 | 1851.14 | SKN | JM | 2025-08-15 | Observation &amp; assessment beyond 3 wks w/o change in condition. Not skilled. |
| 2-16 | 2 | 1825 | 22416857200707TXR | B4179 | 2024-04-14 | 2024-05-13 | 3GB11 |   | 1321.76 | 0 | 1321.76 | HMB | KT | 2025-08-15 | Notes for wk 2-4 state pt attends adult day activity 3x/wk, no taxing effort documented. |
| 2-17 | 2 | 1758 | 22415252414907TXR | B3143 | 2024-04-28 | 2024-05-27 | 3FB21 | 3FB21 | 1460.89 | 1460.89 | 0 | NF | LN | 2025-08-14 | No findings. |
| 2-18 | 2 | 140 | 22308756175207TXR | B6234 | 2023-02-23 | 2023-03-05 | 3EB21 | 3EB21 | 1318.93 | 1318.93 | 0 | NF | LN | 2025-08-12 | No findings. |
| 2-19 | 2 | 877 | 22329852679207TXR | B2183 | 2023-09-10 | 2023-10-09 | 3JB11 | 3JB11 | 1344.35 | 1344.35 | 0 | NF | KT | 2025-08-14 | No findings. |
| 2-20 | 2 | 2380 | 22429652310607TXR | B3596 | 2024-09-11 | 2024-10-10 | 3HA31 | 3HA11 | 1314.97 | 1076.88 | 238.09 | COM | KT | 2025-08-22 | Secondary dx not supported in record; comorbidity adjustment removed. |
| 2-21 | 2 | 182 | 22310655212207TXR | B4022 | 2023-02-15 | 2023-03-16 | 3CB11 | 3CB21 | 1435.71 | 1511.27 | 0 | UPC | JM | 2025-08-18 | Comorbidity documented and treated but not reported. HIPPS recoded upward. |
| 2-23 | 2 | 2549 | 22433055707207TXR | B3649 | 2024-10-18 | 2024-11-16 | 3FC31 | 3FC31 | 1948.89 | 1948.89 | 0 | NF | LN | 2025-08-19 | No findings. Homebound status and skilled need supported. |
| 2-24 | 2 | 2573 | 22433557530507TXR | B1725 | 2024-09-29 | 2024-10-28 | 1LB21 | 1LB21 | 1916.55 | 288.42 | 1628.13 | VIS | JM | 2025-08-20 | Aide and PT visits without signed notes disallowed; period falls below LUPA threshold and repriced per visit. |
| 2-25 | 2 | 1431 | 22407454175607TXR | B5726 | 2024-02-09 | 2024-03-09 | 3FC11 | 3FC11 | 1596.02 | 1596.02 | 0 | NF | KT | 2025-08-20 | No findings. Homebound status and skilled need supported. |
| 2-26 | 2 | 240 | 22312759840807TXR | B8089 | 2023-03-28 | 2023-04-26 | 3BB11 | 3BB11 | 1461.81 | 1461.81 | 0 | NF | JM | 2025-08-29 | Documentation supports services as billed. Late entry note accepted. |
| 2-27 | 2 | 1794 | 22416156191307TXR | B4151 | 2024-04-30 | 2024-05-29 | 3IC11 | 3IC11 | 1504.89 | 1504.89 | 0 | NF | KT | 2025-08-29 | No findings. |
| 2-28 | 2 | 1721 | 22414559514607TXR | B3629 | 2024-04-12 | 2024-05-11 | 3IA31 | 3IA11 | 1342.1 | 1099.14 | 242.96 | COM | JM | 2025-08-25 | Secondary dx not supported in record; comorbidity adjustment removed. |
| 2-29 | 2 | 2488 | 22431851441807TXR | B3596 | 2024-10-11 | 2024-11-09 | 3HA31 | 3HA31 | 1314.97 | 1314.97 | 0 | NF | JM | 2025-08-27 | Documentation supports services as billed. Late entry note accepted. |
| 2-30 | 2 | 2653 | 22435453048007TXR | B4562 | 2024-11-17 | 2024-12-16 | 3EC11 |   | 1459.15 | 0 | 1459.15 | POC | LN | 2025-08-26 | POC unsigned. No attestation submitted. |
| 2-31 | 2 | 550 | 22322052741707TXR | B4086 | 2023-07-01 | 2023-07-13 | 3CB11 |   | 1435.71 | 0 | 1435.71 | POC | KT | 2025-09-02 | Plan of care signed by physician after final claim was billed. |

… (31 more rows in the original file)

**Sheet: Replaced**

| SAMPLE\_ID | FRAME\_SEQ | DCN | BENE\_ID | FROM\_DT | THRU\_DT | PAID\_AMT | REASON FOR REPLACEMENT | REPLACED BY |
|---|---|---|---|---|---|---|---|---|
| 2-09 | 2288 | 22427550641007TXR | B3038 | 2024-07-30 | 2024-08-28 | 1672.02 | Claim cancelled by provider (TOB 328) 05/06/2025, payment returned in full. No claim to review. | 2-31 |
| 2-22 | 2235 | 22426357061907TXR | B1548 | 2024-07-22 | 2024-08-20 | 1419.15 | Claim cancelled by provider (TOB 328) 05/19/2025, payment returned in full. No claim to review. | 2-32 |

**Sheet: Codes**

| Code | Meaning |
|---|---|
| NF | No finding |
| F2F | Face-to-face encounter requirement not met (denied in full) |
| HMB | Homebound status not supported (denied in full) |
| POC | Plan of care not signed / not timely (denied in full) |
| SKN | Skilled need not supported (denied in full) |
| FUN | Functional impairment level recoded |
| COM | Comorbidity adjustment recoded |
| VIS | Visits not documented; claim repriced |
| UPC | Recoded to higher payment |
| OVERPAYMENT | PAID\_AMT less ALLOWED\_AMT. Entered as 0.00 where ALLOWED\_AMT exceeds PAID\_AMT. |
| ALLOWED\_AMT | Amount payable on review, net of sequestration (same basis as PAID\_AMT) |
| REVIEWER | JM, KT, LN = clinical reviewers; LN = L. Nunez, RN, review manager |

## HH-25-0417\_sampling\_frame.xlsx

[Open the file](inputs/HH-25-0417_sampling_frame.xlsx) · Excel workbook, 193 KB

**Sheet: FRAME**

| FRAME\_SEQ | DCN | BENE\_ID | FROM\_DT | THRU\_DT | HIPPS | PAID\_AMT | STRATUM | RANDNO | SAMPLE\_STATUS | SAMPLE\_ID |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22300552278107TXR | B1505 | 2022-12-03 | 2023-01-01 | 1HB21 | 1932.37 | 2 | 0.5772 |   |   |
| 2 | 22300852248107TXR | B8584 | 2022-12-05 | 2023-01-03 | 1LB11 | 1797.9 | 2 | 0.4737 |   |   |
| 3 | 22301252210407TXR | B2697 | 2022-12-09 | 2023-01-05 | 2AA31 | 2423.7 | 3 | 0.6941 |   |   |
| 4 | 22301555996607TXR | B1742 | 2022-12-04 | 2023-01-02 | 2HA31 | 2304.86 | 3 | 0.5347 |   |   |
| 5 | 22301855778707TXR | B4022 | 2022-12-17 | 2023-01-15 | 2CB11 | 2548.38 | 3 | 0.4899 |   |   |
| 6 | 22301954157707TXR | B8443 | 2022-12-07 | 2023-01-05 | 2DA11 | 1907.12 | 2 | 0.4082 |   |   |
| 7 | 22302058060207TXR | B3710 | 2022-12-18 | 2023-01-06 | 3KB21 | 1387.62 | 2 | 0.0792 |   |   |
| 8 | 22302456228207TXR | B4180 | 2023-01-03 | 2023-01-17 | 1KB11 | 1911.42 | 2 | 0.9985 |   |   |
| 9 | 22302556337107TXR | B9701 | 2022-12-24 | 2023-01-22 | 1LB21 | 1892.53 | 2 | 0.4786 |   |   |
| 10 | 22302756029507TXR | B9060 | 2022-12-25 | 2023-01-23 | 1HC21 | 2222.26 | 3 | 0.1815 |   |   |
| 11 | 22302758375607TXR | B2515 | 2022-12-28 | 2023-01-06 | 3IA11 | 1085.37 | 1 | 0.0146 | S | 1-10 |
| 12 | 22302859917107TXR | B6214 | 2022-12-08 | 2023-01-06 | 1IB21 | 1972.21 | 2 | 0.1572 |   |   |
| 13 | 22302959290207TXR | B9457 | 2022-12-10 | 2023-01-08 | 2CA21 | 2253.34 | 3 | 0.6318 |   |   |
| 14 | 22302959916607TXR | B7568 | 2022-12-18 | 2023-01-16 | 1IA11 | 1573.78 | 2 | 0.5042 |   |   |
| 15 | 22303154103807TXR | B4321 | 2022-12-28 | 2023-01-26 | 2GB21 | 2438.64 | 3 | 0.6676 |   |   |
| 16 | 22303158949107TXR | B5926 | 2022-12-26 | 2023-01-13 | 1CA31 | 2135.19 | 3 | 0.0185 | S | 3-11 |
| 17 | 22303254722207TXR | B4384 | 2022-12-22 | 2023-01-20 | 2BB11 | 2594.75 | 3 | 0.4149 |   |   |
| 18 | 22303255834107TXR | B5183 | 2022-12-14 | 2023-01-12 | 1FB21 | 2091.74 | 3 | 0.5202 |   |   |
| 19 | 22303257342707TXR | B8906 | 2022-12-11 | 2023-01-09 | 1DB21 | 1952.29 | 2 | 0.0789 |   |   |
| 20 | 22303452453107TXR | B6696 | 2022-12-20 | 2023-01-18 | 3EB11 | 1252.98 | 1 | 0.3747 |   |   |
| 21 | 22303453787407TXR | B3170 | 2022-12-29 | 2023-01-25 | 3CA21 | 1269.47 | 1 | 0.6611 |   |   |
| 22 | 22303550195807TXR | B4168 | 2022-12-21 | 2023-01-19 | 1FC31 | 2790.36 | 3 | 0.2978 |   |   |
| 23 | 22303652356407TXR | B2408 | 2023-01-06 | 2023-01-28 | 1DB21 | 1952.29 | 2 | 0.2686 |   |   |
| 24 | 22303658163807TXR | B4612 | 2022-12-30 | 2023-01-28 | 2CB21 | 2682.51 | 3 | 0.3454 |   |   |
| 25 | 22303758803107TXR | B3235 | 2023-01-02 | 2023-01-31 | 1CC11 | 345.69 | 1 | 0.1442 |   |   |
| 26 | 22303853548007TXR | B2122 | 2022-12-25 | 2023-01-23 | 3JC31 | 1887.72 | 2 | 0.0646 |   |   |
| 27 | 22304050567807TXR | B7893 | 2023-01-05 | 2023-02-03 | 1HB21 | 1932.37 | 2 | 0.1263 |   |   |
| 28 | 22304156748507TXR | B3156 | 2023-01-02 | 2023-01-31 | 1BB21 | 2231.19 | 3 | 0.4432 |   |   |
| 29 | 22304252863007TXR | B1360 | 2023-01-15 | 2023-01-28 | 1JA11 | 1637.5 | 2 | 0.7008 |   |   |
| 30 | 22304358806907TXR | B1972 | 2022-12-17 | 2023-01-15 | 3AB11 | 1331.29 | 2 | 0.3136 |   |   |
| 31 | 22304454363207TXR | B3128 | 2022-12-24 | 2023-01-22 | 3KB11 | 1318.24 | 2 | 0.84 |   |   |
| 32 | 22304454657307TXR | B6081 | 2023-01-05 | 2023-02-03 | 1JC11 | 2241.66 | 3 | 0.1924 |   |   |
| 33 | 22304551295007TXR | B8414 | 2022-12-20 | 2023-01-18 | 1CC21 | 2520.05 | 3 | 0.0669 |   |   |
| 34 | 22304553024507TXR | B1742 | 2023-01-03 | 2023-02-01 | 3HA31 | 1298.49 | 1 | 0.6001 |   |   |
| 35 | 22304554500507TXR | B6509 | 2022-12-21 | 2023-01-19 | 1CC21 | 2520.05 | 3 | 0.093 |   |   |
| 36 | 22304555936007TXR | B5932 | 2022-12-29 | 2023-01-27 | 2LA21 | 1946.11 | 2 | 0.3703 |   |   |
| 37 | 22304559542907TXR | B9745 | 2022-12-23 | 2023-01-21 | 1GB21 | 1992.13 | 2 | 0.6301 |   |   |
| 38 | 22304658156207TXR | B1972 | 2023-01-16 | 2023-01-28 | 3AB11 | 1331.29 | 2 | 0.5456 |   |   |
| 39 | 22304754707207TXR | B8443 | 2023-01-06 | 2023-02-04 | 3DA11 | 1074.38 | 1 | 0.384 |   |   |
| 40 | 22304757560807TXR | B9935 | 2023-01-07 | 2023-02-05 | 2AA11 | 1984.92 | 2 | 0.594 |   |   |
| 41 | 22304758257507TXR | B3241 | 2022-12-24 | 2023-01-22 | 1AB11 | 1930.31 | 2 | 0.3879 |   |   |
| 42 | 22304758564107TXR | B6234 | 2022-12-25 | 2023-01-23 | 3EB21 | 1318.93 | 2 | 0.7154 |   |   |
| 43 | 22304759449307TXR | B4388 | 2022-12-16 | 2023-01-14 | 2FB21 | 2560.58 | 3 | 0.9378 |   |   |
| 44 | 22304854145807TXR | B7568 | 2023-01-17 | 2023-02-15 | 3IA11 | 1085.37 | 1 | 0.2056 |   |   |
| 45 | 22304953191907TXR | B1951 | 2022-12-27 | 2023-01-25 | 2BC11 | 2983.9 | 3 | 0.8374 |   |   |
| 46 | 22304953282007TXR | B4980 | 2023-01-16 | 2023-02-14 | 2IA21 | 345.69 | 1 | 0.1939 |   |   |
| 47 | 22305056281707TXR | B5917 | 2023-01-27 | 2023-02-08 | 3HA21 | 1119.37 | 1 | 0.2552 |   |   |
| 48 | 22305056834407TXR | B1233 | 2023-01-10 | 2023-02-08 | 1EB31 | 134.14 | 1 | 0.2742 |   |   |
| 49 | 22305151355407TXR | B9882 | 2023-01-07 | 2023-02-05 | 1CC11 | 2393.99 | 3 | 0.0586 |   |   |
| 50 | 22305154329607TXR | B4596 | 2023-01-02 | 2023-01-31 | 1AC21 | 2336.81 | 3 | 0.6816 |   |   |
| 51 | 22305154555007TXR | B4168 | 2023-01-20 | 2023-02-18 | 3FC31 | 1924.47 | 2 | 0.4131 |   |   |
| 52 | 22305250215607TXR | B4022 | 2023-01-16 | 2023-02-14 | 3CB11 | 1435.71 | 2 | 0.5556 |   |   |
| 53 | 22305350504107TXR | B3235 | 2023-02-01 | 2023-02-18 | 3CC11 | 1651.07 | 2 | 0.3596 |   |   |
| 54 | 22305353124307TXR | B9321 | 2023-01-20 | 2023-02-18 | 2KC11 | 2690.92 | 3 | 0.3834 |   |   |
| 55 | 22305353491107TXR | B4211 | 2023-01-11 | 2023-02-09 | 1JA21 | 1723.54 | 2 | 0.1589 |   |   |
| 56 | 22305353932107TXR | B6800 | 2023-01-02 | 2023-01-31 | 1FB11 | 1987.15 | 2 | 0.6145 |   |   |
| 57 | 22305356947207TXR | B4384 | 2023-01-21 | 2023-02-19 | 3BB11 | 1461.81 | 2 | 0.1169 |   |   |
| 58 | 22305359956307TXR | B5917 | 2022-12-28 | 2023-01-26 | 1HA21 | 1623.24 | 2 | 0.2422 |   |   |
| 59 | 22305453321907TXR | B6434 | 2022-12-22 | 2023-01-20 | 3IC11 | 1486.03 | 2 | 0.7087 |   |   |

… (2,728 more rows in the original file)

**Sheet: Key**

| Field | Description |
|---|---|
| FRAME\_SEQ | Record order after sort by DCN, ascending |
| DCN | Document control number |
| BENE\_ID | Masked beneficiary number |
| HIPPS | Billed HIPPS code |
| PAID\_AMT | Medicare payment to provider, net of sequestration |
| STRATUM | 1, 2 or 3 by PAID\_AMT; see methodology sec. 4 |
| RANDNO | SAS RANUNI, seed 81425, assigned in FRAME\_SEQ order |
| SAMPLE\_STATUS | S = selected; R = selected, later replaced; A = alternate used |
| SAMPLE\_ID | Stratum - selection order within stratum |

## HH-25-0417\_sampling\_methodology.pdf

[Open the file](inputs/HH-25-0417_sampling_methodology.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
TRINITY BASIN INTEGRITY PARTNERS
Case HH-25-0417
Contains claim data. Handle as confidential.
Page 1
Statistical Sampling and Overpayment Estimation Methodology
Provider
Valle Alto Home Health, Inc., El Paso, Texas
Case number
HH-25-0417
Period reviewed
Claims with through dates January 1, 2023 to December 31, 2024
Prepared by
Luis Fox, MS, Statistician
Date
November 14, 2025
1. Purpose
This document describes how Trinity Basin Integrity Partners (TBIP) selected a sample of home health
claims paid to Valle Alto Home Health, Inc. and used the review results to estimate the overpayment for the
period. TBIP determined that a high level of payment error was present, based on the error rates found in
three rounds of Targeted Probe and Educate (TPE) review by the MAC, and statistical sampling was
approved on February 18, 2025. Sampling and estimation follow the Medicare Program Integrity Manual,
Pub. 100-08, Chapter 8, section 8.4.
2. Universe and sampling unit
The sampling unit is the claim, which under the Patient-Driven Groupings Model covers one 30-day period
of care. The universe is all final home health claims (TOB 329 and 327) submitted by the provider with a
through date in the period reviewed. It was extracted on March 3, 2025 and holds 2,960 claims with total
payments of $4,475,898.10. Payment amounts are net of sequestration.
3. Sampling frame
Two groups of claims were removed from the universe to form the sampling frame: claims with no payment,
and then claims that had already been medically reviewed by the MAC under TPE (PRIOR_REV field). The
frame was sorted by DCN in ascending order and numbered. Each claim appears once.
Table 1. From universe to frame
Claims
Paid
Universe
2,960
$4,475,898.10
Less: zero payment (denied or rejected)
70
$0.00
Less: paid claims with prior TPE review
103
$164,889.74
Sampling frame
2,787
$4,311,008.36
4. Stratification
The frame was divided into three strata by paid amount. Boundaries were set by the cumulative square root
of frequency rule of Dalenius and Hodges, using $100 classes. The resulting boundaries are $1,300 and
$2,000; a claim equal to a boundary falls in the higher stratum.

--- page 2 of 3 ---
TRINITY BASIN INTEGRITY PARTNERS
Case HH-25-0417
Contains claim data. Handle as confidential.
Page 2
Table 2. Strata
Stratum
Paid amount
Claims in frame
Total paid
Mean
Std. dev.
Sample
1
Under $1,300.00
859
$799,492.46
$930.72
$406.70
30
2
$1,300.00 to $1,999.99
1,373
$2,159,902.97
$1,573.13
$189.33
30
3
$2,000.00 and over
555
$1,351,612.93
$2,435.34
$332.89
30
Total
2,787
$4,311,008.36
$1,546.83
$604.38
90
5. Sample size
A sample of 90 claims was drawn, 30 from each stratum. The size was set with regard to the clinical review
hours available and to the general guideline that 30 or more units per stratum will support the use of the
normal distribution in estimation.
6. Selection
Random numbers were generated in SAS 9.4 with the RANUNI function and a seed of 81425, one number
per claim, in a single pass of the frame in sorted order. Within each stratum, claims were ordered by random
number from lowest to highest and the first 30 were selected. The SAMPLE_ID shows the stratum and the
order of selection. The frame file gives the random number for every claim.
Records were requested from the provider on April 8, 2025. Two selected claims, 2-09 and 2-22, were
cancelled by the provider in May 2025, before records were received, and the payments were returned.
These claims could not be reviewed. They were replaced by the next two claims in random number order in
stratum 2 (2-31 and 2-32), which kept the stratum sample at 30.
7. Medical review
Claims were reviewed by licensed nurses between June and October 2025 under the direction of Laura
Nunez, RN. For each claim the reviewer recorded the amount payable on the documentation submitted. The
overpayment is the paid amount less that amount. Where review supported a payment higher than the
amount paid, the overpayment was entered as zero. Of the 90 claims, 39 had an overpayment, totaling
$50,874.60.
8. Estimation
The total overpayment was estimated with the stratified mean-per-unit estimator. In each stratum the mean
overpayment per sampled claim was multiplied by the number of claims in the stratum, and the results were
summed:
T = Σ Nh yh       SE(T) = [ Σ Nh
2 (1 - nh/Nh) sh
2 / nh ]1/2
where yh and sh are the sample mean and standard deviation of the overpayment in stratum h. The
recommended recovery is the lower limit of the one-sided 90 percent confidence interval, T - 1.2816 x
SE(T). Using the lower limit works to the benefit of the provider.

--- page 3 of 3 ---
TRINITY BASIN INTEGRITY PARTNERS
Case HH-25-0417
Contains claim data. Handle as confidential.
Page 3
Table 3. Results
Estimated overpayment
Standard error
Stratum 1
$227,488.48
$70,955.05
Stratum 2
$881,676.57
$193,046.84
Stratum 3
$471,531.62
$115,623.38
Point estimate, all strata
$1,580,696.67
$235,945.90
One-sided 90 percent lower limit
$1,278,308.41
TBIP recommends that the MAC seek recovery of $1,278,308.
9. Files supplied
HH-25-0417_universe.csv (universe as extracted); HH-25-0417_sampling_frame.xlsx (frame, strata,
random numbers, selections); HH-25-0417_sample_findings.xlsx (results by claim, replaced claims, codes);
HH-25-0417_extrapolation_listing.txt (program output).
Luis Fox, MS
Statistician, Trinity Basin Integrity Partners
```

## HH-25-0417\_universe.csv

[Open the file](inputs/HH-25-0417_universe.csv) · CSV table, 231 KB

| DCN | BENE\_ID | TOB | FROM\_DT | THRU\_DT | HIPPS | LUPA | PAID\_DT | PAID\_AMT | STATUS | PRIOR\_REV |
|---|---|---|---|---|---|---|---|---|---|---|
| 22300552278107TXR | B1505 | 329 | 2022-12-03 | 2023-01-01 | 1HB21 | N | 2023-01-19 | 1932.37 | P |   |
| 22300852248107TXR | B8584 | 329 | 2022-12-05 | 2023-01-03 | 1LB11 | N | 2023-01-22 | 1797.90 | P |   |
| 22301252210407TXR | B2697 | 329 | 2022-12-09 | 2023-01-05 | 2AA31 | N | 2023-01-26 | 2423.70 | P |   |
| 22301555996607TXR | B1742 | 329 | 2022-12-04 | 2023-01-02 | 2HA31 | N | 2023-01-29 | 2304.86 | P |   |
| 22301855778707TXR | B4022 | 329 | 2022-12-17 | 2023-01-15 | 2CB11 | N | 2023-02-01 | 2548.38 | P |   |
| 22301954157707TXR | B8443 | 329 | 2022-12-07 | 2023-01-05 | 2DA11 | N | 2023-02-02 | 1907.12 | P |   |
| 22302058060207TXR | B3710 | 329 | 2022-12-18 | 2023-01-06 | 3KB21 | N | 2023-02-03 | 1387.62 | P |   |
| 22302254406307TXR | B8685 | 329 | 2022-12-19 | 2023-01-17 | 1HB11 | N | 2023-02-05 | 0.00 | R |   |
| 22302456228207TXR | B4180 | 329 | 2023-01-03 | 2023-01-17 | 1KB11 | N | 2023-02-07 | 1911.42 | P |   |
| 22302556337107TXR | B9701 | 329 | 2022-12-24 | 2023-01-22 | 1LB21 | N | 2023-02-08 | 1892.53 | P |   |
| 22302756029507TXR | B9060 | 329 | 2022-12-25 | 2023-01-23 | 1HC21 | N | 2023-02-10 | 2222.26 | P |   |
| 22302758375607TXR | B2515 | 329 | 2022-12-28 | 2023-01-06 | 3IA11 | N | 2023-02-10 | 1085.37 | P |   |
| 22302859917107TXR | B6214 | 329 | 2022-12-08 | 2023-01-06 | 1IB21 | N | 2023-02-11 | 1972.21 | P |   |
| 22302959290207TXR | B9457 | 329 | 2022-12-10 | 2023-01-08 | 2CA21 | N | 2023-02-12 | 2253.34 | P |   |
| 22302959916607TXR | B7568 | 329 | 2022-12-18 | 2023-01-16 | 1IA11 | N | 2023-02-12 | 1573.78 | P |   |
| 22303154103807TXR | B4321 | 329 | 2022-12-28 | 2023-01-26 | 2GB21 | N | 2023-02-14 | 2438.64 | P |   |
| 22303158949107TXR | B5926 | 329 | 2022-12-26 | 2023-01-13 | 1CA31 | N | 2023-02-14 | 2135.19 | P |   |
| 22303254722207TXR | B4384 | 329 | 2022-12-22 | 2023-01-20 | 2BB11 | N | 2023-02-15 | 2594.75 | P |   |
| 22303255834107TXR | B5183 | 329 | 2022-12-14 | 2023-01-12 | 1FB21 | N | 2023-02-15 | 2091.74 | P |   |
| 22303257342707TXR | B8906 | 329 | 2022-12-11 | 2023-01-09 | 1DB21 | N | 2023-02-15 | 1952.29 | P |   |
| 22303452453107TXR | B6696 | 329 | 2022-12-20 | 2023-01-18 | 3EB11 | N | 2023-02-17 | 1252.98 | P |   |
| 22303453787407TXR | B3170 | 329 | 2022-12-29 | 2023-01-25 | 3CA21 | N | 2023-02-17 | 1269.47 | P |   |
| 22303550195807TXR | B4168 | 329 | 2022-12-21 | 2023-01-19 | 1FC31 | N | 2023-02-18 | 2790.36 | P |   |
| 22303652356407TXR | B2408 | 329 | 2023-01-06 | 2023-01-28 | 1DB21 | N | 2023-02-19 | 1952.29 | P |   |
| 22303658163807TXR | B4612 | 329 | 2022-12-30 | 2023-01-28 | 2CB21 | N | 2023-02-19 | 2682.51 | P |   |
| 22303758803107TXR | B3235 | 329 | 2023-01-02 | 2023-01-31 | 1CC11 | Y | 2023-02-20 | 345.69 | P |   |
| 22303853548007TXR | B2122 | 329 | 2022-12-25 | 2023-01-23 | 3JC31 | N | 2023-02-21 | 1887.72 | P |   |
| 22304050567807TXR | B7893 | 329 | 2023-01-05 | 2023-02-03 | 1HB21 | N | 2023-02-23 | 1932.37 | P |   |
| 22304156748507TXR | B3156 | 329 | 2023-01-02 | 2023-01-31 | 1BB21 | N | 2023-02-24 | 2231.19 | P |   |
| 22304252863007TXR | B1360 | 329 | 2023-01-15 | 2023-01-28 | 1JA11 | N | 2023-02-25 | 1637.50 | P |   |
| 22304358806907TXR | B1972 | 329 | 2022-12-17 | 2023-01-15 | 3AB11 | N | 2023-02-26 | 1331.29 | P |   |
| 22304454363207TXR | B3128 | 329 | 2022-12-24 | 2023-01-22 | 3KB11 | N | 2023-02-27 | 1318.24 | P |   |
| 22304454657307TXR | B6081 | 329 | 2023-01-05 | 2023-02-03 | 1JC11 | N | 2023-02-27 | 2241.66 | P |   |
| 22304551295007TXR | B8414 | 329 | 2022-12-20 | 2023-01-18 | 1CC21 | N | 2023-02-28 | 2520.05 | P |   |
| 22304552956107TXR | B1505 | 329 | 2023-01-02 | 2023-01-31 | 3HB21 | N | 2023-02-28 | 0.00 | D |   |
| 22304553024507TXR | B1742 | 329 | 2023-01-03 | 2023-02-01 | 3HA31 | N | 2023-02-28 | 1298.49 | P |   |
| 22304554500507TXR | B6509 | 329 | 2022-12-21 | 2023-01-19 | 1CC21 | N | 2023-02-28 | 2520.05 | P |   |
| 22304555936007TXR | B5932 | 329 | 2022-12-29 | 2023-01-27 | 2LA21 | N | 2023-02-28 | 1946.11 | P |   |
| 22304559542907TXR | B9745 | 329 | 2022-12-23 | 2023-01-21 | 1GB21 | N | 2023-02-28 | 1992.13 | P |   |
| 22304658156207TXR | B1972 | 329 | 2023-01-16 | 2023-01-28 | 3AB11 | N | 2023-03-01 | 1331.29 | P |   |
| 22304754707207TXR | B8443 | 329 | 2023-01-06 | 2023-02-04 | 3DA11 | N | 2023-03-02 | 1074.38 | P |   |
| 22304757560807TXR | B9935 | 329 | 2023-01-07 | 2023-02-05 | 2AA11 | N | 2023-03-02 | 1984.92 | P |   |
| 22304758257507TXR | B3241 | 329 | 2022-12-24 | 2023-01-22 | 1AB11 | N | 2023-03-02 | 1930.31 | P |   |
| 22304758564107TXR | B6234 | 329 | 2022-12-25 | 2023-01-23 | 3EB21 | N | 2023-03-02 | 1318.93 | P |   |
| 22304759449307TXR | B4388 | 329 | 2022-12-16 | 2023-01-14 | 2FB21 | N | 2023-03-02 | 2560.58 | P |   |
| 22304854145807TXR | B7568 | 329 | 2023-01-17 | 2023-02-15 | 3IA11 | N | 2023-03-03 | 1085.37 | P |   |
| 22304953191907TXR | B1951 | 329 | 2022-12-27 | 2023-01-25 | 2BC11 | N | 2023-03-04 | 2983.90 | P |   |
| 22304953282007TXR | B4980 | 329 | 2023-01-16 | 2023-02-14 | 2IA21 | Y | 2023-03-04 | 345.69 | P |   |
| 22305056281707TXR | B5917 | 329 | 2023-01-27 | 2023-02-08 | 3HA21 | N | 2023-03-05 | 1119.37 | P |   |
| 22305056834407TXR | B1233 | 329 | 2023-01-10 | 2023-02-08 | 1EB31 | Y | 2023-03-05 | 134.14 | P |   |
| 22305151355407TXR | B9882 | 329 | 2023-01-07 | 2023-02-05 | 1CC11 | N | 2023-03-06 | 2393.99 | P |   |
| 22305154329607TXR | B4596 | 329 | 2023-01-02 | 2023-01-31 | 1AC21 | N | 2023-03-06 | 2336.81 | P |   |
| 22305154555007TXR | B4168 | 329 | 2023-01-20 | 2023-02-18 | 3FC31 | N | 2023-03-06 | 1924.47 | P |   |
| 22305250215607TXR | B4022 | 329 | 2023-01-16 | 2023-02-14 | 3CB11 | N | 2023-03-07 | 1435.71 | P |   |
| 22305350504107TXR | B3235 | 329 | 2023-02-01 | 2023-02-18 | 3CC11 | N | 2023-03-08 | 1651.07 | P |   |
| 22305353124307TXR | B9321 | 329 | 2023-01-20 | 2023-02-18 | 2KC11 | N | 2023-03-08 | 2690.92 | P |   |
| 22305353491107TXR | B4211 | 329 | 2023-01-11 | 2023-02-09 | 1JA21 | N | 2023-03-08 | 1723.54 | P |   |
| 22305353932107TXR | B6800 | 329 | 2023-01-02 | 2023-01-31 | 1FB11 | N | 2023-03-08 | 1987.15 | P |   |
| 22305356947207TXR | B4384 | 329 | 2023-01-21 | 2023-02-19 | 3BB11 | N | 2023-03-08 | 1461.81 | P |   |

… (2,901 more rows in the original file)
