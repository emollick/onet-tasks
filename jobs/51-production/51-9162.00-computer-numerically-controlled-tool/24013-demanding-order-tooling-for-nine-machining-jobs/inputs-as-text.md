# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-14\_ordering\_tooling\_rev6.docx

[Open the file](inputs/TP-14_ordering_tooling_rev6.docx) · Word document, 37 KB

#### TP-14 Ordering tooling for released jobs

Harney & Voss Processing Equipment, Manufacturing Engineering. Rev 6, effective 03/02/2026. Owner: O. McCoy

##### 1. Who does what

The NC programmer on the dispatch works out what the jobs need and writes the tooling order. The buyer places it as written. The crib receives, kits and presets.

The programmer may accept or refuse any supplier substitution, and owns whatever the substitution changes: tool list, program, other tools.

##### 2. How much

2.1 Work from cut quantity on the dispatch, not order quantity.

2.2 Planned life is 80 percent of the average logged life for that tool in that material. Where no logged life applies, the programmer sets a planned life and writes down the basis.

2.3 Tools and edges are changed between pieces, never part way through one. If planned life does not cover one piece, the job needs a sister tool and the count goes up with it.

2.4 Add one spare per job for each round tool: end mills, chamfer mills, drills, reamers, taps, form tools. No spares on inserts, the box takes care of it.

2.5 Part-used inserts and tools are not carried forward from one job to the next when working out a quantity.

2.6 Reground carbide from the crib may be used where it will do the job. Plan it at 75 percent of the life of a new one.

##### 3. What we already have

3.1 Available is on hand less allocated. Ignore crib minimums, the crib replenishes those on its own orders.

3.2 An open PO counts from its current promise date, not before.

3.3 Holders and cutter bodies: check that what is in service covers every job that will be on a machine at the same time. A holder stays with its job until the job is down. Spare holders are not bought.

##### 4. When

4.1 Tooling is in the crib two working days before it is needed at the machine, for kitting and presetting. If a job starts on a Thursday, that is Tuesday.

4.2 Count supplier lead time in working days on the plant calendar. The day the PO goes out is day zero.

4.3 Purchasing releases perishable tooling POs twice for a dispatch period: on the date the buyer gives, and on the first working day of the next month.

##### 5. Buying

5.1 Buy from quotes in hand. Any of the three approved distributors may be used for any line, and a line may be split between suppliers or releases.

5.2 Standard inserts come by the box. Round the period total for each insert, not each job.

5.3 Do not order ahead for jobs that are not on the dispatch.

5.4 Every order line carries crib ID, supplier and supplier number, quantity, price, release, due date in crib, and the job or jobs it is for.

Rev 6: added 2.5 and 2.6, reworded 4.1. Rev 5: holders (3.3).

## crib\_stock\_2026-11-16.csv

[Open the file](inputs/crib_stock_2026-11-16.csv) · CSV table, 3 KB

| crib\_id | description | cond | bin | on\_hand\_ea | allocated\_ea | min\_ea | last\_count | note |
|---|---|---|---|---|---|---|---|---|
| DR-3026 | Drill #7 (.2010) 5xD carbide, coolant-thru | NEW | D-02 | 4 | 0 | 3 | 2026-11-16 |   |
| DR-3031 | Drill 5/16 (.3125) 5xD carbide, coolant-thru | NEW | D-04 | 5 | 0 | 4 | 2026-11-16 |   |
| DR-3042 | Drill 27/64 (.4219) 5xD carbide, coolant-thru | NEW | D-06 | 4 | 0 | 3 | 2026-11-13 |   |
| DR-3048 | Drill 29/64 (.4531) jobber HSS | NEW | D-06 | 5 | 0 | 2 | 2026-11-10 | old stock |
| DR-3053 | Drill 17/32 (.5312) 5xD carbide, coolant-thru | NEW | D-07 | 2 | 0 | 2 | 2026-11-16 |   |
| DR-3090 | Spot drill .500 90 deg carbide | NEW | D-10 | 19 | 0 | 8 | 2026-11-13 |   |
| EM-2025 | End mill .250 ball 4FL carbide, AlTiN | NEW | C-02 | 8 | 0 | 6 | 2026-11-10 |   |
| EM-2037 | End mill .375 5FL .020 CR carbide, AlTiN | NEW | C-04 | 5 | 0 | 8 | 2026-11-12 |   |
| EM-2040 | End mill .375 3FL carbide, ZrN, aluminum | NEW | C-05 | 6 | 0 | 4 | 2026-11-10 |   |
| EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | NEW | C-06 | 4 | 0 | 10 | 2026-11-12 |   |
| EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | REGRIND | C-06R | 14 | 0 | 0 | 2026-11-10 | reground once, OD .484-.487, recoated |
| EM-2052 | End mill .500 4FL square carbide, AlTiN | NEW | C-07 | 7 | 3 | 6 | 2026-11-16 | alloc: WO 48190 |
| EM-2075 | End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain h6 | NEW | C-08 | 9 | 2 | 10 | 2026-11-12 | alloc: WO 48198 |
| EM-2150 | End mill .500 3FL 1.25 LOC carbide, ZrN, aluminum | NEW | C-12 | 3 | 0 | 4 | 2026-11-09 |   |
| EM-2175 | End mill .750 3FL 1.75 LOC carbide, ZrN, aluminum, Weldon flat | NEW | C-13 | 2 | 0 | 4 | 2026-11-09 |   |
| EM-2500 | Chamfer mill .500 90 deg 4FL carbide | NEW | C-15 | 22 | 0 | 10 | 2026-11-13 |   |
| IN-1021 | Insert CNMG 432-MR, M25 stainless rougher | NEW | A-04 | 11 | 2 | 20 | 2026-11-09 |   |
| IN-1023 | Insert CNMG 431-MF, M15 | NEW | A-04 | 9 | 0 | 10 | 2026-11-09 |   |
| IN-1025 | Insert CNMG 432-MA, P25 steel | NEW | A-04 | 26 | 10 | 20 | 2026-11-16 | alloc: WO 48187 |
| IN-1034 | Insert DNMG 431-MF, M15 stainless finisher | NEW | A-05 | 6 | 0 | 10 | 2026-11-10 |   |
| IN-1041 | Insert WNMG 432-MM, M25 | NEW | A-06 | 8 | 4 | 10 | 2026-11-12 |   |
| IN-1045 | Insert VNMG 331-MF, M15 | NEW | A-07 | 14 | 0 | 10 | 2026-11-13 |   |
| IN-1055 | Insert CCGT 32.52-AL, uncoated, polished | NEW | A-11 | 10 | 0 | 10 | 2026-11-13 |   |
| IN-1056 | Insert CCGT 32.51-AL, uncoated, polished | NEW | A-11 | 2 | 0 | 10 | 2026-11-10 | opened box |
| IN-1062 | Insert 16ER 16UN threading, M20 | NEW | A-14 | 10 | 0 | 5 | 2026-11-10 |   |
| IN-1070 | Insert groove .125 wide, double-ended, M25 | NEW | A-15 | 7 | 0 | 10 | 2026-11-10 |   |
| IN-1082 | Insert CCMT 32.51-MF, M15 | NEW | A-09 | 5 | 0 | 10 | 2026-11-10 |   |
| IN-1110 | Insert SEHT 1204AFN-M, M30, 45 deg face mill | NEW | B-02 | 22 | 6 | 20 | 2026-11-09 | alloc: WO 48198 |
| IN-1115 | Insert SEHT 1204AFN-P, P30 | NEW | B-02 | 17 | 0 | 20 | 2026-11-10 |   |
| IN-1120 | Insert APKT 1604PDER-M, M30, 90 deg shoulder | NEW | B-03 | 28 | 0 | 40 | 2026-11-09 |   |
| IN-1122 | Insert APKT 1604PDER-P, P30, 90 deg shoulder | NEW | B-03 | 12 | 0 | 20 | 2026-11-16 |   |
| IN-1130 | Insert APGT 1604PDFR-AL, uncoated, polished | NEW | B-05 | 4 | 0 | 10 | 2026-11-16 |   |
| IN-1140 | Insert SOMT 09-C, center pocket, 1.250 index. drill | NEW | B-08 | 8 | 0 | 4 | 2026-11-09 |   |
| IN-1141 | Insert SOMT 09-P, outer pocket, 1.250 index. drill | NEW | B-08 | 2 | 0 | 4 | 2026-11-16 |   |
| RM-5050 | Reamer .5000 +.0002/-0 carbide, str. flute | NEW | D-14 | 3 | 0 | 2 | 2026-11-09 |   |
| TP-4011 | Tap 5/8-11 UNC H3 spiral flute, HSS-E PM, TiCN | NEW | E-03 | 1 | 0 | 2 | 2026-11-13 |   |
| TP-4013 | Tap 1/2-13 UNC H3 spiral flute, HSS-E PM, TiCN | NEW | E-02 | 6 | 0 | 6 | 2026-11-10 |   |
| TP-4014 | Tap 1/2-20 UNF H3 spiral flute | NEW | E-02 | 3 | 0 | 2 | 2026-11-09 |   |
| TP-4016 | Tap 3/8-16 UNC H3 spiral flute, HSS-E PM, TiCN | NEW | E-02 | 9 | 0 | 8 | 2026-11-09 |   |
| TP-4018 | Tap 3/8-24 UNF H3 spiral flute | NEW | E-02 | 4 | 0 | 2 | 2026-11-16 |   |
| TP-4020 | Tap 1/4-20 UNC H3 spiral flute, HSS-E PM, TiCN | NEW | E-01 | 5 | 0 | 6 | 2026-11-10 |   |

