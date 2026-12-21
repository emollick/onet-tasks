# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## arroyo\_quote\_ADS-26-0317.pdf

[Open the file](inputs/arroyo_quote_ADS-26-0317.pdf) · PDF, 3 KB

```
Arroyo Data Systems
4410 Pacific Boulevard, Suite 210, Vernon, CA 90058
Quotation ADS-26-0317
Issued 28 January 2026. Valid to 27 February 2026.
To: San Pascual Foodservice Distributors, attn. Jerry Boudreaux
Item
Qty
Unit
Amount
All-flash shelf, 24 x 3.84 TB NVMe
1
$128,900
$128,900
Controller licence, all-flash tier, 3 years
1
$31,600
$31,600
Installation and online volume migration: DWDATA01,
DWDATA02, DWDATA03, DWDATA04
1
$11,400
$11,400
Support uplift, 24x7, 3 years
1
$14,500
$14,500
Total before tax
$186,400
Performance statement
Customers moving from the Performance tier to the all-flash tier see up to 60% less read wait on the
migrated volumes. Results depend on workload and are not guaranteed.
Terms
Five weeks from purchase order to delivery. Net 30. A 15% restocking charge applies to returned
hardware. Volumes not listed above stay on their present tier and can be added for $6,200 each,
subject to capacity.
Accepted for San Pascual Foodservice Distributors: ______________________ Date: ____________
```

## change\_requests.xlsx

[Open the file](inputs/change_requests.xlsx) · Excel workbook, 9 KB

**Sheet: Requests**

| Change board 19 February 2026: open requests touching the nightly warehouse batch |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Estimates and benefits are the requester's own. Compiled by Monique Vargas, 16 Feb 2026, 11:05 |   |   |   |   |   |   |   |   |
| Request | Raised | Requester | Change | Detail | Effort / cost | Needs | Requester's stated benefit | Requester's priority |
| CR-0412 | 2026-01-29 | Jerry Boudreaux | Upgrade warehouse data volumes to the all-flash tier | Arroyo quote ADS-26-0317. Five weeks from signed order to parts on site, then one Sunday window to move data. | \$186,400 capital | Purchase order by 27 Feb; one Sunday window | 35 to 45 minutes off the batch | High |
| CR-0415 | 2026-02-03 | Tariq Murray | Return tempdb to the server-local NVMe drives | The local drives are still fitted and empty (2 x 960 GB, mirrored). tempdb peaks at 410 GB. Instance restart needed. | 45 minutes, no cost | One Sunday window | Not measured. "Should help some of the big sorts." | Medium |
| CR-0416 | 2026-02-04 | Ravi Valdez | Raise worker slots from 4 to 8 | Scheduler setting only. | 10 minutes, no cost | Weekday | "Jobs spend more than an hour queueing. Up to half of that goes away." | High |
| CR-0418 | 2026-02-05 | Tariq Murray | Annual housekeeping: month boundaries to December 2027 | Add month boundaries 2026-02-01 to 2027-12-01 to pfEventMonth and rebuild FACT\_LINE\_EVENT and FACT\_CASE\_SCAN onto them. Both tables offline throughout. Carried over from the December list. Updated 16 Feb: QA rebuild of the rows past the last boundary took 3 h 25 min at the 13 Feb row counts; time … | 3 h 25 min, no cost | One Sunday window | None for the batch. No errors reported. | Low |
| CR-0419 | 2026-02-05 | Ravi Valdez | Rewrite A\_INV\_SNAPSHOT to load changes only | Longest job in the batch. Prototype in QA runs in 35% of the current time. | 56 developer hours | Wednesday release | "Takes about 80 minutes out of the batch." | High |
| CR-0421 | 2026-02-09 | Russell Lee | Hold the fleet telematics jobs until P\_BUYDESK has finished | Make P\_BUYDESK a predecessor of X\_FLEET\_PINGS. | 30 minutes, no cost | Weekday | Buy Desk goes first | High |
| CR-0422 | 2026-02-09 | Russell Lee | Start the nightly batch at 21:45 | Move the calendar start 45 minutes earlier. | 10 minutes, no cost | Weekday | 45 minutes | High |
| CR-0423 | 2026-02-11 | Ravi Valdez | Rewrite A\_PRICE\_WATERFALL to reprice changed lines only | Prototype in QA runs in half the current time on November data. Same output. | 34 developer hours | Wednesday release | "Halves one job. Nice to have." | Low |

**Sheet: Rules**

| No. | Rule |
|---|---|
| 1 | The board sits on Thursdays at 10:00. An approved change can go in from the next day. |
| 2 | Structural changes to fact tables, storage moves, and anything that restarts DWPRD01 go in a Sunday maintenance window and nowhere else. |
| 3 | A window is open from 00:00 to 06:00 by the wall clock. Receiving starts at 06:00 and needs the system. Work, including checks, must be finished by 05:30. |
| 4 | One change per production component per window, so that a fault can be traced to its cause. DWPRD01, its databases and its storage are one component. |
| 5 | Scheduler settings (slots, priorities, predecessors, start times) can be changed on any weekday. |
| 6 | Warehouse code is released on Wednesdays. |
| 7 | Quarter-end freeze: no production change of any kind from Monday 16 March to Sunday 5 April 2026. |
| 8 | Developer hours for batch work: 40 in total between this board and the freeze, then 60 a month from April. |
| 9 | Capital purchases over \$50,000 need the CIO's signature (Josiah Owens). |

**Sheet: Windows**

| Window (Sunday) | Opens | Closes | DWPRD01 | Other bookings |
|---|---|---|---|---|
| 2026-02-22 | 00:00 | 06:00 | Free |   |
| 2026-03-08 | 00:00 | 06:00 | Free | Vernon DC door controllers |
| 2026-04-12 | 00:00 | 06:00 | Free |   |
| 2026-04-26 | 00:00 | 06:00 | Free | ERP patch |
| 2026-05-10 | 00:00 | 06:00 | Free |   |
| 2026-05-24 | 00:00 | 06:00 | Free |   |
| 2026-06-07 | 00:00 | 06:00 | Free |   |
| 2026-06-21 | 00:00 | 06:00 | Free |   |

## file\_io\_weekly.csv

[Open the file](inputs/file_io_weekly.csv) · CSV table, 12 KB

