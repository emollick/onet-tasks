# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cardinal\_Basin\_Service\_Report\_26-0217.pdf

[Open the file](inputs/Cardinal_Basin_Service_Report_26-0217.pdf) · PDF, 4 KB

```
Cardinal Basin Water Technologies   Service Report 26-0217
Page 1
Cardinal Basin Water Technologies
SERVICE REPORT No. 26-0217 Account: Tull Branch Energy Center Contact: Floyd Kennedy
Visit: Tuesday, February 10, 2026, 0900 to 1330. Representative: Ingrid Kelley Previous visit: January 13, 2026
Results
Test
Jan 13
Feb 10
Control range
Boiler pH
9.99
9.77
9.6 - 10.2
Boiler sp. conductance, uS/cm
120.0
56.0
80 - 160
Boiler phosphate, ppm PO4
11.6
5.1
8 - 15
Boiler silica, ppm
1.1
0.5
< 4
Boiler sodium, ppm
8.0
3.2
report
Feedwater pH
9.13
9.1
9.0 - 9.3
Feedwater D.O., ppb
4
3
< 7
Feedwater iron, ppb
7
6
< 15
Condensate cation cond., uS/cm
0.19
0.17
< 0.30
Condensate D.O., ppb
5.0
45.0
report
Condensate sodium, ppb
2.5
1.9
< 5
Phosphate product PC-4: day tank drawdown 3.2 in/day, pump stroke 45%, same as January. Pump catch check
was within 3% of curve. Product strength verified in our lab kit.
Comments
1. Boiler phosphate has fallen below range even though the feed rate has not changed. This is consistent with
phosphate hideout, which we see when firing is unsettled and tube surfaces run hot. The load swings and fan
limits in late January would do it. The phosphate is still in the boiler, deposited on the tubes, and should come back
into solution when load is reduced.
2. Boiler pH has drifted to the bottom of range along with the phosphate.
3. Conductivity is low. The boiler is being over-blown for the quality of your makeup and you can afford to run more
cycles.
4. Condensate hardness and sodium remain clean. No sign of cooling water getting in.
5. Condensate D.O. read high on both the meter and the ampoule. Deaerator is handling it. Will recheck the sample
cooler fittings next month.
Recommendations
a) Raise PC-4 pump stroke from 45% to 75% and hold until phosphate is above 10 ppm.
b) Reduce continuous blowdown from 3.2 to 2.0 klb/h to rebuild cycles. This will also save makeup water and
chemical.
c) Retest at the March visit (week of March 9).
Ingrid Kelley, Account Representative
Reviewed on site with: F. Kennedy
```

## DCS\_Event\_Journal\_Jan01-Feb11\_2026.csv

[Open the file](inputs/DCS_Event_Journal_Jan01-Feb11_2026.csv) · CSV table, 122 KB

| SEQ | TIME | NODE | TAG | DESCRIPTION | TYPE | STATE | VALUE | UNITS | PRI | USER |
|---|---|---|---|---|---|---|---|---|---|---|
| 184403 | 01/01/2026 03:00:26.069 | DPU7 | P-605A | DEMIN TRAIN A | SYS | STOP |   |   |   |   |
| 184404 | 01/01/2026 03:03:32.505 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184405 | 01/01/2026 03:51:00.172 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184406 | 01/01/2026 04:06:01.796 | DPU5 | XS-610 | CONVEYOR C-1 PLUG CHUTE | ALM | TRIP |   |   | 2 |   |
| 184407 | 01/01/2026 04:28:32.417 | DPU5 | XS-610 | CONVEYOR C-1 RUN | OPR | START |   |   |   | OPR2 |
| 184408 | 01/01/2026 04:34:33.903 | DPU2 | LSH-132 | MULTICLONE HOPPER 2 LEVEL HI | ALM | HI |   |   | 3 |   |
| 184409 | 01/01/2026 04:48:29.806 | DPU2 | LSH-132 | MULTICLONE HOPPER 2 LEVEL HI | RTN | NORM |   |   | 3 |   |
| 184410 | 01/01/2026 05:09:02.065 | HMI1 | SIC-150 | FEEDER MASTER BIAS | OPR | SETPT | 0 | % |   | OPR2 |
| 184411 | 01/01/2026 06:00:21.862 | DPU7 | P-605A | DEMIN TRAIN A | SYS | START |   |   |   |   |
| 184412 | 01/01/2026 06:00:45.887 | HMI1 | SYS | OPERATOR LOGON | SYS | LOGON |   |   |   | OPR1 |
| 184413 | 01/01/2026 06:20:19.233 | DPU2 | LSH-133 | MULTICLONE HOPPER 3 LEVEL HI | ALM | HI |   |   | 3 |   |
| 184414 | 01/01/2026 06:54:57.801 | DPU2 | LSH-133 | MULTICLONE HOPPER 3 LEVEL HI | RTN | NORM |   |   | 3 |   |
| 184415 | 01/01/2026 08:39:04.739 | HMI1 | FIC-131 | OVERFIRE AIR SP | OPR | SETPT | 31 | % |   | OPR1 |
| 184416 | 01/01/2026 09:01:22.770 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184417 | 01/01/2026 09:48:38.010 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184418 | 01/01/2026 12:00:54.208 | DPU7 | P-605A | DEMIN TRAIN A | SYS | STOP |   |   |   |   |
| 184419 | 01/01/2026 12:18:36.513 | DPU2 | XS-151 | FUEL FEEDER 1 NO FLOW | ALM | ALM |   |   | 2 |   |
| 184420 | 01/01/2026 12:30:40.517 | DPU2 | XS-151 | FUEL FEEDER 1 NO FLOW | RTN | NORM |   |   | 2 |   |
| 184421 | 01/01/2026 13:36:29.250 | HMI1 | SIC-150 | FEEDER MASTER BIAS | OPR | SETPT | 3 | % |   | OPR1 |
| 184422 | 01/01/2026 15:01:23.924 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184423 | 01/01/2026 15:18:47.077 | DPU6 | II-172 | ESP FIELD 2 SPARK RATE HI | ALM | HI | 64 | spm | 4 |   |
| 184424 | 01/01/2026 15:18:55.404 | DPU2 | LSH-133 | MULTICLONE HOPPER 3 LEVEL HI | ALM | HI |   |   | 3 |   |
| 184425 | 01/01/2026 15:27:44.602 | DPU6 | II-172 | ESP FIELD 2 SPARK RATE HI | RTN | NORM | 50 | spm | 4 |   |
| 184426 | 01/01/2026 15:42:01.148 | DPU2 | LSH-133 | MULTICLONE HOPPER 3 LEVEL HI | RTN | NORM |   |   | 3 |   |
| 184427 | 01/01/2026 15:48:48.610 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184428 | 01/01/2026 16:00:01.211 | DPU7 | P-605A | DEMIN TRAIN A | SYS | START |   |   |   |   |
| 184429 | 01/01/2026 18:03:04.388 | HMI1 | SYS | OPERATOR LOGON | SYS | LOGON |   |   |   | OPR2 |
| 184430 | 01/01/2026 20:44:30.069 | DPU2 | XS-152 | FUEL FEEDER 2 NO FLOW | ALM | ALM |   |   | 2 |   |
| 184431 | 01/01/2026 20:56:55.844 | DPU2 | XS-152 | FUEL FEEDER 2 NO FLOW | RTN | NORM |   |   | 2 |   |
| 184432 | 01/01/2026 21:00:10.904 | DPU7 | P-605A | DEMIN TRAIN A | SYS | STOP |   |   |   |   |
| 184433 | 01/01/2026 21:03:44.754 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184434 | 01/01/2026 21:47:33.172 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184435 | 01/02/2026 01:00:44.549 | DPU7 | P-605A | DEMIN TRAIN A | SYS | START |   |   |   |   |
| 184436 | 01/02/2026 01:40:40.762 | HMI1 | FIC-131 | OVERFIRE AIR SP | OPR | SETPT | 38 | % |   | OPR2 |
| 184437 | 01/02/2026 03:05:51.326 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184438 | 01/02/2026 03:52:43.828 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184439 | 01/02/2026 04:17:06.143 | DPU3 | AT-802 | STACK CO HI | ALM | HI | 261 | ppm | 3 |   |
| 184440 | 01/02/2026 04:24:27.391 | DPU3 | AT-802 | STACK CO HI | RTN | NORM | 235 | ppm | 3 |   |
| 184441 | 01/02/2026 04:29:36.666 | DPU5 | XS-630 | CONVEYOR C-3 PLUG CHUTE | ALM | TRIP |   |   | 2 |   |
| 184442 | 01/02/2026 04:44:44.642 | DPU5 | XS-630 | CONVEYOR C-3 RUN | OPR | START |   |   |   | OPR2 |
| 184443 | 01/02/2026 06:02:44.846 | HMI1 | SYS | OPERATOR LOGON | SYS | LOGON |   |   |   | OPR2 |
| 184444 | 01/02/2026 07:00:35.652 | DPU7 | P-605A | DEMIN TRAIN A | SYS | STOP |   |   |   |   |
| 184445 | 01/02/2026 07:06:18.967 | DPU5 | XS-630 | CONVEYOR C-3 PLUG CHUTE | ALM | TRIP |   |   | 2 |   |
| 184446 | 01/02/2026 07:13:14.860 | DPU5 | XS-630 | CONVEYOR C-3 RUN | OPR | START |   |   |   | OPR2 |
| 184447 | 01/02/2026 07:36:10.054 | HMI1 | SIC-155 | GRATE SPEED SP | OPR | SETPT | 15 | ft/h |   | OPR2 |
| 184448 | 01/02/2026 09:05:56.677 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184449 | 01/02/2026 09:54:01.548 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184450 | 01/02/2026 11:00:43.109 | DPU7 | P-605A | DEMIN TRAIN A | SYS | START |   |   |   |   |
| 184451 | 01/02/2026 11:33:23.076 | HMI1 | SIC-155 | GRATE SPEED SP | OPR | SETPT | 13 | ft/h |   | OPR2 |
| 184452 | 01/02/2026 13:56:47.051 | DPU5 | XS-630 | CONVEYOR C-3 PLUG CHUTE | ALM | TRIP |   |   | 2 |   |
| 184453 | 01/02/2026 14:01:35.487 | DPU5 | XS-630 | CONVEYOR C-3 RUN | OPR | START |   |   |   | OPR2 |
| 184454 | 01/02/2026 14:13:46.167 | DPU5 | XS-630 | CONVEYOR C-3 PLUG CHUTE | ALM | TRIP |   |   | 2 |   |
| 184455 | 01/02/2026 14:26:58.145 | DPU5 | XS-630 | CONVEYOR C-3 RUN | OPR | START |   |   |   | OPR2 |
| 184456 | 01/02/2026 15:03:47.440 | DPU2 | KS-230 | SOOTBLOW SEQ | OPR | START |   |   |   | OPR1 |
| 184457 | 01/02/2026 15:48:21.735 | DPU2 | KS-230 | SOOTBLOW SEQ | SYS | COMPLETE |   |   |   |   |
| 184458 | 01/02/2026 17:00:14.811 | DPU7 | P-605A | DEMIN TRAIN A | SYS | STOP |   |   |   |   |
| 184459 | 01/02/2026 17:34:07.734 | HMI1 | FIC-131 | OVERFIRE AIR SP | OPR | SETPT | 34 | % |   | OPR1 |
| 184460 | 01/02/2026 18:03:02.606 | HMI1 | SYS | OPERATOR LOGON | SYS | LOGON |   |   |   | OPR1 |
| 184461 | 01/02/2026 19:41:12.206 | HMI1 | SIC-150 | FEEDER MASTER BIAS | OPR | SETPT | 0 | % |   | OPR2 |

… (1,551 more rows in the original file)

## Fuel\_Receipts\_and\_Moisture\_Jan-Feb\_2026.xlsx

[Open the file](inputs/Fuel_Receipts_and_Moisture_Jan-Feb_2026.xlsx) · Excel workbook, 78 KB

**Sheet: Receipts**

