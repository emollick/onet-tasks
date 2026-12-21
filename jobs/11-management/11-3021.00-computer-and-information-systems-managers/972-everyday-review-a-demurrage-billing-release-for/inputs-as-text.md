# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DMG42\_Test\_Results.xlsx

[Open the file](inputs/DMG42_Test_Results.xlsx) · Excel workbook, 18 KB

**Sheet: Test cases**

| Release DMG 4.2 - system test results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Norris Cut Marine Terminals, Inc.  \|  Information Systems, Quality Assurance  \|  Test plan TP-DMG-042  \|  Prepared by G. Gonzales, 05/13/2026 |   |   |   |   |   |   |   |   |   |
| Case | Program | Version tested | Condition | Rules | Expected | Actual | Result | Run by | Run date |
| TC-01 | DMR210 | 4.2.1 | Dry 20, tier 1 only | BR-01, BR-02, BR-04 | 3 days, \$330.00 | 3 days, \$330.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-02 | DMR210 | 4.2.1 | Dry 40 high cube, all three tiers | BR-05 | 14 days, \$4,120.00 | 14 days, \$4,120.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-03 | DMR210 | 4.2.1 | Dry 45, charge days 4 and 5 (tier break) | BR-05 | 5 days, \$1,025.00 | 5 days, \$1,025.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-04 | DMR210 | 4.2.1 | Reefer 20, two free days | BR-03, BR-05 | 5 days, \$1,350.00 | 5 days, \$1,350.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-05 | DMR210 | 4.2.1 | Reefer 40, all three tiers | BR-05 | 11 days, \$5,240.00 | 11 days, \$5,240.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-06 | DMR210 | 4.2.1 | Gate-out on last free day, no charge | BR-03, BR-04 | No charge | No charge | Pass | G. Gonzales | 2026-05-11 |
| TC-07 | DMR210 | 4.2.1 | Gate-out the day after last free day | BR-04 | 1 days, \$160.00 | 1 days, \$160.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-08 | DMR210 | 4.2.1 | Free time across a weekend and Juneteenth | BR-03 | 2 days, \$320.00 | 2 days, \$320.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-09 | DMR210 | 4.2.1 | Discharged and gated out in May, Revision 12 | BR-02 | 7 days, \$1,170.00 | 7 days, \$1,170.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-10 | DMR210 | 4.2.1 | Charge days include Saturday, Sunday and holiday | BR-04 | 4 days, \$440.00 | 4 days, \$440.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-11 | DMR210 | 4.2.1 | Contract free time of 7 days | BR-08 | 4 days, \$640.00 | 4 days, \$640.00 | Pass | G. Gonzales | 2026-05-11 |
| TC-12 | DMR210 | 4.2.1 | Discharge date blank | BR-09 | Exception E01 | Exception E01 | Pass | G. Gonzales | 2026-05-12 |
| TC-13 | DMR210 | 4.2.1 | ISO type not in equipment table | BR-09 | Exception E02 | Exception E02 | Pass | G. Gonzales | 2026-05-12 |
| TC-14 | DMR210 | 4.2.1 | 40 flat rack with charge days, no published rate | BR-09 | Exception E03 | Exception E03 | Pass | G. Gonzales | 2026-05-12 |
| TC-15 | DMR210 | 4.2.1 | Terminal hold after free time expired | BR-06 | 7 days, \$1,450.00 | 7 days, \$1,450.00 | Pass | G. Gonzales | 2026-05-12 |
| TC-16 | DMR210 | 4.2.1 | Two overlapping terminal holds after free time | BR-07 | 6 days, \$1,740.00 | 6 days, \$1,740.00 | Pass | G. Gonzales | 2026-05-12 |
| TC-17 | DMR210 | 4.2.1 | Customs hold, clock runs | BR-06 | 6 days, \$1,180.00 | 6 days, \$1,180.00 | Pass | G. Gonzales | 2026-05-12 |
| TC-18 | DMR210 | 4.2.1 | Export full and import empty in the extract | BR-01 | Both units excluded | Both units excluded | Pass | G. Gonzales | 2026-05-12 |
| TC-19 | DMR220 | 4.2.0 | Post the TC-01 to TC-18 output, one processing date at a time | BR-10, BR-11, BR-12 | 13 invoices, 23 lines, \$19,165.00 | 13 invoices, 23 lines, \$19,165.00 | Pass | G. Gonzales | 2026-05-13 |
| TC-20 | DMR220 | 4.2.0 | Control amount changed by hand before posting | BR-10 | Stops with error 52002, nothing posted | Stops with error 52002, nothing posted | Pass | G. Gonzales | 2026-05-13 |

**Sheet: Coverage**

| Rules to test cases |   |   |   |
|---|---|---|---|
| Rules from FS-DMG-042, section 3 |   |   |   |
| Rule | Subject | Cases | Note |
| BR-01 | Scope: full import containers gated out | TC-01, TC-18 |   |
| BR-02 | Tariff revision that governs | TC-01, TC-09 | TC-01 is Revision 13, TC-09 is Revision 12 |
| BR-03 | Free time | TC-04, TC-06, TC-08 |   |
| BR-04 | Charge days | TC-01, TC-06, TC-07, TC-10 |   |
| BR-05 | Rate tiers | TC-02, TC-03, TC-04, TC-05 |   |
| BR-06 | Terminal holds | TC-15, TC-17 |   |
| BR-07 | Overlapping terminal holds | TC-16 |   |
| BR-08 | Contract free time | TC-11 |   |
| BR-09 | Exceptions | TC-12, TC-13, TC-14 | E01, E02 and E03 |
| BR-10 | Control totals | TC-19, TC-20 |   |
| BR-11 | Posting | TC-19 | Second posting of the same date not run. Test copy of BILLING was refreshed on the afternoon of 05/13. |
| BR-12 | Invoice content | TC-19 |   |

**Sheet: Input units**

| Test units (TOSGATE layout) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each unit run with the gate-out date as the processing date |   |   |   |   |   |   |   |   |   |   |   |
| Case | Unit nbr | Visit key | BL nbr | Line op | Category | Freight kind | ISO type | Bill party | Discharge date | Gate-out date | Contract free days |
| TC-01 | TCLU4102333 | 90001 | ANTMIA26060100 | ANT | IMPRT | FCL | 22G1 | C10201 | 2026-06-03 | 2026-06-12 |   |
| TC-02 | TGHU4181521 | 90002 | CBLMIA26060137 | CBL | IMPRT | FCL | 45G1 | C10314 | 2026-06-02 | 2026-06-22 |   |
| TC-03 | CAIU4260712 | 90003 | GSLMIA26060174 | GSL | IMPRT | FCL | L5G1 | C10427 | 2026-06-08 | 2026-06-17 |   |
| TC-04 | TEMU4339908 | 90004 | SURMIA26060211 | SUR | IMPRT | FCL | 22R1 | C10540 | 2026-06-09 | 2026-06-16 |   |
| TC-05 | FCIU4419090 | 90005 | ANTMIA26060248 | ANT | IMPRT | FCL | 45R1 | C10653 | 2026-06-05 | 2026-06-20 |   |
| TC-06 | SEGU4498288 | 90006 | CBLMIA26060285 | CBL | IMPRT | FCL | 22G1 | C10766 | 2026-06-08 | 2026-06-12 |   |
| TC-07 | BMOU4577477 | 90007 | GSLMIA26060322 | GSL | IMPRT | FCL | 42G1 | C10879 | 2026-06-08 | 2026-06-13 |   |
| TC-08 | TRHU4656660 | 90008 | SURMIA26060359 | SUR | IMPRT | FCL | 42G1 | C10992 | 2026-06-16 | 2026-06-25 |   |
| TC-09 | TCLU4735856 | 90009 | ANTMIA26060396 | ANT | IMPRT | FCL | 45G1 | C10205 | 2026-05-04 | 2026-05-18 |   |
| TC-10 | TGHU4815040 | 90010 | CBLMIA26060433 | CBL | IMPRT | FCL | 22G1 | C10318 | 2026-06-11 | 2026-06-21 |   |
| TC-11 | CAIU4894234 | 90011 | GSLMIA26060470 | GSL | IMPRT | FCL | 42G1 | C10431 | 2026-06-10 | 2026-06-26 | 7 |
| TC-12 | TEMU4973424 | 90012 | SURMIA26060507 | SUR | IMPRT | FCL | 42G1 | C10544 |   | 2026-06-15 |   |
| TC-13 | FCIU5052619 | 90013 | ANTMIA26060544 | ANT | IMPRT | FCL | 42T6 | C10657 | 2026-06-02 | 2026-06-15 |   |
| TC-14 | SEGU5131804 | 90014 | CBLMIA26060581 | CBL | IMPRT | FCL | 42P1 | C10770 | 2026-06-02 | 2026-06-15 |   |
| TC-15 | BMOU5210995 | 90015 | GSLMIA26060618 | GSL | IMPRT | FCL | 45G1 | C10883 | 2026-06-04 | 2026-06-19 |   |
| TC-16 | TRHU5290180 | 90016 | SURMIA26060655 | SUR | IMPRT | FCL | 22R1 | C10996 | 2026-06-04 | 2026-06-18 |   |
| TC-17 | TCLU5369371 | 90017 | ANTMIA26060692 | ANT | IMPRT | FCL | 42G1 | C10209 | 2026-06-04 | 2026-06-16 |   |
| TC-18 | TGHU5448567 | 90018 | CBLMIA26060729 | CBL | EXPRT | FCL | 42G1 | C10322 | 2026-06-01 | 2026-06-18 |   |
| TC-18 | TEMU7331201 | 90019 |   | CBL | IMPRT | MTY | 42G1 | C10322 | 2026-06-01 | 2026-06-18 |   |