| week\_starting | database\_name | logical\_file | physical\_path | volume | reads | avg\_read\_ms | writes | avg\_write\_ms |
|---|---|---|---|---|---|---|---|---|
| 2025-11-03 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 1918412 | 6.3 | 94184 | 4.1 |
| 2025-11-03 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 12649354 | 6.8 | 2958262 | 4.2 |
| 2025-11-03 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 11094348 | 6.5 | 2889100 | 4.2 |
| 2025-11-03 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7686753 | 6.5 | 6431943 | 4.2 |
| 2025-11-03 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 38364 | 1.9 | 5073608 | 1.5 |
| 2025-11-03 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2852282 | 0.5 | 3642724 | 0.9 |
| 2025-11-03 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2955043 | 0.5 | 3431948 | 0.9 |
| 2025-11-03 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2899265 | 0.5 | 3672715 | 0.9 |
| 2025-11-03 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2981988 | 0.5 | 3476051 | 0.9 |
| 2025-11-10 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2074113 | 6.4 | 86206 | 3.9 |
| 2025-11-10 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 11024723 | 6.3 | 2586068 | 4.2 |
| 2025-11-10 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 11386075 | 6.6 | 2612482 | 3.8 |
| 2025-11-10 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7838158 | 5.9 | 6903504 | 4.0 |
| 2025-11-10 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 40179 | 2.1 | 5460076 | 1.6 |
| 2025-11-10 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2738218 | 0.5 | 3733527 | 0.9 |
| 2025-11-10 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2957152 | 0.5 | 3726312 | 0.9 |
| 2025-11-10 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2847864 | 0.5 | 3570140 | 0.9 |
| 2025-11-10 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2849313 | 0.5 | 3601686 | 0.9 |
| 2025-11-17 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2181531 | 6.5 | 93299 | 4.0 |
| 2025-11-17 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 11473388 | 6.6 | 3058451 | 4.0 |
| 2025-11-17 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 11277600 | 6.5 | 2493001 | 4.2 |
| 2025-11-17 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7989763 | 6.3 | 7022628 | 4.3 |
| 2025-11-17 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 42064 | 2.2 | 4997970 | 1.6 |
| 2025-11-17 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2883593 | 0.5 | 3606248 | 0.9 |
| 2025-11-17 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2879502 | 0.5 | 3482914 | 0.9 |
| 2025-11-17 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2800339 | 0.5 | 3648084 | 0.9 |
| 2025-11-17 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2748690 | 0.5 | 3533506 | 1.0 |
| 2025-11-24 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2232669 | 6.6 | 89512 | 4.2 |
| 2025-11-24 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 11197987 | 6.6 | 3023461 | 3.9 |
| 2025-11-24 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 10876970 | 6.2 | 2714461 | 4.2 |
| 2025-11-24 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7590345 | 6.6 | 6701079 | 4.4 |
| 2025-11-24 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 38095 | 2.1 | 4816287 | 1.6 |
| 2025-11-24 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2862877 | 0.5 | 3711900 | 0.9 |
| 2025-11-24 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2834862 | 0.5 | 3163088 | 0.9 |
| 2025-11-24 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2830014 | 0.5 | 3453711 | 0.9 |
| 2025-11-24 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2991992 | 0.5 | 3588423 | 0.9 |
| 2025-12-01 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2094847 | 6.6 | 88937 | 4.1 |
| 2025-12-01 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 12333032 | 6.0 | 2831811 | 4.1 |
| 2025-12-01 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 11418038 | 6.4 | 2882264 | 4.1 |
| 2025-12-01 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7489972 | 5.8 | 6814343 | 4.3 |
| 2025-12-01 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 41137 | 2.1 | 5107102 | 1.6 |
| 2025-12-01 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2858898 | 0.5 | 3793025 | 0.9 |
| 2025-12-01 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2881792 | 0.5 | 3519302 | 0.9 |
| 2025-12-01 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2980264 | 0.5 | 3753883 | 0.9 |
| 2025-12-01 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2875494 | 0.5 | 3482184 | 0.9 |
| 2025-12-08 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2117019 | 6.2 | 94896 | 4.0 |
| 2025-12-08 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 10995922 | 6.6 | 3089629 | 4.1 |
| 2025-12-08 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 10931457 | 6.3 | 2780708 | 4.1 |
| 2025-12-08 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7228982 | 6.0 | 6335708 | 4.1 |
| 2025-12-08 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 43547 | 2.2 | 5487275 | 1.6 |
| 2025-12-08 | tempdb | tempdev1 | D:\\TEMPDB\\tempdev1.ndf | local NVMe | 2825587 | 0.5 | 3667217 | 0.9 |
| 2025-12-08 | tempdb | tempdev2 | D:\\TEMPDB\\tempdev2.ndf | local NVMe | 2821136 | 0.5 | 3495832 | 0.9 |
| 2025-12-08 | tempdb | tempdev3 | D:\\TEMPDB\\tempdev3.ndf | local NVMe | 2838157 | 0.5 | 3731011 | 0.9 |
| 2025-12-08 | tempdb | tempdev4 | D:\\TEMPDB\\tempdev4.ndf | local NVMe | 2878508 | 0.5 | 3647546 | 0.9 |
| 2025-12-15 | NDW | NDW\_HIST\_01 | E:\\SQLDATA\\NDW\_HIST\_01.ndf | OLD\_SAN\_01 | 2025270 | 6.4 | 89125 | 4.2 |
| 2025-12-15 | NDW | NDW\_CURR\_01 | E:\\SQLDATA\\NDW\_CURR\_01.ndf | OLD\_SAN\_02 | 11801266 | 6.6 | 3067228 | 3.9 |
| 2025-12-15 | NDW | NDW\_CURR\_02 | F:\\SQLDATA\\NDW\_CURR\_02.ndf | OLD\_SAN\_03 | 10939586 | 6.1 | 2706324 | 3.9 |
| 2025-12-15 | NDW\_STAGE | NDW\_STAGE\_01 | F:\\SQLDATA\\NDW\_STAGE\_01.mdf | OLD\_SAN\_04 | 7424137 | 6.4 | 6584426 | 4.2 |
| 2025-12-15 | NDW | NDW\_LOG | L:\\SQLLOG\\NDW\_LOG.ldf | OLD\_SAN\_LOG | 38988 | 2.1 | 5071611 | 1.7 |

… (76 more rows in the original file)

## job\_run\_history.csv

[Open the file](inputs/job_run_history.csv) · CSV table, 448 KB

