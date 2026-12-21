# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-14\_warehouse\_physical\_standard.pdf

[Open the file](inputs/DBS-14_warehouse_physical_standard.pdf) · PDF, 4 KB

```
DBS-14 issue 6
Page 1
DBS-14 Physical standard for warehouse tables
Database Services, Champlain Basin Dairy Cooperative, Inc.   Issue 6, March 9, 2026   George Tidwell
1. Platform
Production warehouse CBDW runs on SQL Server 2022 Enterprise, compatibility level 160, one
primary and one readable secondary. Nightly load window is 1:30 am to 3:00 am. Reporting is Power BI
over views.
2. Names
One schema per subject area; milk is mlk. Lower case with underscores. Prefixes: dim_, fact_, brg_ for
bridge tables, v_ for views. Surrogate keys end in _sk. Constraints and indexes are named (PK_, FK_,
UQ_, IX_, CK_), never left to the system.
3. Keys and constraints
Every table has a declared primary key. Facts have declared foreign keys to their dimensions, created
WITH CHECK so the optimizer trusts them. No cascading actions and no triggers.
4. Partitioning
Any fact that will pass one million rows in its life is partitioned by month, RANGE RIGHT. Each month
has its own filegroup, FG_MLK_yyyymm, which Database Services creates ahead of time; assume
they exist from July 2026 onward, plus FG_MLK_EMPTY for the end partitions. Your script creates the
partition function and scheme. Which date or period column you partition on is your call; state it.
5. Month close
Two business days after the cutoff of a month's final settlement, that month's filegroup is set
READ_ONLY, gets its last backup, and leaves the nightly backup set. Example: FG_MLK_202608
closed on September 17. We do not reopen closed filegroups to fix data.
6. Retention
A closed month is kept 84 months. After that we SWITCH the oldest partition out to an empty staging
table on the same filegroup and drop it. No row-by-row DELETE on facts, ever. The switch has to work
without taking constraints off first.
7. Storage
Clustered columnstore is the default for facts. If you want something else for a table, ask for it in your
design note with the row counts behind it and I will sign off or call you.
8. What to send
One .sql file that runs top to bottom in an empty schema, batches separated by GO. With it, for each
table, the expected rows and approximate MB at 84 months. Monthly source volumes are available
from Producer Systems.
```

## PP-07\_producer\_settlement.docx

[Open the file](inputs/PP-07_producer_settlement.docx) · Word document, 38 KB

#### PP-07 Producer settlement: pounds, tests and payee splits

Producer Payroll, Champlain Basin Dairy Cooperative, Inc. Rev. 11, effective July 1, 2026 Owner: Anita Jensen

##### 1. What a settlement is

We settle milk by calendar month of pickup. Members get an advance around the 26th and a final the following month. This procedure covers finals. Each final has a cutoff, always 5:00 pm Burlington time.

| **Final**      | **Run no.** | **Cutoff**                | **Checks and registers out** |
|----------------|-------------|---------------------------|------------------------------|
| July 2026      | F-2026-07   | Fri Aug 14, 2026, 5:00 pm | Aug 17                       |
| August 2026    | F-2026-08   | Tue Sep 15, 2026, 5:00 pm | Sep 17                       |
| September 2026 | F-2026-09   | Thu Oct 15, 2026, 5:00 pm | Oct 19                       |

##### 2. What goes in a final

A final pays on the latest ticket and the latest lab result we hold for each pickup at the cutoff. Ticket changes and lab reruns that arrive before the cutoff are simply part of the final.

Pounds are farm pounds from the pickup ticket. Component pounds are the ticket pounds times that pickup's own butterfat, protein and other solids tests, divided by 100. We do not round component pounds until we get to dollars. Voided tickets pay nothing.

##### 3. Prior-period adjustments

Once a final is out it stays out. Nobody reissues a register. Anything we learn after the cutoff about milk from an already-settled month goes on the next final as a prior-period adjustment (PPA): the difference between what that milk should have been settled at and what we have settled it at so far. That covers ticket weights, voids, tickets that turn up late, milk credited to the wrong member, and lab reruns.

A final is therefore two things added together: its own month, and PPAs on earlier months that came in since the last cutoff. Both print on the register and both are in the check.

An adjustment belongs to the member who shipped the milk, even if that member has since left.

##### 4. Payee splits

A member can direct part of the milk check to lenders, landlords and others. Splits are percentages of every pound and every component pound.

- A split set replaces the whole of the member's earlier set from its effective date. The date that counts is the pickup date, not the settlement month, so a set can change mid-month.

- Line 1 is always the member. Whatever the other lines leave over stays with line 1, so the payees on a member always add back to the member's pounds. Thirds are keyed 33.33 and line 1 gets the odd hundredth.

- Paperwork runs late. If a split set is keyed after a final has gone out and its effective date reaches back into settled milk, we take the pounds back from the payees we credited and credit the right ones, as a PPA on the next final. The member's own total does not move; the payees' do.

##### 5. Member numbers

A member number is four digits and belongs to the membership, not the farm. When a farm passes to a new owner the new owner gets a new number from the day they take over. When a member leaves, the number goes back in the drawer and we hand it out again, usually within a couple of months. We have about 3,500 in use and are not going to five digits.

One member can ship from more than one farm under one number and gets one settlement.

##### 6. Over/short

Over/short is plant scale pounds less farm pounds on the same load. Shown as pounds and as a percent of farm pounds; a shortage is negative. Where a load is delivered to two plants, farm pounds go to each plant in proportion to the scale pounds it received. Rejected loads (drug-positive) are left out of over/short on both sides. The members on a rejected load are still paid; the recovery is handled outside settlement.

Over/short always uses the latest ticket weights.

##### 7. Records

Settlement records are kept seven years from the final. Internal Audit may ask for any final as it was issued, down to the member and payee, at any time in those seven years.

## RE\_milk\_warehouse\_last\_call.eml

[Open the file](inputs/RE_milk_warehouse_last_call.eml) · email, 4 KB

```
From: Keisha Richardson <keisha.richardson@champlainbasindairy.coop>
To: Peggy Gibson <peggy.gibson@champlainbasindairy.coop>
Cc: Anita Jensen <anita.jensen@champlainbasindairy.coop>, Joshua Butler <joshua.butler@champlainbasindairy.coop>, Diane Mason <diane.mason@champlainbasindairy.coop>, George Tidwell <george.tidwell@champlainbasindairy.coop>, Lisa Hunter <lisa.hunter@champlainbasindairy.coop>, Willie Rahman <willie.rahman@champlainbasindairy.coop>, Vincent Yang <vincent.yang@champlainbasindairy.coop>
Date: Mon, 12 Oct 2026 16:21:08 -0400
Subject: RE: Milk warehouse - last call for what you need

Peggy,

Two things from Internal Audit.

First, in 2031 I need to be able to ask for the August 2026 final and get what we
issued, member by member and payee by payee. Not a restated version.

Second, I want the database holding the rules, not the load job. Primary keys and
foreign keys on everything. That includes a real foreign key from each pickup row to
the lab result row it was paid on. Last year's milk quality findings came down to rows
that pointed at nothing, and "the load checks it" is how we got there.

Keisha

Keisha Richardson
Internal Audit
Champlain Basin Dairy Cooperative, Inc.


-----Original Message-----
From: Diane Mason
Sent: Monday, October 12, 2026 2:47 PM
To: Peggy Gibson
Subject: RE: Milk warehouse - last call for what you need

Simple for me. One table. A row per farm per month with pounds, the three tests, cell
count, payee, plant, plant pounds and over/short, so my team can point Power BI at it
and never join anything. They'll total it by payee and by plant. If there are other
tables behind it I don't need to know about them.

Diane Mason
Finance


-----Original Message-----
From: Joshua Butler
Sent: Monday, October 12, 2026 11:30 AM
To: Peggy Gibson
Subject: RE: Milk warehouse - last call for what you need

When the lab reruns a sample I want the new number in there and the old one gone. Same
with ticket weights. My field reps stand in a barn with one number on a tablet and they
can't be explaining which version it is. Just update the row.

We'd also like to keep looking at districts the old way for a while. The September
realignment moved all of Caledonia County and people still want to compare.

Josh


-----Original Message-----
From: Vincent Yang
Sent: Monday, October 12, 2026 10:02 AM
To: Peggy Gibson
Subject: RE: Milk warehouse - last call for what you need

Over/short by hauler and by plant. Hauling contracts are up in November and I have a
feeling about one of them.

Vincent Yang
Milk Logistics


-----Original Message-----
From: Willie Rahman
Sent: Monday, October 12, 2026 9:14 AM
To: Peggy Gibson
Subject: RE: Milk warehouse - last call for what you need

Extract's on the share. I pulled the whole producer master. My vote is bring every column
across as is, whether anybody's asked for it or not. Cheaper than coming back to the well
later.

Willie


-----Original Message-----
From: Lisa Hunter
Sent: Monday, October 12, 2026 8:40 AM
To: Peggy Gibson
Subject: RE: Milk warehouse - last call for what you need

Questions doc v3 is in the folder. Once the pilot file is ready I'll put it on the
analytics share and the eight of us will each pull a copy to our laptops and try to
break it.

Lisa


-----Original Message-----
From: Peggy Gibson
Sent: Friday, October 9, 2026 3:55 PM
To: Anita Jensen; Joshua Butler; Diane Mason; George Tidwell; Lisa Hunter; Willie Rahman;
 Vincent Yang; Keisha Richardson
Subject: Milk warehouse - last call for what you need

We meet Tuesday at 10. If there's something the milk tables have to do, reply to this
before then. Anita, I have PP-07 and the July register. George, I have DBS-14.

Peggy
```

## extract\_notes.txt

[Open the file](inputs/extract_notes.txt) · text, 3 KB

```
NORTHERN POOL EXTRACT - NOTES
Willie Rahman, Producer Systems
Pulled Fri Oct 9 2026, 6:00 am. Pickups dated 7/1/2026 to 9/30/2026, with every
change to them up to the pull. Nothing on June or earlier milk is in here.

pickups.csv   (hauler ticket system)
  One row per tank pumped onto a load, plus one row for each later change.
  LOAD_NO + STOP_SEQ   the ticket line. Does not change.
  REV                  0 = as first posted. Each change posts a full new row
                       with the next REV. Take the highest REV, not the sum.
  STATUS               A active, V void (duplicate tickets mostly)
  PRODNO, PERMIT_NO    member number and state dairy permit. Permit = farm.
  TANK                 bulk tank at that farm
  SAMPLE_ID            the sample the driver pulled from the tank. One sample per
                       tank per pickup. If a tank won't fit on one truck the
                       second truck's line carries the same SAMPLE_ID.
  LBS                  farm pounds, off the stick chart
  POSTED_TS            when the row posted. Burlington local time.

lab_results.csv   (lab system)
  One row per sample per result. REV works like tickets: a rerun is a full new row.
  SCC_000              somatic cells, thousands per mL
  MUN                  milk urea nitrogen, mg/dL. Field staff like it. Not paid on.
  RESULT_TS            lab system keeps UTC. (Z on the end.)

plant_receipts.csv   (plant scales)
  One row per delivery. A load can drop at two plants, DELIV_SEQ 1 and 2.
  NET_LBS = GROSS - TARE.  STATUS A accepted, R rejected (drug test positive).
  Plants: SWN Swanton, VGN Vergennes, MLN Malone NY

producer_master.xlsx
  members        one row per membership. MEMBER_THRU blank = still in.
  member_farms   which farms a member ships from, with dates
  farms          one row per permit, as it stands today. We overwrite this table.
  farm_changes   change log behind farms, back to 1/1/2026
  payees         everybody we cut a check to
  splits         payee split sets. EFF_DATE is the pickup date it starts.
                 KEYED_TS is when payroll keyed it, Burlington local.
                 Old sets stay in the table. There is no end date.

source_volumes.csv
  Whole cooperative, all pools, by pickup month. For sizing.

Haulers (no table for this, sorry)
  H04 Lamoille Bulk Haulage
  H11 Tri-Lakes Milk Transport
  H17 Barnet Center Trucking
  H23 North Country Tank Lines
  H31 Cooperative fleet

Districts
  D1 Franklin-Grand Isle   D2 Champlain Valley South   D3 Northeast Kingdom
  D4 Northern New York     D5 Connecticut River (new 9/1/2026)
```