## hart\_tooling\_money\_nov\_dec.eml

[Open the file](inputs/hart_tooling_money_nov_dec.eml) · email, 1 KB

```
From: Angela Hart <ahart@harneyvoss.com>
To: Olga McCoy <omccoy@harneyvoss.com>
Cc: Josiah Espinoza <jespinoza@harneyvoss.com>, <>
Date: Mon, 16 Nov 2026 16:05:41 -0600
Subject: 6120-40 perishable tooling, Nov balance and Dec allotment

Olga,

Account 6120-40 (cutting tools, holders, cutter bodies, specials):

  November, left to commit after POs through 71851     $11,900.00
  December allotment, opens Tuesday 12/1               $13,900.00

Both numbers already have Ryan's weekly min/max buys taken out, so the whole of each is
yours for jobs. Freight hits 6155, not this account.

A PO counts in full in the month it is issued, whatever the delivery dates on it. What you
don't use in November is gone, and I can't run the account over in either month. The
January figure isn't set and won't be until the week of 1/4.

Angela Hart
Finance, Operations
```

## holder\_body\_register.xlsx

[Open the file](inputs/holder_body_register.xlsx) · Excel workbook, 7 KB

**Sheet: Holders and bodies**

| ID | Description | Spindle / machine | In service | Out of service | Note |
|---|---|---|---|---|---|
| HD-7010 | Shell mill arbor, 1.000 pilot, 2.0 proj | CAT40 | 1 | 0 | CB-6030 only |
| HD-7011 | Shell mill arbor, .750 pilot, 1.75 proj | CAT40 | 2 | 0 |   |
| HD-7012 | Shell mill arbor, .500 pilot, 4.0 proj | CAT40 | 3 | 0 | CB-6015 |
| HD-7020 | End mill holder, side-lock 1.000 | CAT40 | 2 | 0 |   |
| HD-7032 | ER32 collet chuck, 4.0 proj | CAT40 | 26 | 2 | 2 out, taper fretted |
| HD-7040 | Tap holder, rigid, ER32 w/ square drive | CAT40 | 5 | 0 |   |
| HD-7050 | End mill holder, side-lock .500 | CAT40 | 3 | 0 |   |
| HD-7052 | End mill holder, side-lock .750 | CAT40 | 2 | 0 |   |
| HD-7055 | End mill holder, side-lock 1.250 | CAT40 | 2 | 0 | index. drills |
| HD-7075 | Hydraulic chuck .750 | CAT40 | 4 | 1 | 1 scrapped 10/28, runout .0011. Not being replaced |
| CB-6015 | 90 deg shoulder mill body 1.500 dia, 4 pocket, APKT 1604 |   | 3 | 0 |   |
| CB-6020 | 90 deg shoulder mill body 2.000 dia, 3 pocket, APGT 1604 |   | 1 | 0 | VMC-3 |
| CB-6030 | 45 deg face mill body 3.000 dia, 6 pocket, SEHT 1204, 1.000 pilot |   | 1 | 1 | 1 crashed 9/14, pockets gone, scrap |
| CB-6125 | Indexable drill body 1.250 x 3xD, SOMT 09 |   | 2 | 0 |   |
| TH-04 | OD turning holder, C-style, 95 deg, right hand | LTH-2 / LTH-4 | 4 | 0 |   |
| TH-05 | OD turning holder, W-style, sub spindle | LTH-4 | 2 | 0 |   |
| TH-06 | OD turning holder, D-style, 93 deg | LTH-2 / LTH-4 | 4 | 0 | also holds CCGT adapter |
| TH-08 | Boring bar .625, CCMT 32.5 | LTH-4 | 2 | 0 |   |
| TH-09 | Groove holder .125 | LTH-2 / LTH-4 | 3 | 0 |   |
| TH-11 | Threading holder 16ER | LTH-2 | 1 | 0 |   |
| TH-14 | Drill sleeve, ER32 | LTH-2 | 3 | 0 |   |
| TH-16 | Tap holder, floating | LTH-2 | 2 | 0 |   |
| TH-22 | Live holder, radial ER25 | LTH-4 | 2 | 0 |   |
| TH-23 | Live tap holder, axial | LTH-4 | 1 | 0 |   |
| HD-7090 | Retention knob, 45 deg, thru-coolant | CAT40 | 31 | 0 |   |

**Sheet: Spindles**

| Machine | Type | Spindle | Magazine | Coolant |
|---|---|---|---|---|
| HMC-1 | Horizontal, 2 pallet, 500 mm | CAT40 | 80 | 1000 psi thru |
| HMC-2 | Horizontal, 2 pallet, 500 mm | CAT40 | 80 | 1000 psi thru |
| VMC-3 | Vertical, 50 x 20 | CAT40 | 40 | 300 psi thru |
| LTH-2 | Turning center, 10 in chuck | 12 sta turret | 12 | Flood |
| LTH-4 | Turn-mill, sub spindle, live | 24 sta turret | 24 | Flood, 1000 psi opt |

## machining\_dispatch\_wk49-02.xlsx

[Open the file](inputs/machining_dispatch_wk49-02.xlsx) · Excel workbook, 8 KB

**Sheet: Dispatch**

