# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GL\_Unearned\_Premium\_Tieout\_0626.xlsx

[Open the file](inputs/GL_Unearned_Premium_Tieout_0626.xlsx) · Excel workbook, 7 KB

**Sheet: UPR tie-out 0626**

| Alum Creek Mutual Insurance Company: Unearned premium, Farm &amp; Rural book, June 30, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prepared by O. Burke 07/08/2026. Balances shown as positive credits. |   |   |   |   |   |   |   |
| GL account | Product | PMS line | Policies in force (UPR-410) | PMS subledger (UPR-410) | Manual entries | GL balance 06/30/2026 | Unreconciled |
| 2410-10 | Farmowners | FO | 1151 | 3,672,304.40 | 1284 | 3,673,588.40 | 0 |
| 2410-20 | Country Homeowners | HO | 1625 | 1,797,491.61 | 0 | 1,797,491.61 | 0 |
| 2410-30 | Dwelling Fire | DF | 970 | 502680 | 0 | 502680 | 0 |
| 2410-40 | Personal &amp; Farm Umbrella | PU | 427 | 100131 | 0 | 100131 | 0 |
|   | Total |   | 4173 | 6,072,606.79 | 1284 | 6,073,890.79 | 0 |
| Manual entry: JE 0626-118, unearned portion of an added-dwelling endorsement on FO0031548, keyed in PMS on 07/02/2026 and so not in the June extract. Reverses in July. |   |   |   |   |   |   |   |

## Mock1\_Defect\_Log.xlsx

[Open the file](inputs/Mock1_Defect_Log.xlsx) · Excel workbook, 6 KB

**Sheet: Mock 1 defects**

| PolicyHarbor conversion defect log: Mock 1 (run 06/06/2026 on build 4.1.5, data as of 05/31/2026) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Log owner: P. Rogers. Vendor contact: A. McDonald, Harborline Software. As of 07/09/2026. |   |   |   |   |   |   |   |   |   |
| Defect | Severity | Lines | Description | Policies affected (Mock 1) | Resolution | Fixed in build | Date closed | Status | Comments |
| D-01 | 1 | DF | 6-month Dwelling Fire terms loaded with a 12-month expiration date. | 212 | Term months now drive expiration date. | 4.1.7 | 2026-06-17 | Closed |   |
| D-02 | 1 | All | Return-premium endorsements (trailing minus in PMS) loaded as positive amounts. Written and unearned premium overstated. | 118 | Signed-field parser corrected. | 4.2.1 | 2026-07-01 | Closed | Vendor unit test passed 07/01. |
| D-03 | 1 | HO, FO | Policies with a second mortgagee loaded twice. | 37 | Second mortgagee now added to the existing policy. | 4.1.7 | 2026-06-17 | Closed |   |
| D-04 | 1 | All | Policies in pending cancellation (PC) dropped from the load. | 21 | PC added to status table; loads as PENDCAN. | 4.1.7 | 2026-06-17 | Closed |   |
| D-05 | 2 | All | Coverage limit loaded in thousands (320 instead of 320,000). | 4102 | Multiplier added. | 4.1.7 | 2026-06-17 | Closed |   |
| D-06 | 2 | All | Leading zeros dropped from PMS agent number, so producer code came back blank. | 4102 | Agent number read as text. | 4.1.7 | 2026-06-17 | Closed |   |
| D-07 | 2 | All | Monthly EFT policies (plan E) loaded as MON-DIR. Insureds would get paper bills and no bank draft. | 887 | Pay plan table corrected. | 4.2.1 | 2026-07-01 | Closed | Vendor unit test passed 07/01. |
| D-08 | 3 | All | Named insured cut off at 30 characters. | 29 | Field length change scheduled for build 4.3. |   |   | Deferred | Accepted for Mock 2 by A. Stallworth 06/24. Policy Services to correct names by hand if not fixed by cutover. |

## Mock2\_Load\_Control\_Report.txt

[Open the file](inputs/Mock2_Load_Control_Report.txt) · text, 2 KB

```
HARBORLINE SOFTWARE - POLICYHARBOR CONVERSION TOOLKIT            PAGE 1
LOAD CONTROL REPORT  CNV-900                        RUN 07/11/26 14:52
CLIENT  ALUM CREEK MUTUAL INSURANCE CO    ENV  CONV2    CYCLE  MOCK 2
VALUATION DATE  06/30/26
----------------------------------------------------------------------
SOURCE FILES
  PMS.INFORCE    POLICY MASTER EXTRACT       CREATED 06/30/26 23:40
  PMS.STATUS     POLICY STATUS SNAPSHOT      CREATED 06/28/26 22:15
  XREF.TABLES    CROSSWALK V2.0              LOADED  07/10/26 16:05
----------------------------------------------------------------------
JOB CNV-PERS   BUILD 4.2.1      START 07/11/26 08:04   END 07/11/26 10:37
  PRODUCTS                          DF HO PU
  RECORDS READ                           3,210
  BYPASSED - NOT IN SCOPE                  183
  REJECTED                                  20
      E214 REFERENCE VALUE NOT FOUND        20
  POLICIES LOADED                        3,007
  WRITTEN PREMIUM LOADED          4,728,313.00
  JOB STATUS                        COMPLETED WITH WARNINGS

JOB CNV-FARM   BUILD 4.1.7      START 07/11/26 10:45   END 07/11/26 12:21
  PRODUCTS                          FO
  RECORDS READ                           1,204
  BYPASSED - NOT IN SCOPE                   51
  REJECTED                                   9
      E214 REFERENCE VALUE NOT FOUND         9
  POLICIES LOADED                        1,144
  WRITTEN PREMIUM LOADED          7,380,913.00
  JOB STATUS                        COMPLETED WITH WARNINGS

----------------------------------------------------------------------
ALL JOBS
  RECORDS READ                           4,414
  BYPASSED - NOT IN SCOPE                  234
  REJECTED                                  29
  POLICIES LOADED                        4,151
  WRITTEN PREMIUM LOADED         12,109,226.00

POST-LOAD JOB  UPR-CALC   ENGINE 4.2.1     RUN 07/11/26 13:30
  POLICIES VALUED                        4,151
  UNEARNED PREMIUM                6,044,468.83
----------------------------------------------------------------------
REJECT DETAIL FILE CNV-910 NOT REQUESTED FOR THIS RUN
*** END OF REPORT ***
```