## july\_final\_register.pdf

[Open the file](inputs/july_final_register.pdf) · PDF, 9 KB

```
--- page 1 of 2 ---
PSR-210  Final settlement register  July 2026  Northern pool
Page 1
Champlain Basin Dairy Cooperative, Inc.
Final settlement register: July 2026, Northern pool, July pickups
Cutoff Friday August 14, 2026, 5:00 pm. Run 08/14/2026 18:12, run no. F-2026-07. Adjustments on June and earlier milk are on a separate register (PSR-211) and are not in these
figures.
Member
Name
Pounds
BF lbs
BF %
Protein lbs
Prot %
Other solids lbs
OS %
2143
Joes Pond Jerseys
82,378
4,034.41
4.897
2,899.58
3.520
4,748.67
5.764
2200
Altona Flat Rock Farm
263,209
9,589.00
3.643
9,010.30
3.423
15,112.01
5.741
2214
Crown Point Road Farms LLC
129,033
5,075.49
3.933
4,124.58
3.197
7,407.20
5.741
2217
Pigeon Hill Farm
113,112
4,330.90
3.829
3,542.18
3.132
6,510.48
5.756
2256
Danville Green Farm
114,951
5,016.33
4.364
3,563.74
3.100
6,622.49
5.761
2304
Dead Creek Farms LLC
95,600
3,821.89
3.998
3,284.26
3.435
5,487.17
5.740
2319
Chazy Landing Jerseys
198,325
9,333.60
4.706
6,718.27
3.388
11,345.63
5.721
2370
Burke Center Dairy Farm Inc.
220,885
9,624.91
4.357
6,915.65
3.131
12,724.49
5.761
2391
Beekmantown Dairy Farm Inc.
199,417
8,167.59
4.096
6,462.37
3.241
11,437.79
5.736
2419
Mooers Forks Farm Partnership
85,539
3,603.76
4.213
2,578.52
3.014
4,896.61
5.724
2475
Swanton Bend Family Farm
154,902
5,917.56
3.820
4,805.85
3.103
8,920.96
5.759
2502
Stannard View Family Farm
93,197
3,655.44
3.922
2,917.51
3.130
5,340.12
5.730
2517
Bangor Flats Holsteins LLC
103,802
3,985.15
3.839
3,217.22
3.099
6,016.11
5.796
2559
Peacham Corner Jerseys
197,361
9,897.82
5.015
7,260.98
3.679
11,462.97
5.808
2565
Highgate Cedar Farm Partnership
137,345
5,413.12
3.941
4,524.10
3.294
7,908.42
5.758
2591
Sutton Ridge Family Farm
174,242
7,482.94
4.295
5,646.61
3.241
10,101.74
5.798
2604
Lake Salem Jerseys
172,182
8,042.66
4.671
6,128.71
3.559
9,890.63
5.744
2618
Rouses Point Road Farms LLC
116,145
4,763.30
4.101
3,534.08
3.043
6,769.32
5.828
2640
Morgan Center Holsteins LLC
79,253
3,207.97
4.048
2,427.65
3.063
4,546.91
5.737
2718
Salmon River Holsteins LLC
116,123
4,703.64
4.051
3,712.92
3.197
6,753.71
5.816
2775
Georgia Shore Holsteins LLC
205,944
8,386.15
4.072
6,812.27
3.308
11,978.92
5.817
2780
Lost Nation Family Farm
81,232
3,452.41
4.250
2,505.89
3.085
4,654.40
5.730
2875
Snake Mountain Farm
274,011
11,158.98
4.072
8,607.50
3.141
15,813.92
5.771
2922
Lincoln Corners Dairy LLC
1,647,345
63,991.98
3.885
51,834.20
3.147
94,902.63
5.761
2933
Churubusco Farm
115,615
4,866.27
4.209
3,902.62
3.376
6,660.05
5.761
2938
Trout River Farms LLC
101,295
4,103.83
4.051
3,205.44
3.164
5,817.60
5.743
2961
Otter Bend Dairy LLC
132,304
4,875.29
3.685
4,571.48
3.455
7,637.16
5.772
2966
Chateaugay Plains Dairy LLC
1,488,861
57,876.81
3.887
46,989.45
3.156
85,638.58
5.752
3037
Moira Station Farm Partnership
102,640
4,275.11
4.165
3,306.47
3.221
5,875.22
5.724
3048
Maple Run Dairy Farm Inc.
203,186
8,016.60
3.945
6,258.03
3.080
11,760.71
5.788
3055
Cold Hollow Dairy LLC
146,177
6,221.29
4.256
5,108.05
3.494
8,407.37
5.752
3082
Carman Brook Jerseys
252,491
11,609.76
4.598
9,239.86
3.659
14,666.56
5.809
3115
Brushton Dairy LLC
83,435
3,080.85
3.693
2,729.32
3.271
4,837.35
5.798
3140
Stevens River Holsteins LLC
101,043
3,830.92
3.791
3,268.02
3.234
5,852.46
5.792

--- page 2 of 2 ---
PSR-210  Final settlement register  July 2026  Northern pool
Page 2
Member
Name
Pounds
BF lbs
BF %
Protein lbs
Prot %
Other solids lbs
OS %
3188
Alburgh Springs Dairy Farm Inc.
83,073
3,677.30
4.427
2,765.03
3.328
4,828.11
5.812
3253
Holland Pond Jerseys
201,594
8,925.12
4.427
7,506.75
3.724
11,652.14
5.780
3290
Brownington Farm Partnership
162,905
7,085.95
4.350
5,580.02
3.425
9,409.16
5.776
3292
Fairfax Falls Jerseys
146,049
7,172.06
4.911
5,120.25
3.506
8,362.93
5.726
3314
Berkshire Line Dairy Farm Inc.
182,076
7,258.27
3.986
5,627.09
3.091
10,488.71
5.761
3317
Passumpsic Bend Farm
156,250
5,745.55
3.677
5,355.35
3.427
9,031.11
5.780
3332
Potash Bay Holsteins LLC
79,871
3,129.60
3.918
2,505.79
3.137
4,572.88
5.725
3343
Ellenburg Ridge Farm Partnership
101,776
4,135.62
4.063
3,191.76
3.136
5,863.93
5.762
3361
Montgomery Notch Family Farm
92,312
3,934.13
4.262
2,952.23
3.198
5,331.03
5.775
3364
Corliss Brook Farm Partnership
157,469
6,160.75
3.912
5,187.29
3.294
9,117.19
5.790
3381
Weybridge Hill Jerseys
154,103
7,265.55
4.715
5,334.43
3.462
8,926.89
5.793
3390
Lemon Fair Jerseys
133,177
6,426.29
4.825
4,662.60
3.501
7,651.84
5.746
3493
Isle La Motte Dairy LLC
144,957
5,644.21
3.894
4,490.82
3.098
8,305.08
5.729
3502
North Hero Farm Partnership
60,372
2,349.85
3.892
2,070.01
3.429
3,481.89
5.767
3561
Tyler Branch Dairy Farm Inc.
65,699
2,838.26
4.320
2,009.96
3.059
3,785.58
5.762
3572
Button Bay Farms LLC
155,433
6,617.05
4.257
5,234.94
3.368
8,890.71
5.720
3589
Harveys Lake Holsteins LLC
163,137
6,284.22
3.852
5,545.65
3.399
9,385.30
5.753
3592
Barton River Dairy LLC
128,276
4,949.26
3.858
4,117.19
3.210
7,376.46
5.750
3604
Kirby Mountain Holsteins LLC
124,156
5,559.05
4.477
3,823.34
3.079
7,138.06
5.749
3606
Deer River Dairy Farm Inc.
185,591
7,396.54
3.985
5,931.65
3.196
10,656.49
5.742
3643
Bakersfield Family Farm
157,399
6,457.77
4.103
5,204.24
3.306
9,021.74
5.732
3803
Coventry Flats Dairy Farm Inc.
85,600
3,367.61
3.934
2,579.26
3.013
4,876.19
5.696
3810
Ledge Haven Holsteins LLC
156,186
6,433.55
4.119
4,866.12
3.116
8,973.59
5.745
3838
Burke Hollow Holsteins LLC
155,889
6,537.04
4.193
4,907.76
3.148
8,974.52
5.757
3916
Hungerford Farm
133,800
5,298.95
3.960
4,162.24
3.111
7,734.63
5.781
3922
Willoughby Gap Holsteins LLC
113,277
4,365.74
3.854
3,498.73
3.089
6,540.95
5.774
3935
Enosburg Hill Holsteins LLC
68,633
2,671.08
3.892
2,195.93
3.200
3,969.64
5.784
3982
Black Creek Holsteins LLC
172,381
6,644.33
3.854
5,623.23
3.262
9,913.95
5.751
Pool total
11,504,021
469,744.44
4.083
373,663.35
3.248
662,767.08
5.761
```

## lab\_results.csv

[Open the file](inputs/lab_results.csv) · CSV table, 161 KB