| TULL BRANCH ENERGY CENTER  -  FUEL RECEIPTS |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Scale house export. Moisture by oven on every 4th truck. |   |   |   |   |   |   |   |   |   |
| Date | Time in | Ticket | Supplier | Type | Gross lb | Tare lb | Net tons | Moisture % | Note |
| 2026-01-02 | 06:02 | TB-48212 | Roanoke Bottom Timber | whole tree chips | 79240 | 28480 | 25.38 | 47.6 |   |
| 2026-01-02 | 06:09 | TB-48213 | Halifax Land Clearing | land clearing | 78340 | 29080 | 24.63 |   |   |
| 2026-01-02 | 06:19 | TB-48214 | Bertie Chip &amp; Pole | whole tree chips | 79260 | 28820 | 25.22 |   |   |
| 2026-01-02 | 06:44 | TB-48215 | Halifax Land Clearing | land clearing | 79680 | 27700 | 25.99 |   |   |
| 2026-01-02 | 07:07 | TB-48216 | Bertie Chip &amp; Pole | whole tree chips | 79420 | 28420 | 25.5 | 45 |   |
| 2026-01-02 | 07:48 | TB-48217 | Halifax Land Clearing | land clearing | 83560 | 30020 | 26.77 |   |   |
| 2026-01-02 | 07:53 | TB-48218 | R&amp;S Grinding | land clearing | 81660 | 29440 | 26.11 |   |   |
| 2026-01-02 | 08:12 | TB-48219 | Roanoke Bottom Timber | whole tree chips | 79540 | 29520 | 25.01 |   |   |
| 2026-01-02 | 08:14 | TB-48220 | R&amp;S Grinding | land clearing | 79320 | 28540 | 25.39 | 46.3 |   |
| 2026-01-02 | 08:45 | TB-48221 | Roanoke Bottom Timber | whole tree chips | 76620 | 29000 | 23.81 |   |   |
| 2026-01-02 | 08:51 | TB-48222 | Tar Landing Sawmill | bark / sawdust | 77440 | 28840 | 24.3 |   |   |
| 2026-01-02 | 09:09 | TB-48223 | Bertie Chip &amp; Pole | whole tree chips | 77060 | 28880 | 24.09 |   |   |
| 2026-01-02 | 09:17 | TB-48224 | Bertie Chip &amp; Pole | whole tree chips | 78480 | 28140 | 25.17 | 47 |   |
| 2026-01-02 | 09:35 | TB-48225 | Cashie Wood Products | bark / sawdust | 78380 | 27200 | 25.59 |   |   |
| 2026-01-02 | 09:50 | TB-48226 | R&amp;S Grinding | land clearing | 77940 | 29220 | 24.36 |   |   |
| 2026-01-02 | 10:01 | TB-48227 | Halifax Land Clearing | land clearing | 78520 | 29320 | 24.6 |   |   |
| 2026-01-02 | 10:22 | TB-48228 | Tar Landing Sawmill | bark / sawdust | 78420 | 29320 | 24.55 | 45.2 |   |
| 2026-01-02 | 10:30 | TB-48229 | Cashie Wood Products | bark / sawdust | 79640 | 29160 | 25.24 |   |   |
| 2026-01-02 | 10:44 | TB-48230 | R&amp;S Grinding | land clearing | 79040 | 28840 | 25.1 |   |   |
| 2026-01-02 | 10:49 | TB-48231 | Cashie Wood Products | bark / sawdust | 79340 | 29040 | 25.15 |   |   |
| 2026-01-02 | 10:56 | TB-48232 | R&amp;S Grinding | land clearing | 78840 | 27740 | 25.55 | 45.3 |   |
| 2026-01-02 | 11:56 | TB-48233 | Halifax Land Clearing | land clearing | 79180 | 28780 | 25.2 |   |   |
| 2026-01-02 | 12:09 | TB-48234 | R&amp;S Grinding | land clearing | 77140 | 27900 | 24.62 |   |   |
| 2026-01-02 | 12:21 | TB-48235 | Roanoke Bottom Timber | whole tree chips | 79920 | 28420 | 25.75 |   |   |
| 2026-01-02 | 13:07 | TB-48236 | Tar Landing Sawmill | bark / sawdust | 79280 | 27860 | 25.71 | 46.8 |   |
| 2026-01-02 | 13:10 | TB-48237 | Halifax Land Clearing | land clearing | 78100 | 28740 | 24.68 |   |   |
| 2026-01-02 | 13:19 | TB-48238 | Bertie Chip &amp; Pole | whole tree chips | 78160 | 29300 | 24.43 |   |   |
| 2026-01-02 | 13:24 | TB-48239 | Cashie Wood Products | bark / sawdust | 79980 | 29080 | 25.45 |   | oversize |
| 2026-01-02 | 13:57 | TB-48240 | R&amp;S Grinding | land clearing | 79200 | 28280 | 25.46 | 46 |   |
| 2026-01-02 | 14:10 | TB-48241 | Cashie Wood Products | bark / sawdust | 78660 | 28660 | 25 |   |   |
| 2026-01-02 | 14:11 | TB-48242 | Conetoe Pallet Recyclers | ground pallet | 79360 | 28240 | 25.56 |   |   |
| 2026-01-02 | 14:26 | TB-48243 | Tar Landing Sawmill | bark / sawdust | 80740 | 29200 | 25.77 |   |   |
| 2026-01-02 | 14:27 | TB-48244 | Cashie Wood Products | bark / sawdust | 81480 | 28340 | 26.57 | 47.5 |   |
| 2026-01-02 | 14:49 | TB-48245 | Roanoke Bottom Timber | whole tree chips | 79880 | 28920 | 25.48 |   |   |
| 2026-01-02 | 15:09 | TB-48246 | Roanoke Bottom Timber | whole tree chips | 77800 | 28380 | 24.71 |   |   |
| 2026-01-02 | 15:17 | TB-48247 | Tar Landing Sawmill | bark / sawdust | 78820 | 28540 | 25.14 |   |   |
| 2026-01-02 | 15:23 | TB-48248 | R&amp;S Grinding | land clearing | 78500 | 28220 | 25.14 | 47.9 |   |
| 2026-01-02 | 16:14 | TB-48249 | R&amp;S Grinding | land clearing | 79620 | 28880 | 25.37 |   |   |
| 2026-01-02 | 16:23 | TB-48250 | Roanoke Bottom Timber | whole tree chips | 78600 | 29680 | 24.46 |   |   |
| 2026-01-02 | 16:31 | TB-48251 | Conetoe Pallet Recyclers | ground pallet | 80840 | 29840 | 25.5 |   |   |
| 2026-01-02 | 16:43 | TB-48252 | Roanoke Bottom Timber | whole tree chips | 78060 | 28700 | 24.68 | 45.9 |   |
| 2026-01-02 | 17:16 | TB-48253 | Tar Landing Sawmill | bark / sawdust | 80260 | 28900 | 25.68 |   |   |
| 2026-01-02 | 17:18 | TB-48254 | Bertie Chip &amp; Pole | whole tree chips | 80320 | 29100 | 25.61 |   |   |
| 2026-01-02 | 18:07 | TB-48255 | Roanoke Bottom Timber | whole tree chips | 79380 | 28980 | 25.2 |   |   |
| 2026-01-02 | 18:47 | TB-48256 | Cashie Wood Products | bark / sawdust | 79060 | 28780 | 25.14 | 46.7 |   |
| 2026-01-02 | 19:06 | TB-48257 | Roanoke Bottom Timber | whole tree chips | 79700 | 29780 | 24.96 |   |   |
| 2026-01-02 | 19:18 | TB-48258 | R&amp;S Grinding | land clearing | 80620 | 28960 | 25.83 |   |   |
| 2026-01-02 | 19:22 | TB-48259 | Cashie Wood Products | bark / sawdust | 81400 | 29180 | 26.11 |   |   |
| 2026-01-02 | 19:33 | TB-48260 | Bertie Chip &amp; Pole | whole tree chips | 78700 | 29120 | 24.79 | 47.8 |   |
| 2026-01-02 | 19:37 | TB-48261 | Halifax Land Clearing | land clearing | 75900 | 27680 | 24.11 |   |   |
| 2026-01-02 | 20:01 | TB-48262 | Roanoke Bottom Timber | whole tree chips | 79180 | 29160 | 25.01 |   |   |
| 2026-01-03 | 06:23 | TB-48263 | Roanoke Bottom Timber | whole tree chips | 80140 | 29080 | 25.53 | 47.2 |   |
| 2026-01-03 | 06:34 | TB-48264 | R&amp;S Grinding | land clearing | 80960 | 29680 | 25.64 |   |   |
| 2026-01-03 | 07:15 | TB-48265 | Conetoe Pallet Recyclers | ground pallet | 77120 | 27520 | 24.8 |   |   |
| 2026-01-03 | 07:35 | TB-48266 | R&amp;S Grinding | land clearing | 78400 | 27980 | 25.21 |   |   |
| 2026-01-03 | 08:28 | TB-48267 | Roanoke Bottom Timber | whole tree chips | 80420 | 29260 | 25.58 | 46 |   |
| 2026-01-03 | 09:03 | TB-48268 | Roanoke Bottom Timber | whole tree chips | 76240 | 29100 | 23.57 |   |   |

… (1,339 more rows in the original file)

**Sheet: As-fired composite**

| AS-FIRED FUEL  -  DAILY COMPOSITE (feeder grab samples, 4 per day) |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Moisture % | HHV dry Btu/lb | Ash % dry | Fines % &lt;1/8 in | Note |
| 2026-01-01 | 44.6 | 8513 | 3.3 | 20 |   |
| 2026-01-02 | 45.1 | 8418 | 3.5 | 17 |   |
| 2026-01-03 | 44.3 | 8442 | 3 | 20 |   |
| 2026-01-04 | 44.8 | 8464 | 2.6 | 18 |   |
| 2026-01-05 | 45 | 8533 | 2.8 | 20 |   |
| 2026-01-06 | 44.4 | 8483 | 2.9 | 17 |   |
| 2026-01-07 | 44.9 | 8440 | 2.9 | 17 |   |
| 2026-01-08 | 45.2 | 8415 | 2.6 | 19 |   |
| 2026-01-09 | 44.7 | 8443 | 3.9 | 19 |   |
| 2026-01-10 | 44.5 | 8497 | 3.2 | 16 |   |
| 2026-01-11 | 45.1 | 8517 | 3.2 | 15 |   |
| 2026-01-12 | 44.8 | 8480 | 3.3 | 16 |   |
| 2026-01-13 | 44.2 | 8424 | 3.2 | 19 |   |
| 2026-01-14 | 44.9 | 8496 | 3.2 | 16 |   |
| 2026-01-15 | 45.3 | 8474 | 3.4 | 14 |   |
| 2026-01-16 | 44.6 | 8442 | 2.7 | 15 |   |
| 2026-01-17 | 44.8 | 8451 | 3.6 | 15 |   |
| 2026-01-18 | 45 | 8432 | 3.3 | 14 |   |
| 2026-01-19 | 46.1 | 8519 | 3.1 | 18 | rain |
| 2026-01-20 | 46.9 | 8475 | 3 | 18 |   |
| 2026-01-21 | 47.4 | 8456 | 3.9 | 13 |   |
| 2026-01-22 | 47.2 | 8568 | 4 | 17 |   |
| 2026-01-23 | 47.8 | 8448 | 3.8 | 16 | dry chips blended 1:4 |
| 2026-01-24 | 48.3 | 8527 | 4.1 | 20 |   |
| 2026-01-25 | 49.6 | 8517 | 3.6 | 18 |   |
| 2026-01-26 | 50.4 | 8491 | 3.9 | 20 |   |
| 2026-01-27 | 50.9 | 8532 | 3.7 | 18 | icy |
| 2026-01-28 | 50.6 | 8451 | 3.9 | 16 |   |
| 2026-01-29 | 50.1 | 8363 | 4 | 18 |   |
| 2026-01-30 | 49.5 | 8457 | 3.7 | 16 |   |
| 2026-01-31 | 48.8 | 8481 | 4.1 | 20 |   |
| 2026-02-01 | 48.1 | 8500 | 3.9 | 16 |   |
| 2026-02-02 | 46.9 | 8517 | 3.1 | 15 |   |
| 2026-02-03 | 45.8 | 8472 | 2.9 | 16 | blend stopped |
| 2026-02-04 | 45.1 | 8531 | 3.4 | 18 |   |
| 2026-02-05 | 44.7 | 8497 | 3 | 20 |   |
| 2026-02-06 | 45 | 8445 | 3.2 | 19 |   |
| 2026-02-07 | 44.6 | 8467 | 3.1 | 17 |   |
| 2026-02-08 | 44.9 | 8484 | 2.7 | 22 |   |
| 2026-02-09 | 44.5 | 8436 | 3.4 | 17 |   |
| 2026-02-10 | 44.8 | 8495 | 3.3 | 15 |   |
| 2026-02-11 | 44.6 | 8367 | 3.2 | 18 |   |

## Kennedy\_Memo\_to\_Owner\_2026-02-11.docx

[Open the file](inputs/Kennedy_Memo_to_Owner_2026-02-11.docx) · Word document, 37 KB