## PMS\_INFORCE\_20260630.csv

[Open the file](inputs/PMS_INFORCE_20260630.csv) · CSV table, 454 KB

| POLNO | LOB | INSNAM | EFFDT | EXPDT | TRMMO | STAT | CANDT | AGTNO | CNTY | FORM | COVA | DEDUCT | BASPRM | ENDPRM | ENDDT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FO0031208 | FO | BEACHY THOMAS F | 1260313 | 1270313 | 12 | A | 0 | 0404 | 041 | F5 | 860 | 2500 | 6571.00 | 0.00 | 0 |
| FO0031215 | FO | WAGONER FARMS INC | 1251210 | 1261210 | 12 | A | 0 | 0242 | 023 | F3 | 420 | 1000 | 6796.00 | 0.00 | 0 |
| FO0031218 | FO | ROWLAND &amp; SONS FARMS | 1260404 | 1270404 | 12 | A | 0 | 0442 | 047 | F3 | 310 | 5000 | 8662.00 | 0.00 | 0 |
| FO0031220 | FO | HARTLEY CHARLES H | 1251019 | 1261019 | 12 | A | 0 | 0313 | 091 | F3 | 750 | 2500 | 5956.00 | 0.00 | 0 |
| FO0031229 | FO | THARP PAUL &amp; JASON | 1251017 | 1261017 | 12 | A | 0 | 0369 | 021 | F5 | 510 | 5000 | 12228.00 | 0.00 | 0 |
| FO0031235 | FO | OVERHOLT SUSAN &amp; GLENN | 1260521 | 1270521 | 12 | A | 0 | 0119 | 041 | F5 | 470 | 2500 | 6391.00 | 0.00 | 0 |
| FO0031240 | FO | CLEMMONS FAMILY FARMS LLC | 1251226 | 1261226 | 12 | A | 0 | 0345 | 127 | F2 | 830 | 5000 | 4271.00 | 255.00 | 1260514 |
| FO0031244 | FO | WORTHINGTON GLENN H | 1260109 | 1270109 | 12 | A | 0 | 0204 | 119 | F3 | 640 | 1000 | 2611.00 | 0.00 | 0 |
| FO0031253 | FO | MARSHALL DAIRY LLC | 1250723 | 1260723 | 12 | A | 0 | 0166 | 073 | F5 | 530 | 2500 | 11023.00 | 0.00 | 0 |
| FO0031254 | FO | YOUNG JOSEPH &amp; JAMES | 1250810 | 1260810 | 12 | A | 0 | 0404 | 041 | F3 | 650 | 5000 | 2954.00 | 0.00 | 0 |
| FO0031257 | FO | STALEY FARMS LLC | 1250730 | 1260730 | 12 | A | 0 | 0348 | 129 | F2 | 740 | 2500 | 5314.00 | 0.00 | 0 |
| FO0031260 | FO | COBLENTZ HAROLD T | 1250926 | 1260926 | 12 | A | 0 | 0313 | 091 | F2 | 640 | 5000 | 9437.00 | 0.00 | 0 |
| FO0031262 | FO | KELLER SANDRA K | 1260615 | 1270615 | 12 | A | 0 | 0169 | 089 | F3 | 530 | 2500 | 8433.00 | 0.00 | 0 |
| FO0031268 | FO | MILLER ALICE &amp; WAYNE | 1251205 | 1261205 | 12 | C | 1260307 | 0386 | 023 | F3 | 310 | 2500 | 4760.00 | 0.00 | 0 |
| FO0031271 | FO | GRUBB FAMILY FARMS LLC | 1251011 | 1261011 | 12 | A | 0 | 0146 | 047 | F5 | 240 | 1000 | 6183.00 | 0.00 | 0 |
| FO0031277 | FO | MILLER TIMOTHY &amp; AMANDA | 1260615 | 1270615 | 12 | A | 0 | 0115 | 023 | F3 | 700 | 2500 | 3643.00 | 0.00 | 0 |
| FO0031280 | FO | VANMETER ALICE &amp; FRANK | 1260609 | 1270609 | 12 | A | 0 | 0491 | 117 | F3 | 670 | 1000 | 2622.00 | 0.00 | 0 |
| FO0031281 | FO | HENSLEY CHRISTINE T | 1251115 | 1261115 | 12 | A | 0 | 0218 | 141 | F3 | 580 | 1000 | 10343.00 | 0.00 | 0 |
| FO0031287 | FO | KIRKPATRICK ALICE &amp; DOUGLAS | 1251122 | 1261122 | 12 | A | 0 | 0210 | 129 | F5 | 630 | 5000 | 5269.00 | 0.00 | 0 |
| FO0031296 | FO | ROWLAND TERESA &amp; JANET | 1260318 | 1270318 | 12 | A | 0 | 0314 | 097 | F2 | 460 | 5000 | 6297.00 | 0.00 | 0 |
| FO0031297 | FO | WALTERS DEBORAH E | 1260104 | 1270104 | 12 | A | 0 | 0261 | 047 | F2 | 590 | 2500 | 2823.00 | 0.00 | 0 |
| FO0031305 | FO | AMSTUTZ SCOTT B | 1251124 | 1261124 | 12 | A | 0 | 0287 | 083 | F3 | 900 | 1000 | 6576.00 | 572.00- | 1260405 |
| FO0031311 | FO | NEWLAND CHRISTINE &amp; DONALD | 1250629 | 1260629 | 12 | E | 0 | 0441 | 045 | F2 | 680 | 2500 | 5641.00 | 0.00 | 0 |
| FO0031316 | FO | STALEY BRENDA M | 1251214 | 1261214 | 12 | A | 0 | 0364 | 141 | F2 | 420 | 2500 | 2288.00 | 0.00 | 0 |
| FO0031317 | FO | FENSTERMAKER FARMS LLC | 1260409 | 1270409 | 12 | A | 0 | 0178 | 021 | F3 | 440 | 1000 | 6231.00 | 0.00 | 0 |
| FO0031322 | FO | HAMMOND DONALD &amp; RONALD | 1260119 | 1270119 | 12 | A | 0 | 0269 | 127 | F5 | 870 | 2500 | 6257.00 | 0.00 | 0 |
| FO0031326 | FO | WORTHINGTON JOAN E | 1250924 | 1260924 | 12 | A | 0 | 0242 | 023 | F3 | 270 | 2500 | 3170.00 | 166.00 | 1251018 |
| FO0031331 | FO | BAUMGARTNER RONALD B | 1260105 | 1270105 | 12 | A | 0 | 0261 | 047 | F2 | 840 | 1000 | 13469.00 | 0.00 | 0 |
| FO0031339 | FO | HOCHSTETLER &amp; SONS FARMS | 1260529 | 1270529 | 12 | A | 0 | 0181 | 097 | F5 | 540 | 5000 | 8552.00 | 0.00 | 0 |
| FO0031346 | FO | SHAFFER FARMS LLC | 1250817 | 1260817 | 12 | A | 0 | 0314 | 097 | F3 | 640 | 1000 | 4288.00 | 0.00 | 0 |
| FO0031354 | FO | LONGSTRETH RAYMOND &amp; SANDRA | 1260531 | 1270531 | 12 | A | 0 | 0181 | 117 | F3 | 590 | 5000 | 12731.00 | 0.00 | 0 |
| FO0031363 | FO | BRICKER RAYMOND &amp; KENNETH | 1251112 | 1261112 | 12 | A | 0 | 0225 | 083 | F5 | 730 | 2500 | 12130.00 | 0.00 | 0 |
| FO0031368 | FO | WINTERS ALICE &amp; ERIC | 1250807 | 1260807 | 12 | A | 0 | 0334 | 117 | F5 | 430 | 2500 | 6075.00 | 848.00- | 1260520 |
| FO0031372 | FO | KNISLEY HAROLD &amp; SHARON | 1251113 | 1261113 | 12 | A | 0 | 0106 | 021 | F3 | 310 | 2500 | 3961.00 | 0.00 | 0 |
| FO0031380 | FO | RINEHART FARMS LLC | 1251002 | 1261002 | 12 | A | 0 | 0287 | 083 | F3 | 300 | 5000 | 5281.00 | 0.00 | 0 |
| FO0031382 | FO | ADKINS ERIC B | 1260327 | 1270327 | 12 | A | 0 | 0106 | 021 | F3 | 710 | 1000 | 4805.00 | 0.00 | 0 |
| FO0031384 | FO | BLANKENSHIP FARMS LLC | 1260401 | 1270401 | 12 | A | 0 | 0473 | 091 | F5 | 650 | 1000 | 5019.00 | 0.00 | 0 |
| FO0031388 | FO | SHOEMAKER FARMS LLC | 1260512 | 1270512 | 12 | A | 0 | 0308 | 089 | F2 | 680 | 1000 | 11663.00 | 1601.00- | 1260630 |
| FO0031389 | FO | GRUBB DAIRY LLC | 1251102 | 1261102 | 12 | A | 0 | 0369 | 021 | F2 | 790 | 2500 | 7401.00 | 0.00 | 0 |
| FO0031393 | FO | ECKHART CHRISTINE E | 1260109 | 1270109 | 12 | A | 0 | 0169 | 083 | F3 | 260 | 1000 | 9593.00 | 1110.00 | 1260617 |
| FO0031395 | FO | MAST CAROL &amp; JASON | 1260317 | 1270317 | 12 | A | 0 | 0261 | 047 | F3 | 430 | 2500 | 11345.00 | 0.00 | 0 |
| FO0031398 | FO | GARVER RUTH &amp; TERESA | 1260529 | 1270529 | 12 | A | 0 | 0386 | 023 | F3 | 830 | 2500 | 7981.00 | 0.00 | 0 |
| FO0031406 | FO | STOUT ALICE &amp; RAYMOND | 1251223 | 1261223 | 12 | A | 0 | 0369 | 021 | F3 | 540 | 2500 | 2813.00 | 0.00 | 0 |
| FO0031408 | FO | KNISLEY GARY &amp; RUTH | 1250619 | 1260619 | 12 | E | 0 | 0386 | 159 | F5 | 710 | 2500 | 9916.00 | 0.00 | 0 |
| FO0031416 | FO | DETWEILER RUTH P | 1260421 | 1270421 | 12 | A | 0 | 0166 | 089 | F2 | 520 | 5000 | 2521.00 | 0.00 | 0 |
| FO0031419 | FO | BAUMGARTNER GLENN &amp; LARRY | 1250701 | 1260701 | 12 | A | 0 | 0240 | 021 | F5 | 830 | 2500 | 6643.00 | 0.00 | 0 |
| FO0031428 | FO | FRALEY FAMILY FARMS LLC | 1251122 | 1261122 | 12 | A | 0 | 0473 | 091 | F3 | 280 | 2500 | 9912.00 | 0.00 | 0 |
| FO0031437 | FO | WINTERS FAMILY FARMS LLC | 1260613 | 1270613 | 12 | A | 0 | 0210 | 129 | F3 | 800 | 5000 | 3480.00 | 0.00 | 0 |
| FO0031441 | FO | COBLENTZ JOAN A | 1260527 | 1270527 | 12 | A | 0 | 0128 | 045 | F2 | 540 | 2500 | 11304.00 | 0.00 | 0 |
| FO0031444 | FO | MULLINS CHARLES F | 1250909 | 1260909 | 12 | A | 0 | 0308 | 089 | F3 | 850 | 1000 | 9570.00 | 340.00 | 1251013 |
| FO0031453 | FO | ZIMMERMAN CAROL J | 1260415 | 1270415 | 12 | A | 0 | 0269 | 073 | F3 | 740 | 5000 | 2859.00 | 0.00 | 0 |
| FO0031458 | FO | SNIDER &amp; SONS FARMS | 1251206 | 1261206 | 12 | A | 0 | 0115 | 023 | F3 | 470 | 2500 | 11005.00 | 0.00 | 0 |
| FO0031466 | FO | MULLINS BRIAN &amp; DOUGLAS | 1251203 | 1261203 | 12 | A | 0 | 0443 | 049 | F5 | 770 | 1000 | 9419.00 | 0.00 | 0 |
| FO0031469 | FO | RATCLIFF FARMS LLC | 1251011 | 1261011 | 12 | A | 0 | 0178 | 023 | F5 | 610 | 2500 | 4318.00 | 0.00 | 0 |
| FO0031474 | FO | WALTERS CHARLES &amp; DIANE | 1251112 | 1261112 | 12 | A | 0 | 0287 | 083 | F2 | 550 | 2500 | 4652.00 | 811.00 | 1260320 |
| FO0031476 | FO | HENSLEY DOUGLAS P | 1250814 | 1260814 | 12 | A | 0 | 0269 | 119 | F2 | 260 | 2500 | 6403.00 | 0.00 | 0 |
| FO0031479 | FO | SNIDER NANCY &amp; STEVEN | 1250923 | 1260923 | 12 | A | 0 | 0404 | 041 | F5 | 720 | 2500 | 3748.00 | 0.00 | 0 |
| FO0031480 | FO | MARSHALL FARMS LLC | 1260414 | 1270414 | 12 | A | 0 | 0364 | 141 | F3 | 280 | 5000 | 7875.00 | 0.00 | 0 |
| FO0031482 | FO | EBERSOLE JASON S | 1260524 | 1270524 | 12 | A | 0 | 0248 | 041 | F3 | 480 | 2500 | 11655.00 | 0.00 | 0 |