| SAMPLE\_ID | REV | BF\_PCT | PROT\_PCT | OS\_PCT | SCC\_000 | MUN | RESULT\_TS |
|---|---|---|---|---|---|---|---|
| 7730401 | 0 | 3.88 | 3.29 | 5.79 | 318 | 9.7 | 2026-07-02T21:05:00Z |
| 7730402 | 0 | 3.95 | 3.11 | 5.75 | 251 | 11.5 | 2026-07-02T16:58:00Z |
| 7730404 | 0 | 3.78 | 3.14 | 5.73 | 316 | 14.6 | 2026-07-03T15:39:00Z |
| 7730408 | 0 | 3.87 | 3.11 | 5.73 | 195 | 10.7 | 2026-07-03T17:24:00Z |
| 7730410 | 0 | 4.84 | 3.50 | 5.73 | 149 | 11.3 | 2026-07-02T15:38:00Z |
| 7730414 | 0 | 4.71 | 3.62 | 5.82 | 249 | 12.1 | 2026-07-03T20:31:00Z |
| 7730417 | 0 | 3.98 | 3.52 | 5.76 | 191 | 11.7 | 2026-07-02T16:09:00Z |
| 7730421 | 0 | 3.62 | 3.50 | 5.82 | 119 | 12.1 | 2026-07-02T17:36:00Z |
| 7730425 | 0 | 4.94 | 3.54 | 5.72 | 243 | 12.5 | 2026-07-03T15:25:00Z |
| 7730428 | 0 | 4.10 | 3.18 | 5.73 | 343 | 11.6 | 2026-07-02T18:04:00Z |
| 7730430 | 0 | 4.20 | 3.12 | 5.70 | 301 | 12.0 | 2026-07-03T17:31:00Z |
| 7730431 | 0 | 3.99 | 3.24 | 5.76 | 269 | 11.4 | 2026-07-02T17:11:00Z |
| 7730434 | 0 | 3.82 | 3.12 | 5.76 | 108 | 13.2 | 2026-07-02T21:25:00Z |
| 7730435 | 0 | 4.14 | 3.26 | 5.83 | 507 | 8.1 | 2026-07-02T17:11:00Z |
| 7730439 | 0 | 5.03 | 3.70 | 5.78 | 148 | 10.9 | 2026-07-02T21:10:00Z |
| 7730443 | 0 | 3.72 | 3.35 | 5.76 | 228 | 9.0 | 2026-07-03T22:25:00Z |
| 7730447 | 0 | 4.58 | 3.09 | 5.75 | 239 | 10.9 | 2026-07-02T15:11:00Z |
| 7730450 | 0 | 4.20 | 3.43 | 5.73 | 169 | 11.3 | 2026-07-03T21:04:00Z |
| 7730451 | 0 | 4.13 | 3.01 | 5.86 | 276 | 10.1 | 2026-07-03T18:51:00Z |
| 7730454 | 0 | 4.15 | 3.10 | 5.74 | 234 | 12.0 | 2026-07-03T22:43:00Z |
| 7730458 | 0 | 4.15 | 3.36 | 5.73 | 160 | 10.2 | 2026-07-02T22:51:00Z |
| 7730460 | 0 | 4.28 | 3.20 | 5.74 | 136 | 11.3 | 2026-07-02T21:38:00Z |
| 7730463 | 0 | 3.92 | 3.16 | 5.74 | 119 | 8.0 | 2026-07-02T23:31:00Z |
| 7730465 | 0 | 4.23 | 3.02 | 5.76 | 307 | 11.0 | 2026-07-02T22:07:00Z |
| 7730468 | 0 | 3.64 | 3.39 | 5.75 | 224 | 10.7 | 2026-07-02T17:57:00Z |
| 7730471 | 0 | 4.04 | 3.20 | 5.72 | 630 | 9.1 | 2026-07-02T16:12:00Z |
| 7730474 | 0 | 3.79 | 3.08 | 5.72 | 128 | 9.5 | 2026-07-02T21:41:00Z |
| 7730475 | 0 | 3.82 | 3.23 | 5.78 | 277 | 8.5 | 2026-07-02T15:05:00Z |
| 7730479 | 0 | 4.21 | 3.21 | 5.74 | 277 | 8.5 | 2026-07-03T16:53:00Z |
| 7730482 | 0 | 4.17 | 3.21 | 5.72 | 216 | 12.7 | 2026-07-02T22:14:00Z |
| 7730483 | 0 | 4.05 | 3.29 | 5.81 | 220 | 8.5 | 2026-07-02T19:57:00Z |
| 7730487 | 0 | 3.70 | 3.21 | 5.76 | 305 | 11.2 | 2026-07-02T19:37:00Z |
| 7730488 | 0 | 3.85 | 3.13 | 5.73 | 204 | 11.3 | 2026-07-03T20:30:00Z |
| 7730491 | 0 | 3.94 | 3.12 | 5.78 | 225 | 9.4 | 2026-07-03T20:47:00Z |
| 7730492 | 0 | 3.88 | 3.21 | 5.73 | 197 | 9.2 | 2026-07-03T17:40:00Z |
| 7730493 | 0 | 4.14 | 3.46 | 5.77 | 526 | 9.6 | 2026-07-04T18:18:00Z |
| 7730494 | 0 | 4.35 | 3.04 | 5.74 | 169 | 11.7 | 2026-07-03T15:46:00Z |
| 7730497 | 0 | 4.18 | 3.10 | 5.72 | 199 | 11.6 | 2026-07-04T15:28:00Z |
| 7730500 | 0 | 3.88 | 3.40 | 5.76 | 240 | 10.2 | 2026-07-04T17:21:00Z |
| 7730504 | 0 | 4.68 | 3.52 | 5.75 | 241 | 10.4 | 2026-07-04T16:38:00Z |
| 7730508 | 0 | 4.18 | 3.36 | 5.72 | 258 | 12.4 | 2026-07-04T23:02:00Z |
| 7730509 | 0 | 4.12 | 3.09 | 5.73 | 470 | 8.7 | 2026-07-03T23:44:00Z |
| 7730512 | 0 | 3.89 | 3.18 | 5.76 | 290 | 10.9 | 2026-07-03T20:43:00Z |
| 7730513 | 0 | 4.23 | 3.15 | 5.76 | 272 | 9.5 | 2026-07-04T16:32:00Z |
| 7730517 | 0 | 3.69 | 3.29 | 5.79 | 247 | 11.4 | 2026-07-03T19:48:00Z |
| 7730520 | 0 | 3.76 | 3.39 | 5.74 | 213 | 10.7 | 2026-07-03T19:36:00Z |
| 7730522 | 0 | 4.41 | 3.10 | 5.78 | 108 | 10.7 | 2026-07-03T16:49:00Z |
| 7730524 | 0 | 4.91 | 3.50 | 5.75 | 121 | 11.9 | 2026-07-03T15:34:00Z |
| 7730527 | 0 | 3.99 | 3.00 | 5.71 | 244 | 13.5 | 2026-07-03T15:10:00Z |
| 7730530 | 0 | 4.78 | 3.58 | 5.70 | 309 | 13.0 | 2026-07-03T17:11:00Z |
| 7730533 | 0 | 4.33 | 3.74 | 5.79 | 262 | 11.7 | 2026-07-03T17:58:00Z |
| 7730537 | 0 | 4.02 | 3.07 | 5.77 | 221 | 13.4 | 2026-07-03T15:18:00Z |
| 7730538 | 0 | 4.77 | 3.40 | 5.73 | 271 | 11.7 | 2026-07-03T16:58:00Z |
| 7730539 | 0 | 4.02 | 3.20 | 5.81 | 109 | 11.3 | 2026-07-03T18:44:00Z |
| 7730543 | 0 | 3.77 | 3.10 | 5.76 | 352 | 11.0 | 2026-07-03T16:29:00Z |
| 7730544 | 0 | 4.26 | 3.17 | 5.71 | 182 | 11.0 | 2026-07-03T22:39:00Z |
| 7730547 | 0 | 3.65 | 3.27 | 5.78 | 174 | 8.9 | 2026-07-03T18:35:00Z |
| 7730548 | 0 | 3.96 | 3.19 | 5.72 | 328 | 12.1 | 2026-07-03T18:58:00Z |
| 7730550 | 0 | 3.91 | 3.40 | 5.75 | 132 | 9.8 | 2026-07-04T23:30:00Z |

… (2,898 more rows in the original file)

## pickups.csv

[Open the file](inputs/pickups.csv) · CSV table, 276 KB