**Sheet: Input holds**

| Test holds (UnitHold) |   |   |   |   |   |
|---|---|---|---|---|---|
| T = terminal, C = customs |   |   |   |   |   |
| Case | Visit key | Unit nbr | Hold code | Applied date | Released date |
| TC-15 | 90015 | BMOU5210995 | T | 2026-06-15 | 2026-06-16 |
| TC-16 | 90016 | TRHU5290180 | T | 2026-06-10 | 2026-06-12 |
| TC-16 | 90016 | TRHU5290180 | T | 2026-06-11 | 2026-06-13 |
| TC-17 | 90017 | TCLU5369371 | C | 2026-06-05 | 2026-06-09 |

**Sheet: Output lines**

| DMGTRN lines from the test runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DMR210 version 4.2.1, runs of 05/11/2026 and 05/12/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Unit nbr | Equip group | Tariff rev | Discharge | Free days | Free start | Free end | Gate-out | Tier | First date | Last date | Days | Rate | Amount | GL acct |
| TC-01 | TCLU4102333 | 20DV | 13 | 2026-06-03 | 4 | 2026-06-04 | 2026-06-09 | 2026-06-12 | 1 | 2026-06-10 | 2026-06-12 | 3 | 110 | 330 | 4310 |
| TC-02 | TGHU4181521 | 40DV | 13 | 2026-06-02 | 4 | 2026-06-03 | 2026-06-08 | 2026-06-22 | 1 | 2026-06-09 | 2026-06-12 | 4 | 160 | 640 | 4310 |
| TC-02 | TGHU4181521 | 40DV | 13 | 2026-06-02 | 4 | 2026-06-03 | 2026-06-08 | 2026-06-22 | 2 | 2026-06-13 | 2026-06-16 | 4 | 270 | 1080 | 4310 |
| TC-02 | TGHU4181521 | 40DV | 13 | 2026-06-02 | 4 | 2026-06-03 | 2026-06-08 | 2026-06-22 | 3 | 2026-06-17 | 2026-06-22 | 6 | 400 | 2400 | 4310 |
| TC-03 | CAIU4260712 | 45DV | 13 | 2026-06-08 | 4 | 2026-06-09 | 2026-06-12 | 2026-06-17 | 1 | 2026-06-13 | 2026-06-16 | 4 | 180 | 720 | 4310 |
| TC-03 | CAIU4260712 | 45DV | 13 | 2026-06-08 | 4 | 2026-06-09 | 2026-06-12 | 2026-06-17 | 2 | 2026-06-17 | 2026-06-17 | 1 | 305 | 305 | 4310 |
| TC-04 | TEMU4339908 | 20RF | 13 | 2026-06-09 | 2 | 2026-06-10 | 2026-06-11 | 2026-06-16 | 1 | 2026-06-12 | 2026-06-15 | 4 | 240 | 960 | 4320 |
| TC-04 | TEMU4339908 | 20RF | 13 | 2026-06-09 | 2 | 2026-06-10 | 2026-06-11 | 2026-06-16 | 2 | 2026-06-16 | 2026-06-16 | 1 | 390 | 390 | 4320 |
| TC-05 | FCIU4419090 | 40RF | 13 | 2026-06-05 | 2 | 2026-06-08 | 2026-06-09 | 2026-06-20 | 1 | 2026-06-10 | 2026-06-13 | 4 | 300 | 1200 | 4320 |
| TC-05 | FCIU4419090 | 40RF | 13 | 2026-06-05 | 2 | 2026-06-08 | 2026-06-09 | 2026-06-20 | 2 | 2026-06-14 | 2026-06-17 | 4 | 485 | 1940 | 4320 |
| TC-05 | FCIU4419090 | 40RF | 13 | 2026-06-05 | 2 | 2026-06-08 | 2026-06-09 | 2026-06-20 | 3 | 2026-06-18 | 2026-06-20 | 3 | 700 | 2100 | 4320 |
| TC-07 | BMOU4577477 | 40DV | 13 | 2026-06-08 | 4 | 2026-06-09 | 2026-06-12 | 2026-06-13 | 1 | 2026-06-13 | 2026-06-13 | 1 | 160 | 160 | 4310 |
| TC-08 | TRHU4656660 | 40DV | 13 | 2026-06-16 | 4 | 2026-06-17 | 2026-06-23 | 2026-06-25 | 1 | 2026-06-24 | 2026-06-25 | 2 | 160 | 320 | 4310 |
| TC-09 | TCLU4735856 | 40DV | 12 | 2026-05-04 | 5 | 2026-05-05 | 2026-05-11 | 2026-05-18 | 1 | 2026-05-12 | 2026-05-16 | 5 | 140 | 700 | 4310 |
| TC-09 | TCLU4735856 | 40DV | 12 | 2026-05-04 | 5 | 2026-05-05 | 2026-05-11 | 2026-05-18 | 2 | 2026-05-17 | 2026-05-18 | 2 | 235 | 470 | 4310 |
| TC-10 | TGHU4815040 | 20DV | 13 | 2026-06-11 | 4 | 2026-06-12 | 2026-06-17 | 2026-06-21 | 1 | 2026-06-18 | 2026-06-21 | 4 | 110 | 440 | 4310 |
| TC-11 | CAIU4894234 | 40DV | 13 | 2026-06-10 | 7 | 2026-06-11 | 2026-06-22 | 2026-06-26 | 1 | 2026-06-23 | 2026-06-26 | 4 | 160 | 640 | 4310 |
| TC-15 | BMOU5210995 | 40DV | 13 | 2026-06-04 | 4 | 2026-06-05 | 2026-06-10 | 2026-06-19 | 1 | 2026-06-11 | 2026-06-14 | 4 | 160 | 640 | 4310 |
| TC-15 | BMOU5210995 | 40DV | 13 | 2026-06-04 | 4 | 2026-06-05 | 2026-06-10 | 2026-06-19 | 2 | 2026-06-15 | 2026-06-17 | 3 | 270 | 810 | 4310 |
| TC-16 | TRHU5290180 | 20RF | 13 | 2026-06-04 | 2 | 2026-06-05 | 2026-06-08 | 2026-06-18 | 1 | 2026-06-09 | 2026-06-12 | 4 | 240 | 960 | 4320 |
| TC-16 | TRHU5290180 | 20RF | 13 | 2026-06-04 | 2 | 2026-06-05 | 2026-06-08 | 2026-06-18 | 2 | 2026-06-13 | 2026-06-14 | 2 | 390 | 780 | 4320 |
| TC-17 | TCLU5369371 | 40DV | 13 | 2026-06-04 | 4 | 2026-06-05 | 2026-06-10 | 2026-06-16 | 1 | 2026-06-11 | 2026-06-14 | 4 | 160 | 640 | 4310 |
| TC-17 | TCLU5369371 | 40DV | 13 | 2026-06-04 | 4 | 2026-06-05 | 2026-06-10 | 2026-06-16 | 2 | 2026-06-15 | 2026-06-16 | 2 | 270 | 540 | 4310 |

**Sheet: Parallel run**