… (4,355 more rows and more columns in the original file)

## PMS\_to\_PolicyHarbor\_Crosswalk\_v2.0.xlsx

[Open the file](inputs/PMS_to_PolicyHarbor_Crosswalk_v2.0.xlsx) · Excel workbook, 11 KB

**Sheet: Field Map**

| PMS to PolicyHarbor crosswalk, version 2.0 |   |   |   |   |
|---|---|---|---|---|
| Phase 1, Farm &amp; Rural book. Maintained by P. Rogers. Last updated 05/04/2026. |   |   |   |   |
| PMS field | Type | PMS description | PolicyHarbor field | Conversion rule |
| POLNO | Char 9 | Policy number, line prefix + 7 digits | PolicyNumber | Insert hyphen after prefix (FO0031204 = FO-0031204) |
| LOB | Char 2 | Line of business | ProductCode | Product table |
| INSNAM | Char 40 | Named insured | NamedInsured | Move as is, full length |
| EFFDT | Num 7 | Term effective date, CYYMMDD (1250815 = 08/15/2025) | EffectiveDate | Convert to YYYY-MM-DD |
| EXPDT | Num 7 | Term expiration date, CYYMMDD | ExpirationDate | Convert to YYYY-MM-DD |
| TRMMO | Num 2 | Term in months, 6 or 12 | TermMonths | Move as is |
| STAT | Char 2 | Policy status at month end | PolicyStatus | Status table |
| CANDT | Num 7 | Date cancellation processed, CYYMMDD. 0 = none | (not loaded) | Used for scope only |
| AGTNO | Char 4 | Agent number, leading zeros significant | ProducerCode | Producer table |
| CNTY | Char 3 | County of risk, Ohio FIPS | County | County table |
| FORM | Char 2 | Policy form | FormCode | Form table |
| COVA | Num 5 | Coverage A or umbrella limit, in thousands | CoverageLimit | Multiply by 1,000 |
| DEDUCT | Num 5 | All-peril deductible, whole dollars | Deductible | Move as is |
| BASPRM | Num 9.2 | Premium for the term at inception or renewal | BasePremium | Move as is |
| ENDPRM | Num 9.2 | Net mid-term endorsement premium. Returns carry a trailing minus (84.00-) | EndorsementPremium | Signed; return premium is negative |
| ENDDT | Num 7 | Endorsement effective date, CYYMMDD. 0 = none | EndorsementDate | Convert to YYYY-MM-DD; blank if 0 |
| (none) |   |   | WrittenPremium | Calculated: BasePremium + EndorsementPremium |
| PAYPLN | Char 1 | Payment plan | PayPlan | Pay plan table |
| BILTO | Char 1 | Bill-to party | BillTo | Bill-to table |
| UPRAMT | Num 9.2 | Unearned premium at month end per PMS | UnearnedPremium | Not converted. PolicyHarbor calculates its own value; see Conversion Plan section 5 |
| (none) |   |   | LoadJob | Set by conversion toolkit |