**TULL BRANCH ENERGY CENTER**

**To:** Linda White, Tull Branch Power, LLC

**From:** Floyd Kennedy, Plant Manager

**Date:** February 11, 2026

**Re:** Where the megawatts went, and what we want to do

Linda, you asked for my read before Monday. Short version is we are down from 32 gross to about 29.5 and I can account for it. None of it is a reason to come down before April 11.

**1. Wet fuel**

The rain on the 18th and 19th and then the ice storm soaked the pile. As-fired went from 45 to 51 percent. We ran out of ID fan on the 20th and have been fan limited since. This is most of it. The pile is still carrying ice water in my opinion even though the samples look better.

**2. Dirty condenser**

Vacuum has gone from 1.4 to 2.9 inches. Both CW pumps are fine. Last tube cleaning was October 2024. I have a quote for \$38,500 to shoot the tubes, needs about 30 hours at no load. I would do it in April, or over a weekend if you want it sooner.

**3. Turbine**

Steam rate was 8.75 lb per kWh in early January and is about 9.35 now, so roughly 7 percent worse. Some is vacuum but not 7 percent. I think we have deposits or seal wear. Lindqvist-Dorr will open and inspect in April for \$412,000 if we give them a purchase order by March 1. It is not in the 2026 budget.

**4. Makeup water**

Makeup has been running high, 25 to 30 gpm against 13 or 14 normal. Steam tracing does not return condensate and we were blowing soot six times a day. I had the guys look for a tube leak in case. Feedwater minus steam was about 6 klb/h in early January and has been 4 to 6 ever since the storm, so that has not opened up at all and I have ruled it out. If we had a tube leak that is the first place it would show.

**5. Chemistry**

Phosphate and conductivity are low in the drum. Ingrid Kelley was here Tuesday and her report is attached. She recommends more phosphate and less blowdown. I will start both Monday. Less blowdown also saves makeup.

**What I am asking for**

1.  Run to April 11 as planned.

2.  Approve the condenser cleaning.

3.  Approve the Lindqvist-Dorr PO for the turbine opening.

4.  OK to cut continuous blowdown from 3.2 to 2.0 klb/h and raise the phosphate pump stroke to 75 percent.

Otherwise the plant is in good shape and the crews did a fine job through the storm. No trips since January 9.

Floyd

## Operator\_Rounds\_Jan-Feb\_2026.xlsx

[Open the file](inputs/Operator_Rounds_Jan-Feb_2026.xlsx) · Excel workbook, 25 KB

**Sheet: Boiler**

| TULL BRANCH ENERGY CENTER  -  OPERATOR ROUNDS  -  BOILER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form OP-14A   Local readings taken once per shift (0900 / 2100) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Init | Drum press (local) psig | Drum glass vs NWL, in | Gas lvg gen bank EAST F | Gas lvg gen bank WEST F | Mud drum blowoff line skin temp, d/s of valves F | Gen bank hopper 2E | Gen bank hopper 2W | Economizer hopper | Multiclone hoppers | ID fan amps | ID fan OB brg F | ID fan vib in/s | Gauge glass lights |
| 2026-01-01 | D | CH | 924 | 0.5 | 739 | 745 | 82 | dry | dry | dry | dry | 79 | 146 | 0.13 | OK |
| 2026-01-01 | N | KA | 936 | 0.8 | 746 | 746 | 85 | dry | dry | dry | dry | 79 | 148 | 0.12 | OK |
| 2026-01-02 | D | WB | 928 | 0.1 | 736 | 749 | 90 | dry | dry | dry | dry | 78 | 146 | 0.11 | OK |
| 2026-01-02 | N | RC | 923 | 1 | 739 | 743 | 85 | dry | dry | dry | dry | 79 | 147 | 0.09 | OK |
| 2026-01-03 | D | WB | 925 | 0.4 | 743 | 754 | 83 | dry | dry | dry | dry | 80 | 146 | 0.12 | OK |
| 2026-01-03 | N | RC | 931 | -0.1 | 750 | 745 | 81 | dry | dry | dry | dry | 79 | 148 | 0.12 | OK |
| 2026-01-04 | D | WB | 930 | -0.1 | 747 | 746 | 74 | dry | dry | dry | dry | 80 | 147 | 0.12 | OK |
| 2026-01-04 | N | RC | 927 | -0.6 | 748 | 747 | 79 | dry | dry | dry | dry | 77 | 143 | 0.12 | OK |
| 2026-01-05 | D | CH | 934 | 0.4 | 746 | 754 | 78 | dry | dry | dry | dry | 78 | 147 | 0.13 | OK |
| 2026-01-05 | N | KA | 931 | 0.3 | 740 | 747 | 84 | dry | dry | dry | dry | 80 | 151 | 0.12 | OK |
| 2026-01-06 | D | CH | 931 | 0 | 746 | 750 | 84 | dry | dry | dry | dry | 77 | 147 | 0.09 | OK |
| 2026-01-06 | N | KA | 928 | 0.3 | 733 | 746 | 84 | dry | dry | dry | dry | 80 | 153 | 0.09 | OK |
| 2026-01-07 | D | WB | 930 | -1.1 | 732 | 747 | 84 | dry | dry | dry | dry | 79 | 147 | 0.1 | OK |
| 2026-01-07 | N | RC | 932 | -1.5 | 743 | 742 | 96 | dry | dry | dry | dry | 76 | 154 | 0.13 | OK |
| 2026-01-08 | D | WB | 923 |   | 743 | 748 | 87 | dry | dry | dry | dry | 78 | 153 | 0.1 | OK |
| 2026-01-08 | N | RC | 928 | 0.4 | 741 | 753 | 95 | dry | dry | dry | dry | 79 | 152 | 0.13 | OK |
| 2026-01-09 | D | CH | 540 | 0.1 | 415 | 415 | 90 | dry | dry | dry | dry | 0 | 145 | 0.11 | OOS |
| 2026-01-09 | N | KA | 932 | 0.7 | 748 | 754 | 83 | dry | dry | dry | dry | 78 | 148 | 0.11 | OK |
| 2026-01-10 | D | CH | 929 | -0.6 | 743 | 757 | 87 | dry | dry | dry | dry | 79 | 144 | 0.12 | OK |
| 2026-01-10 | N | KA | 927 | 0.1 | 748 | 748 | 86 | dry | dry | dry | dry | 76 | 141 | 0.12 | OK |
| 2026-01-11 | D | CH | 925 | 0.3 | 735 | 748 | 84 | dry | dry | dry | dry | 77 | 150 | 0.1 | OK |
| 2026-01-11 | N | KA | 930 | 0.4 | 742 | 746 | 78 | dry | dry | dry | dry | 79 | 145 |   | OK |
| 2026-01-12 | D | WB | 928 | 0.5 | 746 | 757 | 77 | dry | dry | dry | dry | 78 | 150 | 0.11 | OK |
| 2026-01-12 | N | RC | 928 | 1 | 739 | 750 | 79 | dry | dry | dry | dry | 78 | 150 | 0.11 | OK |
| 2026-01-13 | D | WB | 931 | 0.3 | 736 | 747 | 76 | dry | dry | dry | dry | 78 | 144 | 0.15 | OK |
| 2026-01-13 | N | RC | 926 | 0 | 738 | 752 | 82 | dry | dry | dry | dry | 79 | 149 | 0.12 | OK |
| 2026-01-14 | D | CH | 923 | 1 | 741 | 747 | 77 | dry | dry | dry | dry | 77 | 144 | 0.09 | OK |
| 2026-01-14 | N | KA | 925 | -0.3 | 743 | 746 | 83 | dry | dry | dry | dry | 77 | 151 | 0.12 | OK |
| 2026-01-15 | D | CH | 924 | -0.2 | 746 | 752 | 79 | dry | dry | dry | dry | 79 | 147 | 0.1 | OK |
| 2026-01-15 | N | KA | 925 | -0.5 | 741 | 754 | 87 | dry | dry | dry | dry | 80 | 146 | 0.14 | OK |
| 2026-01-16 | D | WB | 929 | 0.1 | 742 | 748 | 85 | dry | dry | dry | dry | 79 | 148 | 0.11 | OK |
| 2026-01-16 | N | RC | 919 | 0.6 | 734 |   | 87 | dry | dry | dry | dry | 78 | 152 | 0.09 | OK |
| 2026-01-17 | D | WB | 924 | 0.5 | 747 | 747 | 83 | dry | dry | dry | dry | 79 | 145 | 0.11 | OK |
| 2026-01-17 | N | RC | 924 | 0.7 | 749 | 743 | 90 | dry | dry | dry | dry | 76 | 148 | 0.1 | OK |
| 2026-01-18 | D | WB | 929 | -0.5 | 740 |   | 84 | dry | dry | dry | dry | 78 | 148 | 0.13 | OK |
| 2026-01-18 | N | RC | 925 | 0 | 743 | 748 | 84 | dry | dry | dry | dry | 79 | 150 | 0.11 | OK |
| 2026-01-19 | D | CH | 928 | 0.4 | 742 | 747 | 85 | dry | dry | dry | dry | 79 | 146 | 0.11 | OK |
| 2026-01-19 | N | KA | 928 | 0.3 | 744 | 749 | 82 | dry | dry | dry | dry | 84 | 146 | 0.13 | OK |
| 2026-01-20 | D | CH | 933 | 0.7 | 736 | 746 | 93 | dry | dry | dry | dry | 84 | 148 | 0.14 | OK |
| 2026-01-20 | N | KA | 926 | 0.4 | 733 | 745 | 82 | dry | dry | dry | dry | 85 | 148 | 0.11 | OK |
| 2026-01-21 | D | WB | 932 | -0.4 | 740 | 745 | 78 | dry | dry | dry | dry | 85 | 147 | 0.1 | OK |
| 2026-01-21 | N | RC | 925 | -0.6 | 736 | 748 | 83 | dry | dry | dry | dry | 84 | 151 | 0.11 | OK |
| 2026-01-22 | D | WB | 927 | 0.2 | 733 | 739 | 74 | dry | dry | dry | dry | 87 | 148 | 0.11 | OK |
| 2026-01-22 | N | RC | 928 | 0.7 | 727 | 742 | 75 | dry | dry | dry | dry | 85 | 145 | 0.13 | OK |
| 2026-01-23 | D | CH | 923 | -0.4 | 734 | 738 | 75 | dry | dry | dry | dry, dark | 85 | 144 | 0.12 | OK |
| 2026-01-23 | N | KA | 924 | 0.1 | 736 | 729 | 73 | dry | dry | dry | dry | 86 | 147 | 0.1 | OK |
| 2026-01-24 | D | CH | 935 | 0.1 | 731 | 730 | 65 | dry | dry | dry | dry | 86 | 142 | 0.11 | OK |
| 2026-01-24 | N | KA | 927 | 0.2 | 727 | 731 | 74 | dry | dry | dry | dry, dark | 85 | 144 | 0.11 | OK |
| 2026-01-25 | D | CH | 925 | 0.7 | 725 | 727 | 63 | dry | dry | dry | dry | 84 | 143 | 0.13 | OK |
| 2026-01-25 | N | KA | 931 | 0.3 | 724 |   | 70 | dry | dry | dry | dry | 86 | 148 |   | OK |
| 2026-01-26 | D | WB | 928 | 0.1 | 724 | 731 | 70 | dry | dry | dry | dry | 84 | 142 | 0.1 | OK |
| 2026-01-26 | N | RC | 926 | 0.3 | 729 | 726 | 63 | dry | dry | dry | dry, dark | 86 | 143 | 0.09 | OK |
| 2026-01-27 | D | WB | 931 | 0 | 714 | 728 | 61 | dry | dry | dry | dry, dark | 84 | 144 | 0.11 | OK |
| 2026-01-27 | N | RC | 928 | -0.1 | 720 | 729 | 71 | dry | dry | dry | dry | 85 | 143 | 0.11 | OK |
| 2026-01-28 | D | CH | 930 | 0.2 | 719 | 721 | 54 | dry | dry | dry | dry | 85 | 146 | 0.1 | OK |
| 2026-01-28 | N | KA | 926 | 0.7 | 721 | 731 | 63 | dry | dry | dry | dry, dark | 84 | 146 | 0.1 | OK |
| 2026-01-29 | D | CH | 927 | 0.8 | 724 | 725 | 62 | dry | dry | dry | dry | 83 | 144 | 0.1 | OK |

… (27 more rows in the original file)

**Sheet: Turbine-Condenser**