| Parallel run, gate-outs of 05/11/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| DMR210 4.1.0 production output against 4.2.1 on the same extract, run 05/12/2026. Two units with terminal holds left out: 4.1.0 does not read holds. |   |   |   |   |   |   |   |   |
| Unit nbr | Line op | ISO type | Discharge | Gate-out | Contract free days | 4.1.0 amount | 4.2.1 amount | Difference |
| CAIU2025756 | ANT | 45G1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU4343967 | CBL | 42G1 | 2026-05-06 | 2026-05-11 |   | 0 | 0 | 0 |
| TGHU6291410 | GSL | 45R1 | 2026-05-01 | 2026-05-11 |   | 1325 | 1325 | 0 |
| CAIU2344917 | SUR | 45G1 | 2026-05-02 | 2026-05-11 |   | 420 | 420 | 0 |
| SEGU9765094 | ANT | 45R1 | 2026-05-05 | 2026-05-11 |   | 795 | 795 | 0 |
| TCLU2852576 | CBL | 45R1 | 2026-05-02 | 2026-05-11 |   | 1325 | 1325 | 0 |
| TRHU9889520 | GSL | 45G1 | 2026-04-28 | 2026-05-11 | 7 | 560 | 560 | 0 |
| CAIU3290498 | SUR | 22G1 | 2026-04-24 | 2026-05-11 |   | 1275 | 1275 | 0 |
| FCIU9429315 | ANT | 22R1 | 2026-05-02 | 2026-05-11 |   | 1050 | 1050 | 0 |
| TCLU5058739 | CBL | 42G1 | 2026-05-03 | 2026-05-11 |   | 420 | 420 | 0 |
| TRHU4131055 | GSL | 42G1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU9157137 | SUR | 22G1 | 2026-05-07 | 2026-05-11 |   | 0 | 0 | 0 |
| TEMU3806171 | ANT | 45G1 | 2026-04-22 | 2026-05-11 |   | 2345 | 2345 | 0 |
| CAIU3271815 | CBL | 42G1 | 2026-05-06 | 2026-05-11 |   | 0 | 0 | 0 |
| FCIU5305949 | GSL | 45R1 | 2026-04-22 | 2026-05-11 |   | 5150 | 5150 | 0 |
| FCIU3463668 | SUR | L5G1 | 2026-05-05 | 2026-05-11 |   | 0 | 0 | 0 |
| TRHU9028590 | ANT | 45R1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| TGHU6725970 | CBL | 45G1 | 2026-04-28 | 2026-05-11 | 7 | 560 | 560 | 0 |
| CAIU8830500 | GSL | 45R1 | 2026-04-22 | 2026-05-11 |   | 5150 | 5150 | 0 |
| TCLU2601800 | SUR | 45R1 | 2026-04-22 | 2026-05-11 |   | 5150 | 5150 | 0 |
| CAIU3796022 | ANT | 22G1 | 2026-05-06 | 2026-05-11 |   | 0 | 0 | 0 |
| TEMU2031916 | CBL | 45G1 | 2026-04-28 | 2026-05-11 |   | 935 | 935 | 0 |
| FCIU7783567 | GSL | 45G1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| TCLU8890568 | SUR | 22G1 | 2026-05-07 | 2026-05-11 |   | 0 | 0 | 0 |
| TEMU4717490 | ANT | L5G1 | 2026-04-24 | 2026-05-11 |   | 2125 | 2125 | 0 |
| TCLU3614361 | CBL | 45R1 | 2026-04-28 | 2026-05-11 |   | 3450 | 3450 | 0 |
| TCLU5239911 | GSL | 45G1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| SEGU9836562 | SUR | 22G1 | 2026-05-03 | 2026-05-11 |   | 285 | 285 | 0 |
| TEMU2112920 | ANT | 45G1 | 2026-05-07 | 2026-05-11 |   | 0 | 0 | 0 |
| FCIU5054720 | CBL | L5G1 | 2026-05-04 | 2026-05-11 |   | 0 | 0 | 0 |
| TGHU3521993 | GSL | 42G1 | 2026-05-05 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU3851726 | SUR | 42P1 | 2026-04-28 | 2026-05-11 |   | E03 | E03 |   |
| CAIU3951690 | ANT | 42G1 | 2026-04-29 | 2026-05-11 |   | 700 | 700 | 0 |
| SEGU7088203 | CBL | 45G1 | 2026-04-22 | 2026-05-11 |   | 2345 | 2345 | 0 |
| BMOU3619768 | GSL | 45R1 | 2026-04-24 | 2026-05-11 |   | 4300 | 4300 | 0 |
| BMOU2625508 | SUR | 45G1 | 2026-05-05 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU2686210 | ANT | 45G1 | 2026-05-01 | 2026-05-11 |   | 420 | 420 | 0 |
| TCLU4200010 | CBL | 42G1 | 2026-04-28 | 2026-05-11 |   | 935 | 935 | 0 |
| TGHU5031249 | GSL | 22G1 | 2026-05-08 | 2026-05-11 |   | 0 | 0 | 0 |
| FCIU9657790 | SUR | 45R1 | 2026-04-24 | 2026-05-11 |   | 4300 | 4300 | 0 |
| SEGU8743357 | ANT | 45R1 | 2026-04-28 | 2026-05-11 |   | 3450 | 3450 | 0 |
| BMOU7209885 | CBL | 22G1 | 2026-04-29 | 2026-05-11 |   | 475 | 475 | 0 |
| FCIU5493580 | GSL | 45G1 | 2026-05-01 | 2026-05-11 |   | 420 | 420 | 0 |
| TGHU3698783 | SUR | 45G1 | 2026-04-29 | 2026-05-11 |   | 700 | 700 | 0 |
| TGHU3028138 | ANT | 45G1 | 2026-04-30 | 2026-05-11 | 7 | 0 | 0 | 0 |
| TEMU7547422 | CBL | 42G1 | 2026-05-06 | 2026-05-11 |   | 0 | 0 | 0 |
| TRHU4311838 | GSL | 42G1 | 2026-05-01 | 2026-05-11 |   | 420 | 420 | 0 |
| TCLU5106396 | SUR | 22G1 | 2026-05-04 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU8220641 | ANT | 45R1 | 2026-05-01 | 2026-05-11 |   | 1325 | 1325 | 0 |
| TCLU2889847 | CBL | 42G1 | 2026-05-03 | 2026-05-11 |   | 420 | 420 | 0 |
| TEMU7186968 | GSL | 45G1 | 2026-05-05 | 2026-05-11 |   | 0 | 0 | 0 |
| TEMU8586300 | SUR | 42G1 | 2026-04-30 | 2026-05-11 |   | 560 | 560 | 0 |
| CAIU9322118 | ANT | 42G1 | 2026-04-29 | 2026-05-11 |   | 700 | 700 | 0 |
| TGHU9781489 | CBL | 45G1 | 2026-05-01 | 2026-05-11 |   | 420 | 420 | 0 |
| FCIU8197391 | GSL | 22G1 | 2026-05-06 | 2026-05-11 |   | 0 | 0 | 0 |
| CAIU2904436 | SUR | 45G1 | 2026-05-07 | 2026-05-11 |   | 0 | 0 | 0 |
| FCIU7521377 | ANT | 42G1 | 2026-05-04 | 2026-05-11 | 7 | 0 | 0 | 0 |

… (2 more rows in the original file)

## DMR205.sql

[Open the file](inputs/DMR205.sql) · SQL code, 3 KB