| run\_id | job\_id | job\_name | batch\_date | attempt | released\_utc | start\_utc | end\_utc | status | rows\_processed | message |
|---|---|---|---|---|---|---|---|---|---|---|
| 884121 | NX020 | X\_WMS\_SCANS | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:30:00Z | 2025-11-03T06:45:22Z | SUCCESS | 2308508 |   |
| 884122 | NX030 | X\_ERP\_PO | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:30:00Z | 2025-11-03T06:46:36Z | SUCCESS | 26730 |   |
| 884123 | NX040 | X\_ERP\_AP | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:30:00Z | 2025-11-03T06:43:46Z | SUCCESS | 14580 |   |
| 884124 | NX050 | X\_ERP\_ITEM | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:30:00Z | 2025-11-03T06:39:18Z | SUCCESS | 41257 |   |
| 884125 | NX060 | X\_ERP\_CUST | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:39:18Z | 2025-11-03T06:47:16Z | SUCCESS | 15511 |   |
| 884126 | NX070 | X\_ERP\_VENDOR | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:43:46Z | 2025-11-03T06:48:12Z | SUCCESS | 2310 |   |
| 884127 | NX080 | X\_PRICE\_BOOK | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:45:22Z | 2025-11-03T06:56:26Z | SUCCESS | 387517 |   |
| 884128 | NX090 | X\_WMS\_ONHAND | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:46:36Z | 2025-11-03T07:01:55Z | SUCCESS | 59246 |   |
| 884129 | NX100 | X\_GL\_DETAIL | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:47:16Z | 2025-11-03T06:59:23Z | SUCCESS | 36450 |   |
| 884130 | NX110 | X\_CREDIT\_MEMO | 2025-11-02 | 1 | 2025-11-03T06:30:00Z | 2025-11-03T06:48:12Z | 2025-11-03T06:52:47Z | SUCCESS | 3645 |   |
| 884131 | NX010 | X\_OMS\_ORDERS | 2025-11-02 | 1 | 2025-11-03T06:35:07Z | 2025-11-03T06:52:47Z | 2025-11-03T07:08:51Z | SUCCESS | 121500 | released by file watch: oms\_orders\_20251102.dat |
| 884132 | ND010 | D\_ITEM | 2025-11-02 | 1 | 2025-11-03T06:39:18Z | 2025-11-03T06:56:26Z | 2025-11-03T07:05:07Z | SUCCESS | 41296 |   |
| 884133 | ND020 | D\_CUSTOMER | 2025-11-02 | 1 | 2025-11-03T06:47:16Z | 2025-11-03T06:59:23Z | 2025-11-03T07:09:27Z | SUCCESS | 15464 |   |
| 884134 | ND030 | D\_VENDOR | 2025-11-02 | 1 | 2025-11-03T06:48:12Z | 2025-11-03T07:01:55Z | 2025-11-03T07:06:09Z | SUCCESS | 2320 |   |
| 884135 | NF070 | F\_GL | 2025-11-02 | 1 | 2025-11-03T06:59:23Z | 2025-11-03T07:05:07Z | 2025-11-03T07:20:34Z | SUCCESS | 36450 |   |
| 884136 | ND050 | D\_ITEM\_LOCATION | 2025-11-02 | 1 | 2025-11-03T07:05:07Z | 2025-11-03T07:06:09Z | 2025-11-03T07:15:02Z | SUCCESS | 58780 |   |
| 884137 | NF020 | F\_CASE\_SCAN | 2025-11-02 | 1 | 2025-11-03T07:05:07Z | 2025-11-03T07:08:51Z | 2025-11-03T07:38:37Z | SUCCESS | 1458005 |   |
| 884138 | NF030 | F\_PO\_RECEIPT | 2025-11-02 | 1 | 2025-11-03T07:06:09Z | 2025-11-03T07:09:27Z | 2025-11-03T07:41:29Z | SUCCESS | 26730 |   |
| 884139 | NF050 | F\_AP\_INVOICE | 2025-11-02 | 1 | 2025-11-03T07:06:09Z | 2025-11-03T07:15:02Z | 2025-11-03T07:34:00Z | SUCCESS | 14580 |   |
| 884140 | ND040 | D\_PRICE\_AGREEMENT | 2025-11-02 | 1 | 2025-11-03T07:09:27Z | 2025-11-03T07:20:34Z | 2025-11-03T07:33:09Z | SUCCESS | 387029 |   |
| 884141 | NF010 | F\_LINE\_EVENT | 2025-11-02 | 1 | 2025-11-03T07:09:27Z | 2025-11-03T07:33:09Z | 2025-11-03T08:10:06Z | SUCCESS | 2430008 |   |
| 884142 | NF060 | F\_CREDIT | 2025-11-02 | 1 | 2025-11-03T07:09:27Z | 2025-11-03T07:34:00Z | 2025-11-03T07:41:20Z | SUCCESS | 3645 |   |
| 884143 | NF040 | F\_ONHAND | 2025-11-02 | 1 | 2025-11-03T07:15:02Z | 2025-11-03T07:38:37Z | 2025-11-03T07:55:42Z | SUCCESS | 58769 |   |
| 884144 | NA070 | A\_GL\_BALANCE | 2025-11-02 | 1 | 2025-11-03T07:34:00Z | 2025-11-03T07:41:20Z | 2025-11-03T07:59:22Z | SUCCESS | 36450 |   |
| 884145 | NA020 | A\_FILL\_RATE | 2025-11-02 | 1 | 2025-11-03T07:38:37Z | 2025-11-03T07:41:29Z | 2025-11-03T07:48:20Z | SUCCESS | 8794 |   |
| 884146 | NA030 | A\_LANDED\_COST | 2025-11-02 | 1 | 2025-11-03T07:41:29Z | 2025-11-03T07:48:20Z | 2025-11-03T08:43:58Z | SUCCESS | 26730 |   |
| 884147 | NA050 | A\_INV\_SNAPSHOT | 2025-11-02 | 1 | 2025-11-03T07:55:42Z | 2025-11-03T07:55:42Z | 2025-11-03T09:24:04Z | SUCCESS | 5302275 |   |
| 884148 | NA010 | A\_ITEM\_DAY | 2025-11-02 | 1 | 2025-11-03T08:10:06Z | 2025-11-03T08:10:06Z | 2025-11-03T08:19:31Z | SUCCESS | 13644 |   |
| 884149 | NA060 | A\_CUST\_MARGIN | 2025-11-02 | 1 | 2025-11-03T08:10:06Z | 2025-11-03T08:10:06Z | 2025-11-03T08:49:59Z | SUCCESS | 121500 |   |
| 884150 | NM010 | M\_DEMAND\_SIGNAL | 2025-11-02 | 1 | 2025-11-03T08:19:31Z | 2025-11-03T08:19:31Z | 2025-11-03T09:19:44Z | SUCCESS | 13365 |   |
| 884151 | NA040 | A\_PRICE\_WATERFALL | 2025-11-02 | 1 | 2025-11-03T08:43:58Z | 2025-11-03T08:43:58Z | 2025-11-03T10:00:51Z | SUCCESS | 121500 |   |
| 884152 | NM030 | M\_SALES | 2025-11-02 | 1 | 2025-11-03T08:49:59Z | 2025-11-03T08:49:59Z | 2025-11-03T09:14:15Z | SUCCESS | 121500 |   |
| 884153 | NM040 | M\_FINANCE | 2025-11-02 | 1 | 2025-11-03T08:49:59Z | 2025-11-03T09:14:15Z | 2025-11-03T09:34:01Z | SUCCESS | 36450 |   |
| 884154 | NP030 | P\_SALES | 2025-11-02 | 1 | 2025-11-03T09:14:15Z | 2025-11-03T09:19:44Z | 2025-11-03T09:33:51Z | SUCCESS | 148423 |   |
| 884155 | NM050 | M\_INVENTORY | 2025-11-02 | 1 | 2025-11-03T09:24:04Z | 2025-11-03T09:24:04Z | 2025-11-03T09:42:55Z | SUCCESS | 58833 |   |
| 884156 | NP040 | P\_FINANCE | 2025-11-02 | 1 | 2025-11-03T09:34:01Z | 2025-11-03T09:34:01Z | 2025-11-03T09:45:21Z | SUCCESS | 22284 |   |
| 884157 | NP050 | P\_INVENTORY | 2025-11-02 | 1 | 2025-11-03T09:42:55Z | 2025-11-03T09:42:55Z | 2025-11-03T09:52:55Z | SUCCESS | 58949 |   |
| 884158 | NZ020 | Z\_LOG\_PURGE | 2025-11-02 | 1 | 2025-11-03T09:52:55Z | 2025-11-03T09:52:55Z | 2025-11-03T09:57:53Z | SUCCESS |   |   |
| 884159 | NM020 | M\_BUY\_SUGGEST | 2025-11-02 | 1 | 2025-11-03T10:00:51Z | 2025-11-03T10:00:51Z | 2025-11-03T10:40:21Z | SUCCESS | 13365 |   |
| 884160 | NP010 | C\_BUYDESK\_CHECKS | 2025-11-02 | 1 | 2025-11-03T10:40:21Z | 2025-11-03T10:40:21Z | 2025-11-03T10:48:24Z | SUCCESS | 37 |   |
| 884161 | NP020 | P\_BUYDESK | 2025-11-02 | 1 | 2025-11-03T10:48:24Z | 2025-11-03T10:48:24Z | 2025-11-03T11:04:48Z | SUCCESS | 61516 |   |
| 884162 | NZ010 | Z\_STATS\_UPDATE | 2025-11-02 | 1 | 2025-11-03T11:04:48Z | 2025-11-03T11:04:48Z | 2025-11-03T11:29:57Z | SUCCESS |   |   |
| 884163 | NX020 | X\_WMS\_SCANS | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:30:00Z | 2025-11-04T06:43:53Z | SUCCESS | 2114465 |   |
| 884164 | NX030 | X\_ERP\_PO | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:30:00Z | 2025-11-04T06:45:51Z | SUCCESS | 24483 |   |
| 884165 | NX040 | X\_ERP\_AP | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:30:00Z | 2025-11-04T06:43:26Z | SUCCESS | 13355 |   |
| 884166 | NX050 | X\_ERP\_ITEM | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:30:00Z | 2025-11-04T06:39:12Z | SUCCESS | 41231 |   |
| 884167 | NX060 | X\_ERP\_CUST | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:39:12Z | 2025-11-04T06:47:07Z | SUCCESS | 15462 |   |
| 884168 | NX070 | X\_ERP\_VENDOR | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:43:26Z | 2025-11-04T06:47:14Z | SUCCESS | 2306 |   |
| 884169 | NX080 | X\_PRICE\_BOOK | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:43:53Z | 2025-11-04T06:55:21Z | SUCCESS | 387350 |   |
| 884170 | NX090 | X\_WMS\_ONHAND | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:45:51Z | 2025-11-04T07:00:31Z | SUCCESS | 59031 |   |
| 884171 | NX100 | X\_GL\_DETAIL | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:47:07Z | 2025-11-04T06:58:03Z | SUCCESS | 33386 |   |
| 884172 | NX110 | X\_CREDIT\_MEMO | 2025-11-03 | 1 | 2025-11-04T06:30:00Z | 2025-11-04T06:47:14Z | 2025-11-04T06:52:16Z | SUCCESS | 3339 |   |
| 884173 | ND010 | D\_ITEM | 2025-11-03 | 1 | 2025-11-04T06:39:12Z | 2025-11-04T06:52:16Z | 2025-11-04T07:00:26Z | SUCCESS | 41053 |   |
| 884174 | NX010 | X\_OMS\_ORDERS | 2025-11-03 | 1 | 2025-11-04T06:42:42Z | 2025-11-04T06:55:21Z | 2025-11-04T07:10:34Z | SUCCESS | 111288 | released by file watch: oms\_orders\_20251103.dat |
| 884175 | ND020 | D\_CUSTOMER | 2025-11-03 | 1 | 2025-11-04T06:47:07Z | 2025-11-04T06:58:03Z | 2025-11-04T07:07:50Z | SUCCESS | 15510 |   |
| 884176 | ND030 | D\_VENDOR | 2025-11-03 | 1 | 2025-11-04T06:47:14Z | 2025-11-04T07:00:26Z | 2025-11-04T07:04:32Z | SUCCESS | 2307 |   |
| 884177 | NF070 | F\_GL | 2025-11-03 | 1 | 2025-11-04T06:58:03Z | 2025-11-04T07:00:31Z | 2025-11-04T07:16:00Z | SUCCESS | 33386 |   |
| 884178 | NF020 | F\_CASE\_SCAN | 2025-11-03 | 1 | 2025-11-04T07:00:26Z | 2025-11-04T07:04:32Z | 2025-11-04T07:30:12Z | SUCCESS | 1335452 |   |
| 884179 | ND050 | D\_ITEM\_LOCATION | 2025-11-03 | 1 | 2025-11-04T07:00:31Z | 2025-11-04T07:07:50Z | 2025-11-04T07:16:34Z | SUCCESS | 59170 |   |

… (3,822 more rows in the original file)

## nightly\_runbook.docx

[Open the file](inputs/nightly_runbook.docx) · Word document, 38 KB

San Pascual Foodservice Distributors, Enterprise Data. Version 3.4, 22 January 2026. Owner: Ravi Valdez. Database administration: Tariq Murray.

#### 1. What runs

NDW_NIGHTLY runs six nights a week, Sunday to Friday. The batch date is the calendar date on which the run starts, so the run that starts at 22:30 on Friday 13 February is batch date 2026-02-13 and is read on Saturday morning. There is no run on Saturday night. All order, warehouse, purchasing and finance sources close their day at 22:30. The order file arrives from the order system (OMS) a few minutes later and is picked up by a file watch.

The database server is DWPRD01: SQL Server 2019 Enterprise, one instance, 12 cores, 384 GB. The operational store and the warehouse share the instance.

#### 2. When it has to be ready