| TULL BRANCH ENERGY CENTER  -  OPERATOR ROUNDS  -  TURBINE / CONDENSER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form OP-14B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Init | Cond press (local) inHgA | Hotwell temp F | Air ejector exhaust rotameter scfm | Ejector elements in service | Gland stm header psig | CW pump A amps | CW pump B amps | CW disch psig | Waterbox dP psi | Lube oil supply F | LO filter dP psi | LO header psig | Thrust brg F |
| 2026-01-01 | D | CH | 1.5 | 91 | 6 | 1 | 3.5 | 149 | 149 | 23.5 | 5.1 |   | 8.7 | 21.4 | 168 |
| 2026-01-01 | N | KA | 1.5 | 90 | 5 | 1 | 4.1 | 148 | 150 | 24.1 | 5.2 | 112 | 8.7 | 21.6 | 169 |
| 2026-01-02 | D | WB | 1.5 | 90 | 6 | 1 | 4 | 147 | 150 | 24 | 4.9 | 112 | 8.5 | 21.5 | 170 |
| 2026-01-02 | N | RC | 1.4 | 89 | 5.5 | 1 | 4.2 | 146 | 149 | 24.6 | 5 | 113 | 8.4 | 21.5 | 169 |
| 2026-01-03 | D | WB | 1.4 | 89 | 5.5 | 1 | 4.2 | 147 | 151 | 24 | 5.1 | 112 | 8.5 |   | 168 |
| 2026-01-03 | N | RC | 1.4 | 87 | 6 | 1 | 4.1 | 148 | 151 |   | 5.2 | 112 | 8.6 | 21.4 | 168 |
| 2026-01-04 | D | WB | 1.4 | 88 | 5.5 | 1 | 3.9 | 149 | 149 | 23.5 | 5 | 112 | 8.4 | 21.5 | 168 |
| 2026-01-04 | N | RC | 1.4 | 89 | 5.5 | 1 | 4.2 | 148 | 150 | 24.1 | 5.2 | 111 | 8.6 | 22.2 | 169 |
| 2026-01-05 | D | CH | 1.4 | 89 | 5 | 1 | 4 | 148 | 150 | 24.4 | 5.3 | 111 | 8.6 | 21.6 | 167 |
| 2026-01-05 | N | KA | 1.5 | 90 | 5.5 | 1 | 4 | 148 | 151 | 24.2 | 5.3 | 112 | 8.7 | 21.9 | 167 |
| 2026-01-06 | D | CH | 1.4 | 90 | 5.5 | 1 | 3.9 | 149 | 150 | 24.2 | 5.1 | 112 | 2.9 | 21.5 | 169 |
| 2026-01-06 | N | KA | 1.5 | 92 | 6 | 1 | 3.8 | 150 | 151 | 24 | 5.1 | 113 |   | 21.2 | 169 |
| 2026-01-07 | D | WB | 1.4 | 90 | 5.5 | 1 | 4 | 149 | 151 | 24.3 | 5.1 | 112 | 3.2 | 21.2 | 169 |
| 2026-01-07 | N | RC | 1.5 | 91 | 5.5 | 1 | 4.2 | 150 | 149 | 24.2 | 5.1 | 113 | 2.8 | 21.4 | 169 |
| 2026-01-08 | D | WB | 1.5 | 90 | 6 | 1 | 4.1 | 147 | 149 | 23.6 | 5.3 | 112 | 3 | 21.6 | 169 |
| 2026-01-08 | N | RC | 1.5 | 90 | 5.5 | 1 | 3.8 | 149 | 149 | 24.5 | 5.1 | 114 | 3.3 | 21.3 | 171 |
| 2026-01-09 | D | CH | 29.8 | 87 | 0 | 0 | 0 | 148 | 149 | 23.7 | 5.2 | 111 | 3.1 | 21.4 | 105 |
| 2026-01-09 | N | KA | 1.5 | 90 | 5 | 1 | 4 | 147 | 149 | 23.7 | 5.1 | 111 | 3.2 | 21.3 | 167 |
| 2026-01-10 | D | CH | 1.5 | 91 | 5 | 1 | 4.2 | 147 | 150 | 24.2 | 5 | 113 | 3.3 | 21.3 | 168 |
| 2026-01-10 | N | KA | 1.4 | 89 | 5 | 1 | 3.9 | 149 | 150 | 24.4 | 5.1 | 111 | 3.3 | 21.6 | 167 |
| 2026-01-11 | D | CH | 1.4 | 89 | 6 | 1 | 3.6 | 148 | 150 | 24.3 | 5.2 | 114 | 3.4 | 21.3 | 168 |
| 2026-01-11 | N | KA | 1.4 | 89 | 6 | 1 | 3.9 | 149 | 149 | 24 | 5.2 | 112 | 3.1 | 21.7 | 168 |
| 2026-01-12 | D | WB | 1.4 | 89 | 4.5 | 1 | 3.8 | 148 | 147 | 24.3 | 5 | 113 | 3.5 | 21.4 | 167 |
| 2026-01-12 | N | RC | 1.4 | 87 | 5 | 1 | 3.8 | 148 | 149 | 23.8 | 5 | 111 | 3 | 20.8 | 168 |
| 2026-01-13 | D | WB | 1.4 | 89 | 6 | 1 | 3.5 | 147 | 150 | 24 | 5 | 113 | 3 | 21.7 | 168 |
| 2026-01-13 | N | RC | 1.4 | 88 | 5.5 | 1 | 3.8 | 146 | 151 | 24.2 | 5 | 113 | 3.4 | 21.7 | 168 |
| 2026-01-14 | D | CH | 1.4 | 89 | 5 | 1 | 4.3 | 148 | 150 | 24.6 | 5.1 | 112 | 3.6 | 21.4 | 167 |
| 2026-01-14 | N | KA | 1.4 | 88 | 5 | 1 | 3.9 | 148 | 149 | 24 | 5 | 112 | 3.5 | 21.3 | 167 |
| 2026-01-15 | D | CH | 1.4 | 88 | 5.5 | 1 | 3.9 | 149 | 150 | 23.5 | 5.1 | 112 | 3.7 | 21.5 | 167 |
| 2026-01-15 | N | KA | 1.4 | 89 | 4.5 | 1 | 4.1 | 148 | 149 | 23.8 | 5.2 | 113 | 3.3 | 21.2 | 168 |
| 2026-01-16 | D | WB | 1.4 | 89 | 5.5 | 1 | 4.1 |   | 152 | 24.4 | 4.9 | 109 | 3.9 | 21.6 | 166 |
| 2026-01-16 | N | RC | 1.4 | 90 | 5 | 1 | 4 | 149 | 150 | 23.9 | 5 | 112 | 3.5 | 21.9 | 168 |
| 2026-01-17 | D | WB | 1.4 | 89 | 6 | 1 | 4 | 147 | 149 | 23.9 | 5.1 | 111 | 3.5 | 21.1 | 168 |
| 2026-01-17 | N | RC | 1.5 | 90 | 4.5 | 1 | 4 | 148 | 150 | 23.9 | 5.3 | 112 | 3.8 | 21.8 | 169 |
| 2026-01-18 | D | WB | 1.5 | 90 | 5.5 | 1 | 3.8 | 148 | 151 | 24.2 | 5.3 | 113 | 3.8 | 21.6 | 167 |
| 2026-01-18 | N | RC | 1.4 | 90 | 5 | 1 | 4 | 148 | 150 | 23.9 | 5 | 111 | 3.5 | 21.8 | 168 |
| 2026-01-19 | D | CH | 1.4 | 89 | 5 | 1 | 3.9 | 148 | 152 | 24.3 | 5.2 | 113 | 3.7 | 21.2 | 168 |
| 2026-01-19 | N | KA | 1.4 | 88 | 5.5 | 1 | 3.9 | 147 | 149 | 23.7 | 5.1 | 111 | 3.8 | 21.9 |   |
| 2026-01-20 | D | CH | 1.4 | 89 | 5.5 | 1 | 3.6 | 148 | 150 | 23.8 | 5.1 | 112 | 4 | 21.3 | 169 |
| 2026-01-20 | N | KA | 1.5 | 89 | 5 | 1 | 3.9 | 148 | 149 | 24.4 | 5 | 111 | 3.7 | 21.7 | 170 |
| 2026-01-21 | D | WB | 1.4 | 87 | 4.5 | 1 | 4.1 | 147 | 150 | 24.2 | 5.3 | 111 | 4.2 | 21.4 | 167 |
| 2026-01-21 | N | RC | 1.4 | 88 | 5.5 | 1 | 4.1 | 148 | 151 | 23.8 | 5.1 | 112 | 3.6 | 21.7 | 168 |
| 2026-01-22 | D | WB | 1.4 | 89 | 5.5 | 1 | 3.7 | 149 | 151 | 24 | 5 | 113 | 3.8 | 22 | 167 |
| 2026-01-22 | N | RC | 1.3 | 86 | 5.5 | 1 | 4.1 | 148 | 151 | 23.6 | 5 | 111 | 3.9 | 22 | 169 |
| 2026-01-23 | D | CH | 1.4 | 87 | 6 | 1 | 4.1 | 147 | 150 | 24 | 5 | 112 | 4.2 | 21.2 | 166 |
| 2026-01-23 | N | KA | 1.3 | 87 | 5.5 | 1 | 4.1 | 148 | 150 | 23.9 | 5.1 | 113 | 4.2 | 21.7 | 166 |
| 2026-01-24 | D | CH | 1.3 | 86 | 5.5 | 1 | 3.8 | 148 | 149 | 23.7 | 5.2 | 112 | 3.9 | 21.8 | 167 |
| 2026-01-24 | N | KA | 1.3 | 87 | 5 | 1 | 4 | 148 | 150 | 24.3 | 5 | 113 | 4.1 | 21.3 | 167 |
| 2026-01-25 | D | CH | 1.3 | 86 | 5 | 1 | 4.1 | 148 | 149 | 24.3 | 5.2 | 112 | 4.3 | 21.8 | 166 |
| 2026-01-25 | N | KA | 1.3 | 86 | 6 | 1 | 3.9 | 147 | 150 | 23.8 | 5.1 | 113 | 4.2 | 21.6 | 166 |
| 2026-01-26 | D | WB | 1.3 | 86 | 5.5 | 1 | 3.7 | 147 | 151 | 24.1 | 5.1 | 111 | 4.3 | 22 | 166 |
| 2026-01-26 | N | RC | 1.3 | 86 | 6 | 1 | 4 | 149 | 152 | 23.3 |   | 110 | 4.1 | 21.9 | 166 |
| 2026-01-27 | D | WB | 1.2 | 83 | 5 | 1 | 3.9 | 149 | 151 | 23.9 | 5 | 111 | 4.3 | 21.4 | 166 |
| 2026-01-27 | N | RC | 1.3 | 86 | 6 | 1 | 3.8 | 147 | 150 | 24.4 | 4.8 |   | 4.4 | 21.7 | 167 |
| 2026-01-28 | D | CH | 1.3 | 85 | 5.5 | 1 | 3.9 | 148 | 151 | 24.2 | 5 | 111 | 4.2 | 22 | 166 |
| 2026-01-28 | N | KA | 1.5 | 88 | 20 | 1 | 0.3 | 148 | 150 | 23.7 | 5.1 | 113 | 4.6 | 21.7 | 165 |
| 2026-01-29 | D | CH | 2.1 | 97 | 21.5 | 1 | 0.5 | 147 | 151 | 24.6 | 5.2 | 112 | 4.2 | 21.5 | 165 |

… (27 more rows and more columns in the original file)

**Sheet: BOP**