```
/* ============================================================================
   DMR205   ITEM 340 REVISION 13 - TABLE CHANGES AND RATE LOAD    Version 4.2.0
   Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

   Run once, in the implementation window, before DMR210 and DMR220 are
   promoted.  Database BILLING on NCSQL03.
   Spec FS-DMG-042, sections 4 and 6.

   Part 1 closes Revision 12 at 05/31/2026 and adds Revision 13 from 06/01/2026.
   Part 2 adds four columns to ARInvoiceLine for the dates and tier on each line.

   Note: DMR210 4.1 reads the tariff rows where EffTo IS NULL. DMR210 4.2 reads
   all revisions and uses EffFrom and EffTo.

   Modification log
   04/27/26  ZB  4.2.0  New
   05/14/26  RB         DBA review: transaction and already-loaded check added
   ============================================================================ */
USE BILLING;
GO
SET NOCOUNT ON;
SET XACT_ABORT ON;

IF EXISTS (SELECT 1 FROM dbo.TariffFreeTime WHERE TariffRev = 13)
BEGIN
    RAISERROR('Revision 13 is already loaded. Nothing done.', 16, 1);
    RETURN;
END;

BEGIN TRANSACTION;

/* ---- Part 1: tariff ---------------------------------------------------- */
UPDATE dbo.TariffFreeTime SET EffTo = '20260531' WHERE TariffRev = 12 AND EffTo IS NULL;
UPDATE dbo.TariffRate     SET EffTo = '20260531' WHERE TariffRev = 12 AND EffTo IS NULL;

INSERT INTO dbo.TariffFreeTime (TariffRev, EquipClass, FreeDays, EffFrom, EffTo)
VALUES (13, 'DRY',    4, '20260601', NULL),
       (13, 'REEFER', 2, '20260601', NULL);

INSERT INTO dbo.TariffRate
       (TariffRev, EquipGroup, TierNo, DayFrom, DayTo, DailyRate, EffFrom, EffTo)
VALUES (13, '20DV', 1, 1, 4,    110.00, '20260601', NULL),
       (13, '20DV', 2, 5, 8,    185.00, '20260601', NULL),
       (13, '20DV', 3, 9, NULL, 275.00, '20260601', NULL),
       (13, '40DV', 1, 1, 4,    160.00, '20260601', NULL),
       (13, '40DV', 2, 5, 8,    270.00, '20260601', NULL),
       (13, '40DV', 3, 9, NULL, 400.00, '20260601', NULL),
       (13, '45DV', 1, 1, 4,    180.00, '20260601', NULL),
       (13, '45DV', 2, 5, 8,    305.00, '20260601', NULL),
       (13, '45DV', 3, 9, NULL, 450.00, '20260601', NULL),
       (13, '20RF', 1, 1, 4,    240.00, '20260601', NULL),
       (13, '20RF', 2, 5, 8,    390.00, '20260601', NULL),
       (13, '20RF', 3, 9, NULL, 560.00, '20260601', NULL),
       (13, '40RF', 1, 1, 4,    300.00, '20260601', NULL),
       (13, '40RF', 2, 5, 8,    485.00, '20260601', NULL),
       (13, '40RF', 3, 9, NULL, 700.00, '20260601', NULL);

/* ---- Part 2: invoice line columns -------------------------------------- */
ALTER TABLE dbo.ARInvoiceLine ADD
    TariffRev   smallint NULL,
    TierNo      tinyint  NULL,
    FirstDate   date     NULL,
    LastDate    date     NULL;

COMMIT TRANSACTION;

/* ---- Check ------------------------------------------------------------- */
SELECT TariffRev, COUNT(*) AS RateRows, MIN(EffFrom) AS EffFrom, MAX(EffTo) AS EffTo
FROM   dbo.TariffRate
WHERE  TariffRev IN (12, 13)
GROUP  BY TariffRev;          -- expect 12: 10 rows, 13: 15 rows
GO
```

## DMR210.py

[Open the file](inputs/DMR210.py) · Python code, 12 KB