| Publish job | Read by                                              | Ready by (local) | Commitment                             |
|-------------|------------------------------------------------------|------------------|----------------------------------------|
| P_BUYDESK   | Produce and protein buyers, before the 04:00 market  | 03:45            | 95% of mornings in each calendar month |
| P_DISPATCH  | Fleet dispatch, driver-hours check before first gate | 05:00            | Every morning                          |
| P_INVENTORY | Receiving, all three buildings                       | 05:30            | 95% of mornings in each calendar month |
| P_SALES     | Field sales tablets                                  | 06:00            | 95% of mornings in each calendar month |
| P_FINANCE   | Controller's office                                  | 06:30            | 95% of mornings in each calendar month |

A morning counts as on time when the publish job finishes at or before the ready-by time. Reruns later in the day do not count.

#### 3. How the scheduler picks the next job

- A job is released when all its predecessors have finished and its clock time or file has arrived.

- The batch has a fixed number of worker slots, set in the calendar. Each running job holds one slot until it ends. A running job is never interrupted.

- When a slot is free, the released job with the lowest priority number starts. Ties go to the job released first, then to the lower job ID.

- There is no measurable delay between a slot coming free and the next job starting.

- A failed job is retried once, 120 seconds after it fails. It keeps its slot while it waits.

New jobs go in at priority 50 unless the requester asks for something else. Priority can be changed per job without a code release.

#### 4. Reading the logs

The scheduler writes job_run_history in UTC. The performance collector on the database server writes perf_by_job_night in local time, one row for each successful run of a job. Its fields:

| Field            | Meaning                                                                                           |
|------------------|---------------------------------------------------------------------------------------------------|
| elapsed_s        | Wall-clock seconds for the successful attempt. Equals the four columns that follow, added up.     |
| cpu_s            | Time on processor. Parallel work is already divided by the number of threads.                     |
| data_read_wait_s | Waiting for reads from NDW and NDW_STAGE data files. Divided by threads in the same way.          |
| tempdb_wait_s    | Waiting for reads and writes in tempdb: sorts, hash spills, temporary tables. Divided by threads. |
| other_wait_s     | Everything else: log writes, locks, network.                                                      |
| data_read_gb     | Physical reads from NDW and NDW_STAGE, in GB.                                                     |
| tempdb_gb        | Data written to tempdb, in GB.                                                                    |

file_io_weekly is a separate collection, from the file statistics in the engine, averaged over each Monday-to-Sunday week and covering daytime use as well as the batch.

#### 5. Job families

| Prefix | Work                                 |
|--------|--------------------------------------|
| X\_    | Extract from a source into NDW_STAGE |
| D\_    | Load a dimension                     |
| F\_    | Load a fact table                    |
| A\_    | Build an aggregate or snapshot       |
| M\_    | Build a data mart                    |
| C\_    | Checks before publishing             |
| P\_    | Publish to readers                   |
| Z\_    | Statistics and log housekeeping      |

#### 6. Open month

Late scans, short-ship corrections and credits can arrive for any day of the open month. A_ITEM_DAY and A_FILL_RATE therefore rebuild the open month each night. Days in closed months are not corrected in the warehouse; Finance books them as adjustments.

#### 7. Who to call

| Area                       | Name             |
|----------------------------|------------------|
| Batch and warehouse code   | Ravi Valdez      |
| Database                   | Tariq Murray     |
| Servers, storage, network  | Jerry Boudreaux  |
| Fleet telematics data      | Diana Esposito   |
| Order volumes and planning | Alice Montgomery |
| Change board               | Monique Vargas   |

## order\_volume\_forecast.xlsx

[Open the file](inputs/order_volume_forecast.xlsx) · Excel workbook, 7 KB

**Sheet: Weekly order lines**

| Order-line forecast, all three buildings |   |   |
|---|---|---|
| Sales planning, issued 12 Feb 2026. Order lines per week, Sunday to Friday order nights. Alice Montgomery |   |   |
| Week starting (Sunday) | Order lines | Note |
| 2026-02-15 | 752400 | Presidents' Day Monday, normal volume expected |
| 2026-02-22 | 750000 |   |
| 2026-03-01 | 770000 |   |
| 2026-03-08 | 773100 |   |
| 2026-03-15 | 776400 |   |
| 2026-03-22 | 771600 |   |
| 2026-03-29 | 784500 | Spring menus start 1 Apr |
| 2026-04-05 | 797600 | Easter Sunday 5 Apr |
| 2026-04-12 | 805000 |   |
| 2026-04-19 | 809200 |   |
| 2026-04-26 | 811200 |   |
| 2026-05-03 | 840500 | School and stadium contracts add volume from 1 May |
| 2026-05-10 | 841900 |   |
| 2026-05-17 | 854800 |   |
| 2026-05-24 | 847800 | Memorial Day 25 May |
| 2026-05-31 | 869700 |   |
| 2026-06-07 | 948300 | Hotels and venues stock up for World Cup, first LA match 12 Jun |
| 2026-06-14 | 953400 | World Cup |
| 2026-06-21 | 956500 | World Cup |
| 2026-06-28 | 957300 | World Cup. Last nights before end of quarter |
| Planning has been within 4% of actual for 11 of the last 12 weeks. |   |   |
| Weekly figures only. The split across the week follows the recent pattern. |   |   |
| Scans and line events follow order lines. |   |   |

**Sheet: Actuals by week**

| Week starting (Sunday) | Order lines |
|---|---|
| 2025-11-02 | 749240 |
| 2025-11-09 | 757197 |
| 2025-11-16 | 774699 |
| 2025-11-23 | 733626 |
| 2025-11-30 | 752544 |
| 2025-12-07 | 813313 |
| 2025-12-14 | 802011 |
| 2025-12-21 | 664971 |
| 2025-12-28 | 647917 |
| 2026-01-04 | 717652 |
| 2026-01-11 | 705513 |
| 2026-01-18 | 746439 |
| 2026-01-25 | 760652 |
| 2026-02-01 | 766682 |
| 2026-02-08 | 747056 |

## partition\_inventory.csv

[Open the file](inputs/partition_inventory.csv) · CSV table, 8 KB

| schema\_name | table\_name | index\_name | index\_type | partition\_scheme | partition\_function | range\_type | partition\_number | lower\_boundary | row\_count | used\_pages | compression | filegroup |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 1 |   | 0 | 0 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 2 | 2024-01-01 | 60039632 | 305412 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 3 | 2024-02-01 | 56548375 | 287653 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 4 | 2024-03-01 | 58945327 | 299845 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 5 | 2024-04-01 | 59120866 | 300738 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 6 | 2024-05-01 | 60927277 | 309927 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 7 | 2024-06-01 | 59485570 | 302594 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 8 | 2024-07-01 | 62552724 | 318196 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 9 | 2024-08-01 | 58252057 | 296319 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 10 | 2024-09-01 | 58654445 | 298366 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 11 | 2024-10-01 | 61180835 | 311217 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 12 | 2024-11-01 | 54972857 | 279638 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 13 | 2024-12-01 | 61682867 | 313771 | PAGE | FG\_HIST |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 14 | 2025-01-01 | 67182431 | 341746 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 15 | 2025-02-01 | 57071889 | 290316 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 16 | 2025-03-01 | 61523273 | 312959 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 17 | 2025-04-01 | 62904038 | 319983 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 18 | 2025-05-01 | 64587882 | 328548 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 19 | 2025-06-01 | 65705746 | 334235 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 20 | 2025-07-01 | 65909353 | 335270 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 21 | 2025-08-01 | 64994204 | 330615 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 22 | 2025-09-01 | 63732030 | 324195 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 23 | 2025-10-01 | 64074354 | 325936 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 24 | 2025-11-01 | 62233233 | 316571 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 25 | 2025-12-01 | 66890339 | 340261 | PAGE | FG\_CURR |
| dbo | FACT\_LINE\_EVENT | PK\_FACT\_LINE\_EVENT | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 26 | 2026-01-01 | 93666627 | 476467 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 1 |   | 0 | 0 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 2 | 2024-01-01 | 35103528 | 156789 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 3 | 2024-02-01 | 33265433 | 148580 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 4 | 2024-03-01 | 34751647 | 155218 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 5 | 2024-04-01 | 35045151 | 156529 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 6 | 2024-05-01 | 36238291 | 161858 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 7 | 2024-06-01 | 34336076 | 153362 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 8 | 2024-07-01 | 36139240 | 161415 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 9 | 2024-08-01 | 33665064 | 150365 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 10 | 2024-09-01 | 35784296 | 159830 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 11 | 2024-10-01 | 35984690 | 160725 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 12 | 2024-11-01 | 33174151 | 148172 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 13 | 2024-12-01 | 36606063 | 163501 | PAGE | FG\_HIST |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 14 | 2025-01-01 | 38391128 | 171474 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 15 | 2025-02-01 | 34688823 | 154937 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 16 | 2025-03-01 | 36416603 | 162654 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 17 | 2025-04-01 | 37057779 | 165518 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 18 | 2025-05-01 | 38010066 | 169772 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 19 | 2025-06-01 | 38358762 | 171329 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 20 | 2025-07-01 | 39064264 | 174480 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 21 | 2025-08-01 | 37760677 | 168658 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 22 | 2025-09-01 | 37083596 | 165633 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 23 | 2025-10-01 | 38275284 | 170956 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 24 | 2025-11-01 | 37339940 | 166778 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 25 | 2025-12-01 | 40134202 | 179259 | PAGE | FG\_CURR |
| dbo | FACT\_CASE\_SCAN | PK\_FACT\_CASE\_SCAN | CLUSTERED | psEventMonth | pfEventMonth | RIGHT | 26 | 2026-01-01 | 56199977 | 251017 | PAGE | FG\_CURR |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 2 | 2022-01-01 | 33028200 | 254063 | PAGE | FG\_HIST |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 3 | 2023-01-01 | 34129140 | 262531 | PAGE | FG\_HIST |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 4 | 2024-01-01 | 35230080 | 271000 | PAGE | FG\_HIST |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 5 | 2025-01-01 | 36331020 | 279469 | PAGE | FG\_CURR |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 6 | 2026-01-01 | 4573680 | 35182 | PAGE | FG\_CURR |
| dbo | FACT\_INVOICE\_LINE | CX\_FACT\_INVOICE\_LINE | CLUSTERED | psYear | pfYear | RIGHT | 7 | 2027-01-01 | 0 | 0 | PAGE | FG\_CURR |
| dbo | FACT\_PO\_RECEIPT | CX\_FACT\_PO\_RECEIPT | CLUSTERED | psYear | pfYear | RIGHT | 2 | 2022-01-01 | 7277400 | 55980 | PAGE | FG\_HIST |