| TULL BRANCH ENERGY CENTER  -  OPERATOR ROUNDS  -  BALANCE OF PLANT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form OP-14C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Shift | Init | BFP in svc | BFP amps | BFP disch psig | Demin trains in svc | Demin tank % | DA press psig | DA temp F | PO4 pump stroke % | Steam tracing | Pile 1 probe F | Pile 2 probe F | Conv C-1 tail brg F |
| 2026-01-01 | D | CH | A | 38.9 | 1194 | A | 88 | 4.9 | 227 | 45 | OFF | 116 | 124 | 116 |
| 2026-01-01 | N | KA | A | 38.3 | 1192 | A | 88 | 4.9 | 226 | 45 | OFF | 121 | 125 | 116 |
| 2026-01-02 | D | WB | A | 38.6 | 1191 | A | 83 | 5 | 227 | 45 | OFF | 121 | 120 | 116 |
| 2026-01-02 | N | RC | A | 38.4 | 1189 | A | 82 | 5 | 228 | 45 | OFF | 118 | 123 | 116 |
| 2026-01-03 | D | WB | A | 38.2 | 1192 | A | 89 | 5 | 228 | 45 | OFF | 118 | 122 | 117 |
| 2026-01-03 | N | RC | A | 38.1 | 1185 | A | 88 | 5 | 226 | 45 | OFF | 116 | 123 | 116 |
| 2026-01-04 | D | WB | A | 38.3 | 1199 | A | 83 | 5 | 228 | 45 | OFF | 114 | 122 | 115 |
| 2026-01-04 | N | RC | A | 38.1 | 1183 | A | 86 | 5.1 | 228 | 45 | OFF | 120 | 121 | 117 |
| 2026-01-05 | D | CH | A | 38.3 | 1192 | B (A regen) | 89 | 5 | 227 | 45 | OFF | 115 | 118 | 116 |
| 2026-01-05 | N | KA | A | 38 | 1184 | A | 88 | 5 | 226 | 45 | OFF | 119 | 122 | 115 |
| 2026-01-06 | D | CH | A | 38.8 | 1177 | A | 83 | 5 | 227 | 45 | OFF | 119 | 122 | 116 |
| 2026-01-06 | N | KA | A | 39.2 | 1189 | A | 86 | 5 | 227 | 45 | OFF | 118 | 127 | 115 |
| 2026-01-07 | D | WB | A | 38.7 | 1189 | A | 89 | 5.1 | 228 | 45 | OFF | 119 | 122 | 117 |
| 2026-01-07 | N | RC | A | 37.4 | 1189 | A | 88 | 5 | 228 | 45 | OFF | 120 | 121 | 114 |
| 2026-01-08 | D | WB | A | 38 | 1189 | A | 84 | 5.1 | 227 | 45 | OFF | 120 | 123 | 118 |
| 2026-01-08 | N | RC | A | 38.3 | 1182 | A | 82 | 4.9 | 227 | 45 | OFF | 119 | 123 | 116 |
| 2026-01-09 | D | CH | B | 0 | 0 | A | 88 | 4.8 | 224 | 0 | OFF | 119 | 125 | 115 |
| 2026-01-09 | N | KA | B | 42.2 | 1181 | A | 88 | 5 | 227 | 45 | OFF | 122 | 124 | 116 |
| 2026-01-10 | D | CH | A | 39.3 | 1186 | A | 90 | 5.1 | 226 | 45 | OFF | 121 | 123 | 116 |
| 2026-01-10 | N | KA | A | 38.7 | 1194 | A | 88 | 4.9 | 226 | 45 | OFF | 116 | 122 | 115 |
| 2026-01-11 | D | CH | A | 38.1 | 1178 | A | 83 | 5 | 228 | 45 | OFF | 122 | 122 | 114 |
| 2026-01-11 | N | KA | A | 38.9 | 1187 | A | 86 | 5 | 226 | 45 | OFF | 120 | 121 | 116 |
| 2026-01-12 | D | WB | A | 38.8 | 1186 | B (A regen) | 89 | 5 | 227 | 45 | OFF | 121 | 125 | 117 |
| 2026-01-12 | N | RC | A | 38.2 | 1196 | A | 88 | 4.9 | 227 | 45 | OFF | 118 | 122 | 116 |
| 2026-01-13 | D | WB | A | 38.2 | 1179 | A | 83 | 5 | 228 | 45 | OFF | 118 | 121 | 117 |
| 2026-01-13 | N | RC | A | 38.1 | 1193 | A | 89 | 5 | 226 | 45 | OFF | 115 | 121 | 116 |
| 2026-01-14 | D | CH | A | 38.6 | 1186 | A | 84 | 5 | 227 | 45 | OFF | 119 |   | 118 |
| 2026-01-14 | N | KA | A | 37.5 | 1187 | A | 82 | 5 | 228 | 45 | OFF | 119 | 122 | 117 |
| 2026-01-15 | D | CH | A | 38.8 | 1190 | A | 85 | 5 | 228 | 45 | OFF | 116 | 124 | 117 |
| 2026-01-15 | N | KA | A | 38.3 | 1183 | A | 87 | 5 | 225 | 45 | OFF | 119 | 124 | 117 |
| 2026-01-16 | D | WB | A | 39.6 | 1192 | A | 90 | 5.1 | 227 | 45 | OFF | 119 | 125 | 115 |
| 2026-01-16 | N | RC | A | 38.6 | 1179 | A | 86 | 5.1 | 228 | 45 | OFF | 117 | 122 | 116 |
| 2026-01-17 | D | WB | A |   | 1179 | A | 84 | 5 | 226 | 45 | ON | 115 | 122 | 115 |
| 2026-01-17 | N | RC | A | 39 | 1197 | A | 84 | 5 | 227 | 45 | ON | 120 | 123 | 114 |
| 2026-01-18 | D | WB | A | 38 | 1179 | A | 88 | 5 | 227 | 45 | ON | 118 | 125 | 115 |
| 2026-01-18 | N | RC | A | 37.8 | 1186 | A | 88 | 5 | 227 | 45 | ON | 120 | 124 | 116 |
| 2026-01-19 | D | CH | A | 37.9 | 1196 | A | 83 | 5 | 227 | 45 | ON | 119 | 121 | 115 |
| 2026-01-19 | N | KA | A | 38.4 | 1175 | A | 84 | 5.1 | 227 | 45 | ON | 122 | 126 | 116 |
| 2026-01-20 | D | CH | A | 38.3 | 1179 | A | 87 | 5 | 227 | 45 | ON | 123 | 126 | 115 |
| 2026-01-20 | N | KA | A | 38.8 | 1195 | A | 87 | 5 | 227 | 45 | ON | 120 | 120 | 117 |
| 2026-01-21 | D | WB | A | 38 | 1191 | A | 87 | 4.9 | 227 | 45 | ON | 120 | 123 | 115 |
| 2026-01-21 | N | RC | A | 38.3 | 1181 | A | 86 | 5 | 227 | 45 | ON | 119 | 120 | 117 |
| 2026-01-22 | D | WB | A | 38.5 | 1188 | B (A regen) | 86 | 4.9 | 226 | 45 | ON | 116 | 123 | 116 |
| 2026-01-22 | N | RC | A | 38.9 | 1194 | A | 86 | 5.1 | 228 | 45 | ON | 119 | 123 | 116 |
| 2026-01-23 | D | CH | A | 39.2 | 1189 | A | 85 | 4.9 |   | 45 | ON | 118 | 122 | 115 |
| 2026-01-23 | N | KA | A | 37.9 | 1179 | A | 82 | 5 | 228 | 45 | ON | 115 | 123 | 116 |
| 2026-01-24 | D | CH | A | 39.5 | 1189 | A | 90 | 5 | 227 | 45 | ON | 119 | 123 | 116 |
| 2026-01-24 | N | KA | A | 38.5 | 1189 | A | 86 | 5.1 | 229 | 45 | ON | 117 | 125 | 116 |
| 2026-01-25 | D | CH | A | 38.1 | 1189 | A | 82 | 5 | 226 | 45 | ON | 118 | 121 | 117 |
| 2026-01-25 | N | KA | A | 38.3 | 1189 | A | 90 | 5 | 226 | 45 | ON | 114 | 121 | 117 |
| 2026-01-26 | D | WB | A | 38.9 | 1187 | A | 90 | 4.9 | 227 | 45 | ON | 114 | 122 | 115 |
| 2026-01-26 | N | RC | A | 38.2 | 1191 | A | 87 | 5.1 | 228 | 45 | ON | 120 | 121 | 115 |
| 2026-01-27 | D | WB | A | 38.6 | 1185 | A | 84 | 5 | 226 | 45 | ON | 119 | 120 | 116 |
| 2026-01-27 | N | RC | A | 38.6 | 1183 | A | 90 | 5 | 227 | 45 | ON | 118 | 121 | 116 |
| 2026-01-28 | D | CH | A | 37.9 | 1196 | A | 88 | 5 | 227 | 45 | ON | 115 | 121 | 116 |
| 2026-01-28 | N | KA | A | 38.1 | 1184 | A |   | 5 | 227 | 45 | ON | 120 | 120 | 117 |
| 2026-01-29 | D | CH | A | 37.9 | 1181 | A | 88 | 5 | 227 | 45 | ON | 114 | 119 | 117 |

… (27 more rows in the original file)

## PPA\_Exhibit\_C\_Winter\_Capacity\_extract.pdf

[Open the file](inputs/PPA_Exhibit_C_Winter_Capacity_extract.pdf) · PDF, 3 KB

```
PPA Exhibit C, conformed through Amendment 2   Confidential
Page 1
Power Purchase Agreement, Exhibit C (extract)
Seller: Tull Branch Power, LLC. Buyer: Pamlico Power Supply Cooperative. Conformed copy, Amendment 2,
effective June 1, 2022.
C-3 Winter Capacity Payment
C-3.1 "Winter Season" means December 1 through the last day of February.
C-3.2 "Peak Hours" means the hours ending 0700, 0800 and 0900 Eastern prevailing time, being the three clock
hours beginning 0600, 0700 and 0800, Monday through Friday, excluding NERC Holidays.
C-3.3 "Contract Capacity" is 28.0 MW measured at the Delivery Point (revenue meter).
C-3.4 "Equivalent Unavailable Hours" for each Peak Hour equals one minus the lesser of 1.0 and (Net Output /
Contract Capacity). All causes count, including forced outages, maintenance outages and deratings, except hours
in which output was limited at the direction of Buyer or the Transmission Provider.
C-3.5 "Seasonal Availability" equals 1 minus (the sum of Equivalent Unavailable Hours in the Winter Season
divided by the total Peak Hours in the Winter Season).
C-3.6 The Winter Capacity Payment for a season is $742,000. If Seasonal Availability is 90.0% or more the
payment is made in full. Below 90.0% the payment is reduced by 2.0% for each 1.0% of shortfall, prorated.
C-3.7 Seller shall notify Buyer's system operations desk of any outage or derating within one hour of a forced event,
and as early as practicable for a planned removal from service. Buyer's consent is not required to remove the unit
from service for safety or to protect equipment.
C-4 Winter 2025-26 settlement status
Month
Peak Hours
Equivalent Unavailable Hours
Status
December 2025
66
2.6
Final, statement of 01/12/26
January 2026
63
In preparation
February 2026
60
```

## Shift\_Log\_Jan01-Feb11\_2026.docx

[Open the file](inputs/Shift_Log_Jan01-Feb11_2026.docx) · Word document, 47 KB

**CONTROL ROOM SHIFT LOG, UNIT 1**

D = 0600 to 1800, N = 1800 to 0600. Readings on the header line are taken by the oncoming supervisor about two hours into the shift.

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

## TB-ENG-101\_Unit\_Data\_Sheet\_rev4.pdf

[Open the file](inputs/TB-ENG-101_Unit_Data_Sheet_rev4.pdf) · PDF, 41 KB

