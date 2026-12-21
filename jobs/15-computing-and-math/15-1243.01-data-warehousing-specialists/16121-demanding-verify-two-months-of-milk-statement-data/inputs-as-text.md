# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 00\_note\_from\_S\_Collins.eml

[Open the file](inputs/00_note_from_S_Collins.eml) · email, 2 KB

```
From: Stephen Collins <scollins@deerfieldhillsmilk.com>
To: DW Data Quality <dwquality@deerfieldhillsmilk.com>
Cc: Wei Bowman <wbowman@deerfieldhillsmilk.com>
Date: Fri, 11 Dec 2026 11:52:07 -0500
Subject: FW: Oct / Nov statements - need your data checked by Tues

Jacqueline's request is yours. I'm in Syracuse until Wednesday, so your reply goes
straight to her. Copy me.

What's in the folder:

  fact_milk_receipt_extract.csv        PROD pull 12/9, plant KVC, date keys 9/30 to 12/2
  dim_farm.csv                         all versions, farms that ship to KVC
  dw_milk_receipt_objects.sql          table scripts and the statement view
  etl_batch_log.csv                    nightly runs, 10/1 on
  handheld_tickets_KVC_0929-1201.csv   straight from the hauling system, every revision
  lab_component_results.csv            straight from the lab system. L1 is ours, L2 is the
                                       contract lab we use when we're short-handed
  organic_certificate_register.xlsx    Brenda Hoffman's register, Member Services
  MR-210_statements_KVC_Oct_Nov_2026.pdf   what KVC was sent
  MSA-2024-031_supply_agreement_extract.pdf
  KVC_receiving_log_Oct-Nov_2026.xlsx  Julia Flores's log, came with Jacqueline's email

Wei has no changes planned in PROD before the holidays. He'll work from your write-up, so
the workbook should say what is broken and where, not only the new totals.

Stephen

Stephen Collins
Manager, Data Warehouse & Reporting
Deerfield Hills Milk Producers Cooperative, Inc.
Utica, NY
```

## KVC\_receiving\_log\_Oct-Nov\_2026.xlsx

[Open the file](inputs/KVC_receiving_log_Oct-Nov_2026.xlsx) · Excel workbook, 42 KB

**Sheet: Oct 2026**

| KUYAHOORA VALLEY CREAMERY - Frankfort plant - RAW MILK RECEIVING LOG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Oct 2026   supplier: Deerfield Hills   weights in lb |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time in | Manifest | Hauler | Trailer | Bay | Prog | Gross | Tare | Net | Temp F | Drug scrn | Disp | Rcvd by | Comments |
| 2026-10-01 | 00:22 | M26132 | MVT | MVT-56 | 2 | CONV | 90680 | 32520 | 58160 | 38.4 | NEG | REC | JF |   |
| 2026-10-01 | 07:57 | M26135 | KRL | KRL-26 | 2 | CONV | 80440 | 31000 | 49440 | 38.3 | NEG | REC | rm |   |
| 2026-10-01 | 09:34 | M26141 | DHH | DHH-42 | 1 | ORG | 79200 | 33380 | 45820 | 38 | NEG | REC | JF |   |
| 2026-10-01 | 11:09 | M26136 | KRL | KRL-62 | 1 | CONV | 91520 | 31940 | 59580 | 39.6 | NEG | REC | JF |   |
| 2026-10-01 | 14:13 | M26137 | MVT | MVT-16 | 2 | CONV | 86200 | 32180 | 54020 | 37.2 | NEG | REC | JF |   |
| 2026-10-01 | 16:11 | M26142 | KRL | KRL-31 | 2 | ORG | 69960 | 32520 | 37440 | 39 | NEG | REC | DL |   |
| 2026-10-01 | 17:50 | M26138 | MVT | MVT-19 | 1 | CONV | 81700 | 31040 | 50660 | 40 | NEG | REC | rm |   |
| 2026-10-01 | 21:33 | M26139 | DHH | DHH-51 | 1 | CONV | 91420 | 31860 | 59560 | 38.7 | NEG | REC | tk |   |
| 2026-10-02 | 03:07 | M26140 | DHH | DHH-42 | 1 | CONV | 90780 | 33460 | 57320 | 38.8 | NEG | REC | JF |   |
| 2026-10-02 | 08:28 | M26143 | DHH | DHH-42 | 1 | CONV | 90580 | 33460 | 57120 | 36.6 | NEG | REC | tk |   |
| 2026-10-02 | 09:43 | M26149 | KRL | KRL-61 | 1 | ORG | 74420 | 31600 | 42820 | 39.9 | NEG | REC | rm |   |
| 2026-10-02 | 11:21 | M26144 | MVT | MVT-16 | 2 | CONV | 89940 | 32220 | 57720 | 38.6 | NEG | REC | tk |   |
| 2026-10-02 | 15:05 | M26145 | MVT | MVT-29 | 1 | CONV | 87880 | 30680 | 57200 | 40.1 | NEG | REC | JF |   |
| 2026-10-02 | 15:24 | M26150 | MVT | MVT-16 | 1 | ORG | 78240 | 32080 | 46160 | 39 | NEG | REC | tk |   |
| 2026-10-02 | 17:28 | M26146 | KRL | KRL-26 | 1 | CONV | 88540 | 30860 | 57680 | 37.7 | NEG | REC | tk |   |
| 2026-10-02 | 20:58 | M26147 | KRL | KRL-22 | 1 | CONV | 90460 | 32320 | 58140 | 38.2 | NEG | REC | tk |   |
| 2026-10-03 | 02:19 | M26148 | DHH | DHH-24 | 2 | CONV | 89360 | 31100 | 58260 | 39.8 | NEG | REC | rm |   |
| 2026-10-03 | 08:46 | M26151 | MVT | MVT-60 | 1 | CONV | 82420 | 31860 | 50560 | 39 | NEG | REC | tk |   |
| 2026-10-03 | 10:15 | M26157 | DHH | DHH-24 | 2 | ORG | 77180 | 31000 | 46180 | 37.2 | NEG | REC | tk |   |
| 2026-10-03 | 11:41 | M26152 | KRL | KRL-22 | 2 | CONV | 91860 | 32160 | 59700 | 38.6 | NEG | REC | JF |   |
| 2026-10-03 | 14:15 | M26153 | MVT | MVT-56 | 2 | CONV | 86060 | 32380 | 53680 | 37 | NEG | REC | tk |   |
| 2026-10-03 | 15:17 | M26158 | KRL | KRL-31 | 1 | ORG | 69940 | 32540 | 37400 | 36.7 | NEG | REC | tk |   |
| 2026-10-03 | 17:36 | M26154 | DHH | DHH-42 | 2 | CONV | 90680 | 33380 | 57300 | 39.4 | NEG | REC | tk |   |
| 2026-10-03 | 20:45 | M26155 | DHH | DHH-42 | 1 | CONV | 91780 | 33300 | 58480 | 38 | NEG | REC | tk |   |
| 2026-10-04 | 02:38 | M26156 | KRL | KRL-22 | 2 | CONV | 82000 | 32260 | 49740 | 39 | NEG | REC | DL |   |
| 2026-10-04 | 07:53 | M26159 | KRL | KRL-26 | 2 | CONV | 89560 | 30980 | 58580 | 36.4 | NEG | REC | JF |   |
| 2026-10-04 | 10:09 | M26165 | KRL | KRL-67 | 1 | ORG | 76020 | 32560 | 43460 | 38.4 | NEG | REC | JF |   |
| 2026-10-04 | 10:37 | M26160 | MVT | MVT-19 | 2 | CONV | 87820 | 30920 | 56900 | 37.2 | NEG | REC | tk |   |
| 2026-10-04 | 14:55 | M26161 | DHH | DHH-16 | 2 | CONV | 88280 | 30280 | 58000 | 39.6 | NEG | REC | JF |   |
| 2026-10-04 | 15:51 | M26166 | MVT | MVT-29 | 2 | ORG | 76420 | 30680 | 45740 | 37.2 | NEG | REC | JF |   |
| 2026-10-04 | 17:26 | M26162 | DHH | DHH-51 | 2 | CONV | 89640 | 31740 | 57900 | 37.5 | NEG | REC | rm |   |
| 2026-10-04 | 20:32 | M26163 | MVT | MVT-48 | 1 | CONV | 91240 | 32760 | 58480 | 38.1 | NEG | REC | JF |   |
| 2026-10-05 | 02:26 | M26164 | KRL | KRL-31 | 2 | CONV | 88960 | 32600 | 56360 | 38.2 | NEG | REC | tk |   |
| 2026-10-05 | 08:23 | M26167 | KRL | KRL-62 | 2 | CONV | 92240 | 31960 | 60280 | 38.5 | NEG | REC | JF |   |
| 2026-10-05 | 10:41 | M26173 | DHH | DHH-42 | 1 | ORG | 79260 | 33400 | 45860 | 38.8 | NEG | REC | DL |   |
| 2026-10-05 | 11:44 | M26168 | MVT | MVT-56 | 1 | CONV | 86540 | 32440 | 54100 | 37.6 | NEG | REC | DL |   |
| 2026-10-05 | 14:12 | M26169 | DHH | DHH-42 | 2 | CONV | 89160 | 33220 | 55940 | 40 | NEG | REC | JF |   |
| 2026-10-05 | 15:13 | M26174 | KRL | KRL-31 | 1 | ORG | 70100 | 32560 | 37540 | 39 | NEG | REC | JF |   |
| 2026-10-05 | 18:04 | M26170 | KRL | KRL-31 | 2 | CONV | 82680 | 32500 | 50180 | 36.7 | NEG | REC | tk |   |
| 2026-10-05 | 20:59 | M26171 | DHH | DHH-51 | 1 | CONV | 91000 | 31760 | 59240 | 36.8 | NEG | REC | JF |   |
| 2026-10-06 | 03:14 | M26172 | MVT | MVT-48 | 2 | CONV | 83740 | 32920 | 50820 | 37.3 | NEG | REC | JF |   |
| 2026-10-06 | 07:52 | M26175 | KRL | KRL-31 | 2 | CONV | 90020 | 32420 | 57600 | 36.9 | NEG | REC | JF |   |
| 2026-10-06 | 10:21 | M26181 | KRL | KRL-62 | 2 | ORG | 75460 | 32100 | 43360 | 39.6 | NEG | REC | DL |   |
| 2026-10-06 | 11:12 | M26176 | MVT | MVT-19 | 2 | CONV | 87880 | 30900 | 56980 | 37.7 | NEG | REC | tk |   |
| 2026-10-06 | 14:59 | M26177 | MVT | MVT-16 | 2 | CONV | 90140 | 32120 | 58020 | 39.5 | NEG | REC | JF |   |
| 2026-10-06 | 15:14 | M26182 | MVT | MVT-16 | 1 | ORG | 77560 | 32180 | 45380 | 39.1 | NEG | REC | DL |   |
| 2026-10-06 | 18:28 | M26178 | DHH | DHH-51 | 1 | CONV | 89980 | 31800 | 58180 | 39.1 | NEG | REC | JF |   |
| 2026-10-06 | 21:44 | M26179 | DHH | DHH-31 | 2 | CONV | 89300 | 30700 | 58600 | 40 | NEG | REC | rm |   |
| 2026-10-07 | 02:56 | M26180 | KRL | KRL-61 | 1 | CONV | 90780 | 31620 | 59160 | 39.7 | NEG | REC | JF |   |
| 2026-10-07 | 08:26 | M26183 | DHH | DHH-51 | 1 | CONV | 90780 | 31900 | 58880 | 38.3 | NEG | REC | DL |   |
| 2026-10-07 | 10:34 | M26189 | DHH | DHH-31 | 2 | ORG | 77080 | 30680 | 46400 | 37.5 | NEG | REC | rm |   |
| 2026-10-07 | 11:53 | M26184 | KRL | KRL-31 | 1 | CONV | 91780 | 32480 | 59300 | 38.6 | NEG | REC | rm |   |
| 2026-10-07 | 14:30 | M26185 | DHH | DHH-16 | 1 | CONV | 86960 | 30300 | 56660 | 36.3 | NEG | REC | JF |   |
| 2026-10-07 | 15:18 | M26190 | KRL | KRL-67 | 2 | ORG | 70140 | 32500 | 37640 | 36.4 | NEG | REC | JF |   |
| 2026-10-07 | 17:45 | M26186 | MVT | MVT-48 | 1 | CONV | 83480 | 32740 | 50740 | 38 | NEG | REC | DL |   |
| 2026-10-07 | 21:33 | M26187 | KRL | KRL-61 | 2 | CONV | 80500 | 31760 | 48740 | 39.3 | NEG | REC | rm |   |
| 2026-10-08 | 02:59 | M26188 | MVT | MVT-19 | 2 | CONV | 84500 | 30960 | 53540 | 39.2 | NEG | REC | JF |   |