| Harney &amp; Voss Processing Equipment - Machining dispatch, weeks 49-02, issued 11/16/26 R. Lockhart |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Machine | Job | Part no. | Rev | Part | Material | Order qty | Extra pcs (setup + scrap) | Setup h | Cycle min/pc | Start | Finish | Machining complete by |
| HMC-1 | 48233 | HV-41006-01 | A | Valve body, high-pressure CIP | Duplex 2205 (S32205) bar, 260-290 HB | 36 | 2 | 10 | 118 | 2026-12-03 | 2026-12-11 | 2027-01-06 |
| HMC-1 | 48211 | HV-21180-01 | G | Auger hub, grinder 13 in | 17-4 PH, H1025, 35-38 HRC | 60 | 3 | 8 | 148 | 2026-12-14 | 2026-12-31 | 2027-01-07 |
| HMC-2 | 48214 | HV-30417-02 | D | Manifold block, stuffer | 316L plate, annealed, 150-170 HB | 120 | 4 | 8 | 49 | 2026-12-02 | 2026-12-11 | 2026-12-18 |
| HMC-2 | 48226 | HV-27733-04 | B | Pump cover | CF8M casting, 160-190 HB | 64 | 3 | 8 | 104 | 2026-12-14 | 2026-12-28 | 2027-01-08 |
| LTH-2 | 48219 | HV-21194-01 | F | Drive shaft, grinder | 17-4 PH, H900, 40-44 HRC | 90 | 3 | 6 | 58 | 2026-12-07 | 2026-12-15 | 2026-12-18 |
| LTH-2 | 48240 | HV-21207-01 | B | Bushing, auger tail | C95400 aluminum bronze | 150 | 3 | 5 | 14 | 2027-01-04 | 2027-01-06 | 2027-01-12 |
| LTH-4 | 48230 | HV-27740-02 | C | Bearing cap | 316L bar, annealed, 150-170 HB | 200 | 4 | 6 | 38 | 2026-12-09 | 2026-12-22 | 2026-12-30 |
| VMC-3 | 48222 | HV-18852-03 | E | Blade carrier plate | 6061-T651 plate | 80 | 2 | 6 | 46 | 2026-12-07 | 2026-12-11 | 2026-12-16 |
| VMC-3 | 48237 | HV-18901-01 | C | Cam plate, lift | 4140 HT, 28-32 HRC | 50 | 2 | 8 | 132 | 2026-12-14 | 2026-12-28 | 2027-01-05 |
| Cut quantity is order qty plus extra pcs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours on machine = setup + cut quantity x cycle. All machines run two shifts, 14 spindle hours per working day. Each job owns its machine until it is down. |   |   |   |   |   |   |   |   |   |   |   |   |
| "Machining complete by" is what plating, passivation and assembly are waiting on. Those dates are fixed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Order of jobs on a machine is mine but it can move if both jobs still make their complete-by dates. Jobs do not move between machines: fixtures and proven programs are machine specific. |   |   |   |   |   |   |   |   |   |   |   |   |
| HMC-1 is down for spindle PM through Wed 12/2, first available Thu 12/3. |   |   |   |   |   |   |   |   |   |   |   |   |
| 48233 is the first run of this valve in 2205. CIP retrofit for Grand Island, complete-by is in the contract. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tool builder in for HMC-1 pallet changer 12/21, no cutting that day if it can be helped. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Calendar**

| Date | Day | Plant | Note |
|---|---|---|---|
| 2026-11-16 | Mon | work |   |
| 2026-11-17 | Tue | work |   |
| 2026-11-18 | Wed | work |   |
| 2026-11-19 | Thu | work |   |
| 2026-11-20 | Fri | work |   |
| 2026-11-23 | Mon | work |   |
| 2026-11-24 | Tue | work |   |
| 2026-11-25 | Wed | work |   |
| 2026-11-26 | Thu | closed | Thanksgiving |
| 2026-11-27 | Fri | closed | Day after Thanksgiving |
| 2026-11-30 | Mon | work |   |
| 2026-12-01 | Tue | work |   |
| 2026-12-02 | Wed | work |   |
| 2026-12-03 | Thu | work |   |
| 2026-12-04 | Fri | work |   |
| 2026-12-07 | Mon | work |   |
| 2026-12-08 | Tue | work |   |
| 2026-12-09 | Wed | work |   |
| 2026-12-10 | Thu | work |   |
| 2026-12-11 | Fri | work |   |
| 2026-12-14 | Mon | work |   |
| 2026-12-15 | Tue | work |   |
| 2026-12-16 | Wed | work |   |
| 2026-12-17 | Thu | work |   |
| 2026-12-18 | Fri | work |   |
| 2026-12-21 | Mon | work |   |
| 2026-12-22 | Tue | work |   |
| 2026-12-23 | Wed | work |   |
| 2026-12-24 | Thu | closed | Christmas Eve |
| 2026-12-25 | Fri | closed | Christmas |
| 2026-12-28 | Mon | work |   |
| 2026-12-29 | Tue | work |   |
| 2026-12-30 | Wed | work |   |
| 2026-12-31 | Thu | work |   |
| 2027-01-01 | Fri | closed | New Year's Day |
| 2027-01-04 | Mon | work |   |
| 2027-01-05 | Tue | work |   |
| 2027-01-06 | Wed | work |   |
| 2027-01-07 | Thu | work |   |
| 2027-01-08 | Fri | work |   |
| 2027-01-11 | Mon | work |   |
| 2027-01-12 | Tue | work |   |
| 2027-01-13 | Wed | work |   |
| 2027-01-14 | Thu | work |   |
| 2027-01-15 | Fri | work |   |

## open\_tooling\_POs.csv

[Open the file](inputs/open_tooling_POs.csv) · CSV table, 1 KB

| po | line | supplier | crib\_id | description | qty\_ea | po\_date | orig\_promise | current\_promise | status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 71744 | 1 | Plains Carbide &amp; Supply | IN-1025 | Insert CNMG 432-MA, P25 steel | 20 | 2026-10-22 | 2026-10-27 | 2026-10-27 | CLOSED | rcvd 10/27, in stock count |
| 71769 | 1 | Nordhaus Tooling Direct | IN-1021 | Insert CNMG 432-MR, M25 | 10 | 2026-10-28 | 2026-11-10 | 2026-11-10 | CLOSED | rcvd 11/10, in stock count |
| 71802 | 1 | Corlett Industrial Tool | TP-4013 | Tap 1/2-13 UNC H3 spiral flute | 10 | 2026-10-20 | 2026-11-13 | 2026-12-29 | OPEN | mfr slipped twice, confirmed 11/16 |
| 71834 | 1 | Nordhaus Tooling Direct | IN-1110 | Insert SEHT 1204AFN-M, M30 | 20 | 2026-11-11 | 2026-12-04 | 2026-12-04 | OPEN | confirmed |
| 71834 | 2 | Nordhaus Tooling Direct | IN-1115 | Insert SEHT 1204AFN-P, P30 | 10 | 2026-11-11 | 2026-12-04 | 2026-12-04 | OPEN | confirmed |
| 71850 | 1 | Corlett Industrial Tool | EM-2025 | End mill .250 ball 4FL carbide, AlTiN | 10 | 2026-11-12 | 2026-11-18 | 2026-12-11 | OPEN | backordered at mfr, confirmed 11/16 |
| 71851 | 1 | Plains Carbide &amp; Supply | TP-4014 | Tap 1/2-20 UNF H3 spiral flute | 3 | 2026-11-12 | 2026-11-20 | 2026-11-20 | OPEN |   |

## quote\_corlett\_Q-26-11873.xlsx

[Open the file](inputs/quote_corlett_Q-26-11873.xlsx) · Excel workbook, 8 KB

**Sheet: Q-26-11873**