… (5 more rows in the original file)

## perf\_by\_job\_night.csv

[Open the file](inputs/perf_by_job_night.csv) · CSV table, 362 KB

| batch\_date | job\_id | job\_name | start\_local | end\_local | elapsed\_s | cpu\_s | data\_read\_wait\_s | tempdb\_wait\_s | other\_wait\_s | data\_read\_gb | tempdb\_gb |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11-02 | NX020 | X\_WMS\_SCANS | 2025-11-02 22:30:00 | 2025-11-02 22:45:22 | 922 | 872 | 0 | 0 | 50 | 0.0 | 0.0 |
| 2025-11-02 | NX030 | X\_ERP\_PO | 2025-11-02 22:30:00 | 2025-11-02 22:46:36 | 996 | 954 | 0 | 0 | 42 | 0.0 | 0.0 |
| 2025-11-02 | NX040 | X\_ERP\_AP | 2025-11-02 22:30:00 | 2025-11-02 22:43:46 | 826 | 790 | 0 | 0 | 36 | 0.0 | 0.0 |
| 2025-11-02 | NX050 | X\_ERP\_ITEM | 2025-11-02 22:30:00 | 2025-11-02 22:39:18 | 558 | 541 | 0 | 0 | 17 | 0.0 | 0.0 |
| 2025-11-02 | NX060 | X\_ERP\_CUST | 2025-11-02 22:39:18 | 2025-11-02 22:47:16 | 478 | 447 | 0 | 0 | 31 | 0.0 | 0.0 |
| 2025-11-02 | NX070 | X\_ERP\_VENDOR | 2025-11-02 22:43:46 | 2025-11-02 22:48:12 | 266 | 252 | 0 | 0 | 14 | 0.0 | 0.0 |
| 2025-11-02 | NX080 | X\_PRICE\_BOOK | 2025-11-02 22:45:22 | 2025-11-02 22:56:26 | 664 | 643 | 0 | 0 | 21 | 0.0 | 0.0 |
| 2025-11-02 | NX090 | X\_WMS\_ONHAND | 2025-11-02 22:46:36 | 2025-11-02 23:01:55 | 919 | 882 | 0 | 0 | 37 | 0.0 | 0.0 |
| 2025-11-02 | NX100 | X\_GL\_DETAIL | 2025-11-02 22:47:16 | 2025-11-02 22:59:23 | 727 | 683 | 0 | 0 | 44 | 0.0 | 0.0 |
| 2025-11-02 | NX110 | X\_CREDIT\_MEMO | 2025-11-02 22:48:12 | 2025-11-02 22:52:47 | 275 | 265 | 0 | 0 | 10 | 0.0 | 0.0 |
| 2025-11-02 | NX010 | X\_OMS\_ORDERS | 2025-11-02 22:52:47 | 2025-11-02 23:08:51 | 964 | 906 | 0 | 0 | 58 | 0.0 | 0.0 |
| 2025-11-02 | ND010 | D\_ITEM | 2025-11-02 22:56:26 | 2025-11-02 23:05:07 | 521 | 494 | 0 | 0 | 27 | 0.0 | 0.0 |
| 2025-11-02 | ND020 | D\_CUSTOMER | 2025-11-02 22:59:23 | 2025-11-02 23:09:27 | 604 | 568 | 0 | 0 | 36 | 0.0 | 0.0 |
| 2025-11-02 | ND030 | D\_VENDOR | 2025-11-02 23:01:55 | 2025-11-02 23:06:09 | 254 | 238 | 0 | 0 | 16 | 0.0 | 0.0 |
| 2025-11-02 | NF070 | F\_GL | 2025-11-02 23:05:07 | 2025-11-02 23:20:34 | 927 | 734 | 150 | 0 | 43 | 15.4 | 0.0 |
| 2025-11-02 | ND050 | D\_ITEM\_LOCATION | 2025-11-02 23:06:09 | 2025-11-02 23:15:02 | 533 | 512 | 0 | 0 | 21 | 0.0 | 0.0 |
| 2025-11-02 | NF020 | F\_CASE\_SCAN | 2025-11-02 23:08:51 | 2025-11-02 23:38:37 | 1786 | 1468 | 257 | 0 | 61 | 26.0 | 0.0 |
| 2025-11-02 | NF030 | F\_PO\_RECEIPT | 2025-11-02 23:09:27 | 2025-11-02 23:41:29 | 1922 | 1284 | 585 | 0 | 53 | 59.6 | 0.0 |
| 2025-11-02 | NF050 | F\_AP\_INVOICE | 2025-11-02 23:15:02 | 2025-11-02 23:34:00 | 1138 | 913 | 157 | 0 | 68 | 16.2 | 0.0 |
| 2025-11-02 | ND040 | D\_PRICE\_AGREEMENT | 2025-11-02 23:20:34 | 2025-11-02 23:33:09 | 755 | 721 | 0 | 0 | 34 | 0.0 | 0.0 |
| 2025-11-02 | NF010 | F\_LINE\_EVENT | 2025-11-02 23:33:09 | 2025-11-03 00:10:06 | 2217 | 1803 | 348 | 0 | 66 | 34.7 | 0.0 |
| 2025-11-02 | NF060 | F\_CREDIT | 2025-11-02 23:34:00 | 2025-11-02 23:41:20 | 440 | 423 | 0 | 0 | 17 | 0.0 | 0.0 |
| 2025-11-02 | NF040 | F\_ONHAND | 2025-11-02 23:38:37 | 2025-11-02 23:55:42 | 1025 | 826 | 156 | 0 | 43 | 16.1 | 0.0 |
| 2025-11-02 | NA070 | A\_GL\_BALANCE | 2025-11-02 23:41:20 | 2025-11-02 23:59:22 | 1082 | 855 | 174 | 0 | 53 | 18.0 | 0.0 |
| 2025-11-02 | NA020 | A\_FILL\_RATE | 2025-11-02 23:41:29 | 2025-11-02 23:48:20 | 411 | 371 | 25 | 0 | 15 | 2.5 | 0.0 |
| 2025-11-02 | NA030 | A\_LANDED\_COST | 2025-11-02 23:48:20 | 2025-11-03 00:43:58 | 3338 | 2211 | 978 | 3 | 146 | 101.1 | 2.6 |
| 2025-11-02 | NA050 | A\_INV\_SNAPSHOT | 2025-11-02 23:55:42 | 2025-11-03 01:24:04 | 5302 | 4325 | 735 | 38 | 204 | 74.1 | 27.9 |
| 2025-11-02 | NA010 | A\_ITEM\_DAY | 2025-11-03 00:10:06 | 2025-11-03 00:19:31 | 565 | 503 | 41 | 0 | 21 | 4.1 | 0.0 |
| 2025-11-02 | NA060 | A\_CUST\_MARGIN | 2025-11-03 00:10:06 | 2025-11-03 00:49:59 | 2393 | 1823 | 465 | 27 | 78 | 47.3 | 20.7 |
| 2025-11-02 | NM010 | M\_DEMAND\_SIGNAL | 2025-11-03 00:19:31 | 2025-11-03 01:19:44 | 3613 | 3054 | 260 | 103 | 196 | 26.2 | 83.9 |
| 2025-11-02 | NA040 | A\_PRICE\_WATERFALL | 2025-11-03 00:43:58 | 2025-11-03 02:00:51 | 4613 | 3456 | 1032 | 2 | 123 | 106.1 | 1.8 |
| 2025-11-02 | NM030 | M\_SALES | 2025-11-03 00:49:59 | 2025-11-03 01:14:15 | 1456 | 1186 | 208 | 12 | 50 | 21.6 | 8.7 |
| 2025-11-02 | NM040 | M\_FINANCE | 2025-11-03 01:14:15 | 2025-11-03 01:34:01 | 1186 | 912 | 219 | 5 | 50 | 22.0 | 4.4 |
| 2025-11-02 | NP030 | P\_SALES | 2025-11-03 01:19:44 | 2025-11-03 01:33:51 | 847 | 802 | 0 | 0 | 45 | 0.0 | 0.0 |
| 2025-11-02 | NM050 | M\_INVENTORY | 2025-11-03 01:24:04 | 2025-11-03 01:42:55 | 1131 | 884 | 201 | 6 | 40 | 20.3 | 5.2 |
| 2025-11-02 | NP040 | P\_FINANCE | 2025-11-03 01:34:01 | 2025-11-03 01:45:21 | 680 | 657 | 0 | 0 | 23 | 0.0 | 0.0 |
| 2025-11-02 | NP050 | P\_INVENTORY | 2025-11-03 01:42:55 | 2025-11-03 01:52:55 | 600 | 561 | 0 | 0 | 39 | 0.0 | 0.0 |
| 2025-11-02 | NZ020 | Z\_LOG\_PURGE | 2025-11-03 01:52:55 | 2025-11-03 01:57:53 | 298 | 280 | 0 | 0 | 18 | 0.0 | 0.0 |
| 2025-11-02 | NM020 | M\_BUY\_SUGGEST | 2025-11-03 02:00:51 | 2025-11-03 02:40:21 | 2370 | 1975 | 270 | 28 | 97 | 27.1 | 22.8 |
| 2025-11-02 | NP010 | C\_BUYDESK\_CHECKS | 2025-11-03 02:40:21 | 2025-11-03 02:48:24 | 483 | 453 | 0 | 0 | 30 | 0.0 | 0.0 |
| 2025-11-02 | NP020 | P\_BUYDESK | 2025-11-03 02:48:24 | 2025-11-03 03:04:48 | 984 | 945 | 0 | 0 | 39 | 0.0 | 0.0 |
| 2025-11-02 | NZ010 | Z\_STATS\_UPDATE | 2025-11-03 03:04:48 | 2025-11-03 03:29:57 | 1509 | 1419 | 0 | 0 | 90 | 0.0 | 0.0 |
| 2025-11-03 | NX020 | X\_WMS\_SCANS | 2025-11-03 22:30:00 | 2025-11-03 22:43:53 | 833 | 782 | 0 | 0 | 51 | 0.0 | 0.0 |
| 2025-11-03 | NX030 | X\_ERP\_PO | 2025-11-03 22:30:00 | 2025-11-03 22:45:51 | 951 | 900 | 0 | 0 | 51 | 0.0 | 0.0 |
| 2025-11-03 | NX040 | X\_ERP\_AP | 2025-11-03 22:30:00 | 2025-11-03 22:43:26 | 806 | 753 | 0 | 0 | 53 | 0.0 | 0.0 |
| 2025-11-03 | NX050 | X\_ERP\_ITEM | 2025-11-03 22:30:00 | 2025-11-03 22:39:12 | 552 | 536 | 0 | 0 | 16 | 0.0 | 0.0 |
| 2025-11-03 | NX060 | X\_ERP\_CUST | 2025-11-03 22:39:12 | 2025-11-03 22:47:07 | 475 | 450 | 0 | 0 | 25 | 0.0 | 0.0 |
| 2025-11-03 | NX070 | X\_ERP\_VENDOR | 2025-11-03 22:43:26 | 2025-11-03 22:47:14 | 228 | 218 | 0 | 0 | 10 | 0.0 | 0.0 |
| 2025-11-03 | NX080 | X\_PRICE\_BOOK | 2025-11-03 22:43:53 | 2025-11-03 22:55:21 | 688 | 644 | 0 | 0 | 44 | 0.0 | 0.0 |
| 2025-11-03 | NX090 | X\_WMS\_ONHAND | 2025-11-03 22:45:51 | 2025-11-03 23:00:31 | 880 | 842 | 0 | 0 | 38 | 0.0 | 0.0 |
| 2025-11-03 | NX100 | X\_GL\_DETAIL | 2025-11-03 22:47:07 | 2025-11-03 22:58:03 | 656 | 618 | 0 | 0 | 38 | 0.0 | 0.0 |
| 2025-11-03 | NX110 | X\_CREDIT\_MEMO | 2025-11-03 22:47:14 | 2025-11-03 22:52:16 | 302 | 292 | 0 | 0 | 10 | 0.0 | 0.0 |
| 2025-11-03 | ND010 | D\_ITEM | 2025-11-03 22:52:16 | 2025-11-03 23:00:26 | 490 | 466 | 0 | 0 | 24 | 0.0 | 0.0 |
| 2025-11-03 | NX010 | X\_OMS\_ORDERS | 2025-11-03 22:55:21 | 2025-11-03 23:10:34 | 913 | 859 | 0 | 0 | 54 | 0.0 | 0.0 |
| 2025-11-03 | ND020 | D\_CUSTOMER | 2025-11-03 22:58:03 | 2025-11-03 23:07:50 | 587 | 562 | 0 | 0 | 25 | 0.0 | 0.0 |
| 2025-11-03 | ND030 | D\_VENDOR | 2025-11-03 23:00:26 | 2025-11-03 23:04:32 | 246 | 235 | 0 | 0 | 11 | 0.0 | 0.0 |
| 2025-11-03 | NF070 | F\_GL | 2025-11-03 23:00:31 | 2025-11-03 23:16:00 | 929 | 737 | 152 | 0 | 40 | 15.6 | 0.0 |
| 2025-11-03 | NF020 | F\_CASE\_SCAN | 2025-11-03 23:04:32 | 2025-11-03 23:30:12 | 1540 | 1209 | 249 | 0 | 82 | 25.0 | 0.0 |
| 2025-11-03 | ND050 | D\_ITEM\_LOCATION | 2025-11-03 23:07:50 | 2025-11-03 23:16:34 | 524 | 496 | 0 | 0 | 28 | 0.0 | 0.0 |