… (193 more rows in the original file)

**Sheet: Nov 2026**

| KUYAHOORA VALLEY CREAMERY - Frankfort plant - RAW MILK RECEIVING LOG |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nov 2026   supplier: Deerfield Hills   weights in lb |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time in | Manifest | Hauler | Trailer | Bay | Prog | Gross | Tare | Net | Temp F | Drug scrn | Disp | Rcvd by | Comments |
| 2026-11-01 | 00:33 | M26380 | KRL | KRL-31 | 2 | CONV | 91860 | 32340 | 59520 | 36.5 | NEG | REC | JF |   |
| 2026-11-01 | 08:42 | M26383 | DHH | DHH-70 | 1 | CONV | 91560 | 33460 | 58100 | 39 | NEG | REC | JF |   |
| 2026-11-01 | 09:40 | M26389 | KRL | KRL-26 | 2 | ORG | 73980 | 30820 | 43160 | 38.6 | NEG | REC | JF |   |
| 2026-11-01 | 11:51 | M26384 | DHH | DHH-42 | 1 | CONV | 91660 | 33340 | 58320 | 40.1 | NEG | REC | rm |   |
| 2026-11-01 | 14:40 | M26385 | MVT | MVT-16 | 2 | CONV | 89960 | 32200 | 57760 | 39 | NEG | REC | rm |   |
| 2026-11-01 | 15:18 | M26390 | MVT | MVT-19 | 1 | ORG | 76120 | 31020 | 45100 | 37.5 | NEG | REC | JF |   |
| 2026-11-01 | 17:31 | M26386 | MVT | MVT-29 | 1 | CONV | 87820 | 30600 | 57220 | 37.4 | NEG | REC | DL |   |
| 2026-11-01 | 21:02 | M26387 | KRL | KRL-62 | 1 | CONV | 90400 | 32100 | 58300 | 39 | NEG | REC | rm |   |
| 2026-11-02 | 02:39 | M26388 | KRL | KRL-26 | 1 | CONV | 88640 | 30960 | 57680 | 38.6 | NEG | REC | JF |   |
| 2026-11-02 | 07:53 | M26391 | KRL | KRL-31 | 1 | CONV | 87940 | 32700 | 55240 | 36 | NEG | REC | JF | resample top |
| 2026-11-02 | 09:42 | M26397 | DHH | DHH-51 | 1 | ORG | 78100 | 31660 | 46440 | 38.7 | NEG | REC | tk |   |
| 2026-11-02 | 11:19 | M26392 | KRL | KRL-62 | 1 | CONV | 90640 | 32020 | 58620 | 39.1 | NEG | REC | DL |   |
| 2026-11-02 | 15:06 | M26393 | MVT | MVT-19 | 2 | CONV | 80720 | 30900 | 49820 | 36.4 | NEG | REC | rm |   |
| 2026-11-02 | 15:32 | M26398 | KRL | KRL-62 | 1 | ORG | 75540 | 32120 | 43420 | 37.6 | NEG | REC | JF |   |
| 2026-11-02 | 17:45 | M26394 | DHH | DHH-51 | 1 | CONV | 90740 | 31840 | 58900 | 38.7 | NEG | REC | tk |   |
| 2026-11-02 | 20:32 | M26395 | MVT | MVT-48 | 1 | CONV | 86420 | 32900 | 53520 | 36.9 | NEG | REC | DL |   |
| 2026-11-03 | 02:32 | M26396 | DHH | DHH-16 | 2 | CONV | 86420 | 30160 | 56260 | 38.4 | NEG | REC | JF |   |
| 2026-11-03 | 08:34 | M26399 | DHH | DHH-16 | 2 | CONV | 88980 | 30180 | 58800 | 36.8 | NEG | REC | rm |   |
| 2026-11-03 | 09:41 | M26405 | KRL | KRL-67 | 1 | ORG | 75180 | 32500 | 42680 | 39 | NEG | REC | JF |   |
| 2026-11-03 | 10:50 | M26400 | KRL | KRL-61 | 1 | CONV | 89580 | 31600 | 57980 | 38.3 | NEG | REC | JF |   |
| 2026-11-03 | 14:51 | M26401 | MVT | MVT-29 | 2 | CONV | 88340 | 30480 | 57860 | 36.7 | NEG | REC | JF |   |
| 2026-11-03 | 16:03 | M26406 | MVT | MVT-56 | 1 | ORG | 78120 | 32560 | 45560 | 38.5 | NEG | REC | rm | silo 2 full, moved to 3 |
| 2026-11-03 | 18:24 | M26402 | KRL | KRL-26 | 1 | CONV | 89400 | 31000 | 58400 | 37.8 | NEG | REC | JF |   |
| 2026-11-03 | 20:51 | M26403 | MVT | MVT-29 | 1 | CONV | 88260 | 30400 | 57860 | 38.3 | NEG | REC | DL |   |
| 2026-11-04 | 02:06 | M26404 | DHH | DHH-51 | 1 | CONV | 91140 | 31780 | 59360 | 36.6 | NEG | REC | JF |   |
| 2026-11-04 | 08:29 | M26407 | KRL | KRL-26 | 2 | CONV | 85440 | 30820 | 54620 | 39.9 | NEG | REC | DL |   |
| 2026-11-04 | 09:48 | M26413 | DHH | DHH-31 | 2 | ORG | 77060 | 30640 | 46420 | 38.6 | NEG | REC | JF |   |
| 2026-11-04 | 11:01 | M26408 | MVT | MVT-48 | 2 | CONV | 87000 | 32680 | 54320 | 39.7 | NEG | REC | JF |   |
| 2026-11-04 | 14:33 | M26409 | DHH | DHH-31 | 2 | CONV | 88460 | 30560 | 57900 | 40.1 | NEG | REC | tk |   |
| 2026-11-04 | 15:54 | M26414 | KRL | KRL-26 | 2 | ORG | 74180 | 30820 | 43360 | 37.9 | NEG | REC | JF |   |
| 2026-11-04 | 18:11 | M26410 | MVT | MVT-16 | 2 | CONV | 82900 | 32080 | 50820 | 36.1 | NEG | REC | rm | silo 4 |
| 2026-11-04 | 21:38 | M26411 | KRL | KRL-26 | 2 | CONV | 88740 | 30740 | 58000 | 37.4 | NEG | REC | rm |   |
| 2026-11-05 | 02:13 | M26412 | DHH | DHH-70 | 2 | CONV | 90140 | 33280 | 56860 | 39.5 | NEG | REC | DL |   |
| 2026-11-05 | 08:49 | M26415 | MVT | MVT-48 | 1 | CONV | 89420 | 32780 | 56640 | 37.1 | NEG | REC | tk |   |
| 2026-11-05 | 09:34 | M26421 | KRL | KRL-62 | 1 | ORG | 75260 | 32120 | 43140 | 36.7 | NEG | REC | JF |   |
| 2026-11-05 | 11:26 | M26416 | KRL | KRL-31 | 2 | CONV | 91280 | 32420 | 58860 | 38.9 | NEG | REC | DL |   |
| 2026-11-05 | 14:30 | M26417 | KRL | KRL-61 | 2 | CONV | 89080 | 31460 | 57620 | 38.3 | POS | REC | JF | SNAP pos, held. Confirm NEG x2, released, unloaded |
| 2026-11-05 | 15:20 | M26422 | MVT | MVT-16 | 2 | ORG | 78100 | 32020 | 46080 | 38.6 | NEG | REC | rm |   |
| 2026-11-05 | 17:29 | M26418 | MVT | MVT-19 | 1 | CONV | 89220 | 30980 | 58240 | 38.2 | NEG | REC | rm |   |
| 2026-11-05 | 21:06 | M26419 | DHH | DHH-70 | 1 | CONV | 91440 | 33500 | 57940 | 36.3 | NEG | REC | tk |   |
| 2026-11-06 | 03:04 | M26420 | DHH | DHH-70 | 2 | CONV | 90740 | 33200 | 57540 | 39.5 | NEG | REC | JF |   |
| 2026-11-06 | 09:08 | M26423 | MVT | MVT-60 | 2 | CONV | 85000 | 31700 | 53300 | 36.8 | NEG | REC | DL |   |
| 2026-11-06 | 09:35 | M26429 | DHH | DHH-51 | 2 | ORG | 77840 | 31760 | 46080 | 37.7 | NEG | REC | rm |   |
| 2026-11-06 | 10:40 | M26424 | KRL | KRL-62 | 1 | CONV | 88180 | 31960 | 56220 | 38.9 | NEG | REC | JF |   |
| 2026-11-06 | 14:45 | M26425 | DHH | DHH-31 | 1 | CONV | 86980 | 30760 | 56220 | 37.8 | NEG | REC | tk |   |
| 2026-11-06 | 15:02 | M26430 | KRL | KRL-67 | 2 | ORG | 74820 | 32380 | 42440 | 37.4 | NEG | REC | rm |   |
| 2026-11-06 | 18:02 | M26426 | MVT | MVT-60 | 1 | CONV | 83080 | 31820 | 51260 | 40.1 | NEG | REC | JF |   |
| 2026-11-06 | 20:33 | M26427 | DHH | DHH-70 | 2 | CONV | 92280 | 33420 | 58860 | 39.9 | NEG | REC | tk |   |
| 2026-11-07 | 02:34 | M26428 | KRL | KRL-67 | 1 | CONV | 91140 | 32580 | 58560 | 37.1 | NEG | REC | tk |   |
| 2026-11-07 | 08:16 | M26431 | KRL | KRL-31 | 2 | CONV | 90500 | 32480 | 58020 | 37.9 | NEG | REC | DL |   |
| 2026-11-07 | 09:55 | M26437 | KRL | KRL-67 | 1 | ORG | 75880 | 32500 | 43380 | 36.7 | NEG | REC | DL |   |
| 2026-11-07 | 11:14 | M26432 | MVT | MVT-56 | 2 | CONV | 88820 | 32420 | 56400 | 37.3 | NEG | REC | tk |   |
| 2026-11-07 | 14:19 | M26433 | KRL | KRL-67 | 1 | CONV | 90220 | 32520 | 57700 | 40 | NEG | REC | DL |   |
| 2026-11-07 | 15:52 | M26438 | MVT | MVT-19 | 2 | ORG | 76140 | 30940 | 45200 | 37.3 | NEG | REC | JF |   |
| 2026-11-07 | 17:19 | M26434 | DHH | DHH-24 | 2 | CONV | 88100 | 30900 | 57200 | 36.8 | NEG | REC | JF |   |
| 2026-11-07 | 21:02 | M26435 | DHH | DHH-70 | 1 | CONV | 89920 | 33440 | 56480 | 38.5 | NEG | REC | JF |   |
| 2026-11-08 | 02:45 | M26436 | MVT | MVT-19 | 2 | CONV | 89160 | 30780 | 58380 | 36.8 | NEG | REC | rm |   |