| Corlett Industrial Tool, Kansas City, MO |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quote Q-26-11873   11/13/26   For: J. Espinoza, Harney &amp; Voss, Omaha   From: Alejandra Bell |   |   |   |   |   |   |
| Firm for POs received through 11/30/26. 2027 price list takes effect 12/1/26: add 6% to every line below. |   |   |   |   |   |   |
| Ships from KC. Lead is working days from PO to your dock. Closed 11/26, 11/27, 12/24, 12/25, 1/1. |   |   |   |   |   |   |
| Inserts sold in boxes of 10 only. Price is each. |   |   |   |   |   |   |
| Your ID | Corlett no. | Description | Pack | Price each | Lead, working days | Note |
| IN-1110 | CIT-41222 | Insert SEHT 1204AFN-M, M30, 45 deg face mill | BX10 | 15.2 | 4 |   |
| IN-1120 | CIT-29886 | Insert APKT 1604PDER-M, M30, 90 deg shoulder | BX10 | 16.75 | 4 |   |
| IN-1122 | CIT-45875 | Insert APKT 1604PDER-P, P30, 90 deg shoulder | BX10 | 15.9 | 4 |   |
| IN-1021 | CIT-62659 | Insert CNMG 432-MR, M25 stainless rougher | BX10 | 12.6 | 4 |   |
| IN-1034 | CIT-23164 | Insert DNMG 431-MF, M15 stainless finisher | BX10 | 13.2 | 4 |   |
| IN-1062 | CIT-24747 | Insert 16ER 16UN threading, M20 | BX10 | 19.8 | 5 |   |
| IN-1070 | CIT-55119 | Insert groove .125 wide, double-ended, M25 | BX10 | 20.4 | 4 |   |
| IN-1082 | CIT-26168 | Insert CCMT 32.51-MF, M15 | BX10 | 11.7 | 4 |   |
| IN-1055 | CIT-43965 | Insert CCGT 32.52-AL, uncoated, polished | BX10 | 15.4 | 4 |   |
| IN-1056 | CIT-58193 | Insert CCGT 32.51-AL, uncoated, polished | BX10 | 15.9 | 4 |   |
| IN-1140 | CIT-23801 | Insert SOMT 09-C, center pocket, 1.250 index. drill | BX10 | 18.1 | 5 |   |
| IN-1141 | CIT-53255 | Insert SOMT 09-P, outer pocket, 1.250 index. drill | BX10 | 18.1 | 5 |   |
| EM-2025 | CIT-34070 | End mill .250 ball 4FL carbide, AlTiN | EA | 52 | 4 |   |
| EM-2037 | CIT-22457 | End mill .375 5FL .020 CR carbide, AlTiN | EA | 74.5 | 4 |   |
| EM-2050 | CIT-25632 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | EA | 96.5 | 4 |   |
| EM-2075 | CIT-48419 | End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain h6 | EA | 162 | 4 |   |
| EM-2150 | CIT-47405 | End mill .500 3FL 1.25 LOC carbide, ZrN, aluminum | EA | 72 | 4 |   |
| EM-2175 | CIT-24578 | End mill .750 3FL 1.75 LOC carbide, ZrN, aluminum, Weldon flat | EA | 124 | 5 |   |
| EM-2500 | CIT-35772 | Chamfer mill .500 90 deg 4FL carbide | EA | 42 | 4 |   |
| DR-3026 | CIT-25944 | Drill #7 (.2010) 5xD carbide, coolant-thru | EA | 91 | 4 |   |
| DR-3031 | CIT-56113 | Drill 5/16 (.3125) 5xD carbide, coolant-thru | EA | 117 | 4 |   |
| DR-3042 | CIT-47821 | Drill 27/64 (.4219) 5xD carbide, coolant-thru | EA | 139 | 4 |   |
| DR-3053 | CIT-23873 | Drill 17/32 (.5312) 5xD carbide, coolant-thru | EA | 188 | 6 |   |
| DR-3090 | CIT-57057 | Spot drill .500 90 deg carbide | EA | 49 | 4 |   |
| RM-5050 | CIT-28113 | Reamer .5000 +.0002/-0 carbide, str. flute | EA | 104 | 4 |   |
| TP-4011 | CIT-34630 | Tap 5/8-11 UNC H3 spiral flute, HSS-E PM, TiCN | EA | 86 | 4 |   |
| TP-4013 | CIT-61328 | Tap 1/2-13 UNC H3 spiral flute, HSS-E PM, TiCN | EA | 62 | 26 | mfr backorder, same slip as your PO 71802 |
| TP-4016 | CIT-61119 | Tap 3/8-16 UNC H3 spiral flute, HSS-E PM, TiCN | EA | 44.5 | 4 |   |
| TP-4020 | CIT-58207 | Tap 1/4-20 UNC H3 spiral flute, HSS-E PM, TiCN | EA | 34 | 4 |   |
| CB-6030 | CIT-24054 | Face mill body 3.000 45 deg 6 pocket SEHT 1204, 1.000 pilot | EA | 612 | 5 |   |
| HD-7010 | CIT-57821 | CAT40 shell mill arbor, 1.000 pilot, 2.0 proj | EA | 204 | 4 |   |
| HD-7075 | CIT-58374 | CAT40 hydraulic chuck .750 x 4.0 | EA | 485 | 4 |   |
|   | CIT-45996 | Drill 15/32 (.4688) 5xD carbide, coolant-thru | EA | 146 | 10 |   |
|   | CIT-23249 | Insert DNMG 432-MF, M15 | BX10 | 13.2 | 4 |   |
|   | CIT-34488 | Collet ER32 1/2 | EA | 21.5 | 3 |   |
|   | CIT-23052 | End mill .500 5FL .030 CR 1.25 LOC, AlTiN, plain shank h6 | EA | 89 | 4 |   |

## quote\_nordhaus\_ND-60952.pdf

[Open the file](inputs/quote_nordhaus_ND-60952.pdf) · PDF, 4 KB

```
Nordhaus Tooling Direct   Quote ND-60952
Page 1
Nordhaus Tooling Direct
Rockford, IL. Factory direct accounts
Quote ND-60952   November 12, 2026   Harney & Voss Processing Equipment, Omaha NE, attn. J. Espinoza
Prices each, USD, firm through January 15, 2027. Inserts in boxes of 10. Lead in working days from receipt of PO to your dock. We
do not ship 11/26, 11/27, or 12/21 through 1/1.
Your ID
Nordhaus no.
Description
Pack
Price each
Lead
IN-1110
NT 89-5185
Insert SEHT 1204AFN-M, M30, 45 deg face mill
BX10
13.10
9
IN-1120
NT 55-9684
Insert APKT 1604PDER-M, M30, 90 deg shoulder
BX10
14.60
9
IN-1122
NT 13-8628
Insert APKT 1604PDER-P, P30, 90 deg shoulder
BX10
14.10
9
IN-1130
NT 41-1849
Insert APGT 1604PDFR-AL, uncoated, polished
BX10
12.20
9
IN-1021
NT 30-2854
Insert CNMG 432-MR, M25 stainless rougher
BX10
10.90
9
IN-1034
NT 57-8685
Insert DNMG 431-MF, M15 stainless finisher
BX10
11.40
9
IN-1041
NT 41-7238
Insert WNMG 432-MM, M25
BX10
12.10
9
IN-1070
NT 79-2670
Insert groove .125 wide, double-ended, M25
BX10
18.30
9
IN-1082
NT 83-5085
Insert CCMT 32.51-MF, M15
BX10
10.20
9
IN-1055
NT 11-4550
Insert CCGT 32.52-AL, uncoated, polished
BX10
13.80
9
IN-1056
NT 62-5579
Insert CCGT 32.51-AL, uncoated, polished
BX10
14.10
9
EM-2037
NT 33-7380
End mill .375 5FL .020 CR carbide, AlTiN
EA
68.00
9
EM-2050
NT 30-2178
End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat
EA
88.00
9
EM-2075
NT 27-8288
End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain h6
EA
148.00
9
EM-2175
NT 26-3166
End mill .750 3FL 1.75 LOC carbide, ZrN, aluminum, Weldon flat
EA
109.00
9
DR-3031
NT 10-1087
Drill 5/16 (.3125) 5xD carbide, coolant-thru
EA
104.00
9
CB-6030
NT 36-4530
Face mill body 3.000 45 deg 6 pocket SEHT 1204, 1.000 pilot
EA
548.00
9
Special: seat form tool per your drawing T-8233 rev A (your ID SP-8233, our no. NT S-8233-A)
Qty
Price each
Lead, working days
Remarks
1 to 2
1,285.00
18
Ground from blank, brazed carbide, TiAlN
3 and up
1,090.00
18
Same, one grind setup
Expedite
add 1,400.00 per order
12
Second shift grind. Best we can do, blanks are on allocation
Plan on 30 seats in 2205 before the form is out of tolerance. Can be reground twice here at $240, 10 working days. Made to order,
not cancellable once blank is cut.
```

## quote\_plains\_carbide\_88214.pdf

[Open the file](inputs/quote_plains_carbide_88214.pdf) · PDF, 6 KB