```
--- page 1 of 3 ---
TB-ENG-101 rev 4   Tull Branch Energy Center
Page 1
Tull Branch Energy Center, Unit 1
Unit Data Sheet and Reference Performance
Doc. TB-ENG-101 rev 4, June 2021. Compiled from the acceptance test report (October 2013), vendor data, and
the 2020 retest. Values are reference figures for plant use, not guarantees.
1. General
Item
Data
Location
Halifax County, NC
Fuel
Wood chips, bark, land clearing residue, clean pallet. Reference as-fired moisture 45%
Boiler
Harwell Boiler Works two-drum, spreader stoker, traveling grate, natural circulation. MCR 300 klb/h, 900
psig / 900 F at superheater outlet. Drum operating pressure 928 psig
Turbine generator
Lindqvist-Dorr single casing condensing, two uncontrolled extractions (DA and one HP feedwater heater).
Nameplate 34.5 MW
Condenser
Single shell, two pass, 304L tubes, mechanical draft cooling tower, 3 cells
Emissions control
Multiclone, 3 field ESP
Expected plant output
32.0 MW gross, 28.7 MW net at 45% moisture fuel, 1.5 inHgA
2. Flow path and metering points
Gas side. Furnace, superheater, generating bank (between the steam drum and mud drum), economizer, tubular
air heater, multiclone, ESP, ID fan, stack. Hoppers are under the generating bank (2E east, 2W west), the
economizer, and the multiclone.
Water side. Makeup enters the hotwell through FT-601 on hotwell level. Condensate pumps discharge through the
gland and ejector condensers to the deaerator. Feedwater passes the HP heater and then FT-101 at the
economizer inlet. Continuous blowdown leaves the steam drum through FT-118 and goes to the sewer cooler.
There is no flash steam recovery. Intermittent blowoff is from the mud drum through two valves in series.
Steam side. Steam temperature is controlled with a drum coil desuperheater, no spray water. Sootblowing steam is
taken from the primary superheater outlet through FT-231, ahead of FT-201. FT-201 is at the superheater outlet.
About 1.2 klb/h of the steam metered at FT-201 goes to the ejectors and gland system and the rest is turbine
throttle flow. Steam tracing is fed from extraction 2 and is not returned.

--- page 2 of 3 ---
TB-ENG-101 rev 4   Tull Branch Energy Center
Page 2
3. Turbine reference performance
Throttle 900 psig, 900 F, exhaust 1.5 inHgA, normal extractions, generator pf 0.95. Valves wide at 300 klb/h.
Throttle flow klb/h
Gross output MW
First stage shell
pressure psia
Extraction 1 pressure
psia
160
17.33
339.2
87.2
180
19.80
381.6
98.1
200
22.27
424.0
109.0
220
24.74
466.4
119.9
240
27.21
508.8
130.8
250
28.45
530.0
136.2
260
29.68
551.2
141.7
265
30.30
561.8
144.4
270
30.91
572.4
147.2
275
31.53
583.0
149.9
280
32.15
593.6
152.6
290
33.38
614.8
158.1
300
34.62
636.0
163.5
Exhaust pressure correction to output
inHgA
1.0
1.5
2.0
2.5
3.0
3.5
4.0
% of output
+0.5
0
-0.9
-2.0
-3.3
-4.7
-6.2
Applies from 60 to 105% load. Interpolate between points. Throttle temperature correction: +1% output per +50 F.
Average of three stop valve and casing pressure taps. 2020 retest agreed with the 2013 table within 0.4% on flow.

--- page 3 of 3 ---
TB-ENG-101 rev 4   Tull Branch Energy Center
Page 3
4. Condenser, circulating water, vacuum and gland system
Item
Reference
CW flow (2 pumps)
22,200 gpm, 148 to 152 A per motor, 24 psig at the pump discharge
CW temperature rise
19 F at 280 klb/h throttle flow
Terminal difference (saturation at condenser pressure
less CW outlet)
9 F, clean, at 280 klb/h
Waterbox differential
5 psi
Condensate subcooling
1 F
Condensate dissolved oxygen, pump discharge
7 ppb typical
Steam jet air ejector
Two 100% elements, one in service. 12 scfm dry air each at 1.5 inHgA.
Normal exhaust reading 4 to 7 scfm
Gland steam header
3.0 to 5.0 psig, controlled by PCV-412. Manual bypass HV-413
Tube cleaning record
Mar 2019, Apr 2022, Oct 2024
5. Boiler water, makeup and normal losses
Item
Reference, klb/h
Continuous blowdown
4.5 (1.6% of feedwater)
Sootblowing, 4 cycles per day at about 9,000 lb each
1.5 average
DA vent, samples, pump seals, misc.
0.7
Total normal makeup
6.7 (13.4 gpm)
Steam tracing when in service
0.8
Boiler water inventory, normal level
85,000 lb
Demin plant, trains A and B
22 gpm net each, including regeneration time
Demin storage tank
34,000 gal usable
500.4 lb/h per gpm at 60 F.
6. Combustion air and gas, reference at 280 klb/h and 45% moisture fuel
Item
Reference
Boiler outlet O2
4.5% wet
Stack moisture
20 to 21% vol
ID fan damper, motor
84%, 78 A
Gas leaving generating bank
745 F, east and west within 10 F
Gas leaving economizer / air heater
467 F / 338 F
Outage planning: cooldown to entry 24 to 30 h with fans. Cold start to full load 14 to 16 h. Next scheduled outage
April 11, 2026.
```

## TB\_Historian\_Hourly\_Jan01-Feb11\_2026.csv

[Open the file](inputs/TB_Historian_Hourly_Jan01-Feb11_2026.csv) · CSV table, 200 KB

| TIMESTAMP | FT-201 | PT-201 | TT-201 | FT-101 | TT-101 | LT-304 | FT-118 | FT-231 | FT-601 | FT-605 | LT-610 | PT-210 | PT-211 | JT-501 | JT-502 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01/01/2026 00:00 | 280.0 | 900.0 | 898.0 | 285.5 | 381.0 | 0.0 | 4.5 | 0.0 | 10.4 | 21.7 | 86.0 | 578.6 | 137.4 | 32.14 | 28.79 |
| 01/01/2026 01:00 | 280.5 | 900.8 | 898.1 | 285.7 | 381.2 | 0.11 | 4.47 | 0.0 | 10.3 | 22.0 | 88.1 | 579.7 | 137.6 | 32.1 | 28.75 |
| 01/01/2026 02:00 | 280.9 | 898.4 | 898.6 | 286.8 | 381.1 | -0.05 | 4.46 | 0.0 | 9.9 | 22.0 | 90.3 | 579.7 | 138.0 | 32.11 | 28.76 |
| 01/01/2026 03:00 | 281.2 | 897.9 | 898.1 | 294.8 | 381.6 | 0.07 | 4.48 | 9.2 | 15.9 | 0.0 | 87.5 | 579.1 | 139.0 | 32.31 | 28.96 |
| 01/01/2026 04:00 | 281.8 | 897.3 | 895.6 | 285.8 | 380.0 | 0.23 | 4.47 | 0.0 | 14.0 | 0.0 | 85.0 | 580.4 | 138.6 | 32.19 | 28.84 |
| 01/01/2026 05:00 | 280.3 | 897.6 | 895.5 | 284.2 | 379.3 | 0.2 | 4.51 | 0.0 | 13.2 | 0.0 | 82.7 | 578.2 | 138.0 | 32.04 | 28.69 |
| 01/01/2026 06:00 | 281.3 | 898.2 | 897.4 | 286.4 | 379.0 | -0.48 | 4.52 | 0.0 | 14.5 | 22.0 | 84.0 | 579.5 | 138.9 | 32.13 | 28.78 |
| 01/01/2026 07:00 | 282.1 | 897.8 | 896.7 | 285.7 | 380.3 | -0.22 | 4.52 | 0.0 | 14.3 | 21.8 | 85.3 | 581.3 | 137.2 | 32.19 | 28.84 |
| 01/01/2026 08:00 | 282.9 | 897.4 | 894.2 | 287.7 | 379.4 | 0.22 | 4.49 | 0.0 | 14.4 | 21.5 | 86.7 | 583.8 | 139.0 | 32.37 | 29.02 |
| 01/01/2026 09:00 | 282.2 | 895.5 | 895.5 | 295.5 | 379.4 | -0.18 | 4.48 | 8.9 | 13.2 | 21.6 | 88.2 | 580.8 | 138.6 | 32.33 | 28.98 |
| 01/01/2026 10:00 | 281.4 | 896.5 | 894.7 | 286.1 | 380.0 | -0.33 | 4.48 | 0.0 | 12.9 | 22.5 | 89.8 | 579.5 | 137.7 | 32.29 | 28.94 |
| 01/01/2026 11:00 | 279.9 | 897.6 | 894.8 | 284.1 | 380.8 | -0.11 | 4.51 | 0.0 | 13.4 | 22.3 | 91.3 | 573.0 | 137.3 | 31.96 | 28.6 |
| 01/01/2026 12:00 | 277.8 | 895.9 | 896.0 | 283.8 | 382.1 | -0.21 | 4.51 | 0.0 | 12.5 | 0.0 | 89.1 | 572.6 | 136.7 | 31.71 | 28.35 |
| 01/01/2026 13:00 | 281.1 | 898.4 | 898.4 | 284.1 | 382.3 | -0.63 | 4.54 | 0.0 | 11.7 | 0.0 | 87.1 | 578.4 | 138.1 | 31.96 | 28.6 |
| 01/01/2026 14:00 | 280.7 | 899.0 | 900.2 | 285.5 | 381.7 | 0.23 | 4.51 | 0.0 | 13.1 | 0.0 | 84.8 | 578.4 | 138.8 | 32.14 | 28.78 |
| 01/01/2026 15:00 | 280.8 | 899.8 | 900.1 | 293.2 | 381.6 | 0.06 | 4.54 | 9.2 | 13.8 | 0.0 | 82.3 | 577.6 | 137.6 | 31.99 | 28.64 |
| 01/01/2026 16:00 | 281.8 | 901.3 | 897.2 | 285.9 | 381.3 | -0.34 | 4.57 | 0.0 | 13.1 | 22.6 | 83.9 | 579.7 | 138.1 | 32.11 | 28.75 |
| 01/01/2026 17:00 | 283.1 | 903.5 | 896.8 | 288.0 | 382.1 | -0.28 | 4.61 | 0.0 | 12.9 | 21.6 | 85.5 | 583.0 | 139.7 | 32.43 | 29.08 |
| 01/01/2026 18:00 | 283.2 | 905.4 | 899.6 | 287.9 | 381.3 | -0.2 | 4.58 | 0.0 | 13.5 | 21.9 | 87.0 | 582.7 | 139.3 | 32.45 | 29.1 |
| 01/01/2026 19:00 | 282.0 | 906.8 | 902.8 | 287.9 | 381.6 | -0.32 | 4.57 | 0.0 | 13.1 | 22.5 | 88.6 | 581.7 | 139.0 | 32.36 | 29.0 |
| 01/01/2026 20:00 | 282.2 | 908.0 | 902.4 | 287.5 | 381.9 | 0.35 | 4.53 | 0.0 | 13.5 | 22.0 | 90.1 | 579.5 | 138.4 | 32.29 | 28.92 |
| 01/01/2026 21:00 | 277.5 | 906.5 | 899.9 | 291.9 | 380.8 | 0.85 | 4.52 | 9.1 | 12.9 | 0.0 | 87.8 | 572.0 | 136.3 | 31.7 | 28.34 |
| 01/01/2026 22:00 | 278.6 | 903.1 | 901.1 | 284.9 | 382.1 | -0.0 | 4.5 | 0.0 | 13.4 | 0.0 | 85.4 | 574.0 | 136.6 | 31.91 | 28.55 |
| 01/01/2026 23:00 | 279.1 | 903.8 | 898.3 | 284.6 | 381.7 | 0.42 | 4.51 | 0.0 | 11.4 | 0.0 | 83.4 | 575.1 | 137.1 | 32.12 | 28.77 |
| 01/02/2026 00:00 | 278.9 | 901.9 | 897.5 | 283.9 | 381.2 | 0.28 | 4.51 | 0.0 | 12.0 | 0.0 | 81.3 | 573.6 | 136.9 | 31.7 | 28.35 |
| 01/02/2026 01:00 | 277.9 | 905.4 | 901.4 | 282.5 | 381.7 | -0.14 | 4.47 | 0.0 | 13.0 | 21.6 | 82.9 | 572.6 | 136.2 | 31.73 | 28.38 |
| 01/02/2026 02:00 | 277.1 | 901.5 | 899.9 | 282.4 | 380.3 | -0.26 | 4.52 | 0.0 | 13.4 | 21.7 | 84.4 | 571.4 | 135.7 | 31.66 | 28.31 |
| 01/02/2026 03:00 | 278.4 | 903.5 | 899.4 | 291.6 | 380.0 | 0.14 | 4.49 | 9.1 | 12.8 | 22.3 | 86.0 | 571.6 | 135.9 | 31.71 | 28.36 |
| 01/02/2026 04:00 | 278.9 | 903.9 | 898.3 | 284.1 | 380.1 | -0.37 | 4.53 | 0.0 | 13.9 | 21.9 | 87.5 | 573.5 | 136.7 | 31.77 | 28.42 |
| 01/02/2026 05:00 | 280.4 | 904.4 | 900.2 | 286.1 | 380.6 | 0.3 | 4.54 | 0.0 | 13.8 | 22.0 | 88.9 | 579.8 | 137.2 | 32.1 | 28.75 |
| 01/02/2026 06:00 | 281.9 | 901.8 | 897.9 | 286.4 | 381.2 | -0.18 | 4.55 | 0.0 | 13.5 | 22.0 | 90.4 | 579.3 | 138.0 | 32.28 | 28.93 |
| 01/02/2026 07:00 | 281.3 | 905.5 | 898.2 | 285.7 | 382.6 | -0.26 | 4.48 | 0.0 | 14.2 | 0.0 | 87.9 | 578.2 | 137.4 | 32.04 | 28.69 |
| 01/02/2026 08:00 | 281.7 | 903.8 | 899.6 | 286.4 | 381.7 | -0.19 | 4.5 | 0.0 | 13.5 | 0.0 | 85.5 | 578.8 | 137.5 | 32.2 | 28.85 |
| 01/02/2026 09:00 | 279.4 | 902.5 | 899.3 | 292.9 | 382.8 | 0.2 | 4.52 | 9.1 | 13.2 | 0.0 | 83.2 | 575.0 | 137.2 | 31.87 | 28.52 |
| 01/02/2026 10:00 | 282.1 | 902.9 | 898.1 | 285.7 | 382.7 | 0.28 | 4.54 | 0.0 | 12.2 | 0.0 | 81.0 | 582.5 | 137.9 | 32.24 | 28.89 |
| 01/02/2026 11:00 | 278.7 | 904.1 | 898.6 | 283.2 | 382.4 | 0.08 | 4.52 | 0.0 | 12.2 | 21.8 | 82.8 | 573.2 | 136.7 | 31.81 | 28.45 |
| 01/02/2026 12:00 | 279.4 | 907.4 | 899.4 | 282.5 | 381.8 | -0.01 | 4.51 | 0.0 | 13.8 | 22.0 | 84.2 | 572.0 | 136.7 | 31.78 | 28.43 |
| 01/02/2026 13:00 | 282.2 | 904.6 | 899.5 | 287.3 | 380.9 | -0.1 | 4.47 | 0.0 | 12.4 | 22.1 | 85.9 | 580.4 | 137.9 | 32.21 | 28.86 |
| 01/02/2026 14:00 | 284.3 | 902.2 | 900.2 | 288.2 | 383.3 | 0.35 | 4.46 | 0.0 | 12.9 | 22.1 | 87.5 | 587.5 | 140.1 | 32.54 | 29.19 |
| 01/02/2026 15:00 | 281.3 | 899.0 | 899.9 | 294.0 | 382.6 | 0.76 | 4.46 | 9.3 | 13.7 | 22.4 | 89.0 | 580.1 | 138.2 | 32.17 | 28.81 |
| 01/02/2026 16:00 | 280.1 | 902.5 | 899.4 | 284.7 | 383.2 | 1.03 | 4.5 | 0.0 | 14.1 | 22.4 | 90.4 | 577.8 | 137.1 | 32.13 | 28.77 |
| 01/02/2026 17:00 | 280.0 | 901.8 | 898.4 | 285.4 | 382.6 | 0.56 | 4.49 | 0.0 | 13.8 | 0.0 | 87.9 | 575.1 | 137.0 | 32.0 | 28.64 |
| 01/02/2026 18:00 | 280.9 | 900.7 | 897.5 | 285.5 | 382.3 | 0.36 | 4.47 | 0.0 | 14.6 | 0.0 | 85.4 | 576.4 | 137.1 | 32.09 | 28.74 |
| 01/02/2026 19:00 | 280.7 | 897.2 | 896.5 | 285.6 | 382.8 | 0.49 | 4.49 | 0.0 | 13.3 | 0.0 | 83.0 | 578.0 | 137.1 | 32.08 | 28.73 |
| 01/02/2026 20:00 | 280.9 | 897.5 | 895.6 | 284.2 | 382.1 | 0.14 | 4.52 | 0.0 | 12.8 | 0.0 | 80.8 | 579.7 | 138.2 | 32.1 | 28.75 |
| 01/02/2026 21:00 | 278.8 | 896.2 | 896.1 | 292.3 | 381.9 | 0.72 | 4.55 | 8.9 | 13.5 | 22.1 | 82.2 | 574.0 | 135.5 | 31.84 | 28.49 |
| 01/02/2026 22:00 | 281.7 | 897.2 | 894.3 | 285.9 | 381.9 | 0.35 | 4.51 | 0.0 | 12.7 | 22.6 | 83.9 | 581.0 | 137.7 | 32.06 | 28.71 |
| 01/02/2026 23:00 | 280.2 | 897.7 | 894.9 | 285.2 | 381.9 | -0.5 | 4.52 | 0.0 | 13.0 | 22.4 | 85.5 | 578.2 | 138.0 | 32.08 | 28.72 |
| 01/03/2026 00:00 | 279.7 | 900.6 | 893.5 | 284.4 | 381.8 | -0.06 | 4.51 | 0.0 | 13.8 | 22.5 | 86.9 | 576.5 | 137.2 | 31.96 | 28.61 |
| 01/03/2026 01:00 | 280.2 | 903.1 | 895.7 | 284.2 | 383.0 | 0.37 | 4.5 | 0.0 | 13.2 | 22.3 | 88.5 | 578.1 | 137.4 | 32.12 | 28.77 |
| 01/03/2026 02:00 | 281.8 | 904.7 | 896.7 | 286.2 | 381.1 | 0.74 | 4.51 | 0.0 | 13.3 | 21.8 | 90.0 | 578.7 | 137.7 | 32.19 | 28.84 |
| 01/03/2026 03:00 | 279.4 | 900.4 | 897.6 | 292.5 | 380.9 | -0.27 | 4.49 | 8.9 | 13.4 | 0.0 | 87.6 | 575.4 | 136.4 | 31.98 | 28.62 |
| 01/03/2026 04:00 | 282.7 | 901.9 | 902.0 | 286.3 | 380.8 | -0.14 | 4.48 | 0.0 | 13.7 | 0.0 | 85.2 | 581.5 | 138.5 | 32.29 | 28.94 |
| 01/03/2026 05:00 | 282.6 | 899.0 | 900.4 | 285.3 | 380.5 | 0.22 | 4.49 | 0.0 | 13.5 | 0.0 | 82.8 | 581.1 | 139.3 | 32.37 | 29.01 |
| 01/03/2026 06:00 | 282.0 | 900.2 | 897.9 | 286.1 | 380.3 | 0.05 | 4.42 | 0.0 | 13.3 | 21.6 | 84.4 | 580.0 | 138.6 | 32.36 | 29.0 |
| 01/03/2026 07:00 | 282.0 | 898.0 | 896.9 | 286.9 | 379.3 | 0.35 | 4.52 | 0.0 | 13.5 | 21.9 | 85.9 | 580.4 | 138.3 | 32.32 | 28.96 |
| 01/03/2026 08:00 | 282.4 | 898.9 | 899.5 | 286.7 | 378.2 | -0.2 | 4.57 | 0.0 | 12.8 | 21.9 | 87.5 | 581.6 | 138.8 | 32.33 | 28.97 |
| 01/03/2026 09:00 | 281.0 | 898.2 | 898.9 | 295.2 | 379.3 | 0.43 | 4.56 | 9.0 | 13.6 | 22.0 | 89.0 | 581.3 | 137.8 | 32.17 | 28.81 |
| 01/03/2026 10:00 | 283.5 | 897.8 | 900.8 | 288.5 | 380.6 | -0.01 | 4.5 | 0.0 | 14.6 | 22.3 | 90.3 | 586.2 | 139.2 | 32.41 | 29.05 |