… (185 more rows in the original file)

## MR-210\_statements\_KVC\_Oct\_Nov\_2026.pdf

[Open the file](inputs/MR-210_statements_KVC_Oct_Nov_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Deerfield Hills Milk Producers Cooperative, Inc.
Utica, New York 13502
CUSTOMER MONTHLY MILK STATEMENT
Customer
KVC  Kuyahoora Valley Creamery, LLC, Frankfort NY
Statement no.
KVC-2026-10
Receipts for
October 2026
Statement date
11/03/2026
Agreement
MSA-2024-031
Payment due
11/18/2026
Average test %
Pounds
Price
Amount $
Loads received
242
Milk received (farm weights)
13,153,950
Butterfat
4.1070
540,226
1.8240 /lb
985,372.22
Protein
3.1909
419,727
2.9165 /lb
1,224,133.80
Other solids
5.7342
754,268
0.4312 /lb
325,240.36
Organic premium
2,626,329
14.25 /cwt
374,251.88
TOTAL DUE
2,908,998.26
Report MR-210  |  source: mart.v_customer_month_statement  |  run 11/03/2026 06:10  |  portal copy

--- page 2 of 2 ---
Deerfield Hills Milk Producers Cooperative, Inc.
Utica, New York 13502
CUSTOMER MONTHLY MILK STATEMENT
Customer
KVC  Kuyahoora Valley Creamery, LLC, Frankfort NY
Statement no.
KVC-2026-11
Receipts for
November 2026
Statement date
12/02/2026
Agreement
MSA-2024-031
Payment due
12/17/2026
Average test %
Pounds
Price
Amount $
Loads received
240
Milk received (farm weights)
13,041,956
Butterfat
4.1585
542,355
1.7618 /lb
955,521.04
Protein
3.3033
430,820
3.0127 /lb
1,297,931.41
Other solids
5.6424
735,880
0.4405 /lb
324,155.14
Organic premium
2,627,885
14.25 /cwt
374,473.61
TOTAL DUE
2,952,081.20
Report MR-210  |  source: mart.v_customer_month_statement  |  run 12/02/2026 06:10  |  portal copy
```

## MSA-2024-031\_supply\_agreement\_extract.pdf

[Open the file](inputs/MSA-2024-031_supply_agreement_extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MSA-2024-031  Deerfield Hills / Kuyahoora Valley Creamery  -  operating extract
Page 1
MILK SUPPLY AGREEMENT No. MSA-2024-031
Operating extract: Articles 1 to 10, Exhibits A and B (Q4 2026)
Between Deerfield Hills Milk Producers Cooperative, Inc., Utica, New York ("Seller") and Kuyahoora
Valley Creamery, LLC, Frankfort, New York ("Buyer"). Effective January 1, 2025, for three years. Articles
11 to 19 (insurance, default, force majeure, assignment, general) are omitted from this extract.
1. Definitions
"Load" means the milk carried on one tanker manifest. "Month" means a calendar month. A Load belongs to
the Month in which its gross weigh-in at Buyer's Frankfort plant took place, in prevailing Eastern time.
"Pickup" means the milk taken from one farm tank on one handheld ticket.
"Producer" means a member of Seller whose milk is delivered under this Agreement.
2. Quantity and delivery
2.1 Seller will supply, and Buyer will take, the volumes in Exhibit A, delivered to Buyer's receiving bays at
Frankfort, New York. Daily schedules are set by Seller's dispatch and Buyer's receiving office by 2:00 p.m. for
the following day.
2.2 Seller may substitute conventional for organic Loads, or the reverse, only with the consent of Buyer's
receiving office. A substituted Load is dispatched, received and paid under the program shown on its manifest.
3. Receipt and rejection
3.1 Every Load is screened for drug residue before unloading. A Load that screens positive is held until a
confirmatory test is complete. A Load confirmed positive is rejected; it is not received milk, title does not pass,
and it is not billed. A Load released after a negative confirmatory test is received in the ordinary way.
3.2 Buyer may refuse a Load above 45 degrees F, with a broken seal, or with an expired wash tag.
4. Weights
4.1 Milk is bought and paid for on farm weights: the pounds on Seller's handheld ticket for each Pickup, as
finally revised. Void tickets do not count.
4.2 Buyer will weigh each Load in and out. Buyer's scale weights are for verification and do not replace farm
weights. If farm weight and scale weight differ by more than 0.50% on any Load, the parties will look into that
Load together.
4.3 Buyer will keep its vehicle scales sealed and maintained as required by NIST Handbook 44 and will give
Seller a copy of any scale service report on request.
5. Components
5.1 Component pounds are the pounds of each Pickup multiplied by the final laboratory test for the sample
taken at that Pickup, added up for the Month. A voided test is not used.
5.2 "Butterfat" is as tested. "Protein" means true protein. "Other Solids" means solids-not-fat less true protein.
5.3 Samples are taken by the licensed hauler at the farm and tested at Seller's laboratory or at a laboratory
engaged by Seller.
6. Organic program
6.1 The organic premium in Exhibit B is paid on the pounds of each Load that is dispatched as organic and
that, at the time of pickup, may be sold and labeled as organic under the National Organic Program, 7 CFR
Part 205.

--- page 2 of 2 ---
MSA-2024-031  Deerfield Hills / Kuyahoora Valley Creamery  -  operating extract
Page 2
6.2 Seller keeps a current certificate on file for each organic Producer. Buyer keeps Seller's certificate and the
Load manifests with its own organic records.
6.3 Each party will tell the other in writing, without delay, of anything it learns that bears on the organic
standing of milk already delivered.
7. Price
7.1 Buyer pays the component prices and premium in Exhibit B. There is no separate charge for skim, fluid
carrier or hauling.
7.2 Seller will issue Exhibit B for each quarter at least ten days before the quarter begins.
8. Statements, payment and corrections
8.1 Seller will issue a monthly statement by the third business day after month end. Payment is due fifteen
days after the statement date.
8.2 Either party may have a statement corrected by written notice to the other given within 45 days after the
statement date, with enough detail to identify the Loads concerned. A statement not noticed within that time is
final between the parties, except as to milk found not to meet Article 6.
8.3 Buyer will pay the undisputed part of a statement when due and will not set off a disputed amount before
notice under 8.2.
9. Records and confidentiality
9.1 Each party may ask for the Load, weight and test records behind a statement.
9.2 Producers' names and farm locations are confidential to Seller and will not be given to Buyer. Where a
record has to be tied to a Producer, the producer number alone is used.
9.3 Neither party will disclose the prices in Exhibit B to any third party other than its auditors.
10. Notices
Notices go by e-mail with a copy by mail: for Seller, to the Manager, Customer Accounts, Utica; for Buyer, to
the Manager, Milk Procurement, Frankfort.
Exhibit A - Planned volumes, Q4 2026
October
November
December
Conventional loads per day
6
6
6
Organic loads per day
2
2
2
Planned pounds (million)
13.2
12.9
13.3
Exhibit B - Component prices and premium, Q4 2026
October
November
December
Butterfat, $ per lb
1.8240
1.7618
1.7405
Protein, $ per lb
2.9165
3.0127
3.0310
Other Solids, $ per lb
0.4312
0.4405
0.4390
Organic premium, $ per cwt
14.25
14.25
14.25
Issued 09/18/2026, Customer Accounts.
```

## dim\_farm.csv

[Open the file](inputs/dim_farm.csv) · CSV table, 8 KB

| farm\_key | farm\_no | farm\_name | town | county | route\_code | hauler\_code | program\_code | eff\_from | eff\_to | is\_current |
|---|---|---|---|---|---|---|---|---|---|---|
| -1 | UNK | Unknown |   |   |   |   |   | 1900-01-01 | 9999-12-31 | Y |
| 5001 | 1409 | Sugarbush Organic | Sangerfield | Oneida | O4 | DHH | ORG | 2019-03-23 | 2022-06-09 | N |
| 5002 | 1384 | Sweet Fern Dairy | Newport | Herkimer | C01 | KRL | CONV | 2019-03-26 | 9999-12-31 | Y |
| 5004 | 1458 | Wild Aster Organic | Boonville | Oneida | O4 | KRL | ORG | 2019-05-29 | 9999-12-31 | Y |
| 5007 | 1966 | Oriskany Meadows | Little Falls | Herkimer | C09 | MVT | CONV | 2019-05-29 | 9999-12-31 | Y |
| 5009 | 1847 | Three Silos Farm | Remsen | Oneida | C11 | KRL | CONV | 2019-05-30 | 2020-12-29 | N |
| 5012 | 1633 | Meadow Rue Farm | Little Falls | Herkimer | C10 | KRL | CONV | 2019-07-16 | 2026-11-03 | N |
| 5013 | 1494 | Stone Arch Dairy | Hamilton | Madison | C03 | MVT | CONV | 2019-07-29 | 2026-10-16 | N |
| 5015 | 1775 | Kettle Hole Pastures | Columbia | Herkimer | O2 | MVT | ORG | 2019-08-08 | 2023-03-17 | N |
| 5016 | 1945 | Bittersweet Farm | Remsen | Oneida | O1 | KRL | ORG | 2019-08-27 | 9999-12-31 | Y |
| 5020 | 1129 | Gray Barn Dairy | Deerfield | Oneida | C09 | DHH | CONV | 2019-09-04 | 2022-05-07 | N |
| 5023 | 1371 | Hop Yard Dairy | Newport | Herkimer | C08 | DHH | CONV | 2019-09-16 | 2026-11-16 | N |
| 5025 | 1866 | Red Clover Dairy | Hamilton | Madison | O1 | KRL | ORG | 2019-09-26 | 9999-12-31 | Y |
| 5028 | 1604 | Tassel Hill Dairy | Vernon | Oneida | C06 | MVT | CONV | 2019-10-15 | 9999-12-31 | Y |
| 5031 | 1149 | Ninety Six Corners Dairy | Little Falls | Herkimer | C11 | DHH | CONV | 2019-10-20 | 2026-11-16 | N |
| 5033 | 1752 | Fly Creek Pastures | Remsen | Oneida | O1 | KRL | ORG | 2019-10-27 | 9999-12-31 | Y |
| 5037 | 1607 | Black Creek Dairy | Edmeston | Otsego | C04 | DHH | CONV | 2019-11-02 | 2022-12-23 | N |
| 5038 | 1275 | Canal View Holsteins | Deerfield | Oneida | C08 | DHH | CONV | 2019-11-06 | 2026-11-16 | N |
| 5039 | 1650 | Sauquoit Creek Farm | Little Falls | Herkimer | C07 | MVT | CONV | 2019-11-20 | 2023-12-24 | N |
| 5043 | 1242 | Upper Lenox Farm | Sangerfield | Oneida | C04 | KRL | CONV | 2019-11-22 | 9999-12-31 | Y |
| 5046 | 1693 | Morning Fog Farm | Hamilton | Madison | O2 | MVT | ORG | 2019-11-26 | 2022-02-09 | N |
| 5047 | 1868 | Blue Vervain Organic | Winfield | Herkimer | O1 | KRL | ORG | 2020-01-06 | 9999-12-31 | Y |
| 5048 | 1148 | Fish Creek Farm | Hamilton | Madison | C10 | MVT | CONV | 2020-01-21 | 2023-09-15 | N |
| 5050 | 1935 | Split Rock Dairy | Edmeston | Otsego | C04 | DHH | CONV | 2020-01-22 | 2023-11-09 | N |
| 5051 | 1587 | Marsh Hawk Farm | Remsen | Oneida | O3 | KRL | ORG | 2020-02-04 | 2023-01-13 | N |
| 5053 | 1919 | Snow Fence Farm | Columbia | Herkimer | O3 | MVT | ORG | 2020-02-24 | 9999-12-31 | Y |
| 5056 | 1723 | Beaver Meadow Dairy | Boonville | Oneida | C12 | DHH | CONV | 2020-03-24 | 2022-09-13 | N |
| 5059 | 1845 | Moss Island Farm | Hamilton | Madison | C08 | DHH | CONV | 2020-04-05 | 2026-11-16 | N |
| 5063 | 1531 | Spruce Knob Farm | Richfield | Otsego | O2 | DHH | ORG | 2020-04-08 | 9999-12-31 | Y |
| 5065 | 1765 | Nine Mile Holsteins | Boonville | Oneida | C02 | DHH | CONV | 2020-04-12 | 9999-12-31 | Y |
| 5069 | 1452 | Long View Organic | Sangerfield | Oneida | O1 | KRL | ORG | 2020-04-14 | 9999-12-31 | Y |
| 5071 | 1937 | Thistle Down Dairy | Vernon | Oneida | O3 | MVT | ORG | 2020-04-14 | 9999-12-31 | Y |
| 5073 | 1757 | Hawkinsville Acres | Deerfield | Oneida | C05 | MVT | CONV | 2020-04-20 | 2022-08-10 | N |
| 5074 | 1546 | Wolf Hollow Farm | Boonville | Oneida | C11 | MVT | CONV | 2020-04-24 | 2022-03-29 | N |
| 5077 | 1297 | Steuben Hill Farm | Columbia | Herkimer | C03 | MVT | CONV | 2020-04-28 | 9999-12-31 | Y |
| 5079 | 1743 | Plank Road Dairy | Edmeston | Otsego | C12 | DHH | CONV | 2020-04-28 | 2023-12-03 | N |
| 5083 | 1456 | Shale Ledge Farm | Remsen | Oneida | C11 | MVT | CONV | 2020-05-22 | 2023-01-05 | N |
| 5084 | 1026 | Milkweed Hollow Farm | Edmeston | Otsego | O1 | KRL | ORG | 2020-05-23 | 9999-12-31 | Y |
| 5085 | 1438 | North Gage Dairy | Boonville | Oneida | C10 | DHH | CONV | 2020-06-10 | 2023-07-25 | N |
| 5086 | 1198 | Big Bend Dairy | Boonville | Oneida | C08 | KRL | CONV | 2020-06-17 | 2022-10-28 | N |
| 5090 | 1649 | Elm Tree Jerseys | Hamilton | Madison | C08 | DHH | CONV | 2020-06-18 | 2026-11-16 | N |
| 5091 | 1087 | Windfall Jerseys | Remsen | Oneida | C04 | KRL | CONV | 2020-07-14 | 9999-12-31 | Y |
| 5094 | 1393 | Trout Lily Farm | Vernon | Oneida | O3 | MVT | ORG | 2020-08-16 | 2026-10-26 | N |
| 5098 | 1016 | Barn Owl Pastures | Columbia | Herkimer | O4 | KRL | ORG | 2020-10-01 | 9999-12-31 | Y |
| 5101 | 1681 | Juniper Flat Dairy | Vernon | Oneida | O4 | KRL | ORG | 2020-10-07 | 9999-12-31 | Y |
| 5104 | 1729 | Paris Hill Dairy | Hamilton | Madison | C05 | MVT | CONV | 2020-11-18 | 2022-10-22 | N |
| 5107 | 1761 | Cedar Lake Farm | Remsen | Oneida | C05 | MVT | CONV | 2020-11-22 | 2024-02-01 | N |
| 5109 | 1628 | Chickadee Hill Farm | Columbia | Herkimer | O2 | DHH | ORG | 2020-11-23 | 9999-12-31 | Y |
| 5112 | 1582 | Limekiln Farm | Edmeston | Otsego | C05 | DHH | CONV | 2020-12-04 | 9999-12-31 | Y |
| 5113 | 1480 | Bridgewater Flats | Remsen | Oneida | C06 | DHH | CONV | 2020-12-18 | 2022-02-23 | N |
| 5116 | 1042 | Apple Rock Dairy | Hamilton | Madison | O3 | MVT | ORG | 2020-12-24 | 2026-10-26 | N |
| 5120 | 1847 | Three Silos Farm | Remsen | Oneida | C11 | DHH | CONV | 2020-12-29 | 2026-11-16 | N |
| 5122 | 1970 | Crooked Elm Dairy | Hamilton | Madison | C11 | DHH | CONV | 2021-01-07 | 2026-11-16 | N |
| 5123 | 1338 | Birdsfoot Farm | Winfield | Herkimer | O4 | MVT | ORG | 2021-03-07 | 2022-08-24 | N |
| 5127 | 1566 | Timothy Field Organic | Little Falls | Herkimer | O2 | DHH | ORG | 2021-03-07 | 9999-12-31 | Y |
| 5130 | 1567 | Larkspur Dairy | Brookfield | Madison | O2 | DHH | ORG | 2021-03-10 | 9999-12-31 | Y |
| 5133 | 1110 | Hemlock Run Organic | Sangerfield | Oneida | O2 | DHH | ORG | 2021-04-14 | 9999-12-31 | Y |
| 5134 | 1661 | Cold Spring Acres | Newport | Herkimer | C03 | DHH | CONV | 2021-05-29 | 2024-01-08 | N |
| 5135 | 1410 | Ridge Mills Farm | Hamilton | Madison | C12 | MVT | CONV | 2021-06-24 | 2026-10-05 | N |

… (44 more rows in the original file)

## dw\_milk\_receipt\_objects.sql

[Open the file](inputs/dw_milk_receipt_objects.sql) · SQL code, 3 KB

```
/* ---------------------------------------------------------------------------
   DHMP_DW  |  subject area: Milk Receipts          SQL Server 2019
   scripted from PROD 12/09/2026 14:22   (w.bowman)
   --------------------------------------------------------------------------- */

CREATE TABLE dw.dim_farm (
    farm_key       int           NOT NULL PRIMARY KEY,
    farm_no        varchar(8)    NOT NULL,          -- member / producer number
    farm_name      varchar(60)   NOT NULL,
    town           varchar(30)   NULL,
    county         varchar(20)   NULL,
    route_code     varchar(6)    NULL,
    hauler_code    char(3)       NULL,
    program_code   char(4)       NULL,              -- ORG | CONV
    eff_from       date          NOT NULL,          -- type 2. date the change was keyed in Member Services
    eff_to         date          NOT NULL,          -- = eff_from of next version; 9999-12-31 if current
    is_current     char(1)       NOT NULL
);

CREATE TABLE dw.fact_milk_receipt (
    receipt_key       bigint IDENTITY NOT NULL PRIMARY KEY,
    manifest_no       varchar(10)  NOT NULL,        -- one tanker load
    ticket_no         varchar(12)  NOT NULL,        -- handheld farm ticket (one farm tank)
    farm_key          int          NOT NULL,        -- -1 if not found at load time
    farm_no           varchar(8)   NOT NULL,
    pickup_date       date         NOT NULL,
    receipt_ts_utc    datetime2(0) NOT NULL,        -- gate message, gross weigh-in at plant
    receipt_date_key  int          NOT NULL,        -- CONVERT(int, CONVERT(char(8), receipt_ts_utc, 112))
    plant_code        char(3)      NOT NULL,
    load_program      char(4)      NULL,            -- from dispatch
    load_status       varchar(4)   NULL,            -- from gate message
    farm_lbs          int          NOT NULL,
    sample_id         varchar(10)  NULL,
    bf_pct            decimal(5,2) NULL,
    prot_pct          decimal(5,2) NULL,
    osol_pct          decimal(5,2) NULL,
    etl_batch_id      varchar(12)  NOT NULL
);
CREATE INDEX ix_fmr_datekey  ON dw.fact_milk_receipt (receipt_date_key) INCLUDE (farm_lbs);
CREATE INDEX ix_fmr_manifest ON dw.fact_milk_receipt (manifest_no, ticket_no);
GO

/* Customer monthly statement. Feeds SSRS report MR-210 and the customer portal. */
CREATE OR ALTER VIEW mart.v_customer_month_statement
AS
SELECT
    f.plant_code                                              AS customer_code,
    f.receipt_date_key / 100                                  AS yyyymm,
    COUNT(DISTINCT f.manifest_no)                             AS loads,
    SUM(f.farm_lbs)                                           AS total_lbs,
    AVG(f.bf_pct)                                             AS bf_pct,
    AVG(f.prot_pct)                                           AS prot_pct,
    AVG(f.osol_pct)                                           AS osol_pct,
    ROUND(SUM(f.farm_lbs) * AVG(f.bf_pct)   / 100.0, 0)       AS bf_lbs,
    ROUND(SUM(f.farm_lbs) * AVG(f.prot_pct) / 100.0, 0)       AS prot_lbs,
    ROUND(SUM(f.farm_lbs) * AVG(f.osol_pct) / 100.0, 0)       AS osol_lbs,
    SUM(CASE WHEN d.program_code = 'ORG' THEN f.farm_lbs ELSE 0 END) AS organic_lbs
FROM dw.fact_milk_receipt f
JOIN dw.dim_farm d
      ON  d.farm_no = f.farm_no
      AND f.pickup_date BETWEEN d.eff_from AND d.eff_to
GROUP BY f.plant_code, f.receipt_date_key / 100;
GO
```

## etl\_batch\_log.csv

[Open the file](inputs/etl_batch_log.csv) · CSV table, 13 KB

| batch\_id | job | start\_et | secs | src\_rows | ins\_rows | rej\_rows | status | message |
|---|---|---|---|---|---|---|---|---|
| B20261001-1 | SCD\_FARM | 2026-10-01 04:24:03 | 9 | 0 | 0 | 0 | COMPLETE |   |
| B20261001-1 | LD\_MILK\_RECEIPT | 2026-10-01 04:30:03 | 55 | 32 | 32 | 0 | COMPLETE |   |
| B20261001-1 | UPD\_COMPONENTS | 2026-10-01 04:39:03 | 28 | 32 | 32 | 0 | COMPLETE |   |
| B20261002-1 | SCD\_FARM | 2026-10-02 04:24:07 | 19 | 0 | 0 | 0 | COMPLETE |   |
| B20261002-1 | LD\_MILK\_RECEIPT | 2026-10-02 04:30:07 | 79 | 29 | 29 | 0 | COMPLETE |   |
| B20261002-1 | UPD\_COMPONENTS | 2026-10-02 04:39:07 | 33 | 29 | 29 | 0 | COMPLETE |   |
| B20261003-1 | SCD\_FARM | 2026-10-03 04:24:06 | 15 | 0 | 0 | 0 | COMPLETE |   |
| B20261003-1 | LD\_MILK\_RECEIPT | 2026-10-03 04:30:06 | 66 | 35 | 35 | 0 | COMPLETE |   |
| B20261003-1 | UPD\_COMPONENTS | 2026-10-03 04:39:06 | 29 | 35 | 35 | 0 | COMPLETE |   |
| B20261004-1 | SCD\_FARM | 2026-10-04 04:24:07 | 19 | 0 | 0 | 0 | COMPLETE |   |
| B20261004-1 | LD\_MILK\_RECEIPT | 2026-10-04 04:30:07 | 129 | 28 | 28 | 0 | COMPLETE |   |
| B20261004-1 | UPD\_COMPONENTS | 2026-10-04 04:39:07 | 23 | 28 | 28 | 0 | COMPLETE |   |
| B20261005-1 | SCD\_FARM | 2026-10-05 04:24:05 | 12 | 3 | 3 | 0 | COMPLETE |   |
| B20261005-1 | LD\_MILK\_RECEIPT | 2026-10-05 04:30:05 | 85 | 30 | 30 | 0 | COMPLETE |   |
| B20261005-1 | UPD\_COMPONENTS | 2026-10-05 04:39:05 | 42 | 30 | 30 | 0 | COMPLETE |   |
| B20261006-1 | SCD\_FARM | 2026-10-06 04:24:02 | 13 | 0 | 0 | 0 | COMPLETE |   |
| B20261006-1 | LD\_MILK\_RECEIPT | 2026-10-06 04:30:02 | 94 | 32 | 32 | 0 | COMPLETE |   |
| B20261006-1 | UPD\_COMPONENTS | 2026-10-06 04:39:02 | 38 | 32 | 32 | 0 | COMPLETE |   |
| B20261007-1 | SCD\_FARM | 2026-10-07 04:24:08 | 18 | 0 | 0 | 0 | COMPLETE |   |
| B20261007-1 | LD\_MILK\_RECEIPT | 2026-10-07 04:30:08 | 63 | 30 | 30 | 0 | COMPLETE |   |
| B20261007-1 | UPD\_COMPONENTS | 2026-10-07 04:39:08 | 34 | 30 | 30 | 0 | COMPLETE |   |
| B20261008-1 | SCD\_FARM | 2026-10-08 04:24:09 | 11 | 0 | 0 | 0 | COMPLETE |   |
| B20261008-1 | LD\_MILK\_RECEIPT | 2026-10-08 04:30:09 | 96 | 32 | 32 | 0 | COMPLETE |   |
| B20261008-1 | UPD\_COMPONENTS | 2026-10-08 04:39:09 | 42 | 32 | 32 | 0 | COMPLETE |   |
| B20261009-1 | SCD\_FARM | 2026-10-09 04:24:03 | 20 | 0 | 0 | 0 | COMPLETE |   |
| B20261009-1 | LD\_MILK\_RECEIPT | 2026-10-09 04:30:03 | 123 | 27 | 27 | 0 | COMPLETE |   |
| B20261009-1 | UPD\_COMPONENTS | 2026-10-09 04:39:03 | 31 | 27 | 27 | 0 | COMPLETE |   |
| B20261010-1 | SCD\_FARM | 2026-10-10 04:24:05 | 19 | 0 | 0 | 0 | COMPLETE |   |
| B20261010-1 | LD\_MILK\_RECEIPT | 2026-10-10 04:30:05 | 93 | 34 | 34 | 0 | COMPLETE |   |
| B20261010-1 | UPD\_COMPONENTS | 2026-10-10 04:39:05 | 35 | 34 | 34 | 0 | COMPLETE |   |
| B20261011-1 | SCD\_FARM | 2026-10-11 04:24:06 | 13 | 0 | 0 | 0 | COMPLETE |   |
| B20261011-1 | LD\_MILK\_RECEIPT | 2026-10-11 04:30:06 | 73 | 32 | 32 | 0 | COMPLETE |   |
| B20261011-1 | UPD\_COMPONENTS | 2026-10-11 04:39:06 | 26 | 32 | 32 | 0 | COMPLETE |   |
| B20261012-1 | SCD\_FARM | 2026-10-12 04:24:06 | 14 | 0 | 0 | 0 | COMPLETE |   |
| B20261012-1 | LD\_MILK\_RECEIPT | 2026-10-12 04:30:06 | 57 | 29 | 29 | 0 | COMPLETE |   |
| B20261012-1 | UPD\_COMPONENTS | 2026-10-12 04:39:06 | 24 | 29 | 29 | 0 | COMPLETE |   |
| B20261013-1 | SCD\_FARM | 2026-10-13 04:24:02 | 15 | 0 | 0 | 0 | COMPLETE |   |
| B20261013-1 | LD\_MILK\_RECEIPT | 2026-10-13 04:30:02 | 117 | 31 | 31 | 0 | COMPLETE |   |
| B20261013-1 | UPD\_COMPONENTS | 2026-10-13 04:39:02 | 22 | 31 | 31 | 0 | COMPLETE |   |
| B20261014-1 | SCD\_FARM | 2026-10-14 04:24:02 | 10 | 0 | 0 | 0 | COMPLETE |   |
| B20261014-1 | LD\_MILK\_RECEIPT | 2026-10-14 04:30:02 | 51 | 31 | 31 | 0 | COMPLETE |   |
| B20261014-1 | UPD\_COMPONENTS | 2026-10-14 04:39:02 | 31 | 31 | 31 | 0 | COMPLETE |   |
| B20261015-1 | SCD\_FARM | 2026-10-15 04:24:02 | 13 | 0 | 0 | 0 | COMPLETE |   |
| B20261015-1 | LD\_MILK\_RECEIPT | 2026-10-15 04:30:02 | 58 | 28 | 8 | 0 | FAILED | Msg 1205 deadlock victim on stg.milk\_receipt; restarted by ops 05:58 |
| B20261015-2 | LD\_MILK\_RECEIPT | 2026-10-15 05:58:06 | 57 | 28 | 28 | 0 | COMPLETE |   |
| B20261015-2 | UPD\_COMPONENTS | 2026-10-15 06:07:06 | 44 | 28 | 28 | 0 | COMPLETE |   |
| B20261016-1 | SCD\_FARM | 2026-10-16 04:24:04 | 11 | 2 | 2 | 0 | COMPLETE |   |
| B20261016-1 | LD\_MILK\_RECEIPT | 2026-10-16 04:30:04 | 88 | 35 | 35 | 0 | COMPLETE |   |
| B20261016-1 | UPD\_COMPONENTS | 2026-10-16 04:39:04 | 40 | 35 | 35 | 0 | COMPLETE |   |
| B20261017-1 | SCD\_FARM | 2026-10-17 04:24:03 | 19 | 0 | 0 | 0 | COMPLETE |   |
| B20261017-1 | LD\_MILK\_RECEIPT | 2026-10-17 04:30:03 | 128 | 27 | 27 | 0 | COMPLETE |   |
| B20261017-1 | UPD\_COMPONENTS | 2026-10-17 04:39:03 | 29 | 27 | 27 | 0 | COMPLETE |   |
| B20261018-1 | SCD\_FARM | 2026-10-18 04:24:02 | 16 | 0 | 0 | 0 | COMPLETE |   |
| B20261018-1 | LD\_MILK\_RECEIPT | 2026-10-18 04:30:02 | 56 | 31 | 31 | 0 | COMPLETE |   |
| B20261018-1 | UPD\_COMPONENTS | 2026-10-18 04:39:02 | 25 | 31 | 31 | 0 | COMPLETE |   |
| B20261019-1 | SCD\_FARM | 2026-10-19 04:24:03 | 13 | 0 | 0 | 0 | COMPLETE |   |
| B20261019-1 | LD\_MILK\_RECEIPT | 2026-10-19 04:30:03 | 106 | 33 | 33 | 0 | COMPLETE |   |
| B20261019-1 | UPD\_COMPONENTS | 2026-10-19 04:39:03 | 27 | 33 | 33 | 0 | COMPLETE |   |
| B20261020-1 | SCD\_FARM | 2026-10-20 04:24:04 | 17 | 0 | 0 | 0 | COMPLETE |   |

… (134 more rows in the original file)

## fact\_milk\_receipt\_extract.csv

[Open the file](inputs/fact_milk_receipt_extract.csv) · CSV table, 237 KB

| receipt\_key | manifest\_no | ticket\_no | farm\_key | farm\_no | pickup\_date | receipt\_ts\_utc | receipt\_date\_key | plant\_code | load\_program | load\_status | farm\_lbs | sample\_id | bf\_pct | prot\_pct | osol\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8841230 | M26123 | 10-006563 | 5023 | 1371 | 2026-09-29 | 2026-09-30 01:36:00 | 20260930 | KVC | CONV |   | 18589 | S418216 | 3.84 | 3.13 | 5.73 |
| 8841231 | M26123 | 10-006564 | 5038 | 1275 | 2026-09-29 | 2026-09-30 01:36:00 | 20260930 | KVC | CONV |   | 14670 | S418217 | 3.85 | 3.18 | 5.70 |
| 8841232 | M26123 | 10-006565 | 5160 | 1198 | 2026-09-29 | 2026-09-30 01:36:00 | 20260930 | KVC | CONV |   | 12600 | S418219 | 4.11 | 3.15 | 5.78 |
| 8841233 | M26123 | 10-006566 | 5059 | 1845 | 2026-09-29 | 2026-09-30 01:36:00 | 20260930 | KVC | CONV |   | 8898 | S418221 | 4.81 | 3.65 | 5.82 |
| 8841234 | M26123 | 10-006567 | 5090 | 1649 | 2026-09-29 | 2026-09-30 01:36:00 | 20260930 | KVC | CONV |   | 4672 | S418223 | 4.94 | 3.67 | 5.77 |
| 8841235 | M26124 | 13-002790 | 5120 | 1847 | 2026-09-29 | 2026-09-30 06:32:00 | 20260930 | KVC | CONV |   | 16077 | S418224 | 4.06 | 3.16 | 5.73 |
| 8841236 | M26124 | 13-002791 | 5122 | 1970 | 2026-09-29 | 2026-09-30 06:32:00 | 20260930 | KVC | CONV |   | 13536 | S418226 | 4.02 | 3.15 | 5.71 |
| 8841237 | M26124 | 13-002792 | 5165 | 1456 | 2026-09-29 | 2026-09-30 06:32:00 | 20260930 | KVC | CONV |   | 11121 | S418228 | 4.05 | 3.15 | 5.79 |
| 8841238 | M26124 | 13-002793 | 5031 | 1149 | 2026-09-29 | 2026-09-30 06:32:00 | 20260930 | KVC | CONV |   | 9714 | S418229 | 4.86 | 3.66 | 5.83 |
| 8841239 | M26124 | 13-002794 | 5147 | 1546 | 2026-09-29 | 2026-09-30 06:32:00 | 20260930 | KVC | CONV |   | 6134 | S418231 | 4.82 | 3.53 | 5.74 |
| 8841240 | M26127 | 03-002833 | 5002 | 1384 | 2026-09-30 | 2026-09-30 12:54:00 | 20260930 | KVC | CONV |   | 28765 | S418250 | 3.77 | 3.14 | 5.81 |
| 8841241 | M26127 | 03-002834 | 5002 | 1384 | 2026-09-30 | 2026-09-30 12:54:00 | 20260930 | KVC | CONV |   | 28797 | S418252 | 3.73 | 3.11 | 5.76 |
| 8841242 | M26133 | 15-007846 | 5047 | 1868 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 9277 | S418275 | 4.18 | 3.07 | 5.70 |
| 8841243 | M26133 | 15-007847 | 5033 | 1752 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 8388 | S418276 | 4.14 | 3.11 | 5.68 |
| 8841244 | M26133 | 15-007848 | 5084 | 1026 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 7441 | S418277 | 4.12 | 3.17 | 5.72 |
| 8841245 | M26133 | 15-007849 | 5069 | 1452 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 6833 | S418278 | 4.06 | 3.09 | 5.76 |
| 8841246 | M26133 | 15-007850 | 5025 | 1866 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 6129 | S418279 | 4.17 | 3.10 | 5.70 |
| 8841247 | M26133 | 15-007851 | 5016 | 1945 | 2026-09-30 | 2026-09-30 13:57:00 | 20260930 | KVC | ORG |   | 4971 | S418281 | 3.97 | 3.05 | 5.65 |
| 8841248 | M26128 | 06-007259 | 5163 | 1607 | 2026-09-30 | 2026-09-30 15:33:00 | 20260930 | KVC | CONV |   | 21191 | S418254 | 4.04 | 3.15 | 5.78 |
| 8841249 | M26128 | 06-007260 | 5091 | 1087 | 2026-09-30 | 2026-09-30 15:33:00 | 20260930 | KVC | CONV |   | 16617 | S418256 | 4.07 | 3.13 | 5.73 |
| 8841250 | M26128 | 06-007261 | 5043 | 1242 | 2026-09-30 | 2026-09-30 15:33:00 | 20260930 | KVC | CONV |   | 12202 | S418257 | 3.98 | 3.21 | 5.75 |
| 8841251 | M26128 | 06-007262 | 5180 | 1935 | 2026-09-30 | 2026-09-30 15:33:00 | 20260930 | KVC | CONV |   | 7296 | S418258 | 4.84 | 3.61 | 5.87 |
| 8841252 | M26129 | 07-003727 | 5152 | 1757 | 2026-09-30 | 2026-09-30 19:00:00 | 20260930 | KVC | CONV |   | 30795 | S418259 | 3.71 | 3.05 | 5.70 |
| 8841253 | M26129 | 07-003728 | 5190 | 1761 | 2026-09-30 | 2026-09-30 19:00:00 | 20260930 | KVC | CONV |   | 17302 | S418261 | 3.77 | 3.13 | 5.71 |
| 8841254 | M26129 | 07-003729 | 5159 | 1729 | 2026-09-30 | 2026-09-30 19:00:00 | 20260930 | KVC | CONV |   | 6293 | S418262 | 4.80 | 3.63 | 5.86 |
| 8841255 | M26129 | 07-003730 | 5112 | 1582 | 2026-09-30 | 2026-09-30 19:00:00 | 20260930 | KVC | CONV |   | 4054 | S418263 | 4.97 | 3.63 | 5.80 |
| 8841256 | M26134 | 17-004366 | 5094 | 1393 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 10077 | S418282 | 4.11 | 3.08 | 5.70 |
| 8841257 | M26134 | 17-004367 | 5116 | 1042 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 8711 | S418283 | 4.04 | 3.08 | 5.69 |
| 8841258 | M26134 | 17-004368 | 5181 | 1152 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 7876 | S418285 | 4.04 | 3.17 | 5.75 |
| 8841259 | M26134 | 17-004369 | 5169 | 1587 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 7046 | S418286 | 4.16 | 3.07 | 5.67 |
| 8841260 | M26134 | 17-004370 | 5071 | 1937 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 6237 | S418288 | 4.21 | 3.09 | 5.74 |
| 8841261 | M26134 | 17-004371 | 5053 | 1919 | 2026-09-30 | 2026-09-30 20:01:00 | 20260930 | KVC | ORG |   | 5451 | S418290 | 4.06 | 3.11 | 5.68 |
| 8841262 | M26130 | 05-004660 | 5013 | 1494 | 2026-09-30 | 2026-10-01 00:14:00 | 20261001 | KVC | CONV |   | 26032 | S418265 | 3.75 | 3.11 | 5.76 |
| 8841263 | M26130 | 05-004661 | 5188 | 1661 | 2026-09-30 | 2026-10-01 00:14:00 | 20261001 | KVC | CONV |   | 18479 | S418267 | 3.85 | 3.09 | 5.82 |
| 8841264 | M26130 | 05-004662 | 5077 | 1297 | 2026-09-30 | 2026-10-01 00:14:00 | 20261001 | KVC | CONV |   | 13027 | S418268 | 3.87 | 3.16 | 5.71 |
| 8841265 | M26131 | 04-003046 | 5136 | 1972 | 2026-09-30 | 2026-10-01 02:37:00 | 20261001 | KVC | CONV |   | 30431 | S418269 | 3.62 | 2.95 | 5.75 |
| 8841266 | M26131 | 04-003047 | 5065 | 1765 | 2026-09-30 | 2026-10-01 02:37:00 | 20261001 | KVC | CONV |   | 26444 | S418271 | 3.74 | 3.07 | 5.76 |
| 8841267 | M26132 | 08-006197 | 5028 | 1604 | 2026-09-30 | 2026-10-01 04:22:00 | 20261001 | KVC | CONV |   | 35436 | S418273 | 3.78 | 3.03 | 5.74 |
| 8841268 | M26132 | 08-006198 | 5143 | 1480 | 2026-09-30 | 2026-10-01 04:22:00 | 20261001 | KVC | CONV |   | 22760 | S418274 | 4.16 | 3.07 | 5.66 |
| 8841269 | M26135 | 12-005384 | 5176 | 1148 | 2026-10-01 | 2026-10-01 11:57:00 | 20261001 | KVC | CONV |   | 24411 | S418291 | 3.86 | 3.16 | 5.70 |
| 8841270 | M26135 | 12-005385 | 5175 | 1438 | 2026-10-01 | 2026-10-01 11:57:00 | 20261001 | KVC | CONV |   | 19108 | S418292 | 3.91 | 3.18 | 5.75 |
| 8841271 | M26135 | 12-005386 | 5012 | 1633 | 2026-10-01 | 2026-10-01 11:57:00 | 20261001 | KVC | CONV |   | 5979 | S418293 | 4.18 | 3.11 | 5.69 |
| 8841272 | M26141 | 16-006715 | 5171 | 1775 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 8900 | S418320 | 4.04 | 3.14 | 5.64 |
| 8841273 | M26141 | 16-006716 | 5109 | 1628 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 8143 | S418322 | 3.91 | 3.15 | 5.65 |
| 8841274 | M26141 | 16-006717 | 5133 | 1110 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 7015 | S418324 | 4.24 | 3.20 | 5.69 |
| 8841275 | M26141 | 16-006718 | 5142 | 1693 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 6378 | S418326 | 4.31 | 3.22 | 5.66 |
| 8841276 | M26141 | 16-006719 | 5130 | 1567 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 5880 | S418327 | 4.14 | 3.10 | 5.69 |
| 8841277 | M26141 | 16-006720 | 5063 | 1531 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 5292 | S418329 | 4.01 | 3.12 | 5.70 |
| 8841278 | M26141 | 16-006721 | 5127 | 1566 | 2026-10-01 | 2026-10-01 13:34:00 | 20261001 | KVC | ORG |   | 4277 | S418331 | 3.85 | 3.10 | 5.65 |
| 8841279 | M26136 | 09-003250 | 5186 | 1650 | 2026-10-01 | 2026-10-01 15:09:00 | 20261001 | KVC | CONV |   | 30135 | S418294 | 3.92 | 3.09 | 5.81 |
| 8841280 | M26136 | 09-003251 | 5186 | 1650 | 2026-10-01 | 2026-10-01 15:09:00 | 20261001 | KVC | CONV |   | 29424 | S418296 | 3.84 | 3.11 | 5.79 |
| 8841281 | M26137 | 14-007485 | 5185 | 1743 | 2026-10-01 | 2026-10-01 18:13:00 | 20261001 | KVC | CONV |   | 28752 | S418298 | 3.60 | 3.13 | 5.70 |
| 8841282 | M26137 | 14-007486 | 5135 | 1410 | 2026-10-01 | 2026-10-01 18:13:00 | 20261001 | KVC | CONV |   | 20094 | S418299 | 3.91 | 3.14 | 5.75 |
| 8841283 | M26137 | 14-007487 | 5156 | 1723 | 2026-10-01 | 2026-10-01 18:13:00 | 20261001 | KVC | CONV |   | 5227 | S418301 | 4.64 | 3.59 | 5.85 |
| 8841284 | M26142 | 18-002721 | 5004 | 1458 | 2026-10-01 | 2026-10-01 20:11:00 | 20261001 | KVC | ORG |   | 9636 | S418333 | 4.00 | 3.18 | 5.78 |
| 8841285 | M26142 | 18-002722 | 5098 | 1016 | 2026-10-01 | 2026-10-01 20:11:00 | 20261001 | KVC | ORG |   | 7974 | S418334 | 4.07 | 3.08 | 5.66 |
| 8841286 | M26142 | 18-002723 | 5155 | 1338 | 2026-10-01 | 2026-10-01 20:11:00 | 20261001 | KVC | ORG |   | 7497 | S418335 | 3.91 | 3.15 | 5.71 |
| 8841287 | M26142 | 18-002724 | 5150 | 1409 | 2026-10-01 | 2026-10-01 20:11:00 | 20261001 | KVC | ORG |   | 6625 | S418336 | 3.93 | 3.17 | 5.75 |
| 8841288 | M26142 | 18-002725 | 5101 | 1681 | 2026-10-01 | 2026-10-01 20:11:00 | 20261001 | KVC | ORG |   | 5746 | S418337 | 4.17 | 3.18 | 5.69 |

… (1,883 more rows and more columns in the original file)

## handheld\_tickets\_KVC\_0929-1201.csv

[Open the file](inputs/handheld_tickets_KVC_0929-1201.csv) · CSV table, 144 KB

| ticket\_no | rev\_no | ticket\_status | device\_id | manifest\_no | route | farm\_no | tank\_no | pickup\_ts\_local | farm\_lbs | temp\_f | sample\_id | rev\_ts\_local | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-007512 | 1 | F | HH11 | M26119 | C09 | 1129 | 1 | 2026-09-29 06:21 | 29631 | 37.0 | S418202 |   |   |
| 11-007513 | 1 | F | HH11 | M26119 | C09 | 1966 | 1 | 2026-09-29 07:07 | 20911 | 38.9 | S418203 |   |   |
| 12-005381 | 1 | F | HH12 | M26120 | C10 | 1148 | 1 | 2026-09-29 08:50 | 23461 | 39.2 | S418204 |   |   |
| 12-005382 | 1 | F | HH12 | M26120 | C10 | 1438 | 1 | 2026-09-29 08:56 | 19450 | 39.0 | S418206 |   |   |
| 12-005383 | 1 | F | HH12 | M26120 | C10 | 1633 | 1 | 2026-09-29 09:23 | 6016 | 39.1 | S418207 |   |   |
| 09-003248 | 1 | F | HH09 | M26121 | C07 | 1650 | 1 | 2026-09-29 13:26 | 29221 | 35.5 | S418208 |   |   |
| 09-003249 | 1 | F | HH09 | M26121 | C07 | 1650 | 2 | 2026-09-29 13:32 | 29659 | 36.5 | S418210 |   |   |
| 14-007482 | 1 | F | HH14 | M26122 | C12 | 1743 | 1 | 2026-09-29 15:52 | 29269 | 37.7 | S418212 |   |   |
| 14-007483 | 1 | F | HH14 | M26122 | C12 | 1410 | 1 | 2026-09-29 15:42 | 20663 | 37.5 | S418213 |   |   |
| 14-007484 | 1 | F | HH14 | M26122 | C12 | 1723 | 1 | 2026-09-29 16:20 | 5217 | 39.4 | S418214 |   |   |
| 10-006563 | 1 | F | HH10 | M26123 | C08 | 1371 | 1 | 2026-09-29 17:46 | 18589 | 36.2 | S418216 |   |   |
| 10-006564 | 1 | F | HH10 | M26123 | C08 | 1275 | 1 | 2026-09-29 18:47 | 14670 | 37.7 | S418217 |   |   |
| 10-006565 | 1 | F | HH10 | M26123 | C08 | 1198 | 1 | 2026-09-29 19:42 | 12600 | 35.7 | S418219 |   |   |
| 10-006566 | 1 | F | HH10 | M26123 | C08 | 1845 | 1 | 2026-09-29 20:07 | 8898 | 38.3 | S418221 |   |   |
| 10-006567 | 1 | F | HH10 | M26123 | C08 | 1649 | 1 | 2026-09-29 20:29 | 4672 | 36.2 | S418223 |   |   |
| 13-002790 | 1 | F | HH13 | M26124 | C11 | 1847 | 1 | 2026-09-29 23:57 | 16077 | 38.2 | S418224 |   |   |
| 13-002791 | 1 | F | HH13 | M26124 | C11 | 1970 | 1 | 2026-09-29 23:23 | 13536 | 36.6 | S418226 |   |   |
| 13-002792 | 1 | F | HH13 | M26124 | C11 | 1456 | 1 | 2026-09-29 23:17 | 11121 | 36.5 | S418228 |   |   |
| 13-002793 | 1 | F | HH13 | M26124 | C11 | 1149 | 1 | 2026-09-29 23:57 | 9714 | 37.9 | S418229 |   |   |
| 13-002794 | 1 | F | HH13 | M26124 | C11 | 1546 | 1 | 2026-09-29 23:22 | 6134 | 39.3 | S418231 |   |   |
| 16-006708 | 1 | F | HH16 | M26125 | O2 | 1775 | 1 | 2026-09-29 06:55 | 9150 | 37.6 | S418233 |   |   |
| 16-006709 | 1 | F | HH16 | M26125 | O2 | 1628 | 1 | 2026-09-29 05:54 | 8227 | 35.7 | S418235 |   |   |
| 16-006710 | 1 | F | HH16 | M26125 | O2 | 1110 | 1 | 2026-09-29 06:46 | 7024 | 38.0 | S418237 |   |   |
| 16-006711 | 1 | F | HH16 | M26125 | O2 | 1693 | 1 | 2026-09-29 08:08 | 6398 | 36.3 | S418238 |   |   |
| 16-006712 | 1 | F | HH16 | M26125 | O2 | 1567 | 1 | 2026-09-29 08:24 | 5982 | 38.9 | S418240 |   |   |
| 16-006713 | 1 | F | HH16 | M26125 | O2 | 1531 | 1 | 2026-09-29 08:36 | 5269 | 35.5 | S418241 |   |   |
| 16-006714 | 1 | F | HH16 | M26125 | O2 | 1566 | 1 | 2026-09-29 09:07 | 4248 | 37.9 | S418242 |   |   |
| 18-002716 | 1 | F | HH18 | M26126 | O4 | 1458 | 1 | 2026-09-29 13:27 | 9294 | 38.2 | S418244 |   |   |
| 18-002717 | 1 | F | HH18 | M26126 | O4 | 1016 | 1 | 2026-09-29 13:14 | 7969 | 38.8 | S418245 |   |   |
| 18-002718 | 1 | F | HH18 | M26126 | O4 | 1338 | 1 | 2026-09-29 13:31 | 7453 | 39.3 | S418246 |   |   |
| 18-002719 | 1 | F | HH18 | M26126 | O4 | 1409 | 1 | 2026-09-29 14:38 | 6547 | 39.2 | S418247 |   |   |
| 18-002720 | 1 | F | HH18 | M26126 | O4 | 1681 | 1 | 2026-09-29 14:51 | 5694 | 35.4 | S418249 |   |   |
| 03-002833 | 1 | F | HH03 | M26127 | C01 | 1384 | 1 | 2026-09-30 07:47 | 28765 | 35.2 | S418250 |   |   |
| 03-002834 | 1 | F | HH03 | M26127 | C01 | 1384 | 2 | 2026-09-30 07:43 | 28797 | 36.2 | S418252 |   |   |
| 06-007259 | 1 | F | HH06 | M26128 | C04 | 1607 | 1 | 2026-09-30 08:44 | 21191 | 36.2 | S418254 |   |   |
| 06-007260 | 1 | F | HH06 | M26128 | C04 | 1087 | 1 | 2026-09-30 09:06 | 16617 | 37.4 | S418256 |   |   |
| 06-007261 | 1 | F | HH06 | M26128 | C04 | 1242 | 1 | 2026-09-30 09:36 | 12202 | 38.6 | S418257 |   |   |
| 06-007262 | 1 | F | HH06 | M26128 | C04 | 1935 | 1 | 2026-09-30 10:15 | 7296 | 38.8 | S418258 |   |   |
| 07-003727 | 1 | F | HH07 | M26129 | C05 | 1757 | 1 | 2026-09-30 12:07 | 30795 | 35.9 | S418259 |   |   |
| 07-003728 | 1 | F | HH07 | M26129 | C05 | 1761 | 1 | 2026-09-30 13:09 | 17302 | 38.0 | S418261 |   |   |
| 07-003729 | 1 | F | HH07 | M26129 | C05 | 1729 | 1 | 2026-09-30 13:09 | 6293 | 36.0 | S418262 |   |   |
| 07-003730 | 1 | F | HH07 | M26129 | C05 | 1582 | 1 | 2026-09-30 13:42 | 4054 | 35.4 | S418263 |   |   |
| 05-004660 | 1 | F | HH05 | M26130 | C03 | 1494 | 1 | 2026-09-30 18:23 | 26032 | 38.9 | S418265 |   |   |
| 05-004661 | 1 | F | HH05 | M26130 | C03 | 1661 | 1 | 2026-09-30 18:31 | 18479 | 36.5 | S418267 |   |   |
| 05-004662 | 1 | F | HH05 | M26130 | C03 | 1297 | 1 | 2026-09-30 19:00 | 13027 | 35.8 | S418268 |   |   |
| 04-003046 | 1 | F | HH04 | M26131 | C02 | 1972 | 1 | 2026-09-30 20:38 | 30431 | 37.9 | S418269 |   |   |
| 04-003047 | 1 | F | HH04 | M26131 | C02 | 1765 | 1 | 2026-09-30 21:26 | 26444 | 35.6 | S418271 |   |   |
| 08-006197 | 1 | F | HH08 | M26132 | C06 | 1604 | 1 | 2026-09-30 22:23 | 35436 | 37.0 | S418273 |   |   |
| 08-006198 | 1 | F | HH08 | M26132 | C06 | 1480 | 1 | 2026-09-30 23:08 | 22760 | 38.1 | S418274 |   |   |
| 15-007846 | 1 | F | HH15 | M26133 | O1 | 1868 | 1 | 2026-09-30 06:24 | 9277 | 35.6 | S418275 |   |   |
| 15-007847 | 1 | F | HH15 | M26133 | O1 | 1752 | 1 | 2026-09-30 07:22 | 8388 | 36.4 | S418276 |   |   |
| 15-007848 | 1 | F | HH15 | M26133 | O1 | 1026 | 1 | 2026-09-30 06:48 | 7441 | 36.5 | S418277 |   |   |
| 15-007849 | 1 | F | HH15 | M26133 | O1 | 1452 | 1 | 2026-09-30 07:30 | 6833 | 38.8 | S418278 |   |   |
| 15-007850 | 1 | F | HH15 | M26133 | O1 | 1866 | 1 | 2026-09-30 08:16 | 6129 | 36.1 | S418279 |   |   |
| 15-007851 | 1 | F | HH15 | M26133 | O1 | 1945 | 1 | 2026-09-30 08:34 | 4971 | 36.6 | S418281 |   |   |
| 17-004366 | 1 | F | HH17 | M26134 | O3 | 1393 | 1 | 2026-09-30 11:52 | 10077 | 38.5 | S418282 |   |   |
| 17-004367 | 1 | F | HH17 | M26134 | O3 | 1042 | 1 | 2026-09-30 13:26 | 8711 | 38.5 | S418283 |   |   |
| 17-004368 | 1 | F | HH17 | M26134 | O3 | 1152 | 1 | 2026-09-30 12:52 | 7876 | 38.1 | S418285 |   |   |
| 17-004369 | 1 | F | HH17 | M26134 | O3 | 1587 | 1 | 2026-09-30 13:49 | 7046 | 37.3 | S418286 |   |   |

… (1,928 more rows in the original file)

## lab\_component\_results.csv

[Open the file](inputs/lab_component_results.csv) · CSV table, 152 KB

| sample\_id | lab | rcvd\_date | test\_date | run\_no | result\_status | butterfat | protein | prot\_method | other\_solids | snf | scc\_k | urea\_n | analyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S418202 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.81 | 3.06 | PN x 6.38 | 5.75 | 8.81 | 240 | 12.2 | r4 |
| S418203 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.92 | 3.05 | PN x 6.38 | 5.72 | 8.77 | 62 | 10.8 | t2 |
| S418204 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.83 | 3.16 | PN x 6.38 | 5.71 | 8.87 | 260 | 11.2 | r7 |
| S418206 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.94 | 3.16 | PN x 6.38 | 5.75 | 8.91 | 102 | 13.6 | t2 |
| S418207 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.23 | 3.05 | PN x 6.38 | 5.68 | 8.73 | 261 | 10.7 | r4 |
| S418208 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.91 | 3.11 | PN x 6.38 | 5.78 | 8.89 | 200 | 10.9 | t2 |
| S418210 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.93 | 3.12 | PN x 6.38 | 5.77 | 8.89 | 209 | 10.5 | r4 |
| S418212 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.60 | 3.10 | PN x 6.38 | 5.71 | 8.81 | 185 | 12.2 | r7 |
| S418213 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.94 | 3.16 | PN x 6.38 | 5.75 | 8.91 | 150 | 8.9 | r7 |
| S418214 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.60 | 3.57 | PN x 6.38 | 5.83 | 9.40 | 112 | 12.7 | r4 |
| S418216 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.84 | 3.13 | PN x 6.38 | 5.73 | 8.86 | 99 | 10.3 | r7 |
| S418217 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.85 | 3.18 | PN x 6.38 | 5.70 | 8.88 | 64 | 9.7 | r7 |
| S418219 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.11 | 3.15 | PN x 6.38 | 5.78 | 8.93 | 306 | 12.6 | t2 |
| S418221 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.81 | 3.65 | PN x 6.38 | 5.82 | 9.47 | 153 | 10.7 | t2 |
| S418223 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.94 | 3.67 | PN x 6.38 | 5.77 | 9.44 | 88 | 9.1 | r7 |
| S418224 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.06 | 3.16 | PN x 6.38 | 5.73 | 8.89 | 166 | 9.3 | r7 |
| S418226 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.02 | 3.15 | PN x 6.38 | 5.71 | 8.86 | 170 | 10.6 | r4 |
| S418228 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.05 | 3.15 | PN x 6.38 | 5.79 | 8.94 | 158 | 11.6 | r4 |
| S418229 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.86 | 3.66 | PN x 6.38 | 5.83 | 9.49 | 139 | 12.3 | t2 |
| S418231 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.82 | 3.53 | PN x 6.38 | 5.74 | 9.27 | 201 | 13.9 | r4 |
| S418233 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.06 | 3.09 | PN x 6.38 | 5.64 | 8.73 | 102 | 12.7 | t2 |
| S418235 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.98 | 3.16 | PN x 6.38 | 5.64 | 8.80 | 117 | 10.7 | r7 |
| S418237 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.19 | 3.15 | PN x 6.38 | 5.73 | 8.88 | 135 | 11.8 | t2 |
| S418238 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.25 | 3.21 | PN x 6.38 | 5.67 | 8.88 | 159 | 11.1 | t2 |
| S418240 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.07 | 3.11 | PN x 6.38 | 5.67 | 8.78 | 214 | 9.7 | r7 |
| S418241 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.06 | 3.13 | PN x 6.38 | 5.71 | 8.84 | 109 | 10.8 | t2 |
| S418242 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.00 | 3.08 | PN x 6.38 | 5.67 | 8.75 | 114 | 10.0 | r7 |
| S418244 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.05 | 3.23 | PN x 6.38 | 5.73 | 8.96 | 155 | 15.1 | r4 |
| S418245 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.06 | 3.08 | PN x 6.38 | 5.65 | 8.73 | 226 | 11.5 | r7 |
| S418246 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.96 | 3.17 | PN x 6.38 | 5.71 | 8.88 | 156 | 12.1 | t2 |
| S418247 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 3.94 | 3.14 | PN x 6.38 | 5.73 | 8.87 | 62 | 8.5 | r4 |
| S418249 | L1 | 2026-09-30 | 2026-09-30 | 1 | F | 4.22 | 3.18 | PN x 6.38 | 5.65 | 8.83 | 199 | 13.2 | t2 |
| S418250 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.77 | 3.14 | PN x 6.38 | 5.81 | 8.95 | 159 | 9.2 | t2 |
| S418252 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.73 | 3.11 | PN x 6.38 | 5.76 | 8.87 | 129 | 11.6 | r4 |
| S418254 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.04 | 3.15 | PN x 6.38 | 5.78 | 8.93 | 166 | 11.5 | r4 |
| S418256 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.07 | 3.13 | PN x 6.38 | 5.73 | 8.86 | 235 | 11.2 | t2 |
| S418257 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.98 | 3.21 | PN x 6.38 | 5.75 | 8.96 | 124 | 12.9 | r7 |
| S418258 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.84 | 3.61 | PN x 6.38 | 5.87 | 9.48 | 112 | 12.6 | r4 |
| S418259 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.71 | 3.05 | PN x 6.38 | 5.70 | 8.75 | 159 | 12.2 | r4 |
| S418261 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.77 | 3.13 | PN x 6.38 | 5.71 | 8.84 | 153 | 11.0 | t2 |
| S418262 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.80 | 3.63 | PN x 6.38 | 5.86 | 9.49 | 228 | 11.7 | t2 |
| S418263 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.97 | 3.63 | PN x 6.38 | 5.80 | 9.43 | 184 | 13.2 | t2 |
| S418265 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.75 | 3.11 | PN x 6.38 | 5.76 | 8.87 | 140 | 14.4 | r7 |
| S418267 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.85 | 3.09 | PN x 6.38 | 5.82 | 8.91 | 211 | 12.8 | r7 |
| S418268 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.87 | 3.16 | PN x 6.38 | 5.71 | 8.87 | 142 | 11.0 | r7 |
| S418269 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.62 | 2.95 | PN x 6.38 | 5.75 | 8.70 | 227 | 10.3 | r4 |
| S418271 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.74 | 3.07 | PN x 6.38 | 5.76 | 8.83 | 223 | 13.7 | r7 |
| S418273 | L1 | 2026-10-02 | 2026-10-02 | 1 | F | 3.78 | 3.03 | PN x 6.38 | 5.74 | 8.77 | 62 | 12.6 | r7 |
| S418274 | L1 | 2026-10-02 | 2026-10-02 | 1 | F | 4.16 | 3.07 | PN x 6.38 | 5.66 | 8.73 | 200 | 13.3 | t2 |
| S418275 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.18 | 3.07 | PN x 6.38 | 5.70 | 8.77 | 180 | 11.9 | r4 |
| S418276 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.14 | 3.11 | PN x 6.38 | 5.68 | 8.79 | 241 | 11.8 | r4 |
| S418277 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.12 | 3.17 | PN x 6.38 | 5.72 | 8.89 | 144 | 11.8 | r4 |
| S418278 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.06 | 3.09 | PN x 6.38 | 5.76 | 8.85 | 181 | 11.4 | t2 |
| S418279 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.17 | 3.10 | PN x 6.38 | 5.70 | 8.80 | 115 | 10.5 | t2 |
| S418281 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 3.97 | 3.05 | PN x 6.38 | 5.65 | 8.70 | 193 | 13.7 | r4 |
| S418282 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.11 | 3.08 | PN x 6.38 | 5.70 | 8.78 | 221 | 9.9 | t2 |
| S418283 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.04 | 3.08 | PN x 6.38 | 5.69 | 8.77 | 214 | 11.8 | r7 |
| S418285 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.04 | 3.17 | PN x 6.38 | 5.75 | 8.92 | 131 | 12.4 | t2 |
| S418286 | L1 | 2026-10-01 | 2026-10-01 | 1 | F | 4.16 | 3.07 | PN x 6.38 | 5.67 | 8.74 | 185 | 12.7 | r7 |

… (1,919 more rows in the original file)

## organic\_certificate\_register.xlsx

[Open the file](inputs/organic_certificate_register.xlsx) · Excel workbook, 7 KB

**Sheet: Organic certs**

| Member Services - Organic Certificate Register |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Last updated 12/07/2026 BH |   |   |   |   |   |   |   |
| Farm no | Farm | Certifier | Cert no | Effective | Status | Status date | Remarks |
| 1016 | Barn Owl Pastures | NEOV | NEOV-4520 | 2021-07-07 | Certified |   | Annual update rec'd 9/14 |
| 1026 | Milkweed Hollow Farm | NEOV | NEOV-1376 | 2020-10-12 | Certified |   | Inspection 10/8, no issues |
| 1042 | Apple Rock Dairy | Champlain OC | COC 8121 | 2021-10-08 | Certified |   |   |
| 1110 | Hemlock Run Organic | NEOV | NEOV-1812 | 2019-10-18 | Certified |   | Annual update rec'd 11/2 |
| 1152 | Goldenrod Acres | Champlain OC | COC 5574 | 2014-09-10 | Certified |   | NoPS issued 10/27/26 (input records). Mediation req'd 11/9, pending |
| 1338 | Birdsfoot Farm | Champlain OC | COC 7127 | 2016-01-26 | Certified |   | Inspection 11/17, report pending |
| 1393 | Trout Lily Farm | NEOV | NEOV-7935 | 2018-01-14 | Certified |   |   |
| 1409 | Sugarbush Organic | NEOV | NEOV-5610 | 2017-09-28 | Certified |   | OSP amended - added 22 ac |
| 1452 | Long View Organic | Champlain OC | COC 1564 | 2024-07-26 | Certified |   |   |
| 1458 | Wild Aster Organic | Champlain OC | COC 3096 | 2020-02-28 | Certified |   | Cert copy re-requested, rec'd 10/30 |
| 1531 | Spruce Knob Farm | NEOV | NEOV-3277 | 2020-01-17 | Certified |   |   |
| 1566 | Timothy Field Organic | NEOV | NEOV-5409 | 2022-09-16 | Certified |   |   |
| 1567 | Larkspur Dairy | Champlain OC | COC 4458 | 2023-11-02 | Certified |   |   |
| 1587 | Marsh Hawk Farm | NEOV | NEOV-4495 | 2015-09-14 | Certified |   |   |
| 1628 | Chickadee Hill Farm | NEOV | NEOV-6425 | 2024-08-08 | Certified |   |   |
| 1633 | Meadow Rue Farm | NEOV | NEOV-8162 | 2026-10-20 | Certified |   | New cert. Was transitional. Cert copy rec'd 10/21 |
| 1681 | Juniper Flat Dairy | NEOV | NEOV-2683 | 2022-05-07 | Certified |   |   |
| 1693 | Morning Fog Farm | NEOV | NEOV-6864 | 2015-05-01 | Suspended | 2026-11-05 | Suspension eff 11/5/26. Ltr rec'd Member Svcs 11/18, appeal not filed |
| 1752 | Fly Creek Pastures | NEOV | NEOV-8110 | 2019-08-20 | Certified |   |   |
| 1775 | Kettle Hole Pastures | NEOV | NEOV-8449 | 2021-02-18 | Certified |   |   |
| 1866 | Red Clover Dairy | NEOV | NEOV-3114 | 2015-08-28 | Certified |   |   |
| 1868 | Blue Vervain Organic | Champlain OC | COC 6628 | 2020-05-05 | Certified |   |   |
| 1919 | Snow Fence Farm | NEOV | NEOV-1872 | 2020-09-22 | Certified |   |   |
| 1937 | Thistle Down Dairy | NEOV | NEOV-3426 | 2017-03-22 | Certified |   |   |
| 1945 | Bittersweet Farm | NEOV | NEOV-5674 | 2021-03-21 | Certified |   |   |
| 1996 | Pine Grosbeak Farm | NEOV | NEOV-3071 | 2017-05-02 | Surrendered | 2025-12-31 | Sold herd |