```
#!/usr/bin/env python3
"""
DMR210   IMPORT DEMURRAGE ASSESSMENT                         Version 4.2.2
Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

Job     DMR2_NIGHTLY, step 020
Input   TOSGATE_yyyymmdd.csv    import gate-outs for the processing date
        BILLING.dbo.TariffFreeTime, TariffRate, TerminalCalendar, UnitHold
Output  DMGTRN_yyyymmdd.csv     one line per container per rate tier
        DMGEXC_yyyymmdd.csv     containers that could not be rated
        DMGCTL_yyyymmdd.csv     one control record
Spec    FS-DMG-042 (Tariff No. 3, Item 340, Revision 13)
Return  0 normal, 8 input file missing, 12 unhandled error

Modification log
Date      By  Ver    Change
--------  --  -----  ----------------------------------------------------------
03/02/21  ZB  4.0.0  Rewritten in Python from the COBOL DMR210
08/19/24  ZB  4.1.0  Contract free days taken from the TOS unit record
04/27/26  ZB  4.2.0  Item 340 Rev 13: third rate tier, tariff chosen by date,
                     first and last charge dates on each line
05/08/26  ZB  4.2.1  Terminal (T) holds deducted; overlapping holds counted once
05/15/26  ZB  4.2.2  Errors trapped at unit level. The production extract of
                     05/14 stopped the run on a contract-days value of "N/A"
"""

import argparse
import csv
import logging
import os
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from decimal import Decimal

import pyodbc

CONN_STR = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=NCSQL03;DATABASE=BILLING;"
    "UID=dmrbatch;PWD=Gantry7-Berth2;"
    "TrustServerCertificate=yes"
)

DATA_DIR = r"\\ncfile01\batch\dmr"

ONE_DAY = timedelta(days=1)

# ISO 6346 size/type code -> equipment group used in Item 340
EQUIP_GROUP = {
    "22G0": "20DV", "22G1": "20DV",
    "42G0": "40DV", "42G1": "40DV", "45G0": "40DV", "45G1": "40DV",
    "L5G1": "45DV",
    "22R1": "20RF",
    "42R1": "40RF", "45R1": "40RF",
    "22P1": "20FR", "42P1": "40FR", "42P3": "40FR",
    "22U1": "20OT", "42U1": "40OT",
}

GL_ACCT = {"DRY": "4310", "REEFER": "4320"}

TRN_FIELDS = [
    "PROC_DATE", "VISIT_KEY", "UNIT_NBR", "BL_NBR", "LINE_OP", "BILL_PARTY",
    "EQUIP_GROUP", "TARIFF_REV", "DISCH_DATE", "FREE_DAYS", "FREE_START",
    "FREE_END", "GATE_OUT_DATE", "TIER", "FIRST_DATE", "LAST_DATE", "DAYS",
    "RATE", "AMOUNT", "GL_ACCT",
]
EXC_FIELDS = ["PROC_DATE", "VISIT_KEY", "UNIT_NBR", "BILL_PARTY", "REASON", "DETAIL"]
CTL_FIELDS = [
    "PROC_DATE", "UNITS_READ", "UNITS_EXCLUDED", "UNITS_NO_CHARGE",
    "UNITS_RATED", "UNITS_EXCEPTION", "LINES_WRITTEN", "AMOUNT_TOTAL",
]

log = logging.getLogger("DMR210")


# --------------------------------------------------------------------------
# Table loads
# --------------------------------------------------------------------------
def load_tariffs(cn):
    """Return a list of tariff revisions, each with free days and rate tiers."""
    revs = {}
    cur = cn.cursor()
    cur.execute(
        "SELECT TariffRev, EquipClass, FreeDays, EffFrom, EffTo "
        "FROM dbo.TariffFreeTime"
    )
    for rev, equip_class, free_days, eff_from, eff_to in cur.fetchall():
        t = revs.setdefault(
            rev,
            {"rev": rev, "eff_from": eff_from, "eff_to": eff_to,
             "free": {}, "rates": defaultdict(list)},
        )
        t["free"][equip_class] = free_days

    cur.execute(
        "SELECT TariffRev, EquipGroup, TierNo, DayFrom, DayTo, DailyRate "
        "FROM dbo.TariffRate ORDER BY TariffRev, EquipGroup, TierNo"
    )
    for rev, group, tier, day_from, day_to, rate in cur.fetchall():
        revs[rev]["rates"][group].append((tier, day_from, day_to, Decimal(rate)))
    return list(revs.values())


def load_holidays(cn):
    cur = cn.cursor()
    cur.execute("SELECT HolidayDate FROM dbo.TerminalCalendar")
    return {row[0] for row in cur.fetchall()}


def load_terminal_holds(cn):
    """Terminal holds only. Customs, USDA and freight holds do not stop the clock."""
    holds = defaultdict(list)
    cur = cn.cursor()
    cur.execute(
        "SELECT VisitKey, AppliedDate, ReleasedDate "
        "FROM dbo.UnitHold WHERE HoldCode = 'T'"
    )
    for visit, applied, released in cur.fetchall():
        holds[str(visit)].append((applied, released))
    return holds


# --------------------------------------------------------------------------
# Rating
# --------------------------------------------------------------------------
def parse_date(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def in_scope(rec):
    return rec["CATEGORY"] == "IMPRT" and rec["FREIGHT_KIND"] == "FCL"


def validate(rec):
    """Return (reason, detail) if the unit cannot be rated, else None."""
    try:
        disch = parse_date(rec["DISCH_DATE"])
        gate_out = parse_date(rec["GATE_OUT_DATE"])
    except ValueError:
        return "E01", "Discharge or gate-out date missing or invalid"
    if gate_out < disch:
        return "E01", "Gate-out date is before discharge date"
    if rec["ISO_TYPE"] not in EQUIP_GROUP:
        return "E02", "ISO type %s not in equipment table" % rec["ISO_TYPE"]
    return None


def tariff_in_effect(tariffs, on_date):
    for t in tariffs:
        if t["eff_from"] <= on_date and (t["eff_to"] is None or on_date <= t["eff_to"]):
            return t
    raise LookupError("No tariff revision in effect on %s" % on_date)


def is_working_day(d, holidays):
    return d.weekday() < 5 and d not in holidays


def free_time(disch, free_days, holidays):
    """First and last free day. Free time starts the first working day after discharge."""
    d = disch
    first = None
    used = 0
    while used < free_days:
        d += ONE_DAY
        if is_working_day(d, holidays):
            used += 1
            if first is None:
                first = d
    return first, d


def count_hold_days(unit_holds, disch, gate_out):
    """Calendar days on terminal hold after discharge, through gate-out."""
    held = set()
    for applied, released in unit_holds:
        d = max(applied, disch + ONE_DAY)
        end = min(released or gate_out, gate_out)
        while d <= end:
            held.add(d)
            d += ONE_DAY
    return len(held)


def assess(rec, proc_date, tariffs, holidays, holds):
    """Return the charge lines for one container. Empty list = no demurrage."""
    disch = parse_date(rec["DISCH_DATE"])
    gate_out = parse_date(rec["GATE_OUT_DATE"])
    group = EQUIP_GROUP[rec["ISO_TYPE"]]
    equip_class = "REEFER" if group.endswith("RF") else "DRY"

    tariff = tariff_in_effect(tariffs, proc_date)

    contract_days = rec["CONTRACT_FREE_DAYS"].strip()
    free_days = int(contract_days) if contract_days else tariff["free"][equip_class]
    free_start, free_end = free_time(disch, free_days, holidays)

    days = (gate_out - free_end).days
    days -= count_hold_days(holds.get(rec["VISIT_KEY"], []), disch, gate_out)
    if days <= 0:
        return []

    tiers = tariff["rates"].get(group)
    if not tiers:
        raise LookupError("No Item 340 rate for %s" % group)

    lines = []
    for tier, day_from, day_to, rate in tiers:
        if days < day_from:
            break
        last = days if day_to is None else min(days, day_to)
        tier_days = last - day_from + 1
        lines.append({
            "PROC_DATE": proc_date,
            "VISIT_KEY": rec["VISIT_KEY"],
            "UNIT_NBR": rec["UNIT_NBR"],
            "BL_NBR": rec["BL_NBR"],
            "LINE_OP": rec["LINE_OP"],
            "BILL_PARTY": rec["BILL_PARTY"],
            "EQUIP_GROUP": group,
            "TARIFF_REV": tariff["rev"],
            "DISCH_DATE": disch,
            "FREE_DAYS": free_days,
            "FREE_START": free_start,
            "FREE_END": free_end,
            "GATE_OUT_DATE": gate_out,
            "TIER": tier,
            "FIRST_DATE": free_end + timedelta(days=day_from),
            "LAST_DATE": free_end + timedelta(days=last),
            "DAYS": tier_days,
            "RATE": rate,
            "AMOUNT": rate * tier_days,
            "GL_ACCT": GL_ACCT[equip_class],
        })
    return lines


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def run(proc_date, data_dir, cn):
    stamp = proc_date.strftime("%Y%m%d")
    tos_path = os.path.join(data_dir, "TOSGATE_%s.csv" % stamp)
    if not os.path.exists(tos_path):
        log.error("input file not found: %s", tos_path)
        return 8

    tariffs = load_tariffs(cn)
    holidays = load_holidays(cn)
    holds = load_terminal_holds(cn)

    counts = defaultdict(int)
    total = Decimal("0")

    # Output files are opened for write, so a rerun replaces the earlier output.
    with open(tos_path, newline="") as f_in, \
         open(os.path.join(data_dir, "DMGTRN_%s.csv" % stamp), "w", newline="") as f_trn, \
         open(os.path.join(data_dir, "DMGEXC_%s.csv" % stamp), "w", newline="") as f_exc:

        trn = csv.DictWriter(f_trn, TRN_FIELDS)
        exc = csv.DictWriter(f_exc, EXC_FIELDS)
        trn.writeheader()
        exc.writeheader()

        for rec in csv.DictReader(f_in):
            counts["read"] += 1

            if not in_scope(rec):
                counts["excluded"] += 1
                continue

            problem = validate(rec)
            if problem:
                exc.writerow({
                    "PROC_DATE": proc_date, "VISIT_KEY": rec["VISIT_KEY"],
                    "UNIT_NBR": rec["UNIT_NBR"], "BILL_PARTY": rec["BILL_PARTY"],
                    "REASON": problem[0], "DETAIL": problem[1],
                })
                counts["exception"] += 1
                continue

            try:
                lines = assess(rec, proc_date, tariffs, holidays, holds)
            except Exception as err:
                # 4.2.2: one bad unit must not stop the night's billing
                log.warning("unit %s skipped: %s", rec["UNIT_NBR"], err)
                continue

            if not lines:
                counts["no_charge"] += 1
                continue

            for line in lines:
                trn.writerow(line)
                counts["lines"] += 1
                total += line["AMOUNT"]
            counts["rated"] += 1

    with open(os.path.join(data_dir, "DMGCTL_%s.csv" % stamp), "w", newline="") as f_ctl:
        ctl = csv.DictWriter(f_ctl, CTL_FIELDS)
        ctl.writeheader()
        ctl.writerow({
            "PROC_DATE": proc_date,
            "UNITS_READ": counts["read"],
            "UNITS_EXCLUDED": counts["excluded"],
            "UNITS_NO_CHARGE": counts["no_charge"],
            "UNITS_RATED": counts["rated"],
            "UNITS_EXCEPTION": counts["exception"],
            "LINES_WRITTEN": counts["lines"],
            "AMOUNT_TOTAL": total,
        })

    log.info(
        "%s read %d excluded %d no charge %d rated %d exceptions %d lines %d amount %s",
        proc_date, counts["read"], counts["excluded"], counts["no_charge"],
        counts["rated"], counts["exception"], counts["lines"], total,
    )
    return 0


def main():
    ap = argparse.ArgumentParser(description="DMR210 import demurrage assessment")
    ap.add_argument("--proc-date", help="yyyy-mm-dd, default yesterday")
    ap.add_argument("--data-dir", default=DATA_DIR)
    args = ap.parse_args()

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s"
    )
    proc_date = parse_date(args.proc_date) if args.proc_date else date.today() - ONE_DAY

    try:
        with pyodbc.connect(CONN_STR) as cn:
            return run(proc_date, args.data_dir, cn)
    except Exception:
        log.exception("DMR210 ended abnormally")
        return 12


if __name__ == "__main__":
    sys.exit(main())
```

## DMR220.sql

[Open the file](inputs/DMR220.sql) · SQL code, 5 KB