… (3,813 more rows in the original file)

## production\_change\_log.csv

[Open the file](inputs/production_change_log.csv) · CSV table, 2 KB

| change\_date | change\_no | component | description | implemented\_by | remarks |
|---|---|---|---|---|---|
| 2025-11-04 | CHG-25-1187 | NDW | Release 25.22: M\_FINANCE cost centre rollup | Ravi Valdez |   |
| 2025-11-11 | CHG-25-1190 | Corporate app servers | Monthly Windows updates incl. OMSAPP01/02, ERPWEB01. Restarts from 22:15 | Jerry Boudreaux | Standing change |
| 2025-11-12 | CHG-25-1194 | NDW | New report login for Deloitte interim audit | Tariq Murray | Read only |
| 2025-11-18 | CHG-25-1201 | NDW | Release 25.23: two columns added to D\_CUSTOMER | Ravi Valdez |   |
| 2025-12-02 | CHG-25-1222 | Network | Core switch firmware, Vernon DC | Jerry Boudreaux | Brief drop 22:41 |
| 2025-12-09 | CHG-25-1230 | Corporate app servers | Monthly Windows updates incl. OMSAPP01/02, ERPWEB01. Restarts from 22:15 | Jerry Boudreaux | Standing change |
| 2025-12-15 | CHG-25-1236 | Scheduler | NDW\_NIGHTLY worker slots 4 to 6, three-night trial | Ravi Valdez |   |
| 2025-12-18 | CHG-25-1237 | Scheduler | NDW\_NIGHTLY worker slots back to 4 | Ravi Valdez | End of trial |
| 2026-01-05 | CHG-26-0004 | NDW | Year roll: pfYear boundary 2027-01-01 added | Tariq Murray | FACT\_INVOICE\_LINE, FACT\_PO\_RECEIPT |
| 2026-01-10 | CHG-26-0011 | DWPRD01 storage | All database volumes moved from old SAN and server-local disk to new array. Instance restarted 05:10 Sunday | Jerry Boudreaux | NDW, NDW\_STAGE, tempdb, logs |
| 2026-01-13 | CHG-26-0014 | Corporate app servers | Monthly Windows updates incl. OMSAPP01/02, ERPWEB01. Restarts from 22:15 | Jerry Boudreaux | Standing change |
| 2026-01-14 | CHG-26-0016 | NDW | Release 26.01: label changes in P\_SALES | Ravi Valdez |   |
| 2026-01-19 | CHG-26-0021 | Scheduler | Fleet telematics jobs NX120, NM060, NM070, NP060 added, priority 10 | Ravi Valdez | Requested by D. Esposito |
| 2026-01-27 | CHG-26-0029 | DWPRD01 | Endpoint agent 7.3 upgrade, SQL folders excluded | Jerry Boudreaux |   |
| 2026-01-28 | CHG-26-0031 | NDW | Release 26.02: fill-rate rounding | Ravi Valdez |   |
| 2026-02-04 | CHG-26-0038 | NDW | Login for Alice Montgomery, planning schema | Tariq Murray | Read only |
| 2026-02-10 | CHG-26-0044 | Corporate app servers | Monthly Windows updates incl. OMSAPP01/02, ERPWEB01. Restarts from 22:15 | Jerry Boudreaux | Standing change |