… (949 more rows and more columns in the original file)

## Tag\_List\_and\_Interlock\_Schedule.xlsx

[Open the file](inputs/Tag_List_and_Interlock_Schedule.xlsx) · Excel workbook, 10 KB

**Sheet: Tags**

| TULL BRANCH UNIT 1  -  HISTORIAN TAG LIST |   |   |   |   |
|---|---|---|---|---|
| Historian values are hourly averages, stamped at the start of the hour. Eastern time. |   |   |   |   |
| Tag | Description | Units | Range | Remarks |
| FT-201 | Main steam flow, superheater outlet | klb/h | 0-350 | DP / flow nozzle |
| PT-201 | Main steam pressure | psig | 0-1200 |   |
| TT-201 | Main steam temperature | F | 0-1200 |   |
| FT-101 | Feedwater flow at economizer inlet | klb/h | 0-350 | DP / orifice |
| TT-101 | Feedwater temp at economizer inlet | F | 0-600 |   |
| LT-304 | Drum level, median of 3 transmitters, control | in from NWL | -15 / +15 | 3-element control |
| FT-118 | Continuous blowdown flow | klb/h | 0-15 | coriolis |
| FT-231 | Sootblowing steam flow | klb/h | 0-20 | hourly average |
| FT-601 | Makeup to hotwell | gpm | 0-100 | mag |
| FT-605 | Demin plant production | gpm | 0-60 | mag |
| LT-610 | Demin storage tank level | % | 0-100 | usable 34,000 gal |
| PT-210 | Turbine first stage pressure | psig | 0-900 |   |
| PT-211 | Extraction 1 pressure | psig | 0-300 |   |
| JT-501 | Generator gross output | MW | 0-40 |   |
| JT-502 | Plant net output at revenue meter | MW | -5 / 40 |   |
| PT-401 | Condenser pressure | inHgA | 0-30 | absolute |
| TT-405 | CW temp, condenser inlet | F | 0-150 |   |
| TT-406 | CW temp, condenser outlet | F | 0-150 |   |
| TT-410 | Hotwell temperature | F | 0-200 |   |
| ST-150 | Fuel feeder speed, average of 4 | % | 0-100 |   |
| AT-130 | Boiler outlet O2 | % wet | 0-25 | zirconia |
| AT-801 | Stack moisture (CEMS) | % vol | 0-50 |   |
| AT-802 | Stack CO (CEMS) | ppm | 0-1000 |   |
| ZT-140 | ID fan inlet damper position | % | 0-100 |   |
| IT-140 | ID fan motor current | A | 0-120 |   |
| PT-135 | Furnace draft | inWC | -5 / 5 |   |
| TT-110E | Gas temp leaving generating bank, east | F | 0-1200 |   |
| TT-110W | Gas temp leaving generating bank, west | F | 0-1200 |   |
| TT-115 | Gas temp leaving economizer | F | 0-800 |   |
| TT-120 | Gas temp leaving air heater | F | 0-600 |   |
| VT-511 | Turbine bearing 1 vibration | mils p-p | 0-10 |   |
| VT-512 | Turbine bearing 2 vibration | mils p-p | 0-10 |   |
| TT-521 | Turbine thrust bearing metal temp | F | 0-300 |   |
| TT-001 | Ambient temperature | F | -20/120 |   |

**Sheet: Trips**

| TRIP AND INTERLOCK SCHEDULE, UNIT 1     DWG I-4410 rev 7 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Trip inputs are energized-healthy. FORCE=1 holds the input in the healthy state, FORCE=0 returns it to live. |   |   |   |   |   |   |
| No. | Cause | Inputs | Voting | Setpoint / delay | Effect | Last proven |
| MFT-01 | Boiler drum level LOW-LOW | LSLL-304A / B / C | 2 of 3 | -8.0 in, 5 s | Master fuel trip, turbine trip | 01/09/26 (actual) |
| MFT-02 | Furnace pressure HIGH-HIGH | PSHH-136A / B / C | 2 of 3 | +5.0 inWC, 3 s | Master fuel trip | 10/21/25 |
| MFT-03 | Loss of ID fan | ZS / I aux | 1 of 1 | - | Master fuel trip | 10/21/25 |
| MFT-04 | Loss of FD fan | ZS / I aux | 1 of 1 | - | Master fuel trip | 10/21/25 |
| MFT-05 | Turbine trip above 30% load | ZS-560 | 1 of 1 | - | Steam vent, fuel runback | 10/22/25 |
| MFT-06 | Manual emergency trip | HS-100A / B | 1 of 2 | - | Master fuel trip | 10/21/25 |
| TT-01 | Boiler drum level HIGH-HIGH | LSHH-305A / B | 2 of 2 | +8.0 in, 5 s | Turbine trip | 10/22/25 |
| TT-02 | Lube oil pressure LOW-LOW | PSLL-234A / B / C | 2 of 3 | 8 psig | Turbine trip | 10/22/25 |
| TT-03 | Condenser pressure HIGH-HIGH | PSHH-402A / B / C | 2 of 3 | 8.0 inHgA | Turbine trip | 10/22/25 |
| TT-04 | Turbine overspeed | SE-570A / B / C | 2 of 3 | 110% | Turbine trip | 10/22/25 |
| TT-05 | Thrust bearing temperature HIGH-HIGH | TT-521A / B | 2 of 2 | 240 F | Turbine trip | 10/22/25 |
| TT-06 | Vibration HIGH-HIGH | VT-511 / 512 | 1 of 2 | 6.0 mils | Turbine trip | 10/22/25 |
| FH-01 | Conveyor drive high temp | TSH-640 | 1 of 1 | 190 F | Conveyor C-2 stop | 06/11/25 |

**Sheet: Alarms**