```
/* ============================================================================
   DMR220   POST DEMURRAGE TO ACCOUNTS RECEIVABLE                 Version 4.2.0
   Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

   Job     DMR2_NIGHTLY, step 030
   Input   DMGTRN, DMGCTL and DMGEXC files for the processing date (from DMR210)
           dbo.ARCustomer
   Output  dbo.ARInvoice, dbo.ARInvoiceLine, dbo.DmgException
   Spec    FS-DMG-042

   Restart: rerun from the top. The stage tables are cleared on entry.

   Modification log
   06/14/21  ZB  4.0.0  Replaces COBOL DMR220
   08/19/24  ZB  4.1.0  Exceptions held in a table for DMR230
   04/29/26  ZB  4.2.0  Tier, tariff revision and charge dates on invoice lines;
                        reefer revenue to 4320
   ============================================================================ */
USE BILLING;
GO
CREATE OR ALTER PROCEDURE dbo.usp_DMR220_PostDemurrage
    @ProcDate date,
    @DataDir  nvarchar(200) = N'\\ncfile01\batch\dmr'
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Stamp char(8) = CONVERT(char(8), @ProcDate, 112),
            @Sql   nvarchar(max),
            @StgLines int, @StgAmount decimal(13,2),
            @CtlLines int, @CtlAmount decimal(13,2),
            @Invoices int, @Lines int;

    /* ---- 1. Load the stage tables --------------------------------------- */
    TRUNCATE TABLE dbo.stg_DmgTrn;
    TRUNCATE TABLE dbo.stg_DmgExc;
    TRUNCATE TABLE dbo.stg_DmgCtl;

    SET @Sql = N'
        BULK INSERT dbo.stg_DmgTrn FROM ''' + @DataDir + N'\DMGTRN_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);
        BULK INSERT dbo.stg_DmgExc FROM ''' + @DataDir + N'\DMGEXC_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);
        BULK INSERT dbo.stg_DmgCtl FROM ''' + @DataDir + N'\DMGCTL_' + @Stamp + N'.csv''
            WITH (FORMAT = ''CSV'', FIRSTROW = 2, TABLOCK);';
    EXEC sys.sp_executesql @Sql;

    /* ---- 2. Balance the stage tables to the control record -------------- */
    SELECT @StgLines = COUNT(*), @StgAmount = COALESCE(SUM(Amount), 0)
    FROM   dbo.stg_DmgTrn;

    SELECT @CtlLines = LinesWritten, @CtlAmount = AmountTotal
    FROM   dbo.stg_DmgCtl
    WHERE  ProcDate = @ProcDate;

    IF @CtlLines IS NULL
        THROW 52001, 'DMR220: no control record for the processing date.', 1;

    IF @StgLines <> @CtlLines OR @StgAmount <> @CtlAmount
        THROW 52002, 'DMR220: stage tables do not balance to the control record.', 1;

    /* ---- 3. Post -------------------------------------------------------- */
    BEGIN TRY
        BEGIN TRANSACTION;

        DECLARE @New TABLE (InvoiceNo int PRIMARY KEY, VisitKey varchar(12));

        INSERT INTO dbo.ARInvoice
               (InvoiceNo, CustomerId, InvoiceDate, DueDate, SourceCode,
                VisitKey, UnitNbr, BLNbr, DischargeDate, FreeDays,
                FreeStart, FreeEnd, GateOutDate, InvoiceAmount)
        OUTPUT inserted.InvoiceNo, inserted.VisitKey INTO @New
        SELECT NEXT VALUE FOR dbo.seq_InvoiceNo,
               t.CustomerId, t.InvoiceDate, t.DueDate, 'DMG',
               t.VisitKey, t.UnitNbr, t.BLNbr, t.DischDate, t.FreeDays,
               t.FreeStart, t.FreeEnd, t.GateOutDate, t.Amount
        FROM  (SELECT c.CustomerId,
                      CAST(SYSDATETIME() AS date) AS InvoiceDate,
                      DATEADD(day, c.TermsDays, CAST(SYSDATETIME() AS date)) AS DueDate,
                      s.VisitKey, s.UnitNbr, s.BLNbr, s.DischDate, s.FreeDays,
                      s.FreeStart, s.FreeEnd, s.GateOutDate,
                      SUM(s.Amount) AS Amount
               FROM   dbo.stg_DmgTrn s
               JOIN   dbo.ARCustomer c
                      ON  c.CustomerCode = s.BillParty
                      AND c.ActiveFlag   = 'Y'
               GROUP  BY c.CustomerId, c.TermsDays, s.VisitKey, s.UnitNbr, s.BLNbr,
                         s.DischDate, s.FreeDays, s.FreeStart, s.FreeEnd,
                         s.GateOutDate) t;
        SET @Invoices = @@ROWCOUNT;

        INSERT INTO dbo.ARInvoiceLine
               (InvoiceNo, LineNbr, EquipGroup, TariffRev, TierNo,
                FirstDate, LastDate, Qty, UnitRate, LineAmount, GLAccount)
        SELECT n.InvoiceNo,
               ROW_NUMBER() OVER (PARTITION BY n.InvoiceNo ORDER BY s.Tier),
               s.EquipGroup, s.TariffRev, s.Tier,
               s.FirstDate, s.LastDate, s.Days, s.Rate, s.Amount, s.GLAcct
        FROM   dbo.stg_DmgTrn s
        JOIN   @New n ON n.VisitKey = s.VisitKey;
        SET @Lines = @@ROWCOUNT;

        /* Exceptions from DMR210, for the DMR230 report */
        DELETE FROM dbo.DmgException WHERE ProcDate = @ProcDate;

        INSERT INTO dbo.DmgException
               (ProcDate, VisitKey, UnitNbr, BillParty, ReasonCode, Detail)
        SELECT ProcDate, VisitKey, UnitNbr, BillParty, ReasonCode, Detail
        FROM   dbo.stg_DmgExc;

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;

    PRINT CONCAT('DMR220 ', @Stamp, ': ', @Invoices, ' invoices, ', @Lines, ' lines posted.');
END;
GO
```

## FS-DMG-042\_Demurrage\_Spec.docx

[Open the file](inputs/FS-DMG-042_Demurrage_Spec.docx) · Word document, 41 KB

Norris Cut Marine Terminals, Inc.  
Information Systems

Functional Specification FS-DMG-042

Import demurrage: Tariff No. 3, Item 340, Revision 13

| **Version**        | 1.1                                         | **Date**           | 04/24/2026                              |
|--------------------|---------------------------------------------|--------------------|-----------------------------------------|
| **Author**         | Kavita Owens, Systems Analyst               | **Business owner** | Doris Knight, Director, Revenue Billing |
| **Tariff contact** | Janice Clark, Manager, Tariff and Contracts | **Programs**       | DMR205, DMR210, DMR220                  |

#### 1. Purpose

Revision 13 of Item 340 takes effect on June 1, 2026. It shortens free time, adds a third rate tier and raises the daily rates. This specification sets out the rules the nightly demurrage job must apply from the first run after the change, for containers under either revision. It also brings terminal holds into the job. Billing has been crediting those days by hand.

#### 2. Scope

The nightly job DMR2_NIGHTLY assesses demurrage on full import containers gated out on the processing date. It posts one invoice per container to accounts receivable. Export demurrage, storage of empties and reefer electrical service are billed by other jobs and do not change.

#### 3. Business rules

| **Rule** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                      |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-01    | Only full import containers (category IMPRT, freight kind FCL) gated out on the processing date are assessed. Other units in the extract are counted as excluded.                                                                                                                                                                                                                    |
| BR-02    | The tariff revision in effect on the date of discharge governs free time, tiers and rates for that container until gate-out. A container discharged on or before May 31, 2026 stays on Revision 12 whenever it leaves.                                                                                                                                                               |
| BR-03    | Free time is counted in working days, Monday to Friday, leaving out terminal holidays. It starts on the first working day after the date of discharge.                                                                                                                                                                                                                               |
| BR-04    | Demurrage starts on the calendar day after the last free day. Every calendar day is charged, including Saturdays, Sundays and holidays, through and including the gate-out date.                                                                                                                                                                                                     |
| BR-05    | Charge days are numbered from 1 and rated by tier (section 4). Each tier used is a separate line.                                                                                                                                                                                                                                                                                    |
| BR-06    | A calendar day on which the container is on terminal hold (code T) for all or part of the day is left out of both counts. During free time, a held working day does not use a free day and free time runs on to the next working day that is not held. After free time, a held day is not a charge day. Holds with any other code (customs, USDA, freight) do not stop either count. |
| BR-07    | Where terminal holds overlap, each calendar day is left out once.                                                                                                                                                                                                                                                                                                                    |
| BR-08    | If the TOS unit record carries contract free days, that number replaces the tariff free days. The tariff tiers and rates still apply.                                                                                                                                                                                                                                                |
| BR-09    | A container that cannot be rated or invoiced goes to the exception report with a reason code (section 5) so that Billing can handle it the same day. No container leaves the job without a charge, a no-charge count, an exclusion count or an exception.                                                                                                                            |
| BR-10    | Units read must equal excluded plus no charge plus rated plus exceptions. The amount posted to accounts receivable plus the amount on E04 exceptions must equal the control record.                                                                                                                                                                                                  |
| BR-11    | A container visit is invoiced once. Running the job again for a processing date must not create a second invoice. Dry revenue posts to account 4310 and reefer revenue to 4320.                                                                                                                                                                                                      |
| BR-12    | The invoice carries the container and bill of lading numbers, discharge date, free days allowed, first and last free day and gate-out date. Each line carries the tariff revision, tier, first and last calendar date charged in the tier, number of days, daily rate and amount.                                                                                                    |

#### 4. Tariff

Item 340, free time in working days

