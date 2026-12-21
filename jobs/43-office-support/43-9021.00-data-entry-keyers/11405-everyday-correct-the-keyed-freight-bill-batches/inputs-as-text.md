# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BE-14\_Correcting\_Keyed\_Batches.docx

[Open the file](inputs/BE-14_Correcting_Keyed_Batches.docx) · Word document, 39 KB

Old Portage Freight Lines, Revenue Accounting, Fort Wayne general office  
Procedure BE-14, rev. 6, effective 09/02/2025. Owner: Christina Reyes, Billing Entry Supervisor. Approved: Charles Hudson.

#### 1. What this covers

Paper bills of lading keyed by hand in Billing Entry, after the nightly edit (FB210) and before the bills are released to Rating. E-BOL and EDI bills do not come through here.

FB210 looks at each field by itself and at batch totals. It does not compare one field with another, so a bill at STAT O can still be wrong. The header and the line items are keyed separately from the bill. Account, name, city, state and ZIP are each keyed from the bill too; the screen does not fill them in.

#### 2. The keyed file

| **Field**             | **Notes**                                                                                                                                                                                                                                                   |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BATCH, SEQ            | Identify the bill on both tabs. Do not renumber SEQ.                                                                                                                                                                                                        |
| PRO                   | Nine digits, on both FBHDR and FBDTL. The ninth is the check digit: the remainder when the first eight digits are divided by 7. PRO labels are used in order, so a batch runs in PRO order from FIRST_PRO to LAST_PRO on the batch control, less any voids. |
| STAT                  | E fatal edit, W warning, O OK to rate, H held for supervisor. Only O goes to Rating.                                                                                                                                                                        |
| PU_DT                 | Pickup date. Every bill in a batch carries the PU_DATE on the batch control.                                                                                                                                                                                |
| ORIG, DEST            | Terminal for the shipper ZIP and for the consignee ZIP, from the POINTS table. A batch is all one origin terminal.                                                                                                                                          |
| CNS_ACCT              | Blank when the consignee has no account. That is normal.                                                                                                                                                                                                    |
| TERMS, BILL_TO        | PPD bills the shipper account, COL bills the consignee account, 3RD bills some other account. The name of a third party is not keyed.                                                                                                                       |
| TOT_PCS, TOT_WT       | The totals written on the bill. They should equal the sum of the lines.                                                                                                                                                                                     |
| COMM, DESC, CLASS, HM | Per line, all four as in the COMMODITY table.                                                                                                                                                                                                               |
| BOL_NO                | Shipper’s reference. Optional, no set format.                                                                                                                                                                                                               |

Batch control totals come from the terminal’s pickup manifest, not from keying. Treat them as correct.

#### 3. FB210 codes

| **Code**        | **Meaning**                                                                                  |
|-----------------|----------------------------------------------------------------------------------------------|
| E01 / E02       | PRO check digit fails / PRO already keyed                                                    |
| E05 / E06       | Account not on customer file / account inactive                                              |
| E10             | ZIP not on point file                                                                        |
| E15             | Terms code not PPD, COL or 3RD                                                               |
| E20 / E22 / E24 | Package code / class / commodity code not valid                                              |
| E30             | Pickup date after the key date or more than 30 days before it                                |
| W40 / W41       | Weight over 15,000 lb / COD over \$10,000.00. Accept as keyed if the batch balances with it. |

#### 4. What you may correct, and what goes to the supervisor

| **Field**                             | **Correct it when**                                                                                                                                                                                             | **Refer it when**                                                                                                                                    |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| PRO                                   | The PRO order in the batch shows which number was missed.                                                                                                                                                       | A number between first and last PRO is neither keyed nor void: the bill was never keyed. Give the PRO, and the pieces and weight the batch is short. |
| Bill keyed twice                      | Every field matches the earlier entry. Delete the second entry from both tabs, whichever batch it is in.                                                                                                        | The two entries differ in more than the PRO.                                                                                                         |
| SHP_ACCT, CNS_ACCT                    | Name, city and ZIP match one active account on the customer file. For an inactive account use the replacement in REMARKS.                                                                                       | No account matches all three.                                                                                                                        |
| Name, city, state, ZIP (with account) | The account and the rest of the address agree. Use the customer file.                                                                                                                                           | Account and address point to different customers.                                                                                                    |
| City, state, ZIP (no account)         | The other two fit only one ZIP, city or state in POINTS.                                                                                                                                                        | The city has several ZIPs and the one keyed is not valid.                                                                                            |
| ORIG, DEST                            | Always. Use POINTS.                                                                                                                                                                                             |                                                                                                                                                      |
| PU_DT                                 | Always. Use the batch control.                                                                                                                                                                                  |                                                                                                                                                      |
| BILL_TO                               | TERMS is PPD or COL and BILL_TO is not on file. Use the shipper or consignee account.                                                                                                                           | A 3RD bill-to is not on file; or TERMS and BILL_TO are both valid but do not go together. We do not decide who pays.                                 |
| TERMS                                 | The code is invalid and BILL_TO is the shipper or the consignee.                                                                                                                                                | Anything else.                                                                                                                                       |
| COD_AMT                               | The batch COD difference is a transposition or a misplaced decimal on one bill only.                                                                                                                            | Anything else.                                                                                                                                       |
| TOT_PCS, TOT_WT                       | Lines do not add to the header, and the batch control agrees with the lines.                                                                                                                                    |                                                                                                                                                      |
| PCS, WGT                              | Lines do not add to the header, the batch control agrees with the header, and either the bill has one line, or a single transposition or extra/dropped zero on only one line accounts for the whole difference. | The batch control agrees with the header but you cannot tell which line is wrong.                                                                    |
| PKG                                   | The letters are transposed and make only one valid code.                                                                                                                                                        | It could be more than one code.                                                                                                                      |
| COMM, DESC, CLASS                     | Two of the three agree with the COMMODITY table. Correct the third.                                                                                                                                             | No two agree.                                                                                                                                        |
| HM                                    | Never.                                                                                                                                                                                                          | HM does not match the COMMODITY table. The hazmat desk must see the bill.                                                                            |

Leave these alone: ordinary abbreviations in names (MFG or MANUFACTURING, DIST or DISTRIBUTING, CO or COMPANY, & or AND, INC or CORP left off) and FT for FORT in Fort Wayne.

#### 5. Setting STAT

Once a bill is right, set it to O, including warnings you have accepted. A bill with anything referred goes to H. On an H bill, leave the referred field as keyed but still correct whatever else is wrong. No bill leaves here at E or W.

#### 6. What to turn in

The corrected file: same tabs, columns and order as the keyed file, with \_COR added to the file name. It loads back as is, so add no columns, notes or colors.

The correction report, an Excel workbook with three tabs:

| **Tab**   | **Contents**                                                                                                                                                                                        |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CORRECTED | One row per correction: BATCH, SEQ, PRO, OPER, LINE (if a line item), FIELD, AS KEYED, CORRECTED TO, BASIS. A PRO is one correction even though it is on both tabs. A deleted duplicate is one row. |
| REFERRED  | One row per problem: BATCH, SEQ, PRO, OPER, LINE, FIELD, AS KEYED, PROBLEM, WHAT TO LOOK FOR ON THE BILL.                                                                                           |
| BALANCE   | Each batch after correction: bills, pieces, weight and COD for control, header and detail, with any difference left explained.                                                                      |

## Batch\_Control\_3607-3624.xlsx