**Sheet: Codes**

| Table | PMS code | PMS meaning | PolicyHarbor value |
|---|---|---|---|
| Product | FO | Farmowners | FARM |
| Product | HO | Country Homeowners | HOME |
| Product | DF | Dwelling Fire | DWELL |
| Product | PU | Personal &amp; Farm Umbrella | UMBR |
| Status | A | Active | ACTIVE |
| Status | PC | Pending cancellation, notice sent, coverage still in force | PENDCAN |
| Status | C | Cancelled | (not converted) |
| Status | E | Expired, awaiting purge | (not converted) |
| Pay plan | A | Annual | ANNUAL |
| Pay plan | S | Semi-annual | SEMI |
| Pay plan | Q | Quarterly | QTR |
| Pay plan | M | Monthly, direct bill | MON-DIR |
| Pay plan | E | Monthly, electronic funds transfer | MON-EFT |
| Bill-to | I | Insured | INSURED |
| Bill-to | M | Mortgagee | MORTGAGEE |
| Form | F2 | Farm broad form | FARM-BROAD |
| Form | F3 | Farm special form | FARM-SPECIAL |
| Form | F5 | Farm comprehensive form | FARM-COMP |
| Form | H3 | Homeowners special | HO-3 |
| Form | H5 | Homeowners comprehensive | HO-5 |
| Form | H8 | Homeowners modified | HO-8 |
| Form | D1 | Dwelling basic | DP-1 |
| Form | D3 | Dwelling special | DP-3 |
| Form | U1 | Umbrella | UMB-1 |

**Sheet: County**

| PMS code | PolicyHarbor value |
|---|---|
| 021 | Champaign |
| 023 | Clark |
| 041 | Delaware |
| 045 | Fairfield |
| 047 | Fayette |
| 049 | Franklin |
| 073 | Hocking |
| 083 | Knox |
| 089 | Licking |
| 091 | Logan |
| 097 | Madison |
| 101 | Marion |
| 117 | Morrow |
| 119 | Muskingum |
| 127 | Perry |
| 129 | Pickaway |
| 141 | Ross |
| 159 | Union |

**Sheet: Producer**