## scheduler\_jobs.json

[Open the file](inputs/scheduler_jobs.json) · JSON data, 10 KB

```
{
 "scheduler": "Meridian Batch 11.4",
 "exported": "2026-02-16T08:12:40-08:00",
 "calendar": {
  "name": "NDW_NIGHTLY",
  "runs_on": [
   "SUN",
   "MON",
   "TUE",
   "WED",
   "THU",
   "FRI"
  ],
  "time_zone": "America/Los_Angeles"
 },
 "worker_slots": 4,
 "retry": {
  "max_attempts": 2,
  "delay_seconds": 120,
  "holds_slot": true
 },
 "jobs": [
  {
   "job_id": "NX010",
   "name": "X_OMS_ORDERS",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "file",
    "pattern": "oms_orders_YYYYMMDD.dat",
    "note": "OMS export after 22:30 order cut-off"
   }
  },
  {
   "job_id": "NX020",
   "name": "X_WMS_SCANS",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "WMS day cut-off 22:30"
   }
  },
  {
   "job_id": "NX030",
   "name": "X_ERP_PO",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX040",
   "name": "X_ERP_AP",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX050",
   "name": "X_ERP_ITEM",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX060",
   "name": "X_ERP_CUST",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX070",
   "name": "X_ERP_VENDOR",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX080",
   "name": "X_PRICE_BOOK",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "Price book published 22:30"
   }
  },
  {
   "job_id": "NX090",
   "name": "X_WMS_ONHAND",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "WMS day cut-off 22:30"
   }
  },
  {
   "job_id": "NX100",
   "name": "X_GL_DETAIL",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX110",
   "name": "X_CREDIT_MEMO",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "ERP day-end close posts 22:30"
   }
  },
  {
   "job_id": "NX120",
   "name": "X_FLEET_PINGS",
   "owner": "DW Load",
   "priority": 10,
   "predecessors": [],
   "release": {
    "type": "clock",
    "local_time": "22:30",
    "note": "Vendor API, data to 22:00"
   },
   "effective": "2026-01-19"
  },
  {
   "job_id": "ND010",
   "name": "D_ITEM",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "ND020",
   "name": "D_CUSTOMER",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX060"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "ND030",
   "name": "D_VENDOR",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX070"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "ND040",
   "name": "D_PRICE_AGREEMENT",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX080",
    "ND020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "ND050",
   "name": "D_ITEM_LOCATION",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "ND010",
    "NX090"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF010",
   "name": "F_LINE_EVENT",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX010",
    "NX020",
    "ND010",
    "ND020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF020",
   "name": "F_CASE_SCAN",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX020",
    "ND010"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF030",
   "name": "F_PO_RECEIPT",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX030",
    "ND030",
    "ND010"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF040",
   "name": "F_ONHAND",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX090",
    "ND050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF050",
   "name": "F_AP_INVOICE",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX040",
    "ND030"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF060",
   "name": "F_CREDIT",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX110",
    "ND020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NF070",
   "name": "F_GL",
   "owner": "DW Load",
   "priority": 50,
   "predecessors": [
    "NX100"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA010",
   "name": "A_ITEM_DAY",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF010"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA020",
   "name": "A_FILL_RATE",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA030",
   "name": "A_LANDED_COST",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF030",
    "NF050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA040",
   "name": "A_PRICE_WATERFALL",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NA030",
    "ND040"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA050",
   "name": "A_INV_SNAPSHOT",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF040",
    "NF030"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA060",
   "name": "A_CUST_MARGIN",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF010",
    "NF060",
    "ND040"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NA070",
   "name": "A_GL_BALANCE",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NF070",
    "NF050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM010",
   "name": "M_DEMAND_SIGNAL",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NA010",
    "ND050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM020",
   "name": "M_BUY_SUGGEST",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NM010",
    "NA040",
    "NF040"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM030",
   "name": "M_SALES",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NA060",
    "NA020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM040",
   "name": "M_FINANCE",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NA070",
    "NA060"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM050",
   "name": "M_INVENTORY",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NA050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NM060",
   "name": "M_FLEET_LOAD",
   "owner": "DW Build",
   "priority": 10,
   "predecessors": [
    "NX120"
   ],
   "release": {
    "type": "dependency"
   },
   "effective": "2026-01-19"
  },
  {
   "job_id": "NM070",
   "name": "M_DRIVER_HOURS",
   "owner": "DW Build",
   "priority": 10,
   "predecessors": [
    "NM060"
   ],
   "release": {
    "type": "dependency"
   },
   "effective": "2026-01-19"
  },
  {
   "job_id": "NP010",
   "name": "C_BUYDESK_CHECKS",
   "owner": "DW Build",
   "priority": 50,
   "predecessors": [
    "NM020"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NP020",
   "name": "P_BUYDESK",
   "owner": "DW Publish",
   "priority": 50,
   "predecessors": [
    "NP010"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NP030",
   "name": "P_SALES",
   "owner": "DW Publish",
   "priority": 50,
   "predecessors": [
    "NM030"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NP040",
   "name": "P_FINANCE",
   "owner": "DW Publish",
   "priority": 50,
   "predecessors": [
    "NM040"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NP050",
   "name": "P_INVENTORY",
   "owner": "DW Publish",
   "priority": 50,
   "predecessors": [
    "NM050"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NP060",
   "name": "P_DISPATCH",
   "owner": "DW Publish",
   "priority": 10,
   "predecessors": [
    "NM070"
   ],
   "release": {
    "type": "dependency"
   },
   "effective": "2026-01-19"
  },
  {
   "job_id": "NZ010",
   "name": "Z_STATS_UPDATE",
   "owner": "DBA",
   "priority": 80,
   "predecessors": [
    "NP020",
    "NP030"
   ],
   "release": {
    "type": "dependency"
   }
  },
  {
   "job_id": "NZ020",
   "name": "Z_LOG_PURGE",
   "owner": "DBA",
   "priority": 80,
   "predecessors": [
    "NP040",
    "NP050"
   ],
   "release": {
    "type": "dependency"
   }
  }
 ]
}
```

## storage\_review\_2026-02-11.pdf

[Open the file](inputs/storage_review_2026-02-11.pdf) · PDF, 50 KB

```
--- page 1 of 2 ---
Storage review after January cutover
Infrastructure, San Pascual Foodservice Distributors. 11 February 2026. Prepared by Jerry Boudreaux
for Josiah Owens and Margaret Fields.
Summary
The warehouse server moved to the new array on Saturday 10 January. The array is faster than what it
replaced. Average read time on the warehouse data volumes fell from 6.4 ms to 3.8 ms, and average
write time from 4.1 ms to 2.0 ms. The array has run at under 40% of rated throughput on every night
since. We see no storage fault behind the late reports.
We do see the warehouse reading more each night than it did in January. If the batch keeps asking for
more, the next step is the all-flash tier for the data volumes (CR-0412). Arroyo has held its price to 27
February.
Figure 1. Average read time, NDW and NDW_STAGE data files.
What moved
Our standard is that no production data stays on server-local disk, because local disk is outside array
snapshots and replication. All six warehouse volumes were therefore moved in one cutover. The
server-local NVMe drives were left in place.

--- page 2 of 2 ---
Appendix A. Volume layout, DWPRD01
Volume
Drive
Holds
Tier
Size
Share of array I/O, batch
hours
DWDATA01
R:
NDW history
Performance
6.0 TB
4%
DWDATA02
R:
NDW current
Performance
4.0 TB
27%
DWDATA03
R:
NDW current
Performance
4.0 TB
25%
DWDATA04
R:
NDW_STAGE
Performance
2.0 TB
19%
DWLOG01
V:
Transaction logs
Performance
0.5 TB
11%
DWTMP01
S:
tempdb
Capacity
0.6 TB
14%
Capacity tier: 7.2K drives behind shared cache. Performance tier: mixed-use SSD. The all-flash tier
quoted by Arroyo replaces the Performance tier for the volumes named in the quote.
Appendix B. Health checks
Check
Result
Path failover test, 17 Jan
Pass
Controller CPU, batch hours, peak
38%
Read cache hit rate
71%
Failed or predictive-fail drives
None
Host queue depth, peak
22 of 64
Firmware
Current as of 5 Jan
```

## warehouse\_procs.sql

[Open the file](inputs/warehouse_procs.sql) · SQL code, 8 KB