[Open the file](inputs/Batch_Control_3607-3624.xlsx) · Excel workbook, 7 KB

**Sheet: BATCH CONTROL**

| BATCH | TERM | PU\_DATE | OPER | FIRST\_PRO | LAST\_PRO | VOID\_PROS | BILLS | PIECES | WEIGHT | COD\_TOTAL |
|---|---|---|---|---|---|---|---|---|---|---|
| 3607 | FTW | 2026-01-12 | AHA | 412831134 | 412831392 |   | 27 | 202 | 79025 | 8574.14 |
| 3608 | FTW | 2026-01-12 | CGA | 412831425 | 412831694 | 412831646 | 27 | 160 | 68716 | 2925.29 |
| 3609 | SBN | 2026-01-12 | T01 | 430562484 | 430562716 | 430562565 | 23 | 175 | 58145 | 12810.3 |
| 3610 | IND | 2026-01-12 | AHU | 426174372 | 426174615 | 426174420 | 24 | 171 | 55597 | 4045.71 |
| 3611 | TOL | 2026-01-12 | T02 | 441028910 | 441029142 | 441029094, 441029120 | 22 | 183 | 67008 | 4294.04 |
| 3612 | DAY | 2026-01-12 | AHA | 455301652 | 455301895 | 455301674 | 24 | 256 | 79861 | 5782.36 |
| 3613 | FTW | 2026-01-13 | T01 | 412831731 | 412831996 | 412831941 | 26 | 203 | 94340 | 4784.37 |
| 3614 | FTW | 2026-01-13 | AHU | 412832055 | 412832302 |   | 26 | 201 | 74381 | 591.98 |
| 3615 | SBN | 2026-01-13 | CGA | 430562764 | 430563011 | 430562812, 430562856 | 24 | 219 | 69163 | 5632.46 |
| 3616 | IND | 2026-01-13 | T02 | 426174641 | 426174906 | 426174711 | 26 | 260 | 112104 | 6569.58 |
| 3617 | GRR | 2026-01-13 | AHA | 462180784 | 462181042 |   | 27 | 279 | 75558 | 3498.82 |
| 3618 | DAY | 2026-01-13 | T01 | 455301932 | 455302175 |   | 25 | 215 | 83810 | 0 |
| 3619 | FTW | 2026-01-14 | CGA | 412832383 | 412832626 |   | 25 | 286 | 78769 | 3445.84 |
| 3620 | FTW | 2026-01-14 | T02 | 412832685 | 412832943 |   | 27 | 206 | 55678 | 15282.7 |
| 3621 | TOL | 2026-01-14 | AHU | 441029212 | 441029433 |   | 23 | 124 | 58440 | 3977.21 |
| 3622 | CMH | 2026-01-14 | T01 | 470039614 | 470039883 | 470039776, 470039802 | 26 | 270 | 76002 | 4821.76 |
| 3623 | DET | 2026-01-14 | CGA | 481206423 | 481206655 | 481206530 | 23 | 233 | 106042 | 6618.98 |
| 3624 | IND | 2026-01-14 | AHA | 426174943 | 426175201 | 426175035, 426175175 | 25 | 198 | 85036 | 9885.8 |

## Billing\_Tables\_Jan2026.xlsx

[Open the file](inputs/Billing_Tables_Jan2026.xlsx) · Excel workbook, 27 KB

**Sheet: CUSTOMER**