```
Plains Carbide & Supply   Quotation 88214
Page 1
Plains Carbide & Supply
S. 72nd Street counter, Omaha, NE
Quotation 88214   November 16, 2026   To: Josiah Espinoza, Harney & Voss   By: Paul Tidwell
Prices each, USD. Firm through December 31, 2026. Inserts in boxes of 10, boxes not split. Lead is working days from PO to
delivery on our truck. Stock items subject to prior sale. Closed 11/26, 11/27, 12/24, 12/25 and 1/1.
Your ID
Our no.
Description
Pack
Each
Lead
Note
DR-3026
PC931496
Drill #7 (.2010) 5xD carbide, coolant-thru
EA
98.00
2
DR-3031
PC295217
Drill 5/16 (.3125) 5xD carbide, coolant-thru
EA
126.00
2
DR-3042
PC198695
Drill 27/64 (.4219) 5xD carbide, coolant-thru
EA
148.00
2
DR-3053
PC568286
Drill 17/32 (.5312) 5xD carbide, coolant-thru
EA
204.00
2
DR-3090
PC418139
Spot drill .500 90 deg carbide
EA
54.00
1
EM-2025
PC942950
End mill .250 ball 4FL carbide, AlTiN
EA
58.00
2
EM-2037
PC636775
End mill .375 5FL .020 CR carbide, AlTiN
EA
81.00
1
EM-2050
PC724360
End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, plain
h6
EA
84.00
1
In place of flatted version,
out until 1/5
EM-2075
PC598873
End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain
h6
EA
174.00
2
EM-2150
PC760479
End mill .500 3FL 1.25 LOC carbide, ZrN, aluminum
EA
79.00
2
EM-2175
PC515403
End mill .750 4FL 1.75 LOC carbide, AlTiN, Weldon flat
EA
112.00
1
In place of 3FL ZrN, out
until 12/21
EM-2500
PC743782
Chamfer mill .500 90 deg 4FL carbide
EA
46.00
1
HD-7010
PC827122
CAT40 shell mill arbor, 1.000 pilot, 2.0 proj
EA
218.00
2
HD-7075
PC765271
CAT40 hydraulic chuck .750 x 4.0
EA
512.00
2
IN-1021
PC588269
Insert CNMG 432-MR, M25 stainless rougher
BX10
13.90
1
IN-1034
PC143914
Insert DNMG 432-MF, M15
BX10
12.80
1
In place of DNMG
431-MF, out until 1/8
IN-1041
PC573780
Insert WNMG 080408-MM, M25
BX10
14.60
2
IN-1062
PC632510
Insert 16ER 16UN threading, M20
BX10
21.50
2
IN-1070
PC996580
Insert groove .125 wide, double-ended, M25
BX10
22.80
2
IN-1082
PC715917
Insert CCMT 32.51-MF, M15
BX10
12.90
2
IN-1110
PC574354
Insert SEHT 1204AFN-M, M30, 45 deg face mill
BX10
16.90
2
IN-1120
PC686963
Insert APKT 1604PDER-M, M30, 90 deg shoulder
BX10
18.40
2
IN-1122
PC998485
Insert APKT 1604PDER-P, P30, 90 deg shoulder
BX10
17.60
2
IN-1130
PC919166
Insert APGT 1604PDFR-AL, uncoated, polished
BX10
14.80
2
IN-1140
PC299126
Insert SOMT 09-C, center pocket, 1.250 index. drill
BX10
19.90
2
IN-1141
PC293630
Insert SOMT 09-P, outer pocket, 1.250 index. drill
BX10
19.90
2
RM-5050
PC248682
Reamer .5000 +.0002/-0 carbide, str. flute
EA
112.00
2
TP-4011
PC195074
Tap 5/8-11 UNC H3 spiral flute, HSS-E PM, TiCN
EA
93.00
2
TP-4013
PC574999
Tap 1/2-13 UNC, thread forming, H6, oil groove, TiN,
bottoming
EA
71.00
2
In place of spiral flute, no
date from mfr
TP-4016
PC664861
Tap 3/8-16 UNC H3 spiral flute, HSS-E PM, TiCN
EA
49.00
2
TP-4020
PC948973
Tap 1/4-20 UNC H3 spiral flute, HSS-E PM, TiCN
EA
38.00
2
PC785687
Drill 27/64 (.4219) jobber HSS-Co
EA
9.80
1
PC874809
Drill 29/64 (.4531) 5xD carbide, coolant-thru
EA
150.00
2
PC745464
Drill 11.8 mm (.4646) 5xD carbide, coolant-thru
EA
152.00
2
PC781648
Drill 15/32 (.4688) 5xD carbide, coolant-thru
EA
154.00
2
PC265144
Drill 12.0 mm (.4724) 5xD carbide, coolant-thru
EA
155.00
2
PC753397
Insert CNMG 431-MF, M15
BX10
13.90
1
PC115729
Retention knob CAT40 45 deg thru-coolant
EA
24.00
1
```

## tidwell\_stock\_offers.eml

[Open the file](inputs/tidwell_stock_offers.eml) · email, 1 KB

```
From: Paul Tidwell <ptidwell@plainscarbide.com>
To: Josiah Espinoza <jespinoza@harneyvoss.com>
Cc: NC Programming <ncprog@harneyvoss.com>
Date: Mon, 16 Nov 2026 14:22:09 -0600
Subject: Quote 88214 - what I have on the shelf instead

Josiah,

Quote 88214 is attached to your portal. A few of your numbers are dry at the mfr, so
here is what I can put on the truck this week in their place:

1. TP-4013, 1/2-13 spiral flute. Nobody in the Midwest has these. I have 14 forming taps
   in 1/2-13, H6, oil grooves, TiN. No chips, and they outlast a cut tap in stainless.
   Same thread, same holder. Would cover both your 1/2-13 jobs.
2. IN-1034, DNMG 431-MF. I have DNMG 432-MF, same grade, same breaker, 40 cents less than
   the others want for yours. Stronger corner too.
3. EM-2175, .750 for aluminum. Have the 4-flute AlTiN in .750, Weldon flat, same length of
   cut. It's the same carbide and you get one more flute.
4. EM-2050. Have it in plain shank, h6, everything else the same. $84.
5. IN-1041 will come in boxes marked WNMG 080408-MM. The mfr went to ISO labels.

Let me know by Friday and I'll set them aside.

Paul Tidwell
Plains Carbide & Supply
```

## tool\_change\_log\_2026.xlsx

[Open the file](inputs/tool_change_log_2026.xlsx) · Excel workbook, 50 KB

**Sheet: Changes**