```
/* ============================================================================
   NDW build procedures, scripted from DWPRD01.NDW  2026-02-16 08:31  T.Murray
   Three build procedures and the two event tables.
   ============================================================================ */

CREATE TABLE dbo.FACT_LINE_EVENT
(
    OrderLineKey   bigint        NOT NULL,
    EventSeq       smallint      NOT NULL,
    EventDate      date          NOT NULL,   -- batch date of the order night
    EventTypeKey   smallint      NOT NULL,   -- pick, short, sub, load, deliver, credit ...
    ItemKey        int           NOT NULL,
    LocationKey    smallint      NOT NULL,
    CustomerKey    int           NOT NULL,
    Cases          decimal(9,2)  NULL,
    CatchWeightLb  decimal(9,3)  NULL,
    ExtAmount      decimal(12,4) NULL,
    LoadRunId      int           NOT NULL,
    CONSTRAINT PK_FACT_LINE_EVENT PRIMARY KEY CLUSTERED (OrderLineKey, EventSeq, EventDate)
) ON psEventMonth (EventDate) WITH (DATA_COMPRESSION = PAGE);
GO
CREATE TABLE dbo.FACT_CASE_SCAN
(
    ScanKey        bigint        NOT NULL,
    EventDate      date          NOT NULL,
    OrderLineKey   bigint        NOT NULL,
    ItemKey        int           NOT NULL,
    LocationKey    smallint      NOT NULL,
    ScanPoint      char(2)       NOT NULL,
    CasesScanned   smallint      NOT NULL,
    LoadRunId      int           NOT NULL,
    CONSTRAINT PK_FACT_CASE_SCAN PRIMARY KEY CLUSTERED (ScanKey, EventDate)
) ON psEventMonth (EventDate) WITH (DATA_COMPRESSION = PAGE);
GO

/* ---------------------------------------------------------------------------
   NA010  A_ITEM_DAY
   2023-08-14 RV  created
   2024-01-09 RV  read the open month by partition number, was a full scan
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_A_ITEM_DAY @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    TRUNCATE TABLE NDW_STAGE.wrk.ItemDay;

    INSERT NDW_STAGE.wrk.ItemDay WITH (TABLOCK)
           (ItemKey, LocationKey, EventDate, CasesOrdered, CasesShipped, CasesShort, CasesCredited, NetAmount)
    SELECT e.ItemKey, e.LocationKey, e.EventDate,
           SUM(CASE WHEN t.EventGroup = 'ORD' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'SHP' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'SHT' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'CRD' THEN e.Cases ELSE 0 END),
           SUM(e.ExtAmount * t.AmountSign)
    FROM   dbo.FACT_LINE_EVENT e
    JOIN   dbo.DIM_EVENT_TYPE  t ON t.EventTypeKey = e.EventTypeKey
    WHERE  $PARTITION.pfEventMonth(e.EventDate) = $PARTITION.pfEventMonth(@BatchDate)   -- open month
    GROUP BY e.ItemKey, e.LocationKey, e.EventDate;

    MERGE dbo.AGG_ITEM_DAY AS tgt
    USING NDW_STAGE.wrk.ItemDay AS src
       ON  tgt.EventDate = src.EventDate AND tgt.ItemKey = src.ItemKey AND tgt.LocationKey = src.LocationKey
    WHEN MATCHED THEN UPDATE SET
         CasesOrdered = src.CasesOrdered, CasesShipped = src.CasesShipped, CasesShort = src.CasesShort,
         CasesCredited = src.CasesCredited, NetAmount = src.NetAmount, UpdatedOn = SYSDATETIME()
    WHEN NOT MATCHED BY TARGET THEN
         INSERT (ItemKey, LocationKey, EventDate, CasesOrdered, CasesShipped, CasesShort, CasesCredited, NetAmount, UpdatedOn)
         VALUES (src.ItemKey, src.LocationKey, src.EventDate, src.CasesOrdered, src.CasesShipped, src.CasesShort,
                 src.CasesCredited, src.NetAmount, SYSDATETIME());

    EXEC etl.usp_LogRows @Job = 'NA010', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO

/* ---------------------------------------------------------------------------
   NA020  A_FILL_RATE      same open-month pattern as NA010
   2026-01-28 RV  26.02 fill rate rounds to one decimal
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_A_FILL_RATE @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    TRUNCATE TABLE NDW_STAGE.wrk.FillRate;

    INSERT NDW_STAGE.wrk.FillRate WITH (TABLOCK) (ItemKey, LocationKey, EventDate, CasesLoaded, CasesPicked, FillPct)
    SELECT s.ItemKey, s.LocationKey, s.EventDate,
           SUM(CASE WHEN s.ScanPoint = 'LD' THEN s.CasesScanned ELSE 0 END),
           SUM(CASE WHEN s.ScanPoint = 'PK' THEN s.CasesScanned ELSE 0 END),
           ROUND(100.0 * SUM(CASE WHEN s.ScanPoint = 'LD' THEN s.CasesScanned ELSE 0 END)
                 / NULLIF(SUM(CASE WHEN s.ScanPoint = 'PK' THEN s.CasesScanned ELSE 0 END), 0), 1)
    FROM   dbo.FACT_CASE_SCAN s
    WHERE  $PARTITION.pfEventMonth(s.EventDate) = $PARTITION.pfEventMonth(@BatchDate)
    GROUP BY s.ItemKey, s.LocationKey, s.EventDate;

    MERGE dbo.AGG_FILL_RATE AS tgt
    USING NDW_STAGE.wrk.FillRate AS src
       ON  tgt.EventDate = src.EventDate AND tgt.ItemKey = src.ItemKey AND tgt.LocationKey = src.LocationKey
    WHEN MATCHED THEN UPDATE SET CasesLoaded = src.CasesLoaded, CasesPicked = src.CasesPicked, FillPct = src.FillPct
    WHEN NOT MATCHED BY TARGET THEN
         INSERT (ItemKey, LocationKey, EventDate, CasesLoaded, CasesPicked, FillPct)
         VALUES (src.ItemKey, src.LocationKey, src.EventDate, src.CasesLoaded, src.CasesPicked, src.FillPct);

    EXEC etl.usp_LogRows @Job = 'NA020', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO

/* ---------------------------------------------------------------------------
   NM010  M_DEMAND_SIGNAL
   56-day history for every item, building and customer group ordered tonight:
   moving averages, weekday index, outlier trim.
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_M_DEMAND_SIGNAL @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    SELECT DISTINCT ItemKey, LocationKey, CustomerGroupKey
    INTO   #touched
    FROM   NDW_STAGE.oms.ORDER_LINE
    WHERE  BatchDate = @BatchDate;

    SELECT a.ItemKey, a.LocationKey, a.EventDate, a.CasesOrdered, a.CasesShort, c.CustomerGroupKey,
           c.ShareOfCases * a.CasesOrdered AS GroupCases
    INTO   #hist
    FROM   dbo.AGG_ITEM_DAY a
    JOIN   dbo.BRIDGE_ITEM_GROUP c ON c.ItemKey = a.ItemKey AND c.LocationKey = a.LocationKey
    JOIN   #touched t ON t.ItemKey = c.ItemKey AND t.LocationKey = c.LocationKey AND t.CustomerGroupKey = c.CustomerGroupKey
    WHERE  a.EventDate > DATEADD(DAY, -56, @BatchDate) AND a.EventDate <= @BatchDate;

    CREATE CLUSTERED INDEX cx ON #hist (ItemKey, LocationKey, CustomerGroupKey, EventDate);

    SELECT h.*,
           AVG(GroupCases)  OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 6  PRECEDING) AS Avg7,
           AVG(GroupCases)  OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 27 PRECEDING) AS Avg28,
           STDEV(GroupCases)OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 27 PRECEDING) AS Sd28,
           PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY GroupCases) OVER (PARTITION BY ItemKey, LocationKey, DATEPART(WEEKDAY, EventDate)) AS P90Wd
    INTO   #signal
    FROM   #hist h;

    DELETE d
    FROM   mart.DEMAND_SIGNAL d
    JOIN   (SELECT DISTINCT ItemKey, LocationKey FROM #touched) t ON t.ItemKey = d.ItemKey AND t.LocationKey = d.LocationKey;

    INSERT mart.DEMAND_SIGNAL WITH (TABLOCK) (ItemKey, LocationKey, SignalDate, BaseCases, PeakCases, WeekdayIndex, OutlierDays)
    SELECT ItemKey, LocationKey, @BatchDate,
           SUM(CASE WHEN EventDate = @BatchDate THEN Avg28 END),
           MAX(P90Wd),
           SUM(CASE WHEN EventDate = @BatchDate THEN Avg7 END) / NULLIF(SUM(CASE WHEN EventDate = @BatchDate THEN Avg28 END), 0),
           COUNT(DISTINCT CASE WHEN GroupCases > Avg28 + 3 * Sd28 THEN EventDate END)
    FROM   #signal
    GROUP BY ItemKey, LocationKey;

    EXEC etl.usp_LogRows @Job = 'NM010', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO
```