| ACCT | NAME | ADDRESS | CITY | ST | ZIP | TERM | STATUS | OPENED | REMARKS |
|---|---|---|---|---|---|---|---|---|---|
| 100235 | LINDENWOOD HEATING &amp; COOLING | 1159 PROGRESS BLVD | ANGOLA | IN | 46703 | FTW | A | 2001-04-08 |   |
| 100393 | TIFFANY &amp; ROSS WIRE &amp; CABLE | 2280 TECHNOLOGY DR | CELINA | OH | 45822 | FTW | A | 2004-07-02 |   |
| 101170 | CORNERPOST LOGISTICS GROUP | 2093 COMMERCE DR | INDIANAPOLIS | IN | 46278 | IND | A | 1994-12-10 | THIRD PARTY PAYOR |
| 101218 | FALLEN TIMBERS COATINGS INC | 2029 DEPOT ST | PERRYSBURG | OH | 43551 | TOL | A | 2003-10-16 |   |
| 101884 | WHITLOCK STAMPING CO | 1895 COMMERCE DR | THREE RIVERS | MI | 49093 | SBN | A | 1996-09-14 |   |
| 101902 | CALLOWAY WINDOW &amp; DOOR | 7409 TECHNOLOGY DR | PLYMOUTH | IN | 46563 | SBN | A | 2020-11-20 |   |
| 103401 | CRESTLINE PRINTING CO | 1887 AIRPORT EXPY | BRISTOL | IN | 46507 | SBN | A | 2016-12-08 |   |
| 103631 | VAN DYKEMA ELECTRIC MFG | 8342 MILL ST | WEST CHICAGO | IL | 60185 | CHI | A | 2013-08-21 |   |
| 104552 | MERIDIAN TIRE SERVICE | 4458 N STATE ST | NEWARK | OH | 43055 | CMH | A | 2010-06-01 |   |
| 105750 | UPLAND MILLWORK CO | 2875 S CLINTON ST | FORT WAYNE | IN | 46815 | FTW | A | 1998-08-25 |   |
| 106355 | LOCKHART WELDING SUPPLY | 3046 S CLINTON ST | FORT WAYNE | IN | 46805 | FTW | A | 2002-09-25 |   |
| 106890 | UPLAND MILLWORK CO | 1229 N STATE ST | LANCASTER | OH | 43130 | CMH | A | 1997-11-16 |   |
| 106906 | PENNINGTON COATINGS INC | 6841 E WASHINGTON ST | FORT WAYNE | IN | 46809 | FTW | A | 1995-06-25 |   |
| 106960 | PATRIOT CHEMICAL CO | 7929 ENTERPRISE CT | GREENWOOD | IN | 46142 | IND | A | 1994-09-26 |   |
| 107011 | GUNDERSON ELECTRIC MFG | 2948 COMMERCE DR | ELKHART | IN | 46516 | SBN | A | 2005-11-27 |   |
| 107035 | LEESBURG WINDOW &amp; DOOR | 3214 PROGRESS BLVD | MIDDLETOWN | OH | 45042 | DAY | A | 2016-12-20 |   |
| 107078 | VAN DYKEMA STEEL SUPPLY INC | 7673 DEPOT ST | ADRIAN | MI | 49221 | TOL | A | 2004-04-07 |   |
| 107147 | MAPLECREST STAMPING CO | 7602 N STATE ST | SOUTH BEND | IN | 46614 | SBN | A | 2001-10-18 |   |
| 108337 | BLACKTHORN PRINTING CO | 9180 AIRPORT EXPY | GREENWOOD | IN | 46142 | IND | A | 2012-03-21 |   |
| 108373 | MERIDIAN MOTOR PARTS INC | 2724 TECHNOLOGY DR | MARION | IN | 46952 | FTW | A | 2020-02-19 |   |
| 110526 | DUNMORE HARDWARE DIST | 3949 AIRPORT EXPY | GOSHEN | IN | 46528 | SBN | A | 2015-02-20 |   |
| 111142 | DUNMORE MILLWORK CO | 6800 COMMERCE DR | AVILLA | IN | 46710 | FTW | A | 2008-06-17 |   |
| 111451 | HOLLISTER WIRE &amp; CABLE | 2375 COMMERCE DR | INDIANAPOLIS | IN | 46218 | IND | A | 1998-02-06 |   |
| 112714 | SCHWARTZKOPF BATTERY CO | 1705 FACTORY ST | TOLEDO | OH | 43608 | TOL | A | 2010-11-18 |   |
| 113660 | NORTH BRANCH 3PL LLC | 1785 DEPOT ST | ADDISON | IL | 60101 | CHI | A | 2006-07-03 | THIRD PARTY PAYOR |
| 114927 | RITTENHOUSE TIRE SERVICE | 4088 AIRPORT EXPY | HAMMOND | IN | 46320 | CHI | A | 2022-01-05 |   |
| 115333 | COVENANT CASTING CO | 8844 ENTERPRISE CT | ANN ARBOR | MI | 48104 | DET | I | 2006-09-07 | MOVED 11/24 - USE 176988 |
| 115721 | SCIOTO BEND OFFICE INTERIORS | 4907 FACTORY ST | GOSHEN | IN | 46528 | SBN | A | 2013-10-12 |   |
| 116188 | CALLOWAY WINDOW &amp; DOOR | 4786 N STATE ST | FORT WAYNE | IN | 46819 | FTW | A | 2000-11-27 |   |
| 116479 | CROSSROADS PACKAGING CORP | 2725 DEPOT ST | COLUMBUS | OH | 43207 | CMH | A | 2003-09-04 |   |
| 116777 | FOXGLOVE FOAM PRODUCTS | 5243 E WASHINGTON ST | GROVE CITY | OH | 43123 | CMH | A | 1995-01-21 |   |
| 117657 | OVERMYER WELDING SUPPLY | 9784 N STATE ST | FORT WAYNE | IN | 46835 | FTW | A | 1995-06-22 |   |
| 117677 | GREAT BLACK SWAMP WELDING SUPPLY | 2562 E WASHINGTON ST | AURORA | IL | 60504 | CHI | A | 2006-02-09 |   |
| 118099 | PATRIOT FOODS INC | 8583 INDUSTRIAL PKWY | CINCINNATI | OH | 45241 | DAY | A | 2000-10-08 |   |
| 119030 | HOCKING STAMPING CO | 8929 PRODUCTION RD | GRAND RAPIDS | MI | 49507 | GRR | I | 2014-09-01 | MOVED 3/22 - USE 135210 |
| 119250 | FOXGLOVE TIRE SERVICE | 802 E WASHINGTON ST | CINCINNATI | OH | 45212 | DAY | A | 2018-10-15 |   |
| 120099 | OTTERBEIN OFFICE INTERIORS | 4091 DEPOT ST | BOLINGBROOK | IL | 60440 | CHI | A | 2014-09-28 |   |
| 120676 | GREAT BLACK SWAMP MOTOR PARTS INC | 1576 ENTERPRISE CT | GRAND RAPIDS | MI | 49503 | GRR | A | 2010-01-24 |   |
| 120678 | MIDLAND ARC MACHINE &amp; TOOL | 2193 PROGRESS BLVD | TIFFIN | OH | 44883 | TOL | A | 2003-08-26 |   |
| 120724 | DELMAR WINDOW &amp; DOOR | 181 INDUSTRIAL PKWY | INDIANAPOLIS | IN | 46201 | IND | A | 2007-09-05 |   |
| 120815 | BLACKTHORN PLASTICS INC | 1940 INDUSTRIAL PKWY | OSSIAN | IN | 46777 | FTW | A | 2008-10-16 |   |
| 120909 | MARQUARDT STEEL SUPPLY INC | 3043 N STATE ST | FORT WAYNE | IN | 46835 | FTW | A | 2002-08-03 |   |
| 121519 | SANDERLING WELDING SUPPLY | 2839 N STATE ST | CINCINNATI | OH | 45237 | DAY | A | 2001-02-20 |   |
| 121627 | BRANDSTETTER WIRE &amp; CABLE | 6448 DEPOT ST | COLUMBUS | OH | 43217 | CMH | A | 2010-07-15 |   |
| 121951 | DRESBACH CASTING CO | 5085 W MAIN ST | ADDISON | IL | 60101 | CHI | A | 2008-06-26 |   |
| 122409 | CEDARVALE FASTENER CORP | 5860 E WASHINGTON ST | DAYTON | OH | 45414 | DAY | A | 2015-04-02 |   |
| 122465 | KESSLER CHEMICAL CO | 671 DEPOT ST | FORT WAYNE | IN | 46819 | FTW | A | 1996-07-09 |   |
| 122950 | HOLLISTER CASTING CO | 3449 S CLINTON ST | NEW HAVEN | IN | 46774 | FTW | A | 2005-01-02 |   |
| 124607 | SANDERLING MILLWORK CO | 4349 TECHNOLOGY DR | INDIANAPOLIS | IN | 46221 | IND | A | 2001-10-17 |   |
| 124668 | TIFFANY &amp; ROSS WIRE &amp; CABLE | 392 W MAIN ST | AURORA | IL | 60505 | CHI | A | 2011-03-15 |   |
| 124670 | OVERMYER HARDWARE DIST | 8218 ENTERPRISE CT | MARION | IN | 46952 | FTW | A | 2013-05-02 |   |
| 124809 | MERIDIAN TIRE SERVICE | 7592 RAILROAD ST | LIMA | OH | 45805 | FTW | A | 2013-09-03 |   |
| 126593 | MARQUARDT STEEL SUPPLY INC | 2756 N STATE ST | MADISON HEIGHTS | MI | 48071 | DET | A | 2019-03-13 |   |
| 127327 | LITTLE MIAMI OFFICE INTERIORS | 5183 RAILROAD ST | WIXOM | MI | 48393 | DET | I | 2003-11-05 | MOVED 3/22 - USE 186510 |
| 127431 | NOTTAWA PLUMBING SUPPLY | 9120 FACTORY ST | MUNCIE | IN | 47304 | IND | A | 2013-03-27 |   |
| 127492 | ARCOLA FASTENER CORP | 2261 W MAIN ST | TOLEDO | OH | 43612 | TOL | A | 2001-08-08 |   |
| 128859 | NORTHGATE RV SUPPLY | 4498 E WASHINGTON ST | WAUSEON | OH | 43567 | TOL | A | 2020-02-20 |   |
| 128861 | LAKESHORE UNION MOTOR PARTS INC | 8535 COMMERCE DR | FORT WAYNE | IN | 46806 | FTW | A | 1997-02-01 |   |
| 129218 | HOAGLAND MOTOR PARTS INC | 2099 INDUSTRIAL PKWY | KALAMAZOO | MI | 49007 | GRR | A | 2007-08-19 |   |

… (117 more rows in the original file)

**Sheet: POINTS**