| LOAD\_NO | STOP\_SEQ | REV | STATUS | PICKUP\_DATE | PICKUP\_TIME | HAULER\_CD | PRODNO | PERMIT\_NO | TANK | SAMPLE\_ID | LBS | TEMP\_F | POSTED\_TS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418201 | 1 | 0 | A | 2026-07-01 | 06:24 | H31 | 3364 | VT-10424 | BT2 | 7730401 | 11073 | 36.7 | 2026-07-02 05:51:33 |
| 418201 | 2 | 0 | A | 2026-07-01 | 06:56 | H31 | 3048 | VT-10432 | BT1 | 7730402 | 13300 | 36.9 | 2026-07-02 08:37:54 |
| 418201 | 3 | 0 | A | 2026-07-01 | 07:46 | H31 | 2217 | VT-10467 | BT1 | 7730404 | 8226 | 36.6 | 2026-07-02 08:43:41 |
| 418201 | 4 | 0 | A | 2026-07-01 | 08:47 | H31 | 2502 | VT-10493 | BT1 | 7730408 | 5932 | 36.8 | 2026-07-02 09:59:57 |
| 418201 | 5 | 0 | A | 2026-07-01 | 09:41 | H31 | 3292 | VT-10524 | BT2 | 7730410 | 9278 | 36.2 | 2026-07-02 05:15:59 |
| 418202 | 1 | 0 | A | 2026-07-01 | 06:12 | H04 | 3082 | VT-10655 | BT1 | 7730414 | 16368 | 36.4 | 2026-07-02 06:20:43 |
| 418202 | 2 | 0 | A | 2026-07-01 | 07:11 | H04 | 2304 | VT-10693 | BT1 | 7730417 | 5938 | 36.4 | 2026-07-02 07:25:51 |
| 418202 | 3 | 0 | A | 2026-07-01 | 08:09 | H04 | 2961 | VT-10731 | BT1 | 7730421 | 8109 | 37.3 | 2026-07-02 09:44:28 |
| 418202 | 4 | 0 | A | 2026-07-01 | 08:54 | H04 | 3390 | VT-10745 | BT1 | 7730425 | 8270 | 37.8 | 2026-07-02 09:20:47 |
| 418203 | 1 | 0 | A | 2026-07-01 | 05:56 | H11 | 2214 | VT-10859 | BT1 | 7730428 | 8140 | 35.9 | 2026-07-02 09:11:04 |
| 418203 | 2 | 0 | A | 2026-07-01 | 06:37 | H11 | 3810 | VT-10897 | BT1 | 7730430 | 9960 | 36.4 | 2026-07-02 08:04:40 |
| 418203 | 3 | 0 | A | 2026-07-01 | 07:09 | H11 | 3592 | VT-10929 | BT1 | 7730431 | 8277 | 36.3 | 2026-07-02 05:43:45 |
| 418203 | 4 | 0 | A | 2026-07-01 | 08:04 | H11 | 3922 | VT-10939 | BT1 | 7730434 | 7123 | 35.4 | 2026-07-02 05:32:44 |
| 418203 | 5 | 0 | A | 2026-07-01 | 09:01 | H11 | 2591 | VT-10953 | BT2 | 7730435 | 11023 | 35.4 | 2026-07-02 07:47:48 |
| 418204 | 1 | 0 | A | 2026-07-01 | 05:03 | H17 | 2559 | VT-11075 | BT2 | 7730439 | 12365 | 36.3 | 2026-07-02 07:35:19 |
| 418204 | 2 | 0 | A | 2026-07-01 | 05:36 | H17 | 3589 | VT-11104 | BT2 | 7730443 | 10708 | 36.6 | 2026-07-02 07:36:19 |
| 418204 | 3 | 0 | A | 2026-07-01 | 06:07 | H17 | 3604 | VT-11107 | BT1 | 7730447 | 7938 | 37.5 | 2026-07-02 09:25:19 |
| 418204 | 4 | 0 | A | 2026-07-01 | 06:53 | H17 | 3290 | VT-11139 | BT2 | 7730450 | 10589 | 37.2 | 2026-07-02 09:48:11 |
| 418205 | 1 | 0 | A | 2026-07-01 | 06:12 | H17 | 2618 | VT-11276 | BT1 | 7730451 | 7486 | 36.1 | 2026-07-02 07:25:13 |
| 418205 | 2 | 0 | A | 2026-07-01 | 06:57 | H17 | 3343 | VT-11286 | BT1 | 7730454 | 6525 | 36.1 | 2026-07-02 08:47:17 |
| 418205 | 3 | 0 | A | 2026-07-01 | 07:55 | H17 | 2933 | VT-11316 | BT1 | 7730458 | 7499 | 37.5 | 2026-07-02 08:44:26 |
| 418205 | 4 | 0 | A | 2026-07-01 | 08:35 | H17 | 2370 | VT-11347 | BT1 | 7730460 | 13944 | 36.8 | 2026-07-02 08:44:21 |
| 418205 | 5 | 0 | A | 2026-07-01 | 09:21 | H17 | 2938 | VT-11361 | BT1 | 7730463 | 6491 | 36.7 | 2026-07-02 11:11:37 |
| 418207 | 1 | 0 | A | 2026-07-01 | 05:56 | H23 | 2419 | NY-11513 | BT1 | 7730465 | 5605 | 35.9 | 2026-07-02 08:28:17 |
| 418207 | 2 | 0 | A | 2026-07-01 | 06:35 | H23 | 2200 | NY-11533 | BT1 | 7730468 | 17237 | 37.9 | 2026-07-02 11:26:09 |
| 418207 | 3 | 0 | A | 2026-07-01 | 07:08 | H23 | 2391 | NY-11556 | BT2 | 7730471 | 12833 | 38.9 | 2026-07-02 08:09:12 |
| 418207 | 4 | 0 | A | 2026-07-01 | 07:52 | H23 | 3493 | NY-11575 | BT1 | 7730474 | 9102 | 37.3 | 2026-07-02 06:39:25 |
| 418211 | 1 | 0 | A | 2026-07-01 | 06:39 | H31 | 3935 | VT-11762 | BT1 | 7730475 | 4353 | 35.6 | 2026-07-02 08:00:31 |
| 418211 | 2 | 0 | A | 2026-07-01 | 07:15 | H31 | 3361 | VT-11786 | BT1 | 7730479 | 5875 | 37.3 | 2026-07-02 10:53:24 |
| 418211 | 3 | 0 | A | 2026-07-01 | 07:59 | H31 | 3643 | VT-11793 | BT1 | 7730482 | 10356 | 36.8 | 2026-07-02 06:22:39 |
| 418211 | 4 | 0 | A | 2026-07-01 | 08:46 | H31 | 2775 | VT-11799 | BT1 | 7730483 | 13219 | 37.1 | 2026-07-02 09:00:00 |
| 418211 | 5 | 0 | A | 2026-07-01 | 14:57 | H31 | 2966 | NY-11840 | BT2 | 7730488 | 3727 | 35.9 | 2026-07-02 09:41:55 |
| 418215 | 1 | 0 | A | 2026-07-01 | 13:29 | H11 | 2922 | VT-11822 | BT1 | 7730487 | 49331 | 35.9 | 2026-07-02 10:30:24 |
| 418220 | 1 | 0 | A | 2026-07-01 | 13:42 | H23 | 2966 | NY-11840 | BT2 | 7730488 | 48103 | 36.0 | 2026-07-02 10:30:46 |
| 418227 | 1 | 0 | A | 2026-07-02 | 05:05 | H31 | 3916 | VT-10527 | BT1 | 7730491 | 8236 | 36.3 | 2026-07-03 05:19:25 |
| 418227 | 2 | 0 | A | 2026-07-02 | 06:01 | H31 | 3982 | VT-10558 | BT1 | 7730492 | 11676 | 37.6 | 2026-07-03 08:28:25 |
| 418227 | 3 | 0 | A | 2026-07-02 | 06:32 | H31 | 3055 | VT-10567 | BT1 | 7730493 | 9790 | 36.5 | 2026-07-03 09:29:43 |
| 418227 | 4 | 0 | A | 2026-07-02 | 07:34 | H31 | 3561 | VT-10605 | BT1 | 7730494 | 4493 | 36.4 | 2026-07-03 05:26:02 |
| 418227 | 5 | 0 | A | 2026-07-02 | 08:11 | H31 | 2780 | VT-10632 | BT1 | 7730497 | 5497 | 37.0 | 2026-07-03 07:58:07 |
| 418227 | 6 | 0 | A | 2026-07-02 | 14:56 | H31 | 2922 | VT-11822 | BT1 | 7730562 | 8132 | 37.3 | 2026-07-03 09:49:00 |
| 418232 | 1 | 0 | A | 2026-07-02 | 06:35 | H11 | 2875 | VT-10769 | BT1 | 7730500 | 3864 | 37.0 | 2026-07-03 11:52:11 |
| 418232 | 2 | 0 | A | 2026-07-02 | 07:34 | H11 | 3381 | VT-10787 | BT2 | 7730504 | 10851 | 36.2 | 2026-07-03 07:43:11 |
| 418232 | 2 | 1 | A | 2026-07-02 | 07:34 | H11 | 3381 | VT-10787 | BT2 | 7730504 | 11391 | 36.2 | 2026-07-06 07:43:11 |
| 418232 | 3 | 0 | A | 2026-07-02 | 08:26 | H11 | 3572 | VT-10819 | BT2 | 7730508 | 10743 | 37.0 | 2026-07-03 05:26:45 |
| 418232 | 4 | 0 | A | 2026-07-02 | 09:15 | H11 | 2875 | VT-10823 | BT1 | 7730509 | 14315 | 37.5 | 2026-07-03 05:22:23 |
| 418232 | 5 | 0 | A | 2026-07-02 | 10:04 | H11 | 3332 | VT-10834 | BT1 | 7730512 | 5504 | 37.0 | 2026-07-03 08:28:11 |
| 418233 | 1 | 0 | A | 2026-07-02 | 06:28 | H04 | 3838 | VT-10978 | BT2 | 7730513 | 10570 | 37.4 | 2026-07-03 05:35:08 |
| 418233 | 2 | 0 | A | 2026-07-02 | 07:23 | H04 | 3140 | VT-10991 | BT1 | 7730517 | 6816 | 35.9 | 2026-07-03 05:41:49 |
| 418233 | 3 | 0 | A | 2026-07-02 | 07:51 | H04 | 3317 | VT-11022 | BT1 | 7730520 | 10787 | 36.0 | 2026-07-03 05:55:39 |
| 418233 | 3 | 1 | A | 2026-07-02 | 07:51 | H04 | 3317 | VT-11022 | BT1 | 7730520 | 11057 | 36.0 | 2026-08-30 10:52:53 |
| 418233 | 4 | 0 | A | 2026-07-02 | 08:37 | H04 | 2256 | VT-11028 | BT1 | 7730522 | 7422 | 37.0 | 2026-07-03 07:30:47 |
| 418233 | 5 | 0 | A | 2026-07-02 | 09:21 | H04 | 2143 | VT-11048 | BT1 | 7730524 | 5765 | 37.0 | 2026-07-03 08:42:43 |
| 418236 | 1 | 0 | A | 2026-07-02 | 06:53 | H17 | 3803 | VT-11179 | BT1 | 7730527 | 5711 | 35.4 | 2026-07-03 11:48:35 |
| 418236 | 2 | 0 | A | 2026-07-02 | 07:27 | H17 | 2604 | VT-11194 | BT2 | 7730530 | 11308 | 37.5 | 2026-07-03 06:30:54 |
| 418236 | 3 | 0 | A | 2026-07-02 | 08:07 | H17 | 3253 | VT-11205 | BT2 | 7730533 | 13446 | 36.8 | 2026-07-03 10:34:08 |
| 418236 | 4 | 0 | A | 2026-07-02 | 08:50 | H17 | 2640 | VT-11229 | BT1 | 7730537 | 5920 | 36.2 | 2026-07-03 11:13:16 |
| 418236 | 5 | 0 | A | 2026-07-02 | 09:46 | H17 | 2319 | VT-11235 | BT2 | 7730538 | 13809 | 36.2 | 2026-07-03 06:42:44 |
| 418237 | 1 | 0 | A | 2026-07-02 | 05:46 | H23 | 2718 | NY-11379 | BT1 | 7730539 | 8038 | 37.5 | 2026-07-03 08:51:44 |
| 418237 | 2 | 0 | A | 2026-07-02 | 06:41 | H23 | 2517 | NY-11420 | BT1 | 7730543 | 7229 | 36.6 | 2026-07-03 07:32:03 |

… (3,028 more rows in the original file)

## plant\_receipts.csv

[Open the file](inputs/plant_receipts.csv) · CSV table, 53 KB