| ALARM SETPOINTS (extract) |   |   |
|---|---|---|
| Tag | Alarm | Setpoint |
| LT-304 | Drum level LO / HI | -4.0 / +4.0 in |
| LT-304 | Drum level LO-LO (alarm) | -8.0 in |
| PT-401 | Condenser pressure HI | 4.0 inHgA |
| AT-802 | CO HI | 250 ppm |
| LT-610 | Demin tank LO | 50 % |
| ZT-140 | ID fan damper at limit | 98 % (event only) |
| VT-511/512 | Vibration HI | 3.0 mils |
| TT-521 | Thrust bearing HI | 220 F |
| LSH-126E/W | Gen bank hopper 2E / 2W level HI | level switch |
| LSH-131..134 | Multiclone hopper level HI | level switch |

**Sheet: Force register**

| DCS FORCE REGISTER 2026 (hand kept, control room) |   |   |   |   |   |
|---|---|---|---|---|---|
| No. | Date on | Tag | Reason | By | Date cleared |
| 26-01 | 01/06/26 | ZS-122 | Ash gate prox change out | JE | 01/06/26 |
| 26-02 | 01/14/26 | PSL-233 | Lube oil press switch cal | JE | 01/14/26 |
| 26-03 | 01/27/26 | LSLL-304A, B, C | Blow down columns after freeze, one at a time | JE | 01/27/26 |
| 26-04 | 02/02/26 | TSH-640 | Replace switch | JE | 02/02/26 |
| 26-05 | 02/04/26 | LSLL-304B | Switch failed, part on order, ETA 02/14 | JE | OPEN |

## Water\_Lab\_Log\_Jan-Feb\_2026.xlsx

[Open the file](inputs/Water_Lab_Log_Jan-Feb_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Daily Lab**

| TULL BRANCH ENERGY CENTER  -  DAILY WATER LAB LOG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grab samples 0700. Boiler water taken from continuous blowdown sample cooler. Control ranges on tab 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | BW sample | BW pH | BW sp. cond. uS/cm | BW phosphate ppm PO4 | BW silica ppm | BW sodium ppm | FW pH | FW D.O. ppb (after DA) | FW iron ppb | FW hardness ppm | Cond. cation cond. uS/cm | Cond. D.O. ppb (CEP disch) | Cond. sodium ppb | Cond. hardness ppm | Demin cond. uS/cm |
| 2026-01-01 | x | 9.96 | 123 | 11.2 | 1.12 | 7.3 | 9.11 | 5 | 8 | &lt;0.01 | 0.19 | 6 | 2.1 | &lt;0.01 | 0.07 |
| 2026-01-02 | x | 9.99 | 123 | 11.9 | 1.08 | 7.9 | 9.14 | 6 | 4 | &lt;0.01 | 0.19 | 7 | 1.9 | &lt;0.01 | 0.07 |
| 2026-01-03 | x | 10 | 122 | 12 | 1.06 | 7.7 | 9.13 | 6 | 6 | &lt;0.01 | 0.19 | 7 | 1.7 | &lt;0.01 | 0.07 |
| 2026-01-04 | x | 9.97 | 124 | 12.1 | 1.15 | 8 | 9.11 | 4 | 6 | &lt;0.01 | 0.18 | 5 | 2.1 | &lt;0.01 | 0.07 |
| 2026-01-05 | x | 9.99 | 124 | 11.4 | 1.09 | 7.4 | 9.04 | 4 | 5 | &lt;0.01 | 0.16 | 5 | 1.7 | &lt;0.01 | 0.07 |
| 2026-01-06 | x | 10.01 | 123 | 11.9 | 1.08 | 7 | 9.1 | 4 | 6 | &lt;0.01 | 0.19 | 6 | 1.8 | &lt;0.01 | 0.07 |
| 2026-01-07 | x | 10 | 122 | 11.9 | 1.09 | 7.5 | 9.11 | 7 | 8 | &lt;0.01 | 0.19 | 6 | 1.8 | &lt;0.01 | 0.07 |
| 2026-01-08 | x | 9.96 | 122 | 11.7 | 1.11 | 8 | 9.11 | 6 | 7 | &lt;0.01 | 0.18 | 7 | 1.9 | &lt;0.01 | 0.08 |
| 2026-01-09 |   |   |   |   |   |   | 9.09 | 4 | 6 | &lt;0.01 | 0.17 |   | 1.9 | &lt;0.01 | 0.07 |
| 2026-01-10 | x | 9.98 | 122 | 11.8 | 1.13 | 7.2 | 9.13 | 5 | 6 | &lt;0.01 | 0.18 | 7 | 1.8 | &lt;0.01 | 0.08 |
| 2026-01-11 | x | 10.02 | 121 | 12.1 | 1.13 | 7.5 | 9.08 | 4 | 7 | &lt;0.01 | 0.17 | 6 | 2 | &lt;0.01 | 0.07 |
| 2026-01-12 | x | 9.97 | 128 | 12.3 | 1.14 | 7.7 | 9.06 | 6 | 7 | &lt;0.01 | 0.17 | 7 | 2.2 | &lt;0.01 | 0.07 |
| 2026-01-13 | x | 9.99 | 120 | 11.6 | 1.1 | 8 | 9.13 | 4 | 7 | &lt;0.01 | 0.19 | 5 | 2.5 | &lt;0.01 | 0.07 |
| 2026-01-14 | x | 10 | 122 | 11.9 | 1.18 | 7.7 | 9.11 | 4 | 7 | &lt;0.01 | 0.18 | 3 | 1.7 | &lt;0.01 | 0.07 |
| 2026-01-15 | x | 10.01 | 122 | 12.1 | 1.08 | 7.7 | 9.06 | 6 | 7 | &lt;0.01 | 0.19 | 5 | 1.8 | &lt;0.01 | 0.08 |
| 2026-01-16 | x | 9.97 | 124 | 12.1 | 1.1 | 7.7 | 9.09 | 5 | 6 | &lt;0.01 | 0.19 | 7 | 1.9 | &lt;0.01 | 0.07 |
| 2026-01-17 | x | 9.97 | 123 | 11.6 | 1.09 | 7.9 | 9.1 | 4 | 7 | &lt;0.01 | 0.18 | 5 | 2.1 | &lt;0.01 | 0.07 |
| 2026-01-18 | x | 9.98 | 122 | 11.8 | 1.13 | 7.7 | 9.05 | 5 | 6 | &lt;0.01 | 0.18 | 6 | 2.2 | &lt;0.01 | 0.07 |
| 2026-01-19 | x | 9.99 | 124 | 11.7 | 1.1 | 7.3 | 9.12 | 6 | 6 | &lt;0.01 | 0.17 | 5 | 2 | &lt;0.01 | 0.07 |
| 2026-01-20 | x | 10 | 124 | 11.8 | 1.16 | 7.3 | 9.1 | 5 | 6 | &lt;0.01 | 0.17 | 5 | 1.9 | &lt;0.01 | 0.08 |
| 2026-01-21 | x | 10 | 125 | 12.3 | 1.11 | 8.1 | 9.09 | 6 | 7 | &lt;0.01 | 0.19 | 4 | 2.2 | &lt;0.01 | 0.06 |
| 2026-01-22 | x | 10 | 124 | 12 | 1.11 | 7.9 | 9.1 | 5 | 8 | &lt;0.01 | 0.19 | 6 | 1.6 | &lt;0.01 | 0.08 |
| 2026-01-23 | x | 10.01 | 122 | 11.9 | 1.04 | 7.5 | 9.09 | 5 | 4 | &lt;0.01 | 0.19 | 7 | 1.8 | &lt;0.01 | 0.08 |
| 2026-01-24 | x | 9.98 | 109 | 11 | 0.91 | 6.6 | 9.1 | 5 | 7 | &lt;0.01 | 0.19 | 7 | 1.6 | &lt;0.01 | 0.07 |
| 2026-01-25 | x | 9.98 | 105 | 9.8 | 0.96 | 6.3 | 9.07 | 6 | 5 | &lt;0.01 | 0.17 | 6 | 2.1 | &lt;0.01 | 0.07 |
| 2026-01-26 | x | 9.98 | 104 | 10.1 | 0.93 | 6.8 | 9.11 | 3 | 6 | &lt;0.01 | 0.17 | 5 | 2.1 | &lt;0.01 | 0.08 |
| 2026-01-27 | x | 9.98 | 103 | 9.7 | 0.94 | 6.3 | 9.07 | 6 | 5 | &lt;0.01 | 0.18 | 6 | 1.9 | &lt;0.01 | 0.07 |
| 2026-01-28 | x | 9.94 | 98 | 9.3 | 0.87 | 6.1 | 9.1 | 4 | 7 | &lt;0.01 | 0.17 | 6 | 2.1 | &lt;0.01 | 0.06 |
| 2026-01-29 | x | 9.93 | 94 | 9.1 | 0.86 | 5.8 | 9.13 | 4 | 5 | &lt;0.01 | 0.18 | 32 | 2.4 | &lt;0.01 | 0.08 |
| 2026-01-30 | x | 9.94 | 93 | 9 | 0.88 | 5.7 | 9.07 | 5 | 5 | &lt;0.01 | 0.18 | 45 | 2 | &lt;0.01 | 0.08 |
| 2026-01-31 | x | 9.98 | 106 | 10.1 | 0.91 | 6.2 | 9.08 | 5 | 5 | &lt;0.01 | 0.17 | 49 | 1.9 | &lt;0.01 | 0.07 |
| 2026-02-01 | x | 9.98 | 105 | 10 | 0.91 | 6.2 | 9.12 | 4 | 6 | &lt;0.01 | 0.16 | 44 | 2.2 | &lt;0.01 | 0.08 |
| 2026-02-02 | x | 9.9 | 100 | 9.1 | 0.87 | 6.4 | 9.13 | 4 | 7 | &lt;0.01 | 0.17 | 47 | 2.3 | &lt;0.01 | 0.06 |
| 2026-02-03 | x | 9.91 | 93 | 8.9 | 0.85 | 6 | 9.12 | 5 | 7 | &lt;0.01 | 0.18 | 51 | 2.2 | &lt;0.01 | 0.06 |
| 2026-02-04 | x | 9.9 | 86 | 8.3 | 0.8 | 5.2 | 9.07 | 4 | 7 | &lt;0.01 | 0.18 | 46 | 2.1 | &lt;0.01 | 0.09 |
| 2026-02-05 | x | 9.92 | 82 | 7.9 | 0.73 | 4.8 | 9.06 | 5 | 9 | &lt;0.01 | 0.18 | 45 | 2.2 | &lt;0.01 | 0.07 |
| 2026-02-06 | x | 9.86 | 78 | 7.3 | 0.69 | 4.6 | 9.11 | 6 | 5 | &lt;0.01 | 0.18 | 48 | 2.1 | &lt;0.01 | 0.08 |
| 2026-02-07 | x | 9.88 | 72 | 6.6 | 0.63 | 4.2 | 9.12 | 5 | 6 | &lt;0.01 | 0.18 | 47 | 2.3 | &lt;0.01 | 0.08 |
| 2026-02-08 | x | 9.8 | 65 | 5.7 | 0.54 | 4 | 9.08 | 5 | 7 | &lt;0.01 | 0.19 | 42 | 2.1 | &lt;0.01 | 0.07 |
| 2026-02-09 | x | 9.78 | 59 | 5.3 | 0.51 | 3.6 | 9.06 | 5 | 6 | &lt;0.01 | 0.18 | 47 | 1.9 | &lt;0.01 | 0.07 |
| 2026-02-10 | x | 9.77 | 56 | 5.1 | 0.5 | 3.2 | 9.1 | 3 | 6 | &lt;0.01 | 0.17 | 45 | 1.9 | &lt;0.01 | 0.08 |
| 2026-02-11 | x | 9.75 | 52 | 4.7 | 0.42 | 2.8 | 9.07 | 5 | 6 | &lt;0.01 | 0.18 | 45 | 2.1 | &lt;0.01 | 0.07 |

… (more columns in the original file)

**Sheet: Control ranges**

| Control ranges, boiler treatment program (rev 06/2023) |   |   |
|---|---|---|
| Stream | Parameter | Range |
| Boiler water | pH | 9.6 - 10.2 |
| Boiler water | Specific conductance | 80 - 160 uS/cm |
| Boiler water | Phosphate as PO4 | 8 - 15 ppm |
| Boiler water | Silica | &lt; 4 ppm |
| Feedwater | pH | 9.0 - 9.3 |
| Feedwater | D.O. after deaerator | &lt; 7 ppb |
| Feedwater | Iron | &lt; 15 ppb |
| Condensate | Cation conductivity | &lt; 0.30 uS/cm |
| Condensate | D.O. | record |
| Condensate | Sodium | &lt; 5 ppb |
| Demin | Conductivity | &lt; 0.10 uS/cm |
| Phosphate pump | Stroke | 45 %, constant feed, product PC-4 at 10% in day tank |