| ZIP | CITY | ST | TERM |
|---|---|---|---|
| 43015 | DELAWARE | OH | CMH |
| 43026 | HILLIARD | OH | CMH |
| 43040 | MARYSVILLE | OH | CMH |
| 43055 | NEWARK | OH | CMH |
| 43123 | GROVE CITY | OH | CMH |
| 43125 | GROVEPORT | OH | CMH |
| 43130 | LANCASTER | OH | CMH |
| 43201 | COLUMBUS | OH | CMH |
| 43204 | COLUMBUS | OH | CMH |
| 43207 | COLUMBUS | OH | CMH |
| 43211 | COLUMBUS | OH | CMH |
| 43213 | COLUMBUS | OH | CMH |
| 43217 | COLUMBUS | OH | CMH |
| 43219 | COLUMBUS | OH | CMH |
| 43223 | COLUMBUS | OH | CMH |
| 43228 | COLUMBUS | OH | CMH |
| 43229 | COLUMBUS | OH | CMH |
| 43302 | MARION | OH | CMH |
| 43402 | BOWLING GREEN | OH | TOL |
| 43420 | FREMONT | OH | TOL |
| 43502 | ARCHBOLD | OH | TOL |
| 43506 | BRYAN | OH | FTW |
| 43512 | DEFIANCE | OH | FTW |
| 43526 | HICKSVILLE | OH | FTW |
| 43528 | HOLLAND | OH | TOL |
| 43537 | MAUMEE | OH | TOL |
| 43545 | NAPOLEON | OH | TOL |
| 43551 | PERRYSBURG | OH | TOL |
| 43567 | WAUSEON | OH | TOL |
| 43605 | TOLEDO | OH | TOL |
| 43607 | TOLEDO | OH | TOL |
| 43608 | TOLEDO | OH | TOL |
| 43612 | TOLEDO | OH | TOL |
| 43615 | TOLEDO | OH | TOL |
| 43701 | ZANESVILLE | OH | CMH |
| 44830 | FOSTORIA | OH | TOL |
| 44870 | SANDUSKY | OH | TOL |
| 44883 | TIFFIN | OH | TOL |
| 44902 | MANSFIELD | OH | CMH |
| 44903 | MANSFIELD | OH | CMH |
| 44906 | MANSFIELD | OH | CMH |
| 45011 | HAMILTON | OH | DAY |
| 45013 | HAMILTON | OH | DAY |
| 45014 | FAIRFIELD | OH | DAY |
| 45015 | HAMILTON | OH | DAY |
| 45040 | MASON | OH | DAY |
| 45042 | MIDDLETOWN | OH | DAY |
| 45044 | MIDDLETOWN | OH | DAY |
| 45203 | CINCINNATI | OH | DAY |
| 45204 | CINCINNATI | OH | DAY |
| 45212 | CINCINNATI | OH | DAY |
| 45215 | CINCINNATI | OH | DAY |
| 45216 | CINCINNATI | OH | DAY |
| 45227 | CINCINNATI | OH | DAY |
| 45237 | CINCINNATI | OH | DAY |
| 45241 | CINCINNATI | OH | DAY |
| 45242 | CINCINNATI | OH | DAY |
| 45246 | CINCINNATI | OH | DAY |
| 45331 | GREENVILLE | OH | DAY |

… (256 more rows in the original file)

**Sheet: TERMINALS**

| TERM | LOCATION |
|---|---|
| FTW | Fort Wayne, IN |
| SBN | South Bend, IN |
| IND | Indianapolis, IN |
| TOL | Toledo, OH |
| CMH | Columbus, OH |
| DAY | Dayton, OH |
| GRR | Grand Rapids, MI |
| DET | Detroit, MI |
| CHI | Chicago, IL |

**Sheet: COMMODITY**

| COMM | DESC | CLASS | HM | UN\_NO |
|---|---|---|---|---|
| 1120 | CASTINGS IRON ROUGH | 50 | N |   |
| 1135 | CASTINGS ALUM | 60 | N |   |
| 1210 | STEEL BARS | 50 | N |   |
| 1225 | STEEL STAMPINGS | 60 | N |   |
| 1240 | TUBING STEEL | 55 | N |   |
| 1310 | WIRE COPPER INS | 65 | N |   |
| 1325 | WIRE MAGNET | 60 | N |   |
| 1340 | CABLE ASSY ELEC | 85 | N |   |
| 1415 | MOTORS ELEC | 70 | N |   |
| 1430 | SWITCHGEAR PARTS | 92.5 | N |   |
| 1520 | MACHINERY PARTS | 85 | N |   |
| 1535 | MACHINES NOI | 92.5 | N |   |
| 1610 | AXLES VEHICLE | 65 | N |   |
| 1625 | AUTO PARTS STEEL | 70 | N |   |
| 1640 | AUTO PARTS PLASTIC | 150 | N |   |
| 1655 | WHEELS ALUM | 77.5 | N |   |
| 1710 | HARDWARE NOI | 70 | N |   |
| 1725 | FASTENERS | 60 | N |   |
| 1740 | TOOLS HAND | 77.5 | N |   |
| 1810 | LUMBER TREATED | 60 | N |   |
| 1825 | MILLWORK | 110 | N |   |
| 1840 | FLOORING WOOD | 65 | N |   |
| 1915 | WINDOWS GLAZED | 100 | N |   |
| 1930 | GLASS FLAT | 70 | N |   |
| 2010 | PLASTIC PELLETS | 60 | N |   |
| 2025 | PLASTIC SHEET | 85 | N |   |
| 2040 | PLASTIC BOTTLES | 300 | N |   |
| 2055 | FILM PLASTIC | 70 | N |   |
| 2110 | FOAM SHEET | 250 | N |   |
| 2125 | INSULATION | 200 | N |   |
| 2210 | PAPER PRINTING | 55 | N |   |
| 2225 | CARTONS CORR FLAT | 77.5 | N |   |
| 2240 | PRINTED MATTER | 70 | N |   |
| 2310 | FURNITURE OFFICE | 125 | N |   |
| 2325 | FURNITURE PARTS | 100 | N |   |
| 2340 | MATTRESSES | 175 | N |   |
| 2410 | PAINT LATEX | 55 | N |   |
| 2425 | PAINT FLAMMABLE | 65 | Y | UN1263 |
| 2440 | ADHESIVE FLAMMABLE | 65 | Y | UN1133 |
| 2455 | CLEANING COMPOUND | 60 | N |   |
| 2470 | BATTERIES WET | 65 | Y | UN2794 |
| 2485 | GASES COMPRESSED | 70 | Y | UN1956 |
| 2510 | FOODSTUFFS CANNED | 60 | N |   |
| 2525 | SNACK FOODS | 150 | N |   |
| 2540 | PET FOOD | 65 | N |   |
| 2610 | TIRES | 100 | N |   |
| 2625 | RV ACCESSORIES | 125 | N |   |
| 2640 | HVAC UNITS | 110 | N |   |
| 2655 | PLUMBING FIXTURES | 125 | N |   |
| 2670 | VALVES &amp; FITTINGS | 70 | N |   |

**Sheet: PACKAGE**

| PKG | MEANING |
|---|---|
| BAG | Bag |
| BDL | Bundle |
| BOX | Box |
| CRT | Crate |
| CTN | Carton |
| CYL | Cylinder |
| DRM | Drum |
| PCS | Loose pieces |
| PLT | Pallet |
| REL | Reel |
| ROL | Roll |
| SKD | Skid |
| TOT | Tote / IBC |

## FB210R1\_Edit\_Listing\_011526.txt

[Open the file](inputs/FB210R1_Edit_Listing_011526.txt) · text, 8 KB