| LOAD\_NO | DELIV\_SEQ | PLANT\_CD | SCALE\_TICKET | RECEIVED\_TS | GROSS\_LBS | TARE\_LBS | NET\_LBS | DRUG\_TEST | STATUS |
|---|---|---|---|---|---|---|---|---|---|
| 418201 | 1 | SWN | SWN-61241 | 2026-07-01 12:03 | 78080 | 30400 | 47680 | NEG | A |
| 418202 | 1 | SWN | SWN-61246 | 2026-07-01 11:19 | 47720 | 27880 | 19840 | NEG | A |
| 418202 | 2 | VGN | VGN-28813 | 2026-07-01 12:54 | 46160 | 27360 | 18800 | NEG | A |
| 418203 | 1 | VGN | VGN-28815 | 2026-07-01 11:09 | 71340 | 26900 | 44440 | NEG | A |
| 418204 | 1 | SWN | SWN-61248 | 2026-07-01 08:20 | 68400 | 27060 | 41340 | NEG | A |
| 418205 | 1 | SWN | SWN-61253 | 2026-07-01 10:48 | 72560 | 30880 | 41680 | NEG | A |
| 418207 | 1 | MLN | MLN-40378 | 2026-07-01 09:06 | 73760 | 29000 | 44760 | NEG | A |
| 418211 | 1 | SWN | SWN-61259 | 2026-07-01 16:52 | 68760 | 31220 | 37540 | NEG | A |
| 418215 | 1 | SWN | SWN-61263 | 2026-07-01 15:40 | 76220 | 27060 | 49160 | NEG | A |
| 418220 | 1 | MLN | MLN-40381 | 2026-07-01 15:41 | 76780 | 28680 | 48100 | NEG | A |
| 418227 | 1 | SWN | SWN-61265 | 2026-07-02 17:25 | 77020 | 29080 | 47940 | NEG | A |
| 418232 | 1 | VGN | VGN-28816 | 2026-07-02 12:03 | 74540 | 28780 | 45760 | NEG | A |
| 418233 | 1 | SWN | SWN-61271 | 2026-07-02 11:46 | 72240 | 30580 | 41660 | NEG | A |
| 418236 | 1 | SWN | SWN-61277 | 2026-07-02 11:48 | 78240 | 28340 | 49900 | NEG | A |
| 418237 | 1 | VGN | VGN-28822 | 2026-07-02 10:47 | 70620 | 30120 | 40500 | NEG | A |
| 418240 | 1 | MLN | MLN-40383 | 2026-07-02 10:56 | 71740 | 30260 | 41480 | NEG | A |
| 418241 | 1 | VGN | VGN-28825 | 2026-07-02 15:50 | 72900 | 27540 | 45360 | NEG | A |
| 418247 | 1 | MLN | MLN-40388 | 2026-07-02 15:35 | 71820 | 29480 | 42340 | NEG | A |
| 418248 | 1 | SWN | SWN-61281 | 2026-07-03 11:25 | 74020 | 28220 | 45800 | NEG | A |
| 418249 | 1 | SWN | SWN-61283 | 2026-07-03 11:12 | 67140 | 28080 | 39060 | NEG | A |
| 418250 | 1 | VGN | VGN-28831 | 2026-07-03 09:11 | 75280 | 30620 | 44660 | NEG | A |
| 418254 | 1 | SWN | SWN-61284 | 2026-07-03 08:57 | 71120 | 30880 | 40240 | NEG | A |
| 418257 | 1 | SWN | SWN-61290 | 2026-07-03 10:55 | 72400 | 30440 | 41960 | NEG | A |
| 418259 | 1 | MLN | MLN-40389 | 2026-07-03 09:25 | 74400 | 30420 | 43980 | NEG | A |
| 418260 | 1 | SWN | SWN-61293 | 2026-07-03 07:59 | 60800 | 28000 | 32800 | NEG | A |
| 418263 | 1 | VGN | VGN-28835 | 2026-07-03 14:48 | 82240 | 30280 | 51960 | NEG | A |
| 418264 | 1 | MLN | MLN-40391 | 2026-07-03 15:37 | 73020 | 27060 | 45960 | NEG | A |
| 418268 | 1 | SWN | SWN-61295 | 2026-07-04 18:02 | 74860 | 27840 | 47020 | NEG | A |
| 418272 | 1 | VGN | VGN-28837 | 2026-07-04 08:45 | 70940 | 26920 | 44020 | NEG | A |
| 418274 | 1 | SWN | SWN-61300 | 2026-07-04 10:38 | 68760 | 27140 | 41620 | NEG | A |
| 418276 | 1 | SWN | SWN-61304 | 2026-07-04 10:05 | 77840 | 29760 | 48080 | NEG | A |
| 418279 | 1 | MLN | MLN-40397 | 2026-07-04 17:32 | 75200 | 29200 | 46000 | NEG | A |
| 418281 | 1 | MLN | MLN-40403 | 2026-07-04 10:55 | 45920 | 30700 | 15220 | NEG | A |
| 418281 | 2 | VGN | VGN-28840 | 2026-07-04 12:30 | 57400 | 30480 | 26920 | NEG | A |
| 418283 | 1 | VGN | VGN-28845 | 2026-07-04 16:24 | 73800 | 27700 | 46100 | NEG | A |
| 418292 | 1 | MLN | MLN-40408 | 2026-07-04 15:11 | 73740 | 29080 | 44660 | NEG | A |
| 418294 | 1 | SWN | SWN-61306 | 2026-07-05 09:05 | 76500 | 30560 | 45940 | NEG | A |
| 418296 | 1 | SWN | SWN-61309 | 2026-07-05 09:12 | 66080 | 28460 | 37620 | NEG | A |
| 418297 | 1 | VGN | VGN-28847 | 2026-07-05 09:36 | 73020 | 28800 | 44220 | NEG | A |
| 418302 | 1 | SWN | SWN-61313 | 2026-07-05 07:28 | 70840 | 30220 | 40620 | NEG | A |
| 418307 | 1 | SWN | SWN-61315 | 2026-07-05 09:01 | 71980 | 30740 | 41240 | NEG | A |
| 418311 | 1 | MLN | MLN-40413 | 2026-07-05 10:46 | 74400 | 30920 | 43480 | NEG | A |
| 418316 | 1 | SWN | SWN-61317 | 2026-07-05 18:18 | 53740 | 30740 | 23000 | NEG | A |
| 418316 | 2 | VGN | VGN-28849 | 2026-07-05 19:53 | 43220 | 27520 | 15700 | NEG | A |
| 418317 | 1 | VGN | VGN-28852 | 2026-07-05 16:23 | 80420 | 31380 | 49040 | NEG | A |
| 418319 | 1 | MLN | MLN-40418 | 2026-07-05 15:25 | 76340 | 31300 | 45040 | NEG | A |
| 418323 | 1 | SWN | SWN-61322 | 2026-07-06 16:31 | 75660 | 29540 | 46120 | NEG | A |
| 418328 | 1 | VGN | VGN-28858 | 2026-07-06 09:41 | 72540 | 28000 | 44540 | NEG | A |
| 418333 | 1 | SWN | SWN-61323 | 2026-07-06 17:20 | 56060 | 31220 | 24840 | NEG | A |
| 418333 | 2 | VGN | VGN-28859 | 2026-07-06 18:55 | 48420 | 28740 | 19680 | NEG | A |
| 418335 | 1 | SWN | SWN-61326 | 2026-07-06 09:28 | 77480 | 27320 | 50160 | NEG | A |
| 418339 | 1 | MLN | MLN-40424 | 2026-07-06 08:42 | 71620 | 31000 | 40620 | NEG | A |
| 418341 | 1 | MLN | MLN-40428 | 2026-07-06 09:03 | 69700 | 28120 | 41580 | NEG | A |
| 418342 | 1 | VGN | VGN-28864 | 2026-07-06 16:52 | 79320 | 30920 | 48400 | NEG | A |
| 418346 | 1 | MLN | MLN-40431 | 2026-07-06 15:30 | 47580 | 27340 | 20240 | NEG | A |
| 418346 | 2 | VGN | VGN-28868 | 2026-07-06 17:05 | 53180 | 28760 | 24420 | NEG | A |
| 418356 | 1 | SWN | SWN-61328 | 2026-07-07 11:12 | 77040 | 31140 | 45900 | NEG | A |
| 418357 | 1 | SWN | SWN-61331 | 2026-07-07 09:06 | 67100 | 28400 | 38700 | NEG | A |
| 418360 | 1 | VGN | VGN-28873 | 2026-07-07 09:59 | 71880 | 27960 | 43920 | NEG | A |

… (776 more rows in the original file)

## producer\_master.xlsx

[Open the file](inputs/producer_master.xlsx) · Excel workbook, 25 KB

**Sheet: members**

| PRODNO | MEMBER\_NAME | MEMBER\_SINCE | MEMBER\_THRU |
|---|---|---|---|
| 2143 | Joes Pond Jerseys | 1982-07-01 |   |
| 2200 | Altona Flat Rock Farm | 1978-05-01 |   |
| 2214 | Crown Point Road Farms LLC | 1986-01-01 |   |
| 2217 | Pigeon Hill Farm | 1998-05-01 | 2026-07-31 |
| 2217 | Milton Crossing Farm | 2026-09-01 |   |
| 2256 | Danville Green Farm | 2002-05-01 |   |
| 2304 | Dead Creek Farms LLC | 1991-03-01 |   |
| 2319 | Chazy Landing Jerseys | 1994-04-01 |   |
| 2370 | Burke Center Dairy Farm Inc. | 1976-03-01 |   |
| 2391 | Beekmantown Dairy Farm Inc. | 1992-04-01 |   |
| 2419 | Mooers Forks Farm Partnership | 2000-07-01 |   |
| 2475 | Swanton Bend Family Farm | 1985-10-01 |   |
| 2502 | Stannard View Family Farm | 2021-01-01 |   |
| 2517 | Bangor Flats Holsteins LLC | 2005-01-01 |   |
| 2559 | Peacham Corner Jerseys | 2010-10-01 |   |
| 2565 | Highgate Cedar Farm Partnership | 1998-07-01 |   |
| 2591 | Sutton Ridge Family Farm | 1980-01-01 |   |
| 2604 | Lake Salem Jerseys | 1974-10-01 |   |
| 2618 | Rouses Point Road Farms LLC | 2009-10-01 |   |
| 2640 | Morgan Center Holsteins LLC | 2005-09-01 |   |
| 2718 | Salmon River Holsteins LLC | 1985-05-01 |   |
| 2775 | Georgia Shore Holsteins LLC | 1991-10-01 |   |
| 2780 | Lost Nation Family Farm | 2013-05-01 |   |
| 2875 | Snake Mountain Farm | 1991-10-01 |   |
| 2922 | Lincoln Corners Dairy LLC | 2007-04-01 |   |
| 2933 | Churubusco Farm | 1991-04-01 |   |
| 2938 | Trout River Farms LLC | 1998-10-01 |   |
| 2961 | Otter Bend Dairy LLC | 1993-09-01 |   |
| 2966 | Chateaugay Plains Dairy LLC | 2008-04-01 |   |
| 3037 | Moira Station Farm Partnership | 1975-03-01 |   |
| 3048 | Maple Run Dairy Farm Inc. | 2008-05-01 |   |
| 3055 | Cold Hollow Dairy LLC | 1981-04-01 |   |
| 3082 | Carman Brook Jerseys | 2017-07-01 |   |
| 3115 | Brushton Dairy LLC | 1979-07-01 |   |
| 3140 | Stevens River Holsteins LLC | 1987-04-01 | 2026-08-15 |
| 3188 | Alburgh Springs Dairy Farm Inc. | 1991-04-01 |   |
| 3253 | Holland Pond Jerseys | 1992-04-01 |   |
| 3290 | Brownington Farm Partnership | 2017-10-01 |   |
| 3292 | Fairfax Falls Jerseys | 1997-10-01 |   |
| 3314 | Berkshire Line Dairy Farm Inc. | 2005-03-01 |   |
| 3317 | Passumpsic Bend Farm | 1990-07-01 |   |
| 3332 | Potash Bay Holsteins LLC | 1981-03-01 |   |
| 3343 | Ellenburg Ridge Farm Partnership | 2001-04-01 |   |
| 3361 | Montgomery Notch Family Farm | 1977-10-01 |   |
| 3364 | Corliss Brook Farm Partnership | 1980-10-01 |   |
| 3381 | Weybridge Hill Jerseys | 1992-09-01 |   |
| 3390 | Lemon Fair Jerseys | 1981-05-01 |   |
| 3406 | Stevens River Next Generation LLC | 2026-08-16 |   |
| 3493 | Isle La Motte Dairy LLC | 1994-09-01 |   |
| 3502 | North Hero Farm Partnership | 2020-10-01 |   |
| 3561 | Tyler Branch Dairy Farm Inc. | 1993-04-01 |   |
| 3572 | Button Bay Farms LLC | 1994-03-01 |   |
| 3589 | Harveys Lake Holsteins LLC | 1996-09-01 |   |
| 3592 | Barton River Dairy LLC | 2015-10-01 |   |
| 3604 | Kirby Mountain Holsteins LLC | 2019-04-01 |   |
| 3606 | Deer River Dairy Farm Inc. | 1980-01-01 |   |
| 3643 | Bakersfield Family Farm | 1981-09-01 |   |
| 3664 | Hazens Notch Dairy LLC | 2026-09-14 |   |
| 3803 | Coventry Flats Dairy Farm Inc. | 1999-04-01 |   |