| Date | WO | Machine | Crib ID | Description | Material | SFM | Life at change | Unit | Reason | Operator | Remark |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-12 | 46939 | LTH-4 | IN-1082 | Insert CCMT 32.51-MF, M15 | 316L | 390 | 18.8 | min | J | R. Salas | back to crib used bin |
| 2026-01-13 | 46965 | LTH-4 | IN-1082 | Insert CCMT 32.51-MF, M15 | 316L | 390 | 43.4 | min | W | L. Brandt |   |
| 2026-01-14 | 46966 | HMC-1 | IN-1120 | Insert APKT 1604PDER-M, M30, 90 deg shoulder | 17-4 H1025 | 330 | 26.3 | min | J | L. Brandt |   |
| 2026-01-15 | 46944 | HMC-1 | IN-1120 | Insert APKT 1604PDER-M, M30, 90 deg shoulder | 17-4 H1025 | 330 | 67.3 | min | W | J. Davis |   |
| 2026-01-19 | 46975 | LTH-4 | IN-1082 | Insert CCMT 32.51-MF, M15 | 316L | 390 | 34.1 | min | W | T. Wren |   |
| 2026-01-20 | 46986 | LTH-2 | IN-1021 | Insert CNMG 432-MR, M25 stainless rougher | 17-4 H900 | 220 | 12.9 | min | J | J. Davis |   |
| 2026-01-20 | 46993 | LTH-2 | IN-1034 | Insert DNMG 431-MF, M15 stainless finisher | 17-4 H900 | 270 | 43.5 | min | W | L. Brandt |   |
| 2026-01-26 | 46984 | HMC-2 | EM-2075 | End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain h6 | 316L | 250 | 188.6 | min | W | L. Brandt |   |
| 2026-01-28 | 46988 | LTH-2 | IN-1021 | Insert CNMG 432-MR, M25 stainless rougher | 17-4 H900 | 220 | 27.9 | min | W | J. Davis |   |
| 2026-01-28 | 47018 | LTH-4 | IN-1082 | Insert CCMT 32.51-MF, M15 | 316L | 390 | 32.5 | min | C | L. Brandt | recut chips |
| 2026-01-29 | 47008 | LTH-2 | IN-1034 | Insert DNMG 431-MF, M15 stainless finisher | 17-4 H900 | 270 | 33.4 | min | W | J. Davis |   |
| 2026-02-02 | 47022 | LTH-4 | TP-4020 | Tap 1/4-20 UNC H3 spiral flute, HSS-E PM, TiCN | 316L | 35 | 88 | holes | J | M. Okafor |   |
| 2026-02-02 | 47043 | LTH-2 | IN-1021 | Insert CNMG 432-MR, M25 stainless rougher | 17-4 H900 | 220 | 21.6 | min | C | M. Okafor | notch, broke out |
| 2026-02-03 | 47024 | HMC-1 | EM-2025 | End mill .250 ball 4FL carbide, AlTiN | 17-4 H1025 | 280 | 30.8 | min | P | T. Wren | sounded rough, looked ok |
| 2026-02-04 | 47046 | LTH-4 | IN-1025 | Insert CNMG 432-MA, P25 steel | 4140 HT | 520 | 24.7 | min | W | T. Wren |   |
| 2026-02-04 | 47050 | LTH-2 | IN-1045 | Insert VNMG 331-MF, M15 | 17-4 H1025 | 340 | 14 | min | W | R. Salas |   |
| 2026-02-06 | 47054 | HMC-2 | RM-5050 | Reamer .5000 +.0002/-0 carbide, str. flute | 316L | 90 | 516 | holes | W | T. Wren |   |
| 2026-02-06 | 47059 | HMC-1 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | 17-4 H1025 | 220 | 71.5 | min | W | R. Salas |   |
| 2026-02-09 | 47036 | VMC-3 | TP-4011 | Tap 5/8-11 UNC H3 spiral flute, HSS-E PM, TiCN | 4140 HT | 35 | 247 | holes | W | M. Okafor |   |
| 2026-02-09 | 47040 | HMC-2 | TP-4013 | Tap 1/2-13 UNC H3 spiral flute, HSS-E PM, TiCN | 316L | 35 | 209 | holes | W | T. Wren |   |
| 2026-02-09 | 47045 | HMC-2 | EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | CF8M | 280 | 49.5 | min | P | M. Okafor | changed with neighbor tool |
| 2026-02-09 | 47045 | HMC-2 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | 316L | 300 | 29.6 | min | J | T. Wren |   |
| 2026-02-09 | 47046 | HMC-1 | TP-4016 | Tap 3/8-16 UNC H3 spiral flute, HSS-E PM, TiCN | 17-4 H1025 | 25 | 112 | holes | W | R. Salas |   |
| 2026-02-09 | 47050 | VMC-3 | EM-2052 | End mill .500 4FL square carbide, AlTiN | A36 | 450 | 82 | min | W | M. Okafor |   |
| 2026-02-09 | 47060 | LTH-4 | IN-1070 | Insert groove .125 wide, double-ended, M25 | 316L | 320 | 22.1 | min | W | J. Davis |   |
| 2026-02-09 | 47061 | VMC-3 | DR-3090 | Spot drill .500 90 deg carbide | 4140 HT | 280 | 42.4 | min | J | M. Okafor |   |
| 2026-02-09 | 47069 | LTH-4 | IN-1041 | Insert WNMG 432-MM, M25 | 316L | 480 | 17.9 | min | C | T. Wren | recut chips |
| 2026-02-10 | 47042 | LTH-2 | IN-1070 | Insert groove .125 wide, double-ended, M25 | C95400 | 450 | 38.3 | min | W | R. Salas |   |
| 2026-02-10 | 47077 | HMC-1 | EM-2025 | End mill .250 ball 4FL carbide, AlTiN | 17-4 H1025 | 280 | 21.4 | min | J | L. Brandt | still good |
| 2026-02-11 | 47045 | VMC-3 | TP-4016 | Tap 3/8-16 UNC H3 spiral flute, HSS-E PM, TiCN | 4140 HT | 40 | 253 | holes | W | J. Davis |   |
| 2026-02-11 | 47063 | LTH-4 | IN-1034 | Insert DNMG 431-MF, M15 stainless finisher | 316L | 560 | 16.3 | min | J | T. Wren |   |
| 2026-02-12 | 47065 | HMC-1 | DR-3031 | Drill 5/16 (.3125) 5xD carbide, coolant-thru | 17-4 H1025 | 150 | 128 | holes | J | M. Okafor |   |
| 2026-02-12 | 47072 | LTH-2 | IN-1021 | Insert CNMG 432-MR, M25 stainless rougher | 4140 HT | 540 | 8.9 | min | J | J. Davis |   |
| 2026-02-12 | 47078 | HMC-1 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | 17-4 H1025 | 220 | 31.5 | min | J | T. Wren |   |
| 2026-02-13 | 47077 | VMC-3 | DR-3090 | Spot drill .500 90 deg carbide | 4140 HT | 280 | 132.7 | min | W | T. Wren |   |
| 2026-02-13 | 47079 | VMC-3 | DR-3031 | Drill 5/16 (.3125) 5xD carbide, coolant-thru | 4140 HT | 270 | 651 | holes | W | L. Brandt |   |
| 2026-02-13 | 47080 | VMC-3 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | 4140 HT | 350 | 96.8 | min | W | J. Davis |   |
| 2026-02-13 | 47088 | HMC-2 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | CF8M | 300 | 72.1 | min | W | L. Brandt |   |
| 2026-02-16 | 47066 | LTH-2 | IN-1034 | Insert DNMG 431-MF, M15 stainless finisher | 17-4 H900 | 270 | 20.8 | min | J | L. Brandt | back to crib used bin |
| 2026-02-16 | 47070 | HMC-2 | DR-3031 | Drill 5/16 (.3125) 5xD carbide, coolant-thru | CF8M | 200 | 364 | holes | W | M. Okafor |   |
| 2026-02-16 | 47072 | LTH-4 | DR-3026 | Drill #7 (.2010) 5xD carbide, coolant-thru | 316L | 200 | 729 | holes | W | T. Wren |   |
| 2026-02-16 | 47072 | LTH-4 | IN-1041 | Insert WNMG 432-MM, M25 | 316L | 480 | 33.6 | min | W | L. Brandt |   |
| 2026-02-16 | 47077 | HMC-1 | IN-1110 | Insert SEHT 1204AFN-M, M30, 45 deg face mill | 17-4 H1025 | 290 | 38.2 | min | C | L. Brandt | chipped corner |
| 2026-02-16 | 47080 | VMC-3 | IN-1130 | Insert APGT 1604PDFR-AL, uncoated, polished | 6061-T651 | 2200 | 219.2 | min | W | R. Salas |   |
| 2026-02-16 | 47083 | VMC-3 | TP-4011 | Tap 5/8-11 UNC H3 spiral flute, HSS-E PM, TiCN | 4140 HT | 35 | 297 | holes | W | T. Wren |   |
| 2026-02-16 | 47087 | LTH-4 | DR-3026 | Drill #7 (.2010) 5xD carbide, coolant-thru | 316L | 200 | 181 | holes | J | R. Salas |   |
| 2026-02-16 | 47091 | VMC-3 | IN-1130 | Insert APGT 1604PDFR-AL, uncoated, polished | 6061-T651 | 2200 | 163.4 | min | W | T. Wren |   |
| 2026-02-16 | 47095 | LTH-2 | IN-1070 | Insert groove .125 wide, double-ended, M25 | C95400 | 450 | 37.3 | min | W | L. Brandt |   |
| 2026-02-17 | 47094 | HMC-2 | EM-2500 | Chamfer mill .500 90 deg 4FL carbide | 316L | 300 | 102.3 | min | W | T. Wren |   |
| 2026-02-17 | 47100 | VMC-3 | IN-1115 | Insert SEHT 1204AFN-P, P30 | A36 | 700 | 62.9 | min | W | J. Davis |   |
| 2026-02-19 | 47100 | HMC-1 | EM-2075 | End mill .750 7FL .030 CR 1.75 LOC carbide, AlTiN, plain h6 | 17-4 H1025 | 260 | 35.2 | min | J | J. Davis |   |
| 2026-02-20 | 47116 | HMC-2 | EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | CF8M | 280 | 73 | min | W | R. Salas |   |
| 2026-02-23 | 47093 | HMC-2 | IN-1120 | Insert APKT 1604PDER-M, M30, 90 deg shoulder | CF8M | 450 | 43.2 | min | W | R. Salas |   |
| 2026-02-23 | 47106 | LTH-2 | IN-1055 | Insert CCGT 32.52-AL, uncoated, polished | C95400 | 700 | 28.3 | min | J | R. Salas |   |
| 2026-02-23 | 47113 | HMC-2 | IN-1110 | Insert SEHT 1204AFN-M, M30, 45 deg face mill | 316L | 520 | 36.4 | min | W | J. Davis |   |
| 2026-02-23 | 47114 | VMC-3 | DR-3053 | Drill 17/32 (.5312) 5xD carbide, coolant-thru | 4140 HT | 260 | 734 | holes | W | J. Davis |   |
| 2026-02-23 | 47118 | VMC-3 | EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | 4140 HT | 320 | 58.4 | min | P | T. Wren | sounded rough, looked ok |
| 2026-02-23 | 47126 | HMC-1 | EM-2025 | End mill .250 ball 4FL carbide, AlTiN | 17-4 H1025 | 280 | 30.7 | min | C | J. Davis | chip packed |
| 2026-02-23 | 47129 | HMC-1 | EM-2050 | End mill .500 5FL .030 CR 1.25 LOC carbide, AlTiN, Weldon flat | 17-4 H1025 | 240 | 85.9 | min | W | L. Brandt |   |