```
FB210R1                        OLD PORTAGE FREIGHT LINES - FREIGHT BILL EDIT LISTING                      PAGE   1
RUN 01/15/26                               MANUAL-KEY BATCHES 3607 - 3624                                 22:14:07

SECTION 1 - FATAL (STAT = E)
BATCH  SEQ  PRO        OPER  CODE  FIELD       VALUE KEYED    MESSAGE
----------------------------------------------------------------------------------------------------
3607   018  412831300  AHA   E30   PU_DT       01/12/2025     PICKUP DATE OUT OF RANGE
3607   025  412831370  AHA   E10   CNS_ZIP     45104          ZIP NOT ON POINT FILE
3609   005  430562521  T01   E30   PU_DT       01/12/2025     PICKUP DATE OUT OF RANGE
3609   010  430562580  T01   E22   CLASS L1    925            INVALID CLASS
3609   011  430562951  T01   E01   PRO         430562951      PRO CHECK DIGIT
3609   013  430562613  T01   E05   CNS_ACCT    10689O         ACCOUNT NOT ON FILE
3609   014  430562624  T01   E24   COMM L1     1102           COMMODITY NOT ON FILE
3610   008  426174453  AHU   E10   CNS_ZIP     43556          ZIP NOT ON POINT FILE
3610   011  426174486  AHU   E20   PKG L1      SDK            INVALID PACKAGE CODE
3610   017  426174545  AHU   E05   SHP_ACCT    128631         ACCOUNT NOT ON FILE
3610   020  426174571  AHU   E10   CNS_ZIP     48039          ZIP NOT ON POINT FILE
3611   017  441029061  T02   E02   PRO         441029061      DUPLICATE PRO - SEE 3611/016
3612   006  455301700  AHA   E02   PRO         455301700      DUPLICATE PRO - SEE 3612/005
3612   012  455301766  AHA   E05   CNS_ACCT    137668         ACCOUNT NOT ON FILE
3612   014  455301781  AHA   E05   BILL_TO     179511         ACCOUNT NOT ON FILE
3613   008  412831801  T01   E05   BILL_TO     141630         ACCOUNT NOT ON FILE
3615   005  430562801  CGA   E22   CLASS L1    77             INVALID CLASS
3616   009  426174733  T02   E30   PU_DT       01/13/2025     PICKUP DATE OUT OF RANGE
3616   013  426177470  T02   E01   PRO         426177470      PRO CHECK DIGIT
3616   021  426174851  T02   E15   TERMS       PDP            INVALID TERMS CODE
3617   015  462180924  AHA   E05   BILL_TO     184468         ACCOUNT NOT ON FILE
3617   020  462180972  AHA   E30   PU_DT       01/31/2026     PICKUP DATE OUT OF RANGE
3618   004  455301965  T01   E20   PKG L1      CT             INVALID PACKAGE CODE
3618   009  455302013  T01   E30   PU_DT       01/13/2025     PICKUP DATE OUT OF RANGE
3619   023  412832604  CGA   E20   PKG L1      CNT            INVALID PACKAGE CODE
3620   001  412832626  T02   E02   PRO         412832626      DUPLICATE PRO - SEE 3619/025
3620   013  412832792  T02   E10   CNS_ZIP     43103          ZIP NOT ON POINT FILE
3620   020  412832862  T02   E10   SHP_ZIP     45981          ZIP NOT ON POINT FILE
3621   005  441029256  AHU   E15   TERMS       CLO            INVALID TERMS CODE
3622   016  470039765  T01   E06   CNS_ACCT    130985         ACCOUNT INACTIVE
3623   010  481206515  CGA   E05   SHP_ACCT    188908         ACCOUNT NOT ON FILE
3623   011  481206526  CGA   E20   PKG L1      PTL            INVALID PACKAGE CODE
3623   018  481206600  CGA   E06   CNS_ACCT    119030         ACCOUNT INACTIVE
3623   023  481206655  CGA   E24   COMM L1     2301           COMMODITY NOT ON FILE

   34 FATAL MESSAGES ON 34 BILLS

SECTION 2 - WARNING (STAT = W)
BATCH  SEQ  PRO        OPER  CODE  FIELD       VALUE KEYED    MESSAGE
----------------------------------------------------------------------------------------------------
3611   006  441028965  T02   W41   COD_AMT     27798.90       COD OVER 10,000.00 - VERIFY
3613   010  412831823  T01   W40   TOT_WT      18225          WEIGHT OVER 15,000 - VERIFY
3618   014  455302061  T01   W40   TOT_WT      16480          WEIGHT OVER 15,000 - VERIFY
3620   005  412832711  T02   W41   COD_AMT     11900.00       COD OVER 10,000.00 - VERIFY
3623   020  481206622  CGA   W40   TOT_WT      15349          WEIGHT OVER 15,000 - VERIFY

   5 WARNINGS
FB210R1                        OLD PORTAGE FREIGHT LINES - FREIGHT BILL EDIT LISTING                      PAGE   2
RUN 01/15/26                               MANUAL-KEY BATCHES 3607 - 3624                                 22:14:07

SECTION 3 - BATCH BALANCE, KEYED TO CONTROL
BATCH              BILLS   PIECES     WEIGHT          COD
------------------------------------------------------------
3607   CONTROL        27      202     79,025     8,574.14
       HEADER         27      202     79,115     8,574.14
       DETAIL                 202     79,025
       ** OUT OF BALANCE **

3608   CONTROL        27      160     68,716     2,925.29
       HEADER         27      160     68,716     2,925.29
       DETAIL                 160     68,916
       ** OUT OF BALANCE **

3609   CONTROL        23      175     58,145    12,810.32
       HEADER         23      175     58,145    12,810.32
       DETAIL                 215     58,145
       ** OUT OF BALANCE **

3610   CONTROL        24      171     55,597     4,045.71
       HEADER         24      162     55,597     4,045.71
       DETAIL                 171     61,807
       ** OUT OF BALANCE **

3611   CONTROL        22      183     67,008     4,294.04
       HEADER         22      183     67,008    29,313.05
       DETAIL                 183     67,008
       ** OUT OF BALANCE **

3612   CONTROL        24      256     79,861     5,782.36
       HEADER         25      277     90,124     5,782.36
       DETAIL                 277     90,052
       ** OUT OF BALANCE **

3613   CONTROL        26      203     94,340     4,784.37
       HEADER         26      203     94,340     4,784.37
       DETAIL                 203     94,340
       IN BALANCE

3614   CONTROL        26      201     74,381       591.98
       HEADER         26      273     74,408       591.98
       DETAIL                 201     74,381
       ** OUT OF BALANCE **

3615   CONTROL        24      219     69,163     5,632.46
       HEADER         23      204     66,361     5,632.46
       DETAIL                 204     66,361
       ** OUT OF BALANCE **

3616   CONTROL        26      260    112,104     6,569.58
       HEADER         26      260    112,104     7,109.58
       DETAIL                 260    113,004
       ** OUT OF BALANCE **

FB210R1                        OLD PORTAGE FREIGHT LINES - FREIGHT BILL EDIT LISTING                      PAGE   3
RUN 01/15/26                               MANUAL-KEY BATCHES 3607 - 3624                                 22:14:07

BATCH              BILLS   PIECES     WEIGHT          COD
------------------------------------------------------------
3617   CONTROL        27      279     75,558     3,498.82
       HEADER         27      279     75,558     3,498.82
       DETAIL                 279     74,658
       ** OUT OF BALANCE **

3618   CONTROL        25      215     83,810         0.00
       HEADER         25      215     83,810         0.00
       DETAIL                 215     83,810
       IN BALANCE

3619   CONTROL        25      286     78,769     3,445.84
       HEADER         25      286     78,769     3,445.84
       DETAIL                 286     78,769
       IN BALANCE

3620   CONTROL        27      206     55,678    15,282.73
       HEADER         28      213     59,730    15,282.73
       DETAIL                 213     59,820
       ** OUT OF BALANCE **

3621   CONTROL        23      124     58,440     3,977.21
       HEADER         23      124     58,440     3,977.21
       DETAIL                 124     58,440
       IN BALANCE

3622   CONTROL        26      270     76,002     4,821.76
       HEADER         26      270     76,002     4,821.76
       DETAIL                 270     76,002
       IN BALANCE

3623   CONTROL        23      233    106,042     6,618.98
       HEADER         23      233    106,042     6,618.98
       DETAIL                 233    106,042
       IN BALANCE

3624   CONTROL        25      198     85,036     9,885.80
       HEADER         25      198     85,036     9,885.80
       DETAIL                 201     85,036
       ** OUT OF BALANCE **

   12 OF 18 BATCHES OUT OF BALANCE

*** END OF FB210R1 ***
```