… (6 more rows in the original file)

**Sheet: member\_farms**

| PRODNO | PERMIT\_NO | FROM\_DATE | THRU\_DATE |
|---|---|---|---|
| 2143 | VT-11048 | 1982-07-01 |   |
| 2200 | NY-11533 | 1978-05-01 |   |
| 2214 | VT-10859 | 1986-01-01 |   |
| 2217 | VT-10467 | 1998-05-01 | 2026-07-31 |
| 2217 | VT-11808 | 2026-09-01 |   |
| 2256 | VT-11028 | 2002-05-01 |   |
| 2304 | VT-10693 | 1991-03-01 |   |
| 2319 | VT-11235 | 1994-04-01 |   |
| 2370 | VT-11347 | 1976-03-01 |   |
| 2391 | NY-11556 | 1992-04-01 |   |
| 2419 | NY-11513 | 2000-07-01 |   |
| 2475 | NY-11705 | 1985-10-01 |   |
| 2502 | VT-10493 | 2021-01-01 |   |
| 2517 | NY-11420 | 2005-01-01 |   |
| 2559 | VT-11075 | 2010-10-01 |   |
| 2565 | NY-11673 | 1998-07-01 |   |
| 2591 | VT-10953 | 1980-01-01 |   |
| 2604 | VT-11194 | 1974-10-01 |   |
| 2618 | VT-11276 | 2009-10-01 |   |
| 2640 | VT-11229 | 2005-09-01 |   |
| 2718 | NY-11379 | 1985-05-01 |   |
| 2775 | VT-11799 | 1991-10-01 |   |
| 2780 | VT-10632 | 2013-05-01 |   |
| 2875 | VT-10769 | 1991-10-01 |   |
| 2875 | VT-10823 | 2013-05-01 |   |
| 2922 | VT-11822 | 2007-04-01 |   |
| 2933 | VT-11316 | 1991-04-01 |   |
| 2938 | VT-11361 | 1998-10-01 |   |
| 2961 | VT-10731 | 1993-09-01 |   |
| 2966 | NY-11840 | 2008-04-01 |   |
| 3037 | NY-11436 | 1975-03-01 |   |
| 3048 | VT-10432 | 2008-05-01 |   |
| 3055 | VT-10567 | 1981-04-01 |   |
| 3082 | VT-10655 | 2017-07-01 |   |
| 3115 | NY-11454 | 1979-07-01 |   |
| 3140 | VT-10991 | 1987-04-01 | 2026-08-15 |
| 3188 | NY-11636 | 1991-04-01 |   |
| 3253 | VT-11205 | 1992-04-01 |   |
| 3290 | VT-11139 | 2017-10-01 |   |
| 3292 | VT-10524 | 1997-10-01 |   |
| 3314 | NY-11721 | 2005-03-01 |   |
| 3317 | VT-11022 | 1990-07-01 |   |
| 3332 | VT-10834 | 1981-03-01 |   |
| 3343 | VT-11286 | 2001-04-01 |   |
| 3361 | VT-11786 | 1977-10-01 |   |
| 3364 | VT-10424 | 1980-10-01 |   |
| 3381 | VT-10787 | 1992-09-01 |   |
| 3390 | VT-10745 | 1981-05-01 |   |
| 3406 | VT-10991 | 2026-08-16 |   |
| 3493 | NY-11575 | 1994-09-01 |   |
| 3502 | NY-11600 | 2020-10-01 |   |
| 3561 | VT-10605 | 1993-04-01 |   |
| 3572 | VT-10819 | 1994-03-01 |   |
| 3589 | VT-11104 | 1996-09-01 |   |
| 3592 | VT-10929 | 2015-10-01 |   |
| 3604 | VT-11107 | 2019-04-01 |   |
| 3606 | NY-11483 | 1980-01-01 |   |
| 3643 | VT-11793 | 1981-09-01 |   |
| 3664 | VT-11302 | 2026-09-14 |   |

… (7 more rows in the original file)

**Sheet: farms**

| PERMIT\_NO | FARM\_NAME | TOWN | COUNTY | STATE | DISTRICT | FIELD\_REP |
|---|---|---|---|---|---|---|
| NY-11379 | Salmon River Holsteins LLC | Mooers | Clinton | NY | D4 | FR-11 |
| NY-11420 | Bangor Flats Holsteins LLC | Altona | Clinton | NY | D4 | FR-11 |
| NY-11436 | Moira Station Farm Partnership | Altona | Clinton | NY | D1 | FR-02 |
| NY-11454 | Brushton Dairy LLC | Mooers | Clinton | NY | D4 | FR-11 |
| NY-11483 | Deer River Dairy Farm Inc. | Altona | Clinton | NY | D4 | FR-11 |
| NY-11513 | Mooers Forks Farm Partnership | Chazy | Clinton | NY | D4 | FR-11 |
| NY-11533 | Altona Flat Rock Farm | Chazy | Clinton | NY | D4 | FR-11 |
| NY-11556 | Beekmantown Dairy Farm Inc. | Chazy | Clinton | NY | D4 | FR-11 |
| NY-11575 | Isle La Motte Dairy LLC | Mooers | Clinton | NY | D4 | FR-11 |
| NY-11600 | North Hero Farm Partnership | Bangor | Franklin | NY | D4 | FR-11 |
| NY-11636 | Alburgh Springs Dairy Farm Inc. | Bangor | Franklin | NY | D4 | FR-11 |
| NY-11673 | Highgate Cedar Farm Partnership | Bangor | Franklin | NY | D4 | FR-11 |
| NY-11705 | Swanton Bend Family Farm | Burke | Franklin | NY | D4 | FR-11 |
| NY-11721 | Berkshire Line Dairy Farm Inc. | Moira | Franklin | NY | D4 | FR-11 |
| NY-11840 | Chateaugay Plains Dairy LLC | Chazy | Clinton | NY | D4 | FR-11 |
| VT-10424 | Corliss Brook Farm Partnership | Berkshire | Franklin | VT | D1 | FR-02 |
| VT-10432 | Maple Run Dairy Farm Inc. | St. Albans Town | Franklin | VT | D1 | FR-02 |
| VT-10467 | Pigeon Hill Farm | Enosburgh | Franklin | VT | D1 | FR-02 |
| VT-10493 | Stannard View Family Farm | Swanton | Franklin | VT | D1 | FR-02 |
| VT-10524 | Fairfax Falls Jerseys | Enosburgh | Franklin | VT | D1 | FR-02 |
| VT-10527 | Hungerford Farm | Berkshire | Franklin | VT | D1 | FR-02 |
| VT-10558 | Black Creek Holsteins LLC | Highgate | Franklin | VT | D1 | FR-02 |
| VT-10567 | Cold Hollow Dairy LLC | Fairfield | Franklin | VT | D1 | FR-02 |
| VT-10605 | Tyler Branch Dairy Farm Inc. | Enosburgh | Franklin | VT | D1 | FR-02 |
| VT-10632 | Lost Nation Family Farm | St. Albans Town | Franklin | VT | D1 | FR-02 |
| VT-10655 | Carman Brook Jerseys | Highgate | Franklin | VT | D1 | FR-02 |
| VT-10693 | Dead Creek Farms LLC | Enosburgh | Franklin | VT | D1 | FR-02 |
| VT-10731 | Otter Bend Farm &amp; Creamery | Swanton | Franklin | VT | D1 | FR-02 |
| VT-10745 | Lemon Fair Jerseys | Fairfield | Franklin | VT | D1 | FR-02 |
| VT-10769 | Snake Mountain Farm | Bridport | Addison | VT | D2 | FR-05 |
| VT-10787 | Weybridge Hill Jerseys | Addison | Addison | VT | D2 | FR-06 |
| VT-10819 | Button Bay Farms LLC | Bridport | Addison | VT | D2 | FR-05 |
| VT-10823 | Snake Mountain Dairy - Lower Barn | Shoreham | Addison | VT | D2 | FR-05 |
| VT-10834 | Potash Bay Holsteins LLC | Addison | Addison | VT | D2 | FR-05 |
| VT-10859 | Crown Point Road Farms LLC | Addison | Addison | VT | D2 | FR-05 |
| VT-10897 | Ledge Haven Holsteins LLC | Weybridge | Addison | VT | D2 | FR-05 |
| VT-10929 | Barton River Dairy LLC | Addison | Addison | VT | D2 | FR-05 |
| VT-10939 | Willoughby Gap Holsteins LLC | Bridport | Addison | VT | D2 | FR-05 |
| VT-10953 | Sutton Ridge Family Farm | Shoreham | Addison | VT | D2 | FR-05 |
| VT-10978 | Burke Hollow Holsteins LLC | Brownington | Orleans | VT | D3 | FR-07 |
| VT-10991 | Stevens River Holsteins LLC | Morgan | Orleans | VT | D3 | FR-07 |
| VT-11022 | Passumpsic Bend Farm | Coventry | Orleans | VT | D3 | FR-07 |
| VT-11028 | Danville Green Farm | Holland | Orleans | VT | D3 | FR-07 |
| VT-11048 | Joes Pond Jerseys | Brownington | Orleans | VT | D3 | FR-07 |
| VT-11075 | Peacham Corner Jerseys | Brownington | Orleans | VT | D3 | FR-07 |
| VT-11104 | Harveys Lake Holsteins LLC | Brownington | Orleans | VT | D3 | FR-07 |
| VT-11107 | Kirby Mountain Holsteins LLC | Brownington | Orleans | VT | D3 | FR-07 |
| VT-11139 | Brownington Farm Partnership | Barton | Orleans | VT | D3 | FR-07 |
| VT-11179 | Coventry Flats Dairy Farm Inc. | Sutton | Caledonia | VT | D5 | FR-09 |
| VT-11194 | Lake Salem Jerseys | Danville | Caledonia | VT | D5 | FR-09 |
| VT-11205 | Holland Pond Jerseys | Danville | Caledonia | VT | D5 | FR-09 |
| VT-11229 | Morgan Center Holsteins LLC | Danville | Caledonia | VT | D5 | FR-09 |
| VT-11235 | Chazy Landing Jerseys | Danville | Caledonia | VT | D5 | FR-09 |
| VT-11276 | Rouses Point Road Farms LLC | Burke | Caledonia | VT | D5 | FR-09 |
| VT-11286 | Ellenburg Ridge Farm Partnership | Peacham | Caledonia | VT | D5 | FR-09 |
| VT-11302 | Hazens Notch Dairy LLC | Westfield | Orleans | VT | D3 | FR-07 |
| VT-11316 | Churubusco Farm | Sutton | Caledonia | VT | D5 | FR-09 |
| VT-11347 | Burke Center Dairy Farm Inc. | Sutton | Caledonia | VT | D5 | FR-09 |
| VT-11361 | Trout River Farms LLC | Sutton | Caledonia | VT | D5 | FR-09 |

… (6 more rows in the original file)

**Sheet: farm\_changes**