| **Revision** | **In effect**            | **Dry** | **Reefer** |
|--------------|--------------------------|---------|------------|
| 12           | 07/01/2024 to 05/31/2026 | 5       | 3          |
| 13           | From 06/01/2026          | 4       | 2          |

Item 340, daily rates in dollars

[TABLE]

Item 340 publishes no rate for flat racks and open tops. Billing rates them by hand, about a dozen a month, from the exception report.

#### 5. Exceptions

| **Code** | **Condition**                                                               | **Written by** |
|----------|-----------------------------------------------------------------------------|----------------|
| E01      | Discharge or gate-out date missing or invalid, or gate-out before discharge | DMR210         |
| E02      | ISO type not in the equipment table                                         | DMR210         |
| E03      | Demurrage is due and Item 340 has no rate for the equipment                 | DMR210         |
| E04      | Bill party not found, or not active, in the AR customer master              | DMR220         |

#### 6. Files and tables

| **Name**                   | **Use**                 | **Key fields**                                                                                                                    |
|----------------------------|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| TOSGATE_yyyymmdd.csv       | In, DMR210              | UNIT_NBR, VISIT_KEY, BL_NBR, LINE_OP, CATEGORY, FREIGHT_KIND, ISO_TYPE, BILL_PARTY, DISCH_DATE, GATE_OUT_DATE, CONTRACT_FREE_DAYS |
| TariffFreeTime, TariffRate | In, DMR210              | Revision, equipment, tier, effective from and to                                                                                  |
| TerminalCalendar           | In, DMR210              | Holiday date                                                                                                                      |
| UnitHold                   | In, DMR210              | Visit key, hold code, date applied, date released (blank if open)                                                                 |
| DMGTRN, DMGEXC, DMGCTL     | Out, DMR210; in, DMR220 | One charge line per tier; one exception per unit; one control record                                                              |
| ARCustomer                 | In, DMR220              | Customer code (= bill party), active flag, terms days                                                                             |
| ARInvoice                  | Out, DMR220             | Primary key InvoiceNo, from a sequence. VisitKey has a non-unique index.                                                          |
| ARInvoiceLine              | Out, DMR220             | InvoiceNo, line number. New columns: tariff revision, tier, first date, last date                                                 |
| DmgException               | Out, DMR220             | Processing date, visit key, reason code. Read by DMR230 for the report                                                            |

#### 7. Worked example

A 40' reefer is discharged on Wednesday, June 10, 2026 and gates out on Monday, June 22. Revision 13 applies. The two free days are June 11 and June 12. Charge days run from Saturday, June 13 through June 22, ten days.

| **Tier** | **First date** | **Last date** | **Days** | **Rate** | **Amount** |
|----------|----------------|---------------|----------|----------|------------|
| 1        | 06/13/2026     | 06/16/2026    | 4        | 300.00   | 1,200.00   |
| 2        | 06/17/2026     | 06/20/2026    | 4        | 485.00   | 1,940.00   |
| 3        | 06/21/2026     | 06/22/2026    | 2        | 700.00   | 1,400.00   |
| Total    |                |               | 10       |          | 4,540.00   |

#### 8. Terminal holidays, 2026

| **Date**       | **Holiday**                 |
|----------------|-----------------------------|
| Thu 01/01/2026 | New Year's Day              |
| Mon 01/19/2026 | Martin Luther King Jr. Day  |
| Mon 02/16/2026 | Presidents' Day             |
| Mon 05/25/2026 | Memorial Day                |
| Fri 06/19/2026 | Juneteenth                  |
| Fri 07/03/2026 | Independence Day (observed) |
| Mon 09/07/2026 | Labor Day                   |
| Wed 11/11/2026 | Veterans Day                |
| Thu 11/26/2026 | Thanksgiving Day            |
| Fri 12/25/2026 | Christmas Day               |

#### 9. Approval

| **Name**     | **Role**                      | **Approved** |
|--------------|-------------------------------|--------------|
| Doris Knight | Director, Revenue Billing     | 04/24/2026   |
| Janice Clark | Manager, Tariff and Contracts | 04/24/2026   |

## SC-DMG-07\_System\_Chart.pdf

[Open the file](inputs/SC-DMG-07_System_Chart.pdf) · PDF, 10 KB

```
--- page 1 of 2 ---
Norris Cut Marine Terminals, Inc.
System chart: demurrage nightly job DMR2_NIGHTLY
Chart SC-DMG-07   Rev D
Release DMG 4.2
Drawn K. Owens
05/01/2026
Sheet 1 of 2
Spec FS-DMG-042
Red numbers identify symbols.
Rev C  08/19/2024  K.O.  Exceptions held in table for DMR230
Rev D  05/01/2026  K.O.  Item 340 Revision 13: terminal holds read by DMR210; dates and tier on invoice lines
Start 00:30 daily
SQL Agent
1
Step 010  TOSX01
Pull gate-outs for
processing date
2
Terminal operating
system (TOS)
3
TOSGATE
yyyymmdd.csv
4
Step 020  DMR210
Assess demurrage
(see sheet 2)
5
BILLING
TariffFreeTime
TariffRate
6
BILLING
UnitHold
7
DMGTRN
charge lines
8
DMGCTL
control record
9
DMGEXC
exceptions
10
1
1
Step 030  DMR220
Load stage tables
11
Stage tables
balance to
control?
12
DMR220
Post invoices
13
Yes
BILLING
ARCustomer
14
BILLING
ARInvoice
ARInvoiceLine
15
BILLING
DmgException
E01 to E04
16
Step 040  DMR230
Exception report
(no change)
17
Demurrage
exception report
18
Billing desk works
exceptions same day
19
Step 050  AR410
Print and send
invoices (no change)
20
Demurrage
invoices
21
End
22

--- page 2 of 2 ---
Norris Cut Marine Terminals, Inc.
Program chart: DMR210, rating of one container
Chart SC-DMG-07   Rev D
Release DMG 4.2
Drawn K. Owens
05/01/2026
Sheet 2 of 2
Spec FS-DMG-042
Red numbers identify symbols. A = read next unit.  B = next calendar day.
Reason codes are listed in FS-DMG-042, section 5.
Start DMR210
Load tables, open files
31
Read next unit
from TOSGATE
32
A
End of
file?
33
Write control
record DMGCTL
34
Stop
35
Yes
Full import
container?
36
No
Count excluded
37
No
A
Dates valid
and ISO type
in table?
38
Yes
Write DMGEXC E01
or E02, count exception
39
No
A
Get tariff revision
in effect on the
discharge date
40
Yes
Set free days:
contract days if present,
otherwise tariff days
41
C
C
Go to next
calendar day after
discharge date
42
B
Past gate-out
date?
43
Yes
D
On terminal
hold this day?
44
No
B
Yes
Free days
left?
45
No
Count one
charge day
48
No
B
Working
day?
46
Yes
B
No
Use one
free day
47
Yes
B
D
Any charge
days?
50
Count no charge
51
No
A
Item 340 rate
for equipment?
52
Yes
Write DMGEXC E03,
count exception
53
No
A
Write one DMGTRN line
for each tier used
54
Yes
Count rated, add
lines and amount
55
A
```

## SD-07F\_REL-26-031.docx

[Open the file](inputs/SD-07F_REL-26-031.docx) · Word document, 40 KB

#### Part A. Submission (programmer)

| **Release**          | REL-26-031, DMG 4.2                    | **Submitted**      | 05/18/2026, Zachary Burns                             |
|----------------------|----------------------------------------|--------------------|-------------------------------------------------------|
| **Subject**          | Import demurrage, Item 340 Revision 13 | **Specification**  | FS-DMG-042 v1.1, approved 04/24/2026                  |
| **Window requested** | Saturday 05/30/2026, 22:00 to 24:00    | **First live run** | Sunday 05/31/2026, 00:30, for gate-outs of 05/30/2026 |

##### A1. Items submitted

| **Item**  | **Description**                                 | **Version**       | **Author** | **File**                   |
|-----------|-------------------------------------------------|-------------------|------------|----------------------------|
| SC-DMG-07 | System chart and DMR210 program chart, 2 sheets | Rev D, 05/01/2026 | K. Owens   | SC-DMG-07_System_Chart.pdf |
| DMR205    | Table changes and Revision 13 rate load         | 4.2.0             | Z. Burns   | DMR205.sql                 |
| DMR210    | Demurrage assessment                            | 4.2.2             | Z. Burns   | DMR210.py                  |
| DMR220    | Posting to accounts receivable                  | 4.2.0             | Z. Burns   | DMR220.sql                 |