## FBKEY\_3607-3624.xlsx

[Open the file](inputs/FBKEY_3607-3624.xlsx) · Excel workbook, 102 KB

**Sheet: FBHDR**

| BATCH | SEQ | PRO | STAT | OPER | KEY\_DT | PU\_DT | ORIG | DEST | SHP\_ACCT | SHP\_NAME | SHP\_CITY | SHP\_ST | SHP\_ZIP | CNS\_ACCT | CNS\_NAME |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3607 | 1 | 412831134 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | CHI | 182040 | OTTERBEIN PLASTICS INC | LIGONIER | IN | 46767 |   | MILLER RESIDENCE |
| 3607 | 2 | 412831145 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | IND | 177092 | AULGAIZE RV SUPPLY | FORT WAYNE | IN | 46815 | 182631 | HENSLEY WIRE &amp; CABLE |
| 3607 | 3 | 412831156 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | FTW | 148029 | SUMMITVIEW FOODS INC | HICKSVILLE | OH | 43526 | 124670 | OVERMYER HARDWARE DIST |
| 3607 | 4 | 412831160 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DET | 185439 | STAUFFER CHEMICAL CO | BLUFFTON | IN | 46714 | 187940 | TIPPECANOE MILLWORK CO |
| 3607 | 5 | 412831171 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | IND | 167072 | JEROME STEEL SUPPLY INC | FORT WAYNE | IN | 46835 |   | K &amp; L EXCAVATING |
| 3607 | 6 | 412831182 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | CHI | 163823 | VANDERWEIDE PLUMBING SUPPLY | WABASH | IN | 46992 |   | BRIGHT START DAYCARE |
| 3607 | 7 | 412831193 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | TOL | 158646 | DUNES PRINTING CO | FORT WAYNE | IN | 46809 | 177796 | FALLEN TIMBERS FOAM PRODUCTS |
| 3607 | 8 | 412831204 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | FTW | 122950 | HOLLISTER CASTING CO | NEW HAVEN | IN | 46774 | 128861 | LAKESHORE UNION MOTOR PARTS INC |
| 3607 | 9 | 412831215 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 149802 | WOLVERINE TRAIL BATTERY CO | ANGOLA | IN | 46703 | 186065 | DUNES HARDWARE DIST |
| 3607 | 10 | 412831226 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 117657 | OVERMYER WELDING SUPPLY | FORT WAYNE | IN | 46835 | 119250 | FOXGLOVE TIRE SERVICE |
| 3607 | 11 | 412831230 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | GRR | 177092 | AUGLAIZE RV SUPPLY | FORT WAYNE | IN | 46815 |   | OAK HILL FARM &amp; GARDEN |
| 3607 | 12 | 412831241 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 185439 | STAUFFER CHEMICAL CO | BLUFFTON | IN | 46714 |   | HARBOR POINT CONDOS |
| 3607 | 13 | 412831252 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DET | 100235 | LINDENWOOD HEATING &amp; COOLING | ANGOLA | IN | 46703 | 162661 | NORTHGATE CHEMICAL CO |
| 3607 | 14 | 412831263 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 177092 | AUGLAIZE RV SUPPLY | FORT WAYNE | IN | 46815 | 122409 | CEDARVALE FASTENER CORP |
| 3607 | 15 | 412831274 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 177092 | AUGLAIZE RV SUPPLY | FORT WAYNE | IN | 46815 |   | OAK HILL FARM &amp; GARDEN |
| 3607 | 16 | 412831285 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | SBN | 106355 | LOCKHART WELDING SUPPLY | FORT WAYNE | IN | 46805 | 160982 | HELMKE HEATING &amp; COOLING |
| 3607 | 17 | 412831296 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | SBN | 106906 | PENNINGTON COATINGS INC | FT WAYNE | IN | 46809 | 130334 | JEROME FOODS INC |
| 3607 | 18 | 412831300 | E | AHA | 2026-01-13 | 2025-01-12 | FTW | FTW | 116188 | CALLOWAY WINDOW &amp; DOOR | FORT WAYNE | IN | 46819 | 133598 | ROCKFIELD FOAM PRODUCTS |
| 3607 | 19 | 412831311 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | DET | 133598 | ROCKFIELD FOAM PRODUCTS | MARION | IN | 46952 |   | CITY STREET DEPT |
| 3607 | 20 | 412831322 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | TOL | 117657 | OVERMYER WELDING SUPPLY | FORT WAYNE | IN | 46835 | 107078 | VAN DYKEMA STEEL SUPPLY INC |
| 3607 | 21 | 412831333 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | TOL | 148029 | SUMMITVIEW FOODS INC | HICKSVILLE | OH | 43526 | 157686 | VANDERWEIDE PLASTICS INC |
| 3607 | 22 | 412831344 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | FTW | 111142 | DUNMORE MILLWORK CO | AVILLA | IN | 46710 | 100393 | TIFFANY &amp; ROSS WIRE &amp; CABLE |
| 3607 | 23 | 412831355 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | TOL | 148092 | GUNDERSON TIRE SERVICE | LIMA | OH | 45804 |   | BAKER &amp; SONS CONSTRUCTION |
| 3607 | 24 | 412831366 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | FTW | 106355 | LOCKHART WELDING SUPPLY | FORT WAYNE | IN | 46805 | 159341 | TRUMBULL CASTING CO |
| 3607 | 25 | 412831370 | E | AHA | 2026-01-13 | 2026-01-12 | FTW | DAY | 180462 | WESTERHOLT MACHINE &amp; TOOL | WABASH | IN | 46992 | 160391 | CEDARVALE MACHINE &amp; TOOL |
| 3607 | 26 | 412831381 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | SBN | 185439 | STAUFFER CHEMICAL CO | BLUFFTON | IN | 46714 | 107011 | GUNDERSON ELECTRIC MFG |
| 3607 | 27 | 412831392 | O | AHA | 2026-01-13 | 2026-01-12 | FTW | FTW | 140759 | LAKELAND PRINTING CO | FORT WAYNE | IN | 46825 | 158646 | DUNES PRINTING CO |
| 3608 | 1 | 412831425 | O | CGA | 2026-01-13 | 2026-01-02 | FTW | FTW | 128861 | LAKESHORE UNION MOTOR PARTS INC | FORT WAYNE | IN | 46806 | 148159 | PENNINGTON WIRE &amp; CABLE |
| 3608 | 2 | 412831436 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 117657 | OVERMYER WELDING SUPPLY | FT WAYNE | IN | 46835 | 157207 | KNIGHTSBRIDGE PRINTING CO |
| 3608 | 3 | 412831440 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | IND | 111142 | DUNMORE MILLWORK CO | AVILLA | IN | 46710 |   | DOWNTOWN YMCA ANNEX |
| 3608 | 4 | 412831451 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | IND | 138364 | KNIGHTSBRIDGE FOODS INC | DEFIANCE | OH | 43512 | 157516 | HOCKING OFFICE INTERIORS |
| 3608 | 5 | 412831462 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 180462 | WESTERHOLT MACHINE &amp; TOOL | WABASH | IN | 46992 | 108373 | MERIDIAN MOTOR PARTS |
| 3608 | 6 | 412831473 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | TOL | 100235 | LINDENWOOD HEATING &amp; COOLING | ANGOLA | IN | 46703 | 186501 | ROCKFIELD PRINTING CO |
| 3608 | 7 | 412831484 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 120909 | MARQUARDT STEEL SUPPLY INC | FORT WAYNE | IN | 46835 | 128861 | LAKESHORE UNION MOTOR PARTS INC |
| 3608 | 8 | 412831495 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 182040 | OTTERBEIN PLASTICS INC | LIGONIER | IN | 46767 |   | NORTHSIDE CYCLE SHOP |
| 3608 | 9 | 412831506 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 169733 | INDEPENDENT PLUMBING SUPPLY | OSSIAN | IN | 46777 |   | CITY STREET DEPT |
| 3608 | 10 | 412831510 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 111142 | DUNMORE MILLWORK CO | AVILLA | IN | 46710 | 118099 | PATRIOT FOODS INC |
| 3608 | 11 | 412831521 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 177813 | KIMBERLIN STAMPING CO | BUTLER | IN | 46721 | 167072 | JEROME STEEL SUPPLY INC |
| 3608 | 12 | 412831532 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DET | 120909 | MARQUARDT STEEL SUPPLY INC | FORT WAYNE | IN | 46835 |   | CORNER MARKET &amp; DELI |
| 3608 | 13 | 412831543 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | IND | 169733 | INDEPENDENT PLUMBING SUPPLY | OSSIAN | IN | 46777 | 157132 | LAKESHORE UNION PLUMBING SUPPLY |
| 3608 | 14 | 412831554 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 156578 | ZIMMERLY MACHINE AND TOOL | FORT WAYNE | IN | 46808 | 169733 | INDEPENDENT PLUMBING SUPPLY |
| 3608 | 15 | 412831565 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | TOL | 187583 | STEUBEN MOTOR PARTS INC | HICKSVILLE | OH | 43526 | 150789 | AMBASSADOR STAMPING COMPANY |
| 3608 | 16 | 412831576 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 116188 | CALLOWAY WINDOW &amp; DOOR | FORT WAYNE | IN | 46819 | 148029 | SUMMITVIEW FOODS INC |
| 3608 | 17 | 412831580 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | IND | 106355 | LOCKHART WELDING SUPPLY | FORT WAYNE | IN | 46805 | 157132 | LAKESHORE UNION PLUMBING SUPPLY |
| 3608 | 18 | 412831591 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | CMH | 185439 | STAUFFER CHEMICAL CO | BLUFFTON | IN | 46714 | 106890 | UPLAND MILLWORK CO |
| 3608 | 19 | 412831602 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | GRR | 120815 | BLACKTHORN PLASTICS INC | OSSIAN | IN | 46777 | 171959 | HOOSIER PRIDE HEATING &amp; COOLING |
| 3608 | 20 | 412831613 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 111142 | DUNMORE MILLWORK CO | AVILLA | IN | 46710 |   | PARKVIEW DENTAL SUITE |
| 3608 | 21 | 412831624 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | TOL | 106906 | PENNINGTON COATINGS INC | FORT WAYNE | IN | 46809 | 172299 | TERRITORIAL MILLWORK CO |
| 3608 | 22 | 412831635 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 170258 | KIMBERLIN WINDOW &amp; DOOR | VAN WERT | OH | 45891 | 120909 | MARQUARDT STEEL SUPPLY INC |
| 3608 | 23 | 412831650 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | SBN | 120909 | MARQUARDT STEEL SUPPLY INC | FORT WAYNE | IN | 46835 | 161141 | REDBUD HARDWARE DIST |
| 3608 | 24 | 412831661 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DET | 120909 | MARQUARDT STEEL SUPPLY INC | FORT WAYNE | IN | 46835 | 189738 | BARTELSON COATINGS INC |
| 3608 | 25 | 412831672 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | DAY | 159341 | TRUMBULL CASTING CO | KENDALLVILLE | IN | 46755 |   | NORTHSIDE CYCLE SHOP |
| 3608 | 26 | 412831683 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | FTW | 138364 | KNIGHTSBRIDGE FOODS INC | DEFIANCE | OH | 43512 | 106355 | LOCKHART WELDING SUPPLY |
| 3608 | 27 | 412831694 | O | CGA | 2026-01-13 | 2026-01-12 | FTW | CMH | 167072 | JEROME STEEL SUPPLY INC | FORT WAYNE | IN | 46835 | 116479 | CROSSROADS PACKAGING CORP |
| 3609 | 1 | 430562484 | O | T01 | 2026-01-13 | 2026-01-12 | SBN | CHI | 107011 | GUNDERSON ELECTRIC MFG | ELKHART | IN | 46516 | 120099 | OTTERBEIN OFFICE INTERIORS |
| 3609 | 2 | 430562495 | O | T01 | 2026-01-13 | 2026-01-12 | SBN | DET | 110526 | DUNMORE HARDWARE DIST | GOSHEN | IN | 46528 | 187940 | TIPPECANOE MILLWORK CO |
| 3609 | 3 | 430562506 | O | T01 | 2026-01-13 | 2026-01-12 | SBN | IND | 132234 | TALL OAKS PACKAGING CORP | SOUTH BEND | IN | 46613 | 111451 | HOLLISTER WIRE &amp; CABLE |
| 3609 | 4 | 430562510 | O | T01 | 2026-01-13 | 2026-01-12 | SBN | IND | 132234 | TALL OAKS PACKAGING CORP | SOUTH BEND | IN | 46613 | 111451 | HOLLISTER WIRE &amp; CABLE |
| 3609 | 5 | 430562521 | E | T01 | 2026-01-13 | 2025-01-12 | SBN | GRR | 136768 | DELMAR MACHINE &amp; TOOL | SOUTH BEND | IN | 46601 |   | GIBSON AUTO BODY |