| Producer table |   |   |
|---|---|---|
| Built from the agency master as of 04/30/2026. |   |   |
| PMS agent no. | Agency | PolicyHarbor producer code |
| 0106 | Worthington Insurance Services, Champaign Co. | P20450 |
| 0115 | Amstutz Insurance Agency, Clark Co. | P20286 |
| 0119 | Detweiler Farm Insurance Agency, Delaware Co. | P20529 |
| 0128 | Galloway Farm Insurance Agency, Fairfield Co. | P20148 |
| 0146 | Hartley Farm Insurance Agency, Fayette Co. | P20271 |
| 0160 | Newland Insurance Agency, Franklin Co. | P20334 |
| 0166 | Shoemaker &amp; Associates Insurance, Hocking Co. | P21746 |
| 0169 | VanMeter Insurance Services, Knox Co. | P21682 |
| 0178 | Fenstermaker Insurance Services, Licking Co. | P20948 |
| 0180 | Arnett &amp; Associates Insurance, Logan Co. | P21220 |
| 0181 | Goodrich &amp; Associates Insurance, Madison Co. | P21007 |
| 0190 | Bricker Insurance Services, Marion Co. | P21565 |
| 0191 | Coblentz Insurance Agency, Morrow Co. | P21582 |
| 0204 | Fraley Insurance Agency, Muskingum Co. | P21442 |
| 0208 | Foust Insurance Agency, Perry Co. | P20169 |
| 0210 | Mullins Farm Insurance Agency, Pickaway Co. | P21284 |
| 0218 | Tackett &amp; Associates Insurance, Ross Co. | P21300 |
| 0225 | Hensley Insurance Services, Union Co. | P20267 |
| 0240 | Crabtree Insurance Agency, Champaign Co. | P20421 |
| 0242 | Beachy Insurance Agency, Clark Co. | P21551 |
| 0248 | Brenneman Farm Insurance Agency, Delaware Co. | P20200 |
| 0257 | Ratcliff Insurance Services, Fairfield Co. | P21798 |
| 0261 | Landis &amp; Associates Insurance, Fayette Co. | P20907 |
| 0267 | Dunlap Insurance Agency, Franklin Co. | P21618 |
| 0269 | Garver &amp; Associates Insurance, Hocking Co. | P20315 |
| 0287 | Eckhart Insurance Services, Knox Co. | P20798 |
| 0308 | Hershberger &amp; Associates Insurance, Licking Co. | P21040 |
| 0313 | Stout Farm Insurance Agency, Logan Co. | P20858 |
| 0314 | Slaughter Insurance Agency, Madison Co. | P20402 |
| 0331 | Carpenter &amp; Associates Insurance, Marion Co. | P20625 |
| 0334 | Cremeans &amp; Associates Insurance, Morrow Co. | P20638 |
| 0336 | Oswalt Insurance Services, Muskingum Co. | P20736 |
| 0345 | Winters Farm Insurance Agency, Perry Co. | P21708 |
| 0348 | Yoder Farm Insurance Agency, Pickaway Co. | P20890 |
| 0364 | Clemmons &amp; Associates Insurance, Ross Co. | P21865 |
| 0368 | Shaffer Insurance Agency, Union Co. | P20766 |
| 0369 | Snider Farm Insurance Agency, Champaign Co. | P21625 |
| 0386 | Swartz &amp; Associates Insurance, Clark Co. | P21015 |
| 0404 | Holloway &amp; Associates Insurance, Delaware Co. | P21775 |
| 0441 | Wagoner Insurance Agency, Fairfield Co. | P20352 |
| 0442 | Marshall Insurance Services, Fayette Co. | P21581 |
| 0443 | Conklin &amp; Associates Insurance, Franklin Co. | P20774 |
| 0452 | Reinhard Farm Insurance Agency, Hocking Co. | P21003 |
| 0469 | Schmucker Insurance Agency, Knox Co. | P21695 |
| 0470 | Rinehart Farm Insurance Agency, Licking Co. | P21887 |
| 0473 | Kirkpatrick Insurance Agency, Logan Co. | P21713 |

## PolicyHarbor\_Conversion\_and\_Acceptance\_Plan\_v2.1.pdf