| CHANGE\_NO | PERMIT\_NO | FIELD | OLD\_VALUE | NEW\_VALUE | EFFECTIVE | KEYED\_TS |
|---|---|---|---|---|---|---|
| 3311 | VT-10731 | FARM\_NAME | Otter Bend Dairy LLC | Otter Bend Farm &amp; Creamery | 2026-07-15 | 2026-07-13 10:10 |
| 3316 | VT-11793 | DISTRICT | D1 | D2 | 2026-08-16 | 2026-08-14 15:22 |
| 3321 | VT-11793 | FIELD\_REP | FR-02 | FR-05 | 2026-08-16 | 2026-08-14 15:22 |
| 3324 | VT-11179 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:00 |
| 3326 | VT-11179 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:00 |
| 3330 | VT-11194 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:01 |
| 3334 | VT-11194 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:01 |
| 3336 | VT-11205 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:02 |
| 3339 | VT-11205 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:02 |
| 3343 | VT-11229 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:03 |
| 3347 | VT-11229 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:04 |
| 3348 | VT-11235 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:05 |
| 3351 | VT-11235 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:05 |
| 3355 | VT-11276 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:06 |
| 3356 | VT-11276 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:06 |
| 3360 | VT-11286 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:07 |
| 3366 | VT-11286 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:08 |
| 3367 | VT-11316 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:09 |
| 3373 | VT-11316 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:09 |
| 3378 | VT-11347 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:10 |
| 3379 | VT-11347 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:11 |
| 3384 | VT-11361 | DISTRICT | D3 | D5 | 2026-09-01 | 2026-08-28 13:12 |
| 3388 | VT-11361 | FIELD\_REP | FR-07 | FR-09 | 2026-09-01 | 2026-08-28 13:12 |
| 3393 | NY-11436 | DISTRICT | D4 | D1 | 2026-08-01 | 2026-09-21 11:48 |
| 3397 | NY-11436 | FIELD\_REP | FR-11 | FR-02 | 2026-08-01 | 2026-09-21 11:48 |
| 3402 | VT-10787 | FIELD\_REP | FR-05 | FR-06 | 2026-09-14 | 2026-09-11 09:00 |

**Sheet: payees**

| PAYEE\_ID | PAYEE\_NAME | PAYEE\_TYPE | TIN | BANK\_ABA | BANK\_ACCT | REMIT\_TOWN |
|---|---|---|---|---|---|---|
| P50114 | Champlain Agricultural Credit, ACA | LENDER | 00-3665612 | 999036734 | 5669386680 | St. Johnsbury VT |
| P50119 | Missisquoi Savings Bank | LENDER | 00-2376775 | 999079899 | 2359376709 | Plattsburgh NY |
| P50127 | Adirondack Farm Finance Corp. | LENDER | 00-7199314 | 999044660 | 4202678842 | St. Johnsbury VT |
| P50137 | Pigeon Hill Land Holdings LLC | LANDLORD | 00-6622838 | 999077869 | 4998551204 | Plattsburgh NY |
| P50144 | Orleans County Farmland Trust | LANDLORD | 00-9246415 | 999076979 | 1612267212 | Swanton VT |
| P50150 | Northern Tier Dairy Equipment Leasing | EQUIP LEASE | 00-5841391 | 999049605 | 7830247599 | Swanton VT |
| P50158 | Corliss Brook Farm Partnership | MEMBER | 00-8666792 | 999059666 | 3860724883 | Swanton VT |
| P50165 | Maple Run Dairy Farm Inc. | MEMBER | 00-6120622 | 999027785 | 9197050759 | Malone NY |
| P50169 | Pigeon Hill Farm | MEMBER | 00-3926094 | 999090091 | 787228989 | Barton VT |
| P50175 | Stannard View Family Farm | MEMBER | 00-2960088 | 999035600 | 8005306069 | St. Johnsbury VT |
| P50182 | Fairfax Falls Jerseys | MEMBER | 932-45-8979 | 999064921 | 9031528995 | Plattsburgh NY |
| P50193 | Hungerford Farm | MEMBER | 00-6785190 | 999018489 | 1701249954 | St. Johnsbury VT |
| P50201 | Black Creek Holsteins LLC | MEMBER | 00-7498224 | 999018610 | 8704864241 | Plattsburgh NY |
| P50204 | Cold Hollow Dairy LLC | MEMBER | 00-5011725 | 999020637 | 6405542769 | Malone NY |
| P50215 | Tyler Branch Dairy Farm Inc. | MEMBER | 00-3792268 | 999089560 | 6853215369 | St. Johnsbury VT |
| P50220 | Lost Nation Family Farm | MEMBER | 995-26-5707 | 999090054 | 4030763791 | Swanton VT |
| P50224 | Carman Brook Jerseys | MEMBER | 00-1257161 | 999033016 | 7324434067 | Barton VT |
| P50232 | Dead Creek Farms LLC | MEMBER | 00-6488043 | 999095637 | 6097697995 | St. Johnsbury VT |
| P50238 | Otter Bend Dairy LLC | MEMBER | 00-4526927 | 999020534 | 3134809981 | Swanton VT |
| P50250 | Lemon Fair Jerseys | MEMBER | 00-2224248 | 999018842 | 5186409219 | Plattsburgh NY |
| P50257 | Snake Mountain Farm | MEMBER | 947-24-6185 | 999024986 | 8150366995 | Swanton VT |
| P50260 | Weybridge Hill Jerseys | MEMBER | 00-1027279 | 999017296 | 3277639701 | Enosburg Falls VT |
| P50269 | Button Bay Farms LLC | MEMBER | 00-1056857 | 999064770 | 124325050 | St. Johnsbury VT |
| P50275 | Potash Bay Holsteins LLC | MEMBER | 00-1124670 | 999045410 | 2410512123 | Swanton VT |
| P50282 | Crown Point Road Farms LLC | MEMBER | 00-6056442 | 999016275 | 4417608423 | Enosburg Falls VT |
| P50287 | Ledge Haven Holsteins LLC | MEMBER | 00-6502809 | 999093318 | 7340342661 | Swanton VT |
| P50295 | Barton River Dairy LLC | MEMBER | 00-2039783 | 999017761 | 2993058595 | Burlington VT |
| P50305 | Willoughby Gap Holsteins LLC | MEMBER | 00-9741775 | 999032487 | 4616434505 | Swanton VT |
| P50311 | Sutton Ridge Family Farm | MEMBER | 00-7576178 | 999043592 | 6029595745 | Swanton VT |
| P50315 | Burke Hollow Holsteins LLC | MEMBER | 00-3543749 | 999098554 | 6008752793 | Middlebury VT |
| P50325 | Stevens River Holsteins LLC | MEMBER | 00-2118516 | 999016005 | 2313324333 | St. Johnsbury VT |
| P50331 | Stevens River Next Generation LLC | MEMBER | 00-6441128 | 999045484 | 2840082096 | Barton VT |
| P50338 | Passumpsic Bend Farm | MEMBER | 00-3378559 | 999016209 | 9267509943 | Malone NY |
| P50348 | Danville Green Farm | MEMBER | 972-15-2339 | 999077097 | 9784846884 | Plattsburgh NY |
| P50350 | Joes Pond Jerseys | MEMBER | 00-8346647 | 999055761 | 5057537384 | Enosburg Falls VT |
| P50357 | Peacham Corner Jerseys | MEMBER | 935-23-5400 | 999033473 | 2639183564 | Middlebury VT |
| P50369 | Harveys Lake Holsteins LLC | MEMBER | 00-8017027 | 999045699 | 1931550128 | Malone NY |
| P50372 | Kirby Mountain Holsteins LLC | MEMBER | 00-7261235 | 999063160 | 5469108696 | Barton VT |
| P50381 | Brownington Farm Partnership | MEMBER | 976-34-1320 | 999025366 | 3811239057 | St. Johnsbury VT |
| P50389 | Coventry Flats Dairy Farm Inc. | MEMBER | 00-9207844 | 999014268 | 8839308369 | Plattsburgh NY |
| P50393 | Lake Salem Jerseys | MEMBER | 982-42-1018 | 999053332 | 6844032952 | Middlebury VT |
| P50403 | Holland Pond Jerseys | MEMBER | 986-10-7229 | 999098511 | 9629813448 | Swanton VT |
| P50409 | Morgan Center Holsteins LLC | MEMBER | 00-7462608 | 999097084 | 2681604190 | St. Johnsbury VT |
| P50416 | Chazy Landing Jerseys | MEMBER | 00-6504402 | 999040123 | 8170154559 | Swanton VT |
| P50424 | Rouses Point Road Farms LLC | MEMBER | 00-4936261 | 999035921 | 406529983 | St. Johnsbury VT |
| P50432 | Ellenburg Ridge Farm Partnership | MEMBER | 958-30-1910 | 999029286 | 8873723429 | Enosburg Falls VT |
| P50436 | Churubusco Farm | MEMBER | 938-36-2738 | 999026780 | 6168192790 | Middlebury VT |
| P50443 | Burke Center Dairy Farm Inc. | MEMBER | 00-7801465 | 999023618 | 4944847947 | Burlington VT |
| P50452 | Trout River Farms LLC | MEMBER | 00-2946018 | 999067687 | 1467365605 | Burlington VT |
| P50459 | Salmon River Holsteins LLC | MEMBER | 00-6739067 | 999026803 | 1918408396 | Barton VT |
| P50464 | Bangor Flats Holsteins LLC | MEMBER | 00-5451963 | 999019307 | 1801062760 | Enosburg Falls VT |
| P50474 | Moira Station Farm Partnership | MEMBER | 00-6545727 | 999035203 | 8473716918 | Barton VT |
| P50478 | Brushton Dairy LLC | MEMBER | 00-9841847 | 999090336 | 7514277071 | Barton VT |
| P50488 | Deer River Dairy Farm Inc. | MEMBER | 00-7371725 | 999066114 | 7755875862 | Swanton VT |
| P50495 | Mooers Forks Farm Partnership | MEMBER | 00-1511449 | 999095526 | 4298101372 | Swanton VT |
| P50500 | Altona Flat Rock Farm | MEMBER | 927-38-3503 | 999041175 | 8210409977 | Plattsburgh NY |
| P50504 | Beekmantown Dairy Farm Inc. | MEMBER | 00-6086997 | 999035202 | 1257466457 | Burlington VT |
| P50514 | Isle La Motte Dairy LLC | MEMBER | 00-5247981 | 999037074 | 4841535421 | Malone NY |
| P50523 | North Hero Farm Partnership | MEMBER | 994-49-9406 | 999040825 | 4268605686 | Plattsburgh NY |

… (13 more rows in the original file)

**Sheet: splits**