… (392 more rows and more columns in the original file)

**Sheet: FBDTL**

| BATCH | SEQ | PRO | LINE | PCS | PKG | WGT | COMM | DESC | CLASS | HM |
|---|---|---|---|---|---|---|---|---|---|---|
| 3607 | 1 | 412831134 | 1 | 3 | SKD | 1683 | 2025 | PLASTIC SHEET | 85 | N |
| 3607 | 2 | 412831145 | 1 | 4 | CTN | 437 | 2340 | MATTRESSES | 175 | N |
| 3607 | 3 | 412831156 | 1 | 4 | PLT | 5339 | 2540 | PET FOOD | 65 | N |
| 3607 | 4 | 412831160 | 1 | 11 | SKD | 8630 | 2010 | PLASTIC PELLETS | 60 | N |
| 3607 | 5 | 412831171 | 1 | 1 | BDL | 1588 | 1210 | STEEL BARS | 50 | N |
| 3607 | 6 | 412831182 | 1 | 2 | SKD | 1084 | 2670 | VALVES &amp; FITTINGS | 70 | N |
| 3607 | 6 | 412831182 | 2 | 1 | CRT | 200 | 2655 | PLUMBING FIXTURES | 125 | N |
| 3607 | 7 | 412831193 | 1 | 1 | PLT | 670 | 2210 | PAPER PRINTING | 55 | N |
| 3607 | 8 | 412831204 | 1 | 5 | SKD | 8070 | 1120 | CASTINGS IRON ROUGH | 50 | N |
| 3607 | 8 | 412831204 | 2 | 1 | PLT | 490 | 1135 | CASTINGS ALUM | 60 | N |
| 3607 | 9 | 412831215 | 1 | 4 | PLT | 5470 | 2470 | BATTERIES WET | 65 | Y |
| 3607 | 10 | 412831226 | 1 | 9 | CYL | 1390 | 2485 | GASES COMPRESSED | 70 | Y |
| 3607 | 11 | 412831230 | 1 | 4 | CTN | 300 | 2340 | MATTRESSES | 175 | N |
| 3607 | 11 | 412831230 | 2 | 4 | CTN | 380 | 2625 | RV ACCESSORIES | 125 | N |
| 3607 | 12 | 412831241 | 1 | 1 | PLT | 799 | 2455 | CLEANING COMPOUND | 60 | N |
| 3607 | 12 | 412831241 | 2 | 3 | BAG | 4770 | 2010 | PLASTIC PELLETS | 60 | N |
| 3607 | 13 | 412831252 | 1 | 11 | BDL | 250 | 2125 | INSULATION | 200 | N |
| 3607 | 13 | 412831252 | 2 | 4 | CRT | 2100 | 2640 | HVAC UNITS | 110 | N |
| 3607 | 14 | 412831263 | 1 | 4 | CTN | 226 | 2625 | RV ACCESSORIES | 125 | N |
| 3607 | 15 | 412831274 | 1 | 9 | CTN | 520 | 2625 | RV ACCESSORIES | 125 | N |
| 3607 | 15 | 412831274 | 2 | 11 | CTN | 758 | 2340 | MATTRESSES | 175 | N |
| 3607 | 16 | 412831285 | 1 | 4 | BDL | 2447 | 1210 | STEEL BARS | 50 | N |
| 3607 | 17 | 412831296 | 1 | 3 | DRM | 503 | 2440 | ADHESIVE FLAMMABLE | 65 | Y |
| 3607 | 18 | 412831300 | 1 | 6 | CRT | 2721 | 1915 | WINDOWS GLAZED | 100 | N |
| 3607 | 19 | 412831311 | 1 | 4 | BDL | 244 | 2110 | FOAM SHEET | 250 | N |
| 3607 | 19 | 412831311 | 2 | 10 | BDL | 220 | 2125 | INSULATION | 200 | N |
| 3607 | 20 | 412831322 | 1 | 1 | BDL | 842 | 1210 | STEEL BARS | 50 | N |
| 3607 | 21 | 412831333 | 1 | 9 | PLT | 920 | 2525 | SNACK FOODS | 150 | N |
| 3607 | 21 | 412831333 | 2 | 9 | PLT | 4001 | 2510 | FOODSTUFFS CANNED | 60 | N |
| 3607 | 22 | 412831344 | 1 | 4 | BDL | 790 | 1825 | MILLWORK | 110 | N |
| 3607 | 22 | 412831344 | 2 | 1 | PLT | 949 | 1840 | FLOORING WOOD | 65 | N |
| 3607 | 23 | 412831355 | 1 | 4 | PLT | 1460 | 1655 | WHEELS ALUM | 77.5 | N |
| 3607 | 23 | 412831355 | 2 | 17 | PCS | 970 | 2610 | TIRES | 100 | N |
| 3607 | 24 | 412831366 | 1 | 11 | CYL | 1881 | 2485 | GASES COMPRESSED | 70 | Y |
| 3607 | 25 | 412831370 | 1 | 2 | SKD | 3816 | 1535 | MACHINES NOI | 92.5 | N |
| 3607 | 25 | 412831370 | 2 | 4 | CTN | 148 | 1740 | TOOLS HAND | 77.5 | N |
| 3607 | 25 | 412831370 | 3 | 2 | CRT | 1731 | 1520 | MACHINERY PARTS | 85 | N |
| 3607 | 26 | 412831381 | 1 | 6 | SKD | 5968 | 2010 | PLASTIC PELLETS | 60 | N |
| 3607 | 26 | 412831381 | 2 | 6 | DRM | 2600 | 2440 | ADHESIVE FLAMMABLE | 65 | Y |
| 3607 | 27 | 412831392 | 1 | 2 | SKD | 1660 | 2240 | PRINTED MATTER | 70 | N |
| 3608 | 1 | 412831425 | 1 | 1 | PLT | 977 | 1610 | AXLES VEHICLE | 65 | N |
| 3608 | 2 | 412831436 | 1 | 4 | BDL | 1939 | 1210 | STEEL BARS | 50 | N |
| 3608 | 3 | 412831440 | 1 | 3 | PLT | 1022 | 1825 | MILLWORK | 110 | N |
| 3608 | 4 | 412831451 | 1 | 9 | CTN | 8232 | 2510 | FOODSTUFFS CANNED | 60 | N |
| 3608 | 5 | 412831462 | 1 | 2 | BOX | 1030 | 1520 | MACHINERY PARTS | 85 | N |
| 3608 | 5 | 412831462 | 2 | 1 | SKD | 1500 | 1535 | MACHINES NOI | 92.5 | N |
| 3608 | 5 | 412831462 | 3 | 6 | CTN | 1344 | 1740 | TOOLS HAND | 77.5 | N |
| 3608 | 6 | 412831473 | 1 | 9 | ROL | 388 | 2125 | INSULATION | 200 | N |
| 3608 | 7 | 412831484 | 1 | 2 | CTN | 2270 | 1725 | FASTENERS | 60 | N |
| 3608 | 8 | 412831495 | 1 | 2 | SKD | 1050 | 2010 | PLASTIC PELLETS | 60 | N |
| 3608 | 8 | 412831495 | 2 | 8 | ROL | 4642 | 2055 | FILM PLASTIC | 70 | N |
| 3608 | 9 | 412831506 | 1 | 8 | CTN | 1059 | 2670 | VALVES &amp; FITTINGS | 70 | N |
| 3608 | 10 | 412831510 | 1 | 2 | PLT | 1794 | 1840 | FLOORING WOOD | 65 | N |
| 3608 | 11 | 412831521 | 1 | 6 | SKD | 1150 | 1625 | AUTO PARTS STEEL | 70 | N |
| 3608 | 12 | 412831532 | 1 | 1 | BDL | 210 | 1240 | TUBING STEEL | 55 | N |
| 3608 | 12 | 412831532 | 2 | 1 | SKD | 721 | 1725 | FASTENERS | 60 | N |
| 3608 | 13 | 412831543 | 1 | 2 | CRT | 440 | 2655 | PLUMBING FIXTURES | 125 | N |
| 3608 | 14 | 412831554 | 1 | 6 | SKD | 2584 | 1520 | MACHINERY PARTS | 85 | N |
| 3608 | 15 | 412831565 | 1 | 3 | CTN | 418 | 1640 | AUTO PARTS PLASTIC | 150 | N |

… (602 more rows in the original file)