[Open the file](inputs/PolicyHarbor_Conversion_and_Acceptance_Plan_v2.1.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
PH-CNV-02 v2.1   Alum Creek Mutual Insurance Company   Internal
Page 1
Alum Creek Mutual Insurance Company
PolicyHarbor Phase 1: Data Conversion and Acceptance
Plan
Version 2.1, approved by the Steering Committee June 24, 2026. Document PH-CNV-02.
1. Purpose
Alum Creek Mutual is replacing its policy management system (PMS, on the AS/400) with PolicyHarbor,
licensed from Harborline Software. Phase 1 moves the Farm & Rural book: Farmowners, Country
Homeowners, Dwelling Fire and Umbrella. Standard personal auto and homeowners follow in Phase 2 in 2027.
This plan sets out what is converted, how PolicyHarbor values unearned premium, and what must be true
before the Steering Committee approves cutover.
2. Responsibilities
Role
Name
Steering Committee chair; VP Policy Services
Astrid Stallworth
Project manager, Information Systems
Piotr Rogers
Controller
Olga Burke
Conversion lead, Harborline Software
Adaeze McDonald
Independent pre-implementation testing
Internal Audit (Beatriz Ward, Director)
3. Schedule
Date
Event
Sat., June 6, 2026
Mock 1 (May 31 data). Complete.
Sat., July 11, 2026
Mock 2 (June 30 data)
Wed., July 22, 2026
Steering Committee reviews Mock 2 and the Internal Audit readiness rating
Sat., August 8, 2026
Mock 3 (July 31 data). Held in reserve; run if section 7 requires it.
Wed., August 19, 2026
Steering Committee final cutover decision
Sat. and Sun., August 29 and 30, 2026
Cutover weekend
Tue., September 1, 2026
PolicyHarbor live for Phase 1
4. What is converted
4.1 The PMS extract (PMS_INFORCE) is the full policy master for the book, including records waiting to be
purged. A policy is in scope if its status is A or PC, its effective date is on or before the valuation date, and its
expiration date is after the valuation date. Policies with status C or E are not converted.
4.2 Two jobs load the policies. CNV-PERS loads Country Homeowners, Dwelling Fire and Umbrella.
CNV-FARM loads Farmowners, which has its own record layout in PMS. Build numbers are tracked separately
for each job and appear on the Load Control Report (CNV-900).
4.3 Field rules and code tables are in the PMS to PolicyHarbor Crosswalk, version 2.0.

--- page 2 of 3 ---
PH-CNV-02 v2.1   Alum Creek Mutual Insurance Company   Internal
Page 2
5. Unearned premium calculation
5.1 PolicyHarbor does not import unearned premium. It calculates it for each policy by the daily pro rata
method, consistent with the company's statutory accounting policy (SSAP No. 53).
5.2 Coverage runs from 12:01 a.m. on the effective date to 12:01 a.m. on the expiration date, so the valuation
date itself is fully earned. For a June 30, 2026 valuation, unearned days are the expiration date minus July 1,
2026.
5.3 Each premium transaction is earned over the period it covers:
Component
Formula
Base premium
BasePremium x unearned days / (expiration date - effective date)
Endorsement premium
EndorsementPremium x unearned days / (expiration date - endorsement date)
Unearned premium
Sum of the two, rounded to the cent
5.4 PMS uses the same method but rounds each pro rata factor to four decimals. PolicyHarbor carries the full
factor. Differences of less than $1.00 per policy are expected for this reason.
6. Acceptance criteria
Each criterion is tested on the whole population, not a sample. "Agree" means agree after the crosswalk rule is
applied. Field tests (AC-3, AC-4) and AC-6 are measured on in-scope policies that loaded.
No.
Criterion
Required result
AC-1
Completeness. In-scope PMS policies are in PolicyHarbor, and
nothing out of scope is.
100% of in-scope policies loaded; no
out-of-scope policies loaded
AC-2
No policy is loaded more than once.
No duplicates
AC-3
Critical fields agree: effective date, expiration date, term months,
status, producer code, base premium, endorsement premium,
endorsement date.
100% for every field
AC-4
Other fields agree: named insured, county, form, coverage limit,
deductible, pay plan, bill-to.
At least 99.0% for every field
AC-5
Total written premium by product agrees to in-scope PMS written
premium (BASPRM + ENDPRM).
Within 0.05% for every product
AC-6
Unearned premium by policy agrees to an independent calculation
under section 5.
At least 99.5% of policies within $1.00
AC-7
Total unearned premium by product agrees to the June 30 PMS
subledger (report UPR-410), which the Controller ties to the
general ledger.
Within 0.10% for every product
AC-8
Mock 1 defects of severity 1 and 2 are corrected, confirmed by
retest on Mock 2 data.
All corrected

--- page 3 of 3 ---
PH-CNV-02 v2.1   Alum Creek Mutual Insurance Company   Internal
Page 3
7. Readiness rating
Internal Audit gives the Steering Committee one of three ratings.
Rating
When it applies
Ready
All eight criteria are met.
Ready with conditions
AC-4 is the only criterion not met, and the business owner has accepted a workaround.
Not ready
Any other criterion is not met. The causes are corrected and Mock 3 is run and passed
before the August 19 decision.
8. Defect severity
Severity
Meaning
1
Misstates premium or unearned premium, or loses, adds or duplicates policies
2
Wrong data that affects billing, commissions or coverage shown to the insured
3
Cosmetic, or can be corrected by hand without effect on the insured or the ledger
9. Approvals
Name
Approved
Astrid Stallworth, VP Policy Services
June 24, 2026
Olga Burke, Controller
June 24, 2026
Piotr Rogers, Project Manager
June 24, 2026
```

## PolicyHarbor\_Mock2\_Policies\_20260630.csv

[Open the file](inputs/PolicyHarbor_Mock2_Policies_20260630.csv) · CSV table, 637 KB

| PolicyNumber | ProductCode | NamedInsured | EffectiveDate | ExpirationDate | TermMonths | PolicyStatus | ProducerCode | County | FormCode | CoverageLimit | Deductible | BasePremium | EndorsementPremium | EndorsementDate | WrittenPremium |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DF-0070404 | DWELL | SLAUGHTER EARL &amp; JEFFREY | 2026-02-09 | 2027-02-09 | 12 | ACTIVE | P20948 | Licking | DP-3 | 120000 | 1000 | 672.00 | 0.00 |   | 672.00 |
| DF-0070405 | DWELL | HOCHSTETLER LARRY &amp; LOIS | 2026-06-04 | 2027-06-04 | 12 | ACTIVE | P21713 | Logan | DP-3 | 160000 | 1000 | 1155.00 | 0.00 |   | 1155.00 |
| DF-0070408 | DWELL | SCHLABACH THOMAS K | 2026-04-23 | 2027-04-23 | 12 | ACTIVE | P21003 | Hocking | DP-3 | 300000 | 500 | 2012.00 | 0.00 |   | 2012.00 |
| DF-0070410 | DWELL | NEWLAND JANET D | 2025-09-15 | 2026-09-15 | 12 | ACTIVE | P21007 | Madison | DP-3 | 220000 | 1000 | 2095.00 | 0.00 |   | 2095.00 |
| DF-0070415 | DWELL | SHOEMAKER KENNETH &amp; THOMAS | 2025-10-20 | 2026-10-20 | 12 | ACTIVE | P20858 | Logan | DP-3 | 180000 | 2500 | 1681.00 | 0.00 |   | 1681.00 |
| DF-0070422 | DWELL | GOODRICH WILLIAM &amp; JEFFREY | 2026-05-23 | 2027-05-23 | 12 | ACTIVE | P21713 | Logan | DP-3 | 220000 | 500 | 795.00 | 0.00 |   | 795.00 |
| DF-0070423 | DWELL | GOODRICH WILLIAM &amp; BRIAN | 2026-01-16 | 2026-07-16 | 6 | ACTIVE | P21708 | Perry | DP-3 | 120000 | 500 | 998.00 | -177.00 | 2026-06-19 | 821.00 |
| DF-0070426 | DWELL | KNISLEY DENNIS &amp; NANCY | 2026-05-21 | 2027-05-21 | 12 | ACTIVE | P20315 | Hocking | DP-1 | 140000 | 1000 | 1219.00 | 0.00 |   | 1219.00 |
| DF-0070433 | DWELL | OVERHOLT CAROL J | 2025-11-29 | 2026-11-29 | 12 | ACTIVE | P21565 | Marion | DP-3 | 160000 | 2500 | 1350.00 | 0.00 |   | 1350.00 |
| DF-0070441 | DWELL | WISEMAN STEVEN D | 2026-05-04 | 2026-11-04 | 6 | PENDCAN | P20890 | Knox | DP-3 | 120000 | 2500 | 484.00 | 0.00 |   | 484.00 |
| DF-0070450 | DWELL | BLANKENSHIP WAYNE E | 2025-12-24 | 2026-12-24 | 12 | ACTIVE | P20890 | Pickaway | DP-1 | 130000 | 500 | 1233.00 | 0.00 |   | 1233.00 |
| DF-0070458 | DWELL | RATCLIFF DALE S | 2026-05-17 | 2026-11-17 | 6 | ACTIVE | P21300 | Ross | DP-3 | 160000 | 500 | 506.00 | 0.00 |   | 506.00 |
| DF-0070465 | DWELL | KAUFFMAN JASON J | 2026-06-30 | 2026-12-30 | 6 | ACTIVE | P21746 | Hocking | DP-3 | 200000 | 500 | 365.00 | 0.00 |   | 365.00 |
| DF-0070470 | DWELL | ZIMMERMAN KAREN S | 2026-06-27 | 2026-12-27 | 6 | ACTIVE | P20450 | Champaign | DP-3 | 100000 | 2500 | 414.00 | 0.00 |   | 414.00 |
| DF-0070476 | DWELL | BRENNEMAN BRIAN &amp; ALICE | 2026-06-22 | 2027-06-22 | 12 | ACTIVE | P21708 | Perry | DP-1 | 310000 | 500 | 1258.00 | 0.00 |   | 1258.00 |
| DF-0070485 | DWELL | DAUGHERTY JASON &amp; PAUL | 2025-09-09 | 2026-09-09 | 12 | ACTIVE | P21775 | Delaware | DP-3 | 200000 | 2500 | 835.00 | 0.00 |   | 835.00 |
| DF-0070495 | DWELL | GRUBB DEBORAH F | 2026-02-05 | 2027-02-05 | 12 | ACTIVE | P20890 | Pickaway | DP-3 | 150000 | 1000 | 960.00 | 0.00 |   | 960.00 |
| DF-0070499 | DWELL | MCKENZIE HAROLD B | 2025-07-22 | 2026-07-22 | 12 | ACTIVE | P21887 | Licking | DP-3 | 290000 | 1000 | 1598.00 | 0.00 |   | 1598.00 |
| DF-0070505 | DWELL | ADKINS BRIAN &amp; MARY | 2026-06-13 | 2026-12-13 | 6 | ACTIVE | P20334 | Franklin | DP-3 | 320000 | 500 | 588.00 | 0.00 |   | 588.00 |
| DF-0070509 | DWELL | CALDWELL JASON &amp; WAYNE | 2026-03-14 | 2026-09-14 | 6 | ACTIVE | P20402 | Madison | DP-1 | 200000 | 500 | 785.00 | 0.00 |   | 785.00 |
| DF-0070511 | DWELL | GARVER PROPERTIES LLC | 2026-03-23 | 2026-09-23 | 6 | ACTIVE | P21625 | Champaign | DP-3 | 290000 | 2500 | 664.00 | 0.00 |   | 664.00 |
| DF-0070519 | DWELL | MCCLELLAND DALE W | 2026-05-29 | 2026-11-29 | 6 | ACTIVE | P20736 | Muskingum | DP-3 | 130000 | 1000 | 562.00 | 0.00 |   | 562.00 |
| DF-0070522 | DWELL | REINHARD PROPERTIES LLC | 2026-01-29 | 2027-01-29 | 12 | ACTIVE | P21220 | Fairfield | DP-1 | 150000 | 500 | 1290.00 | 0.00 |   | 1290.00 |
| DF-0070526 | DWELL | CREMEANS DOUGLAS K | 2025-11-20 | 2026-11-20 | 12 | ACTIVE | P21581 | Fayette | DP-1 | 280000 | 500 | 878.00 | 0.00 |   | 878.00 |
| DF-0070532 | DWELL | CALDWELL SCOTT D | 2026-02-02 | 2027-02-02 | 12 | ACTIVE | P21618 | Delaware | DP-3 | 150000 | 2500 | 1333.00 | 215.00 | 2026-03-06 | 1548.00 |
| DF-0070536 | DWELL | DETWEILER CHRISTINE &amp; JOSEPH | 2025-10-28 | 2026-10-28 | 12 | ACTIVE | P20267 | Union | DP-1 | 160000 | 2500 | 1626.00 | 0.00 |   | 1626.00 |
| DF-0070544 | DWELL | MILLER RENTALS LLC | 2026-04-09 | 2027-04-09 | 12 | ACTIVE | P21015 | Clark | DP-3 | 210000 | 2500 | 1292.00 | 0.00 |   | 1292.00 |
| DF-0070550 | DWELL | KIRKPATRICK RONALD &amp; FRANK | 2026-02-15 | 2026-08-15 | 6 | ACTIVE | P20352 | Fairfield | DP-3 | 260000 | 500 | 608.00 | 0.00 |   | 608.00 |
| DF-0070553 | DWELL | COBLENTZ RENTALS LLC | 2026-06-11 | 2026-12-11 | 6 | ACTIVE | P21015 | Clark | DP-1 | 210000 | 1000 | 451.00 | 0.00 |   | 451.00 |
| DF-0070557 | DWELL | TROYER RENTALS LLC | 2026-06-20 | 2026-12-20 | 6 | ACTIVE | P21618 | Delaware | DP-3 | 150000 | 500 | 824.00 | 0.00 |   | 824.00 |
| DF-0070565 | DWELL | RUTLEDGE ELAINE &amp; NANCY | 2025-07-02 | 2026-07-02 | 12 | ACTIVE | P21040 | Licking | DP-1 | 260000 | 2500 | 1920.00 | 0.00 |   | 1920.00 |
| DF-0070566 | DWELL | BAUMGARTNER JOSEPH &amp; WILLIAM | 2026-03-11 | 2026-09-11 | 6 | ACTIVE | P21625 | Champaign | DP-1 | 260000 | 2500 | 302.00 | 0.00 |   | 302.00 |
| DF-0070573 | DWELL | TACKETT BRIAN &amp; DALE | 2025-10-01 | 2026-10-01 | 12 | ACTIVE | P21015 | Clark | DP-3 | 80000 | 1000 | 1143.00 | 0.00 |   | 1143.00 |
| DF-0070580 | DWELL | FENSTERMAKER RUTH G | 2026-06-14 | 2027-06-14 | 12 | ACTIVE | P21625 | Champaign | DP-1 | 180000 | 2500 | 1893.00 | 0.00 |   | 1893.00 |
| DF-0070581 | DWELL | SHAFFER CAROL &amp; PHILIP | 2025-07-06 | 2026-07-06 | 12 | ACTIVE | P21746 | Hocking | DP-1 | 100000 | 2500 | 1314.00 | 0.00 |   | 1314.00 |
| DF-0070589 | DWELL | JUSTICE SHARON &amp; MICHAEL | 2026-03-22 | 2026-09-22 | 6 | ACTIVE | P20948 | Licking | DP-1 | 120000 | 500 | 613.00 | 0.00 |   | 613.00 |
| DF-0070592 | DWELL | CALDWELL DALE P | 2026-06-19 | 2027-06-19 | 12 | ACTIVE | P20271 | Fayette | DP-3 | 140000 | 1000 | 1311.00 | 0.00 |   | 1311.00 |
| DF-0070609 | DWELL | YOUNG ELAINE S | 2026-02-27 | 2026-08-27 | 6 | ACTIVE | P20625 | Marion | DP-1 | 260000 | 2500 | 708.00 | 0.00 |   | 708.00 |
| DF-0070614 | DWELL | GOODRICH RAYMOND G | 2026-01-06 | 2027-01-06 | 12 | ACTIVE | P21551 | Clark | DP-1 | 150000 | 1000 | 768.00 | 0.00 |   | 768.00 |
| DF-0070615 | DWELL | AMSTUTZ WILLIAM &amp; RAYMOND | 2026-05-11 | 2027-05-11 | 12 | ACTIVE | P21284 | Pickaway | DP-3 | 240000 | 2500 | 1090.00 | 0.00 |   | 1090.00 |
| DF-0070624 | DWELL | GALLOWAY KAREN F | 2026-06-22 | 2026-12-22 | 6 | ACTIVE | P20315 | Hocking | DP-3 | 300000 | 1000 | 514.00 | 0.00 |   | 514.00 |
| DF-0070625 | DWELL | MORELAND MARK B | 2026-03-23 | 2027-03-23 | 12 | ACTIVE | P20267 | Union | DP-3 | 230000 | 1000 | 1282.00 | 0.00 |   | 1282.00 |
| DF-0070634 | DWELL | VANCE MARY &amp; TERESA | 2026-06-27 | 2027-06-27 | 12 | ACTIVE | P20315 | Hocking | DP-3 | 310000 | 2500 | 977.00 | 0.00 |   | 977.00 |
| DF-0070640 | DWELL | WILLIAMSON AARON &amp; DONALD | 2025-10-31 | 2026-10-31 | 12 | ACTIVE | P20267 | Union | DP-3 | 180000 | 1000 | 1481.00 | 144.00 | 2026-04-06 | 1625.00 |
| DF-0070646 | DWELL | ADKINS RENTALS LLC | 2026-01-12 | 2027-01-12 | 12 | ACTIVE | P20858 | Logan | DP-1 | 210000 | 500 | 834.00 | 0.00 |   | 834.00 |
| DF-0070648 | DWELL | VANCE AARON &amp; LARRY | 2026-06-11 | 2026-12-11 | 6 | ACTIVE | P21775 | Delaware | DP-3 | 210000 | 1000 | 744.00 | 0.00 |   | 744.00 |
| DF-0070656 | DWELL | HOLLOWAY JUDITH &amp; GLENN | 2026-02-22 | 2027-02-22 | 12 | ACTIVE | P20890 | Pickaway | DP-3 | 210000 | 500 | 1756.00 | 0.00 |   | 1756.00 |
| DF-0070663 | DWELL | YODER RENTALS LLC | 2026-01-24 | 2027-01-24 | 12 | ACTIVE | P21775 | Delaware | DP-3 | 310000 | 2500 | 815.00 | 0.00 |   | 815.00 |
| DF-0070668 | DWELL | MORELAND SUSAN B | 2026-01-21 | 2027-01-21 | 12 | ACTIVE | P21618 | Franklin | DP-3 | 130000 | 500 | 697.00 | 0.00 |   | 697.00 |
| DF-0070680 | DWELL | ECKHART SHARON J | 2025-07-28 | 2026-07-28 | 12 | ACTIVE | P21713 | Logan | DP-3 | 80000 | 1000 | 2078.00 | 0.00 |   | 2078.00 |
| DF-0070688 | DWELL | HOLLOWAY PROPERTIES LLC | 2026-06-22 | 2026-12-22 | 6 | ACTIVE | P21040 | Licking | DP-3 | 270000 | 500 | 408.00 | 0.00 |   | 408.00 |
| DF-0070690 | DWELL | YODER PAUL H | 2026-03-06 | 2026-09-06 | 6 | ACTIVE | P20625 | Marion | DP-1 | 270000 | 500 | 460.00 | 0.00 |   | 460.00 |
| DF-0070691 | DWELL | KAUFFMAN HAROLD &amp; ERIC | 2026-04-14 | 2027-04-14 | 12 | ACTIVE | P21746 | Hocking | DP-3 | 210000 | 2500 | 1596.00 | 0.00 |   | 1596.00 |
| DF-0070696 | DWELL | EBERSOLE RENTALS LLC | 2026-05-11 | 2027-05-11 | 12 | ACTIVE | P20267 | Union | DP-3 | 260000 | 500 | 1151.00 | 0.00 |   | 1151.00 |
| DF-0070701 | DWELL | CRABTREE CHARLES W | 2026-01-08 | 2026-07-08 | 6 | ACTIVE | P20267 | Union | DP-3 | 90000 | 500 | 761.00 | 0.00 |   | 761.00 |
| DF-0070705 | DWELL | SHOEMAKER RUTH &amp; CHRISTINE | 2026-05-19 | 2026-11-19 | 6 | ACTIVE | P20638 | Morrow | DP-3 | 90000 | 500 | 864.00 | 0.00 |   | 864.00 |
| DF-0070714 | DWELL | MAST STEVEN K | 2026-01-06 | 2027-01-06 | 12 | ACTIVE | P21798 | Fairfield | DP-3 | 180000 | 2500 | 1774.00 | 0.00 |   | 1774.00 |
| DF-0070718 | DWELL | ALTMAN DALE F | 2026-05-04 | 2026-11-04 | 6 | ACTIVE | P21565 | Marion | DP-3 | 110000 | 1000 | 455.00 | 0.00 |   | 455.00 |
| DF-0070726 | DWELL | KNISLEY ROGER C | 2025-12-06 | 2026-12-06 | 12 | ACTIVE | P20352 | Licking | DP-3 | 290000 | 2500 | 1246.00 | 0.00 |   | 1246.00 |

… (4,092 more rows and more columns in the original file)