… (667 more rows in the original file)

**Sheet: Codes**

| Tool change log, cells HMC / VMC / LTH, Jan to mid-Nov 2026 |   |
|---|---|
| Life at change | Minutes in cut, or holes, on the edge or tool that came out. For indexable mills the log is one line per index of the cutter. |
| SFM | Programmed surface speed at the time |
| Reason W | Worn to limit: .012 flank, or finish / size gone |
| Reason C | Chipped or broken |
| Reason J | Job down, tool pulled with it |
| Reason P | Operator pulled it |
| Kept by second shift (J. Davis). Questions to the crib window. |   |

## tool\_lists\_wk49-02.pdf

[Open the file](inputs/tool_lists_wk49-02.pdf) · PDF, 23 KB

```
--- page 1 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 1
Tool list   Job 48211   HV-21180-01 rev G
Auger hub, grinder 13 in  |  Material: 17-4 PH, H1025, 35-38 HRC  |  Machine: HMC-1  |  Program: O4211  |  Posted by: NC Prog, 11/05/26
Pockets roughed in one pass per level. Last run WO 47733.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1110
Insert SEHT 1204AFN-M, M30, 45 deg face mill
6
HD-7010
340
6.4
min/pc
Face both sides. Body CB-6030
T02
IN-1120
Insert APKT 1604PDER-M, M30, 90 deg
shoulder
4
HD-7012
380
14.5
min/pc
Rough OD steps. Body CB-6015
T03
EM-2050
End mill .500 5FL .030 CR 1.25 LOC carbide,
AlTiN, Weldon flat
HD-7050
1.60
240
17
min/pc
Rough 4 pockets, leaves .015/side. G41 D03, dia from
presetter
T04
EM-2075
End mill .750 7FL .030 CR 1.75 LOC carbide,
AlTiN, plain h6
HD-7075
2.10
260
9.5
min/pc
Finish pockets and OD. 1 chuck
T05
EM-2025
End mill .250 ball 4FL carbide, AlTiN
HD-7032
1.10
280
12
min/pc
Flight root blend, 3D
T06
DR-3031
Drill 5/16 (.3125) 5xD carbide, coolant-thru
HD-7032
2.00
150
8
holes/pc
Tap drill, 8X 3/8-16
T07
TP-4016
Tap 3/8-16 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
2.30
25
8
holes/pc
8X 3/8-16 UNC-2B x .75 deep
T08
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
180
0.5
min/pc
Spot
T09
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
220
1.4
min/pc
Break edges
Use per pc is minutes in cut, or holes, for that tool on one finished piece.

--- page 2 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 2
Tool list   Job 48214   HV-30417-02 rev D
Manifold block, stuffer  |  Material: 316L plate, annealed, 150-170 HB  |  Machine: HMC-2  |  Program: O4214  |  Posted by: S. Romero, 11/09/26
Run history since 2024. Last run WO 47902.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1110
Insert SEHT 1204AFN-M, M30, 45 deg face mill
6
HD-7010
520
5.2
min/pc
Face 6 sides. Body CB-6030
T02
EM-2075
End mill .750 7FL .030 CR 1.75 LOC carbide,
AlTiN, plain h6
HD-7075
2.10
300
6.8
min/pc
Finish profile. Sisters T22, T42 loaded, 3 chucks
T04
EM-2037
End mill .375 5FL .020 CR carbide, AlTiN
HD-7032
1.25
260
5.5
min/pc
Cross ports, interpolate
T05
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
250
0.4
min/pc
Spot all holes
T06
DR-3042
Drill 27/64 (.4219) 5xD carbide, coolant-thru
HD-7032
2.60
210
6
holes/pc
Tap drill, 6X 1/2-13, 1.45 deep blind
T07
TP-4013
Tap 1/2-13 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
2.75
35
6
holes/pc
6X 1/2-13 UNC-2B x 1.10 deep blind, guard mtg holes,
dry side
T08
RM-5050
Reamer .5000 +.0002/-0 carbide, str. flute
HD-7032
2.40
90
2
holes/pc
2X dowel
T09
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
300
1.1
min/pc
Break edges .02-.03
Use per pc is minutes in cut, or holes, for that tool on one finished piece. Sister tools share the work of the parent T number. Minutes shown are for the group.

--- page 3 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 3
Tool list   Job 48219   HV-21194-01 rev F
Drive shaft, grinder  |  Material: 17-4 PH, H900, 40-44 HRC  |  Machine: LTH-2  |  Program: O4219  |  Posted by: S. Romero, 11/11/26
Heat treated before finish machining. Turn after H900.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1021
Insert CNMG 432-MR, M25 stainless rougher
1
TH-04
260
11
min/pc
Rough turn both ends
T02
IN-1034
Insert DNMG 431-MF, M15 stainless finisher
1
TH-06
320
7.5
min/pc
Finish turn. Brg shoulder fillets .012-.020 R, formed by
insert
T03
IN-1070
Insert groove .125 wide, double-ended, M25
1
TH-09
180
1.6
min/pc
2X retaining ring grooves
T04
IN-1062
Insert 16ER 16UN threading, M20
1
TH-11
210
2.2
min/pc
Thread 1.500-16UN-2A
T05
DR-3042
Drill 27/64 (.4219) 5xD carbide, coolant-thru
TH-14
2.60
110
2
holes/pc
Tap drill, 1/2-13 each end, 1.50 deep blind
T06
TP-4013
Tap 1/2-13 UNC H3 spiral flute, HSS-E PM,
TiCN
TH-16
2.75
15
2
holes/pc
1/2-13 UNC-2B x 1.15 deep blind, each end
Use per pc is minutes in cut, or holes, for that tool on one finished piece.

--- page 4 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 4
Tool list   Job 48222   HV-18852-03 rev E
Blade carrier plate  |  Material: 6061-T651 plate  |  Machine: VMC-3  |  Program: O4222  |  Posted by: S. Romero, 11/12/26
Program proven, rev E adds 4 tapped holes.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1130
Insert APGT 1604PDFR-AL, uncoated, polished
3
HD-7011
2200
8
min/pc
Face, rough perimeter. Body CB-6020
T02
EM-2175
End mill .750 3FL 1.75 LOC carbide, ZrN,
aluminum, Weldon flat
HD-7052
2.00
1400
12
min/pc
Windows, 6X, full depth
T03
EM-2150
End mill .500 3FL 1.25 LOC carbide, ZrN,
aluminum
HD-7032
1.60
1200
6
min/pc
Finish profile
T04
DR-3026
Drill #7 (.2010) 5xD carbide, coolant-thru
HD-7032
1.50
400
12
holes/pc
Tap drill, 12X 1/4-20
T05
TP-4020
Tap 1/4-20 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
1.80
60
12
holes/pc
12X 1/4-20 UNC-2B
T06
RM-5050
Reamer .5000 +.0002/-0 carbide, str. flute
HD-7032
2.40
250
4
holes/pc
4X dowel
T07
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
500
0.5
min/pc
Spot
T08
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
800
1.5
min/pc
Break edges
Use per pc is minutes in cut, or holes, for that tool on one finished piece.

--- page 5 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 5
Tool list   Job 48226   HV-27733-04 rev B
Pump cover  |  Material: CF8M casting, 160-190 HB  |  Machine: HMC-2  |  Program: O4226  |  Posted by: S. Romero, 11/11/26
Castings from Fremont, skin .06-.10.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1120
Insert APKT 1604PDER-M, M30, 90 deg
shoulder
4
HD-7012
450
11.2
min/pc
Rough face and boss. Body CB-6015
T02
IN-1140
Insert SOMT 09-C, center pocket, 1.250 index.
drill
1
HD-7055
480
2.6
min/pc
1.250 index. drill body CB-6125, center pocket
T02
IN-1141
Insert SOMT 09-P, outer pocket, 1.250 index.
drill
1
HD-7055
480
2.6
min/pc
1.250 index. drill body CB-6125, outer pocket
T03
EM-2050
End mill .500 5FL .030 CR 1.25 LOC carbide,
AlTiN, Weldon flat
HD-7050
1.60
280
10.5
min/pc
Rough volute, leaves .020/side. G41 D03, dia from
presetter
T04
EM-2075
End mill .750 7FL .030 CR 1.75 LOC carbide,
AlTiN, plain h6
HD-7075
2.10
300
7.4
min/pc
Finish volute walls. Sister T24, 2 chucks
T05
DR-3031
Drill 5/16 (.3125) 5xD carbide, coolant-thru
HD-7032
2.00
200
10
holes/pc
Tap drill, 10X 3/8-16
T06
TP-4016
Tap 3/8-16 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
2.30
30
10
holes/pc
10X 3/8-16 UNC-2B x .75 deep
T07
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
300
1.2
min/pc
Break edges
T08
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
230
0.5
min/pc
Spot
Use per pc is minutes in cut, or holes, for that tool on one finished piece. Sister tools share the work of the parent T number. Minutes shown are for the group.

--- page 6 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 6
Tool list   Job 48230   HV-27740-02 rev C
Bearing cap  |  Material: 316L bar, annealed, 150-170 HB  |  Machine: LTH-4  |  Program: O4230  |  Posted by: NC Prog, 11/05/26
Complete in one chucking with sub spindle.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1021
Insert CNMG 432-MR, M25 stainless rougher
1
TH-04
480
8
min/pc
Rough turn and face
T02
IN-1041
Insert WNMG 432-MM, M25
1
TH-05
480
6
min/pc
Rough back side, sub spindle
T03
IN-1034
Insert DNMG 431-MF, M15 stainless finisher
1
TH-06
560
5.5
min/pc
Finish turn. Pilot fillet .020 R max
T04
IN-1082
Insert CCMT 32.51-MF, M15
1
TH-08
450
4.2
min/pc
Finish bore
T05
IN-1070
Insert groove .125 wide, double-ended, M25
1
TH-09
320
1.2
min/pc
O-ring groove
T06
DR-3026
Drill #7 (.2010) 5xD carbide, coolant-thru
TH-22
1.50
200
6
holes/pc
Live, tap drill, 6X 1/4-20
T07
TP-4020
Tap 1/4-20 UNC H3 spiral flute, HSS-E PM,
TiCN
TH-23
1.80
35
6
holes/pc
Live, 6X 1/4-20 UNC-2B
Use per pc is minutes in cut, or holes, for that tool on one finished piece.

--- page 7 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 7
Tool list   Job 48233   HV-41006-01 rev A
Valve body, high-pressure CIP  |  Material: Duplex 2205 (S32205) bar, 260-290 HB  |  Machine: HMC-1  |  Program: O4233  |  Posted by: S. Romero, 11/12/26
New part. No run history. Posted from HV-41006-00 (CF8M version), speeds and feeds carried over.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1120
Insert APKT 1604PDER-M, M30, 90 deg
shoulder
4
HD-7012
450
13.5
min/pc
Square up, rough steps. Body CB-6015
T02
IN-1140
Insert SOMT 09-C, center pocket, 1.250 index.
drill
1
HD-7055
480
4
min/pc
1.250 index. drill body CB-6125, center pocket
T02
IN-1141
Insert SOMT 09-P, outer pocket, 1.250 index.
drill
1
HD-7055
480
4
min/pc
1.250 index. drill body CB-6125, outer pocket
T03
EM-2037
End mill .375 5FL .020 CR carbide, AlTiN
HD-7032
1.25
260
12.6
min/pc
Seat bore, interpolate
T04
EM-2075
End mill .750 7FL .030 CR 1.75 LOC carbide,
AlTiN, plain h6
HD-7075
2.10
300
8.4
min/pc
Finish OD. Sister T24, 2 chucks
T05
SP-8233
Seat form tool, special, dwg T-8233 rev A
HD-7020
2.25
110
1
seats/pc
Form seat, 1 per part, plunge and dwell. No other way to
make this seat
T06
DR-3031
Drill 5/16 (.3125) 5xD carbide, coolant-thru
HD-7032
2.00
200
4
holes/pc
Tap drill, 4X 3/8-16
T07
TP-4016
Tap 3/8-16 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
2.30
30
4
holes/pc
4X 3/8-16 UNC-2B x .75 deep
T08
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
230
0.3
min/pc
Spot
T09
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
300
1
min/pc
Break edges
Use per pc is minutes in cut, or holes, for that tool on one finished piece. Sister tools share the work of the parent T number. Minutes shown are for the group.

--- page 8 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 8
Tool list   Job 48237   HV-18901-01 rev C
Cam plate, lift  |  Material: 4140 HT, 28-32 HRC  |  Machine: VMC-3  |  Program: O4237  |  Posted by: NC Prog, 11/13/26
Rev C program posted 11/10/26.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1122
Insert APKT 1604PDER-P, P30, 90 deg
shoulder
4
HD-7012
480
10.5
min/pc
Rough cam form. Body CB-6015. Rev C: 480 SFM, was
400, to hold cycle
T02
EM-2050
End mill .500 5FL .030 CR 1.25 LOC carbide,
AlTiN, Weldon flat
HD-7050
1.60
320
8.5
min/pc
Slot .500 +.005/-.000 x .60, 3X. Slot width by tool, G40,
centerline program
T03
DR-3053
Drill 17/32 (.5312) 5xD carbide, coolant-thru
HD-7032
3.00
260
4
holes/pc
Tap drill, 4X 5/8-11
T04
TP-4011
Tap 5/8-11 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
3.00
35
4
holes/pc
4X 5/8-11 UNC-2B x 1.25 deep
T05
DR-3031
Drill 5/16 (.3125) 5xD carbide, coolant-thru
HD-7032
2.00
270
6
holes/pc
Tap drill, 6X 3/8-16
T06
TP-4016
Tap 3/8-16 UNC H3 spiral flute, HSS-E PM,
TiCN
HD-7040
2.30
40
6
holes/pc
6X 3/8-16 UNC-2B x .75 deep
T07
EM-2500
Chamfer mill .500 90 deg 4FL carbide
HD-7032
1.50
350
1.8
min/pc
Break edges
T08
DR-3090
Spot drill .500 90 deg carbide
HD-7032
1.50
280
0.4
min/pc
Spot
Use per pc is minutes in cut, or holes, for that tool on one finished piece.

--- page 9 of 9 ---
Harney & Voss Processing Equipment, NC Programming. Tool lists, dispatch weeks 49-02
Page 9
Tool list   Job 48240   HV-21207-01 rev B
Bushing, auger tail  |  Material: C95400 aluminum bronze  |  Machine: LTH-2  |  Program: O4240  |  Posted by: S. Romero, 11/08/26
Bar, 2.25 OD.
T no.
Crib ID
Tool
Inserts
in cutter
Holder
Stick
out
SFM
Use
per pc
Unit
Operation
T01
IN-1055
Insert CCGT 32.52-AL, uncoated, polished
1
TH-04
700
3
min/pc
Rough turn and bore
T02
IN-1056
Insert CCGT 32.51-AL, uncoated, polished
1
TH-06
800
2.2
min/pc
Finish turn and bore
T03
IN-1070
Insert groove .125 wide, double-ended, M25
1
TH-09
450
0.8
min/pc
2X grease grooves
Use per pc is minutes in cut, or holes, for that tool on one finished piece.
```