| SPLIT\_SET | PRODNO | EFF\_DATE | LINE | PAYEE\_ID | PCT | KEYED\_TS |
|---|---|---|---|---|---|---|
| 8886 | 2143 | 2024-11-01 | 1 | P50350 | 100 | 2024-11-03 10:51 |
| 8945 | 2200 | 2022-04-01 | 1 | P50500 | 100 | 2022-04-01 10:38 |
| 8854 | 2214 | 2021-01-01 | 1 | P50282 | 100 | 2021-01-01 09:45 |
| 8808 | 2217 | 2019-04-01 | 1 | P50169 | 70 | 2019-04-01 09:41 |
| 8808 | 2217 | 2019-04-01 | 2 | P50119 | 30 | 2019-04-01 09:41 |
| 8984 | 2217 | 2026-09-01 | 1 | P50584 | 85 | 2026-08-26 10:00 |
| 8984 | 2217 | 2026-09-01 | 2 | P50114 | 15 | 2026-08-26 10:00 |
| 8882 | 2256 | 2019-04-01 | 1 | P50348 | 72.5 | 2019-04-05 09:30 |
| 8882 | 2256 | 2019-04-01 | 2 | P50119 | 20 | 2019-04-05 09:30 |
| 8882 | 2256 | 2019-04-01 | 3 | P50144 | 7.5 | 2019-04-05 09:30 |
| 8832 | 2304 | 2023-04-01 | 1 | P50232 | 100 | 2023-04-03 14:01 |
| 8915 | 2319 | 2020-11-01 | 1 | P50416 | 72.5 | 2020-11-02 12:16 |
| 8915 | 2319 | 2020-11-01 | 2 | P50114 | 20 | 2020-11-02 12:16 |
| 8915 | 2319 | 2020-11-01 | 3 | P50137 | 7.5 | 2020-11-02 12:16 |
| 8931 | 2370 | 2020-04-01 | 1 | P50443 | 100 | 2020-04-01 11:03 |
| 8947 | 2391 | 2021-11-01 | 1 | P50504 | 92 | 2021-11-05 09:49 |
| 8947 | 2391 | 2021-11-01 | 2 | P50119 | 8 | 2021-11-05 09:49 |
| 8944 | 2419 | 2021-11-01 | 1 | P50495 | 72.5 | 2021-11-02 11:52 |
| 8944 | 2419 | 2021-11-01 | 2 | P50127 | 20 | 2021-11-02 11:52 |
| 8944 | 2419 | 2021-11-01 | 3 | P50144 | 7.5 | 2021-11-02 11:52 |
| 8964 | 2475 | 2020-04-01 | 1 | P50540 | 77.5 | 2020-04-02 13:28 |
| 8964 | 2475 | 2020-04-01 | 2 | P50114 | 22.5 | 2020-04-02 13:28 |
| 8811 | 2502 | 2024-11-01 | 1 | P50175 | 100 | 2024-11-04 11:34 |
| 8937 | 2517 | 2024-04-01 | 1 | P50464 | 100 | 2024-04-01 11:52 |
| 8888 | 2559 | 2019-06-01 | 1 | P50357 | 72.5 | 2019-06-02 10:25 |
| 8888 | 2559 | 2019-06-01 | 2 | P50127 | 20 | 2019-06-02 10:25 |
| 8888 | 2559 | 2019-06-01 | 3 | P50137 | 7.5 | 2019-06-02 10:25 |
| 8962 | 2565 | 2021-11-01 | 1 | P50536 | 77.5 | 2021-11-01 11:59 |
| 8962 | 2565 | 2021-11-01 | 2 | P50127 | 22.5 | 2021-11-01 11:59 |
| 8865 | 2591 | 2024-06-01 | 1 | P50311 | 100 | 2024-06-04 13:37 |
| 8905 | 2604 | 2025-06-01 | 1 | P50393 | 100 | 2025-06-03 12:41 |
| 8919 | 2618 | 2023-04-01 | 1 | P50424 | 87.5 | 2023-04-04 09:59 |
| 8919 | 2618 | 2023-04-01 | 2 | P50114 | 12.5 | 2023-04-04 09:59 |
| 8910 | 2640 | 2025-11-01 | 1 | P50409 | 75 | 2025-11-03 13:06 |
| 8910 | 2640 | 2025-11-01 | 2 | P50119 | 25 | 2025-11-03 13:06 |
| 8934 | 2718 | 2023-06-01 | 1 | P50459 | 100 | 2023-06-01 10:40 |
| 8935 | 2718 | 2026-07-16 | 1 | P50459 | 60 | 2026-08-20 11:27 |
| 8935 | 2718 | 2026-07-16 | 2 | P50127 | 40 | 2026-08-20 11:27 |
| 8982 | 2775 | 2025-06-01 | 1 | P50579 | 92 | 2025-06-05 14:14 |
| 8982 | 2775 | 2025-06-01 | 2 | P50114 | 8 | 2025-06-05 14:14 |
| 8827 | 2780 | 2021-04-01 | 1 | P50220 | 100 | 2021-04-03 12:17 |
| 8842 | 2875 | 2024-11-01 | 1 | P50257 | 33.33 | 2024-11-02 10:17 |
| 8842 | 2875 | 2024-11-01 | 2 | P50114 | 33.33 | 2024-11-02 10:17 |
| 8842 | 2875 | 2024-11-01 | 3 | P50137 | 33.33 | 2024-11-02 10:17 |
| 8987 | 2922 | 2021-01-01 | 1 | P50589 | 100 | 2021-01-01 10:52 |
| 8927 | 2933 | 2019-04-01 | 1 | P50436 | 100 | 2019-04-05 12:43 |
| 8933 | 2938 | 2021-06-01 | 1 | P50452 | 90 | 2021-06-01 14:11 |
| 8933 | 2938 | 2021-06-01 | 2 | P50119 | 10 | 2021-06-01 14:11 |
| 8835 | 2961 | 2024-11-01 | 1 | P50238 | 100 | 2024-11-03 09:51 |
| 8991 | 2966 | 2024-01-01 | 1 | P50595 | 100 | 2024-01-02 11:22 |
| 8939 | 3037 | 2021-06-01 | 1 | P50474 | 100 | 2021-06-05 10:16 |
| 8805 | 3048 | 2023-06-01 | 1 | P50165 | 72.5 | 2023-06-02 09:19 |
| 8805 | 3048 | 2023-06-01 | 2 | P50114 | 20 | 2023-06-02 09:19 |
| 8805 | 3048 | 2023-06-01 | 3 | P50137 | 7.5 | 2023-06-02 09:19 |
| 8820 | 3055 | 2020-06-01 | 1 | P50204 | 50 | 2020-06-04 12:57 |
| 8820 | 3055 | 2020-06-01 | 2 | P50114 | 50 | 2020-06-04 12:57 |
| 8823 | 3055 | 2026-08-01 | 1 | P50204 | 33.33 | 2026-09-22 15:03 |
| 8823 | 3055 | 2026-08-01 | 2 | P50114 | 33.33 | 2026-09-22 15:03 |
| 8823 | 3055 | 2026-08-01 | 3 | P50137 | 33.33 | 2026-09-22 15:03 |

… (54 more rows in the original file)

## source\_volumes.csv

[Open the file](inputs/source_volumes.csv) · CSV table, 1 KB

| MONTH | PICKUP\_LINES | SAMPLES | LOADS | DELIVERIES | TICKETS\_CHANGED\_AFTER\_CUTOFF | SAMPLES\_RERUN\_AFTER\_CUTOFF | ACTIVE\_MEMBERS | ACTIVE\_PAYEES |
|---|---|---|---|---|---|---|---|---|
| 2025-10 | 59812 | 58051 | 15537 | 16562 | 712 | 160 | 3572 | 5124 |
| 2025-11 | 57990 | 56247 | 15068 | 16062 | 682 | 173 | 3571 | 5122 |
| 2025-12 | 60377 | 58678 | 15599 | 16628 | 764 | 150 | 3569 | 5120 |
| 2026-01 | 60641 | 58919 | 15653 | 16686 | 683 | 200 | 3565 | 5115 |
| 2026-02 | 55206 | 53614 | 14306 | 15250 | 621 | 156 | 3557 | 5109 |
| 2026-03 | 61918 | 60173 | 15991 | 17046 | 720 | 188 | 3554 | 5109 |
| 2026-04 | 60744 | 58941 | 15704 | 16740 | 658 | 156 | 3553 | 5106 |
| 2026-05 | 63155 | 61376 | 16390 | 17471 | 780 | 196 | 3548 | 5114 |
| 2026-06 | 61020 | 59185 | 15757 | 16796 | 697 | 198 | 3541 | 5096 |
| 2026-07 | 61487 | 59760 | 15881 | 16929 | 767 | 158 | 3541 | 5108 |
| 2026-08 | 61306 | 59507 | 15835 | 16880 | 760 | 192 | 3537 | 5105 |
| 2026-09 | 58731 | 57026 | 15170 | 16171 | 752 | 148 | 3533 | 5097 |

## standing\_questions\_v3.docx

[Open the file](inputs/standing_questions_v3.docx) · Word document, 37 KB

#### Milk warehouse: standing questions

Lisa Hunter, Analytics. Version 3, October 8, 2026. These are the questions people ask every month. The warehouse has to answer them without anybody building a side spreadsheet.

For the pilot, run them on the Northern pool extract (pickups July 1 to September 30, 2026). "Now" means the latest of everything in the extract, taken October 9. Please use the tab names and columns below so I can drop the results next to what people have today. Whole pounds are fine for pounds, two decimals for component pounds, three for percents.

##### Q1. Pounds by field district

Asked by Joshua Butler. Farm pounds by district for July, August, September and the quarter, two ways: by the district each farm was in on the day of pickup, and by the district each farm is in now. Latest ticket weights.

**Columns:** District; July; August; September; Quarter (two blocks: district at pickup, district now).

##### Q2. Pool tests

Asked by Joshua Butler. Butterfat, protein and other solids tests for the pool by pickup month, pound-weighted. July and August as that month's own milk was first settled, and all three months as they stand now.

**Columns:** Month; basis (first settled / now); pounds; BF %; protein %; OS %.

##### Q3. Member settlement

Asked by Anita Jensen. (a) The August final as it went out, by member: August milk, PPAs on July milk, and the total, for pounds and the three component pounds. (b) What is already waiting to go on the September final as PPAs on July and August milk, same columns, as of the extract.

**Columns:** Member no.; member name; August pounds, BF, protein, OS; PPA pounds, BF, protein, OS; total pounds, BF, protein, OS.

##### Q4. Payee pounds

Asked by Anita Jensen. (a) The August final as it went out, by member and payee. (b) August pickups only, by member and payee, as they stand now.

**Columns:** Member no.; member name; payee ID; payee name; August pounds; PPA pounds; total pounds (for b: pounds only).

##### Q5. Over/short

Asked by Vincent Yang. Over/short for the quarter by hauler and, separately, by receiving plant.

**Columns:** Hauler or plant; loads; farm pounds; scale pounds; over/short pounds; over/short %.

##### Q6. Export cell count

Asked by Joshua Butler. Somatic cell count standing of every farm at September 30 for the export certificate. A farm is over when the geometric mean of the cell counts on its samples for the last three calendar months is above 400,000 per mL. A farm needs at least one sample in each of the three months, otherwise it is "not determined". The certificate is by farm (state dairy permit), whoever owns it. Use results as they stand now.

**Columns:** Permit no.; farm name; samples; geometric mean (000/mL, one decimal); standing (OK / over / not determined).

##### Q7. Members with no milk

Asked by Joshua Butler. Members active on September 30 with no milk picked up in September, as it stands now.

**Columns:** Member no.; member name; member since; last pickup date in the extract, if any.