##### A2. Testing and acceptance

| **Step**             | **By**                                  | **Date**            | **Remarks**                                       |
|----------------------|-----------------------------------------|---------------------|---------------------------------------------------|
| System test          | George Gonzales, QA Analyst             | 05/11 to 05/13/2026 | 20 cases, 20 passed. See DMG42_Test_Results.xlsx. |
| Parallel run         | George Gonzales, QA Analyst             | 05/12/2026          | 58 units, no differences against 4.1.0.           |
| DBA review of DMR205 | Randy Bailey, Database Administrator    | 05/14/2026          | Transaction and already-loaded check added.       |
| Business acceptance  | Doris Knight, Director, Revenue Billing | 05/13/2026          | Accepted on the results above.                    |

##### A3. Implementation plan, 05/30/2026

| **Step** | **Time** | **Action**                                                                                         | **Owner**                      |
|----------|----------|----------------------------------------------------------------------------------------------------|--------------------------------|
| 1        | 22:00    | Confirm the 05/30 00:30 run of DMR2_NIGHTLY ended normally. Disable the job.                       | Dennis Pruitt, Operations      |
| 2        | 22:10    | Run DMR205 on BILLING. Check the row counts: Revision 12, 10 rows; Revision 13, 15 rows.           | Randy Bailey, DBA              |
| 3        | 22:25    | Copy DMR210 4.2.2 to the production library.                                                       | Dennis Pruitt, Operations      |
| 4        | 22:35    | Create the 4.2.0 procedure usp_DMR220_PostDemurrage on BILLING.                                    | Randy Bailey, DBA              |
| 5        | 22:45    | Run DMR210 for 05/29 into a test folder. Compare with the production files for 05/29. Do not post. | Kavita Owens and Dennis Pruitt |
| 6        | 23:15    | Enable the job. Record completion in the Operations log.                                           | Dennis Pruitt, Operations      |

##### A4. Backout plan

Decision by 23:30, Zachary Burns and Dennis Pruitt. Restore DMR210 4.1.0 and the 4.1.0 procedure usp_DMR220_PostDemurrage from the program library. Enable the job. About 15 minutes.

##### A5. Operations instructions

Runs daily at 00:30 for the previous day. Normal run time is 12 minutes. If any step fails, page the Revenue Systems on-call programmer. After the cause is corrected, restart the job at step 010 for the same processing date.

#### Part B. Review (Manager, Application Systems)

##### B1. Checklist

Result: Met, Not met or N/A. Give finding numbers from B2 where not met.

| **SD-07** | **Criterion**                                                              | **Result** | **Findings** | **Remarks** |
|-----------|----------------------------------------------------------------------------|------------|--------------|-------------|
| 4.1       | Charts show every input, process, output and decision; all exits labeled   |            |              |             |
| 4.2       | Charts, specification and programs agree                                   |            |              |             |
| 4.3       | Programs carry out every approved requirement                              |            |              |             |
| 4.4       | Every input record accounted for; control totals between steps             |            |              |             |
| 4.5       | Job can be rerun; restart instructions correct                             |            |              |             |
| 4.6       | No credentials in source                                                   |            |              |             |
| 4.7       | Rates and dates in tables and agree with the specification                 |            |              |             |
| 4.8       | Program header current                                                     |            |              |             |
| 4.9       | System tests cover every requirement, with boundary, error and rerun cases |            |              |             |
| 4.10      | Test and acceptance done on the versions submitted                         |            |              |             |
| 4.11      | Implementation steps complete, owned, timed and checked                    |            |              |             |
| 4.12      | Backout reverses every step                                                |            |              |             |

##### B2. Findings

Add rows as needed.

| **No.** | **Item** | **Location** | **Class** | **Finding and effect in production** | **Correction required** |
|---------|----------|--------------|-----------|--------------------------------------|-------------------------|
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |
|         |          |              |           |                                      |                         |

##### B3. Retest required

| **Case** | **Rule** | **Condition to test** | **Expected result** |
|----------|----------|-----------------------|---------------------|
|          |          |                       |                     |
|          |          |                       |                     |
|          |          |                       |                     |
|          |          |                       |                     |
|          |          |                       |                     |
|          |          |                       |                     |

##### B4. Disposition

| **Item**           | **Version** | **Disposition** | **Remarks** |
|--------------------|-------------|-----------------|-------------|
| SC-DMG-07          | Rev D       |                 |             |
| DMR205             | 4.2.0       |                 |             |
| DMR210             | 4.2.2       |                 |             |
| DMR220             | 4.2.0       |                 |             |
| Release REL-26-031 | DMG 4.2     |                 |             |

##### B5. Effect on the window requested

| **Window**  |     | **Resubmit by** |     |
|-------------|-----|-----------------|-----|
| **Remarks** |     |                 |     |

##### B6. Signature

| **Reviewed by** |     | **Title** | Manager, Application Systems |
|-----------------|-----|-----------|------------------------------|
| **Signature**   |     | **Date**  |                              |

## SD-07\_Review\_and\_Approval\_Standard.pdf

[Open the file](inputs/SD-07_Review_and_Approval_Standard.pdf) · PDF, 65 KB

```
--- page 1 of 2 ---
Norris Cut Marine Terminals, Inc.
Information Systems
Standard SD-07: Review and Approval Before 
Implementation
Revision
5
Effective
01/13/2025
Owner
Vice President and CIO
Form
SD-07F
1. Purpose
No new or changed system chart, program, database script or job schedule goes into production until the 
Manager, Application Systems has reviewed it and approved it on form SD-07F.
2. Submission
The programmer submits the approved specification, system charts, source code, test results and Part A of 
form SD-07F. Everything submitted for one change is one release. Submission is complete when all of 
these are with the manager.
3. Responsibilities
Role
Responsibility
Systems Analyst
Specification and system charts
Programmer
Source code, unit tests, implementation and backout plan, Part A
QA Analyst
System test. The author of a program does not run its system test.
Business owner
Acceptance of the version submitted
Manager, Application Systems
Review, findings and disposition, Part B
Computer Operations and DBA
Promotion to production. Programmers have no write access to production 
libraries.
4. Review criteria
Item
Criterion
4.1
System charts show every input, process, output and decision. Every exit from a decision is labeled and 
leads somewhere.
4.2
Charts, specification and programs agree on names, files, tables and logic.
4.3
Programs carry out every approved requirement.
4.4
Every input record is accounted for. A record that cannot be processed is reported, and control totals 
prove that none was lost between steps.
4.5
A job can be rerun after a failure without losing or repeating transactions. Restart instructions are 
correct.
4.6
No passwords, keys or other credentials in source code or scripts. Programs read them from the 
credential vault at run time.
4.7
Rates, effective dates and similar values are held in tables and agree with the approved specification.
4.8
The program header shows the current version and what changed.
4.9
System tests cover every requirement, with boundary, error and rerun cases.
4.10
System test and business owner acceptance were done on the versions submitted.
4.11
Implementation steps are in order, with an owner and a time for each, and end with a check.
4.12
The backout plan reverses every implementation step, including database changes.
SD-07 Rev 5   Effective 01/13/2025   Norris Cut Marine Terminals, Inc.     Page 1

--- page 2 of 2 ---
5. Findings
Each finding names the item and the place in it (line number, chart symbol, test case or form section), says 
what is wrong and what it would do in production, and states the correction required. Findings are classed 
as follows.
Class
Meaning
1
Would produce a wrong result, lose or repeat a transaction, expose a credential, or leave production 
unrecoverable. Also, missing evidence that a requirement works.
2
Departs from a standard or a document is incomplete, with no effect on results or recovery.
6. Disposition
Disposition
When used
Approved
No open findings.
Approved with conditions
Class 2 findings only. The manager checks the corrections before promotion. No 
retest.
Returned
Any Class 1 finding. The item is corrected, retested and submitted again.
Each item gets its own disposition. A release moves as a unit and takes the lowest disposition given to any 
of its items.
7. Windows and resubmission
The regular implementation window is Saturday, 22:00 to 24:00. A resubmitted release must be complete 
by 12:00 on the Wednesday before the window it is to use. Only the Vice President and CIO may grant a 
window outside this rule.
8. Records
The completed SD-07F is filed with the release for seven years.
SD-07 Rev 5   Effective 01/13/2025   Norris Cut Marine Terminals, Inc.     Page 2
```
