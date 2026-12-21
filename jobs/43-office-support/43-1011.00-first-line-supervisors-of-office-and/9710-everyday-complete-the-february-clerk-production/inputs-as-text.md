# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-02\_production\_standards.docx

[Open the file](inputs/PS-02_production_standards.docx) · Word document, 38 KB

#### PS-02 Production Standards and Monthly Review

Harrisburg Imaging & Records, LLC \| Rev. 6, effective 11/03/2025 \| Owner: Hannah Cruz, Operations Manager

#### 1. Standards

| **Step** | **Counted in**       | **WF Well files** | **MC Clinic charts** | **AP AP invoices** |
|----------|----------------------|-------------------|----------------------|--------------------|
| PREP     | Sheets per hour      | 600               | 800                  | 1,100              |
| SCAN     | Images kept per hour | 1,700             | 2,600                | 3,200              |
| INDEX    | Documents per hour   | 100               | 130                  | 200                |

Images kept is the count after blank backs are dropped. Well files are indexed on API number, operator, lease and well, document type and date. Charts on chart number, name, date of birth and document type. Invoices on vendor, invoice number, date, amount and PO.

#### 2. New clerks

Speed target is 60% of standard for weeks 1 to 4, 80% for weeks 5 to 8, and 100% from week 9. Week 1 is the week they start. Accuracy is shown from the start but not rated until week 5. The accuracy target is the same for everybody.

#### 3. Cleaning up the record

Do this before working out anybody's numbers. List every change on the Corrections tab with where it came from.

- **Open batches.** If a batch was left open overnight, count from start to clock-out, then clock-in to stop. Breaks and lunch go in PauseMin, so they are already out of Hrs.

- **Scan counts.** Scanner 1 keeps its own count. If BatchTrack is more than 1% away from the scanner job log, use the scanner. Leave smaller differences alone.

- **Downtime.** If somebody stayed logged on to a batch while the equipment was down, take that time (less lunch) off the batch and put it under DOWN.

- **Wrong login.** Work goes to the person who did it. Move the lines, and any QC errors that went with them.

- **Floor work.** Boxes, truck and other floor work nobody logged goes under HSK, using the times in the floor log.

- **Same work entered twice.** Keep the kiosk entry (Src K), drop the one typed in by hand (Src M).

- **Blank count.** Use the lot quantity on the QC log.

- **Rework.** Type R lines are rework and never earn credit. If you are fixing your own errors the hours stay in your direct hours. If you are fixing somebody else's, the hours move to RWK.

#### 4. The numbers

| **Measure**  | **How it is worked out**                                                                                                                       |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Direct hours | Hours logged to batches (PREP, SCAN, INDEX), after corrections                                                                                 |
| Earned hours | Credited quantity divided by the standard for that step and job, added up over all jobs                                                        |
| Speed %      | Earned hours / direct hours                                                                                                                    |
| Speed index  | Speed % / the person's speed target                                                                                                            |
| Accuracy     | 1 - errors / items sampled, by QC date, by step. Errors are charged to whoever did the original work on the batch, not whoever touched it last |
| Logged %     | (Direct + MTG + HSK + DOWN + TRN + RWK) / hours worked on the time clock. The two paid breaks are not logged, so nobody hits 100%              |

#### 5. Ratings

| **Rating** | **Rule**                                                                                                                    |
|------------|-----------------------------------------------------------------------------------------------------------------------------|
| Speed      | Above: index 110% or more. On: 95% up to 110%. Below: under 95%                                                             |
| Quality    | On: at or over target in every step that is rated. Below: under target in any. Targets: PREP 99.0%, SCAN 99.5%, INDEX 98.5% |
| Overall    | Strong: speed Above and quality On. Solid: speed On and quality On. Needs work: either one Below                            |

A step with fewer than three batches checked in the month is shown but not rated. Logged % is not part of the rating. We look for 86% or better.

#### 6. What happens next

| **Result**                           | **Next step**                                                                                                                                                                              |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Quality Below, first month           | Go over the actual errors together. Two extra batches a week to QC until the next review.                                                                                                  |
| Quality Below, second month in a row | Every batch they finish in that step goes to QC, starting the Monday after the check-in, until ten in a row have one error or none. Supervisor sits with them for an hour that first week. |
| Speed Below                          | Watch one batch start to finish with them and find out what is slowing it down.                                                                                                            |
| Logged % under 86%                   | Not a rating. Walk through a few days of the log together and find the gaps.                                                                                                               |
| Strong                               | Tell them so.                                                                                                                                                                              |

#### 7. Check-in sheets

One page per clerk on the check-in form, written to the person. Use their own numbers and real batches, not the team ranking, and leave other people's names off. Leave the clerk comments and signatures blank. The supervisor and the clerk each keep a copy.

## batchtrack\_export\_2026-02.csv

[Open the file](inputs/batchtrack_export_2026-02.csv) · CSV table, 44 KB

| Entry | Login | Station | Batch | Job | Step | Seg | Type | Start | Stop | PauseMin | Hrs | Qty | Unit | Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48207 | aharper | X1 |   | MTG | IND |   |   | 02/02/2026 08:01 | 02/02/2026 08:15 | 0 | 0.23 |   |   | K |
| 48209 | kmatthews | P1 |   | MTG | IND |   |   | 02/02/2026 08:02 | 02/02/2026 08:15 | 0 | 0.22 |   |   | K |
| 48210 | mtorres | P2 |   | MTG | IND |   |   | 02/02/2026 08:03 | 02/02/2026 08:15 | 0 | 0.20 |   |   | K |
| 48211 | bwallace | S1 |   | MTG | IND |   |   | 02/02/2026 08:03 | 02/02/2026 08:15 | 0 | 0.20 |   |   | K |
| 48212 | hweber | X2 |   | MTG | IND |   |   | 02/02/2026 08:03 | 02/02/2026 08:15 | 0 | 0.20 |   |   | K |
| 48213 | aharper | X1 | MC-0446 | MC | INDEX | 2 | N | 02/02/2026 08:17 | 02/02/2026 08:40 | 0 | 0.38 | 49 | DOC | K |
| 48214 | bwallace | S1 | MC-0452 | MC | SCAN | 2 | N | 02/02/2026 08:17 | 02/02/2026 09:01 | 0 | 0.73 | 2077 | IMG | K |
| 48215 | hweber | X2 | WF-1101 | WF | INDEX | 2 | N | 02/02/2026 08:16 | 02/02/2026 10:26 | 15 | 1.92 | 217 | DOC | K |
| 48217 | kmatthews | P1 | WF-1120 | WF | PREP | 2 | N | 02/02/2026 08:18 | 02/02/2026 10:26 | 15 | 1.88 | 1209 | SHT | K |
| 48218 | bwallace | S1 | WF-1118 | WF | SCAN | 1 | N | 02/02/2026 09:05 | 02/02/2026 10:50 | 15 | 1.50 | 2587 | IMG | K |
| 48219 | mtorres | P2 | WF-1119 | WF | PREP | 2 | N | 02/02/2026 08:18 | 02/02/2026 11:33 | 15 | 3.00 | 1168 | SHT | K |
| 48220 | bwallace | S1 | AP-0309 | AP | SCAN | 1 | N | 02/02/2026 10:51 | 02/02/2026 11:40 | 0 | 0.82 | 2569 | IMG | K |
| 48221 | aharper | X1 | AP-0306 | AP | INDEX | 1 | N | 02/02/2026 08:43 | 02/02/2026 11:48 | 15 | 2.83 | 523 | DOC | K |
| 48222 | hweber | X2 | MC-0448 | MC | INDEX | 1 | N | 02/02/2026 10:27 | 02/02/2026 12:44 | 30 | 1.78 | 253 | DOC | K |
| 48223 | bwallace | S1 | WF-1120 | WF | SCAN | 1 | N | 02/02/2026 11:41 | 02/02/2026 13:16 | 30 | 1.08 | 1999 | IMG | K |
| 48225 | kmatthews | P1 | MC-0454 | MC | PREP | 1 | N | 02/02/2026 10:44 | 02/02/2026 13:34 | 30 | 2.33 | 2127 | SHT | K |
| 48226 | bwallace | S1 | WF-1119 | WF | SCAN | 1 | N | 02/02/2026 13:20 | 02/02/2026 14:57 | 15 | 1.37 | 2383 | IMG | K |
| 48228 | hweber | X2 | WF-1103 | WF | INDEX | 1 | N | 02/02/2026 12:48 | 02/02/2026 15:16 | 15 | 2.22 | 259 | DOC | K |
| 48229 | aharper | X1 | MC-0447 | MC | INDEX | 1 | N | 02/02/2026 11:50 | 02/02/2026 15:23 | 45 | 2.80 | 370 | DOC | K |
| 48230 | bwallace | S1 | MC-0454 | MC | SCAN | 1 | N | 02/02/2026 14:58 | 02/02/2026 16:13 | 0 | 1.25 | 3257 | IMG | K |
| 48231 | mtorres | P2 | WF-1122 | WF | PREP | 1 | N | 02/02/2026 11:37 | 02/02/2026 16:23 | 45 | 4.02 | 2168 | SHT | K |
| 48232 | aharper | X1 | WF-1104 | WF | INDEX | 1 | N | 02/02/2026 15:27 | 02/02/2026 16:23 | 0 | 0.93 | 98 | DOC | K |
| 48233 | kmatthews | P1 | WF-1123 | WF | PREP | 1 | N | 02/02/2026 13:46 | 02/02/2026 16:24 | 15 | 2.38 | 1563 | SHT | K |
| 48234 | hweber | X2 | WF-1102 | WF | INDEX | 1 | N | 02/02/2026 15:20 | 02/02/2026 16:25 | 0 | 1.08 | 138 | DOC | K |
| 48235 | gshaw | P3 | WF-1121 | WF | PREP | 2 | N | 02/02/2026 12:33 | 02/02/2026 16:28 | 15 | 3.67 | 2088 | SHT | K |
| 48237 | gshaw | P3 | WF-1124 | WF | PREP | 1 | N | 02/02/2026 16:29 | 02/02/2026 17:28 | 0 | 0.98 | 628 | SHT | K |
| 48238 | kmatthews | P1 | WF-1123 | WF | PREP | 2 | N | 02/03/2026 08:01 | 02/03/2026 09:13 | 0 | 1.20 | 785 | SHT | K |
| 48240 | hweber | X2 | WF-1102 | WF | INDEX | 2 | N | 02/03/2026 08:01 | 02/03/2026 09:30 | 0 | 1.48 | 188 | DOC | K |
| 48242 | bwallace | S1 | WF-1122 | WF | SCAN | 1 | N | 02/03/2026 08:02 | 02/03/2026 09:33 | 0 | 1.52 | 2613 | IMG | K |
| 48243 | aharper | X1 | WF-1104 | WF | INDEX | 2 | N | 02/03/2026 08:01 | 02/03/2026 09:47 | 0 | 1.77 | 186 | DOC | K |
| 48244 | bwallace | S1 | WF-1121 | WF | SCAN | 1 | N | 02/03/2026 09:37 | 02/03/2026 11:17 | 15 | 1.42 | 2498 | IMG | K |
| 48245 | kmatthews | P1 | MC-0455 | MC | PREP | 1 | N | 02/03/2026 09:32 | 02/03/2026 11:55 | 15 | 2.13 | 1972 | SHT | K |
| 48246 | hweber | X2 | AP-0307 | AP | INDEX | 1 | N | 02/03/2026 09:33 | 02/03/2026 11:58 | 15 | 2.17 | 484 | DOC | K |
| 48247 | mtorres | P2 | WF-1125 | WF | PREP | 1 | N | 02/03/2026 08:02 | 02/03/2026 13:00 | 45 | 4.22 | 2320 | SHT | K |
| 48248 | aharper | X1 | MC-0449 | MC | INDEX | 1 | N | 02/03/2026 09:51 | 02/03/2026 13:12 | 45 | 2.60 | 360 | DOC | K |
| 48250 | bwallace | S1 | WF-1123 | WF | SCAN | 1 | N | 02/03/2026 11:20 | 02/03/2026 13:22 | 30 | 1.53 | 2714 | IMG | K |
| 48251 | gshaw | P3 | WF-1124 | WF | PREP | 2 | N | 02/03/2026 12:31 | 02/03/2026 14:58 | 0 | 2.45 | 1562 | SHT | K |
| 48252 | bwallace | S1 | WF-1125 | WF | SCAN | 1 | N | 02/03/2026 13:24 | 02/03/2026 15:10 | 15 | 1.52 | 2816 | IMG | K |
| 48254 | hweber | X2 | WF-1106 | WF | INDEX | 1 | N | 02/03/2026 12:30 | 02/03/2026 15:14 | 15 | 2.48 | 298 | DOC | K |
| 48255 | aharper | X1 | WF-1107 | WF | INDEX | 1 | N | 02/03/2026 13:15 | 02/03/2026 15:23 | 15 | 1.88 | 190 | DOC | K |
| 48256 | kmatthews | P1 | WF-1126 | WF | PREP | 1 | N | 02/03/2026 12:30 | 02/03/2026 15:25 | 15 | 2.67 | 1700 | SHT | K |
| 48257 | bwallace | S1 | MC-0455 | MC | SCAN | 1 | N | 02/03/2026 15:13 | 02/03/2026 16:14 | 0 | 1.02 | 2792 | IMG | K |
| 48259 | mtorres | P2 | WF-1127 | WF | PREP | 1 | N | 02/03/2026 13:02 | 02/03/2026 16:25 | 15 | 3.13 | 1551 | SHT | K |
| 48260 | hweber | X2 | WF-1105 | WF | INDEX | 1 | N | 02/03/2026 15:17 | 02/03/2026 16:25 | 0 | 1.13 | 134 | DOC | K |
| 48261 | bwallace | S1 | WF-1126 | WF | SCAN | 1 | N | 02/03/2026 16:15 | 02/03/2026 16:25 | 0 | 0.17 | 308 | IMG | K |
| 48263 | kmatthews | P1 | WF-1128 | WF | PREP | 1 | N | 02/03/2026 15:44 | 02/03/2026 16:26 | 0 | 0.70 | 463 | SHT | K |
| 48264 | gshaw | P3 | MC-0456 | MC | PREP | 1 | N | 02/03/2026 15:17 | 02/03/2026 17:24 | 0 | 2.12 | 1665 | SHT | K |
| 48265 | hweber | X2 | WF-1105 | WF | INDEX | 2 | N | 02/04/2026 08:01 | 02/04/2026 08:59 | 0 | 0.97 | 114 | DOC | K |
| 48267 | bwallace | S1 | WF-1126 | WF | SCAN | 2 | N | 02/04/2026 08:02 | 02/04/2026 09:00 | 0 | 0.97 | 1748 | IMG | K |
| 48269 | aharper | X1 | AP-0308 | AP | INDEX | 1 | N | 02/03/2026 15:24 | 02/04/2026 09:45 | 0 | 18.35 | 477 | DOC | K |
| 48271 | kmatthews | P1 | WF-1128 | WF | PREP | 2 | N | 02/04/2026 08:02 | 02/04/2026 10:26 | 15 | 2.15 | 1421 | SHT | K |
| 48272 | bwallace | S1 | WF-1124 | WF | SCAN | 1 | N | 02/04/2026 09:02 | 02/04/2026 10:40 | 15 | 1.38 | 2342 | IMG | K |
| 48273 | mtorres | P2 | MC-0457 | MC | PREP | 1 | N | 02/04/2026 08:01 | 02/04/2026 10:59 | 15 | 2.72 | 1788 | SHT | K |
| 48275 | hweber | X2 | WF-1110 | WF | INDEX | 1 | N | 02/04/2026 09:00 | 02/04/2026 11:35 | 15 | 2.33 | 302 | DOC | K |
| 48276 | bwallace | S1 | WF-1127 | WF | SCAN | 1 | N | 02/04/2026 10:43 | 02/04/2026 11:48 | 0 | 1.08 | 18730 | IMG | K |
| 48277 | gshaw | P3 | MC-0456 | MC | PREP | 2 | N | 02/04/2026 12:31 | 02/04/2026 12:35 | 0 | 0.07 | 52 | SHT | K |
| 48278 | mtorres | P2 | MC-0458 | MC | PREP | 1 | N | 02/04/2026 11:01 | 02/04/2026 13:00 | 30 | 1.48 | 972 | SHT | K |
| 48279 | bwallace | S1 | MC-0457 | MC | SCAN | 1 | N | 02/04/2026 11:49 | 02/04/2026 13:20 | 30 | 1.02 | 2825 | IMG | K |
| 48280 | aharper | X1 | WF-1109 | WF | INDEX | 1 | N | 02/04/2026 09:46 | 02/04/2026 13:31 | 45 | 3.00 | 314 | DOC | K |

… (449 more rows in the original file)

## check-in\_form.docx

[Open the file](inputs/check-in_form.docx) · Word document, 36 KB

#### Monthly check-in

Harrisburg Imaging & Records

| Name      |     | Month         |     |
|-----------|-----|---------------|-----|
| Main step |     | Check-in date |     |

|             | **This month** | **Last month** | **Target** |
|-------------|----------------|----------------|------------|
| Speed index |                |                |            |
| Accuracy    |                |                |            |
| Logged %    |                |                |            |
| Overall     |                |                |            |

**What went well**

|     |
|-----|

**What to work on**

|     |
|-----|

**What we will do before the next check-in**

|     |
|-----|

**Clerk comments**

|     |
|-----|

Clerk \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_

Supervisor \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_

## floor\_log\_feb2026.docx

[Open the file](inputs/floor_log_feb2026.docx) · Word document, 38 KB

#### Production floor log - February 2026

Kept by Bruce Goldberg, lead / QC

[TABLE]

## production\_review\_2026-01.xlsx

[Open the file](inputs/production_review_2026-01.xlsx) · Excel workbook, 18 KB

**Sheet: Summary**

| Monthly production review - January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Harrisburg Imaging &amp; Records  \|  Reviewed by Laura Nichols, 02/04/2026  \|  Method: PS-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Step | Clocked hrs | Direct hrs | Earned hrs | Speed % | Speed target | Speed index | Index last month | Accuracy | Accuracy target | Logged % | Speed | Quality | Overall | Comment |
| Kyle Matthews | PREP | 160 | 140 | 155.346 | 1.1096 | 1 | 1.1096 | 1.082 | 0.9975 | 0.99 | 0.8906 | Above | On | Strong | Quick and clean. Best month since summer. |
| Graciela Shaw | PREP | 100 | 90.73 | 88.412 | 0.9745 | 1 | 0.9745 | 0.969 | 0.9978 | 0.99 | 0.9118 | On | On | Solid | Part-time, 25 hrs a week. Steady. |
| Matthew Torres | PREP | 160 | 131.32 | 83.7072 | 0.6374 | 0.6 | 1.0624 | n/a | 0.98 | 0.99 | 0.9147 | On | Not rated | Solid | Started 1/5. Speed is against the 60% new-clerk target. Staples are the thing to fix. |
| Bradley Wallace | SCAN | 168 | 145.9 | 148.424 | 1.0173 | 1 | 1.0173 | 1.009 | 0.9977 | 0.995 | 0.8916 | On | On | Solid | One hour down 1/22 for roller change. Filled in on prep when the scan shelf was empty. |
| Ama Harper | INDEX | 160 | 142.75 | 140.656 | 0.9853 | 1 | 0.9853 | 0.991 | 0.9892 | 0.985 | 0.9087 | On | On | Solid | AP invoices still her slowest job. |
| Hiroshi Weber | INDEX | 168 | 149.64 | 171.4 | 1.1454 | 1 | 1.1454 | 1.126 | 0.9707 | 0.985 | 0.9077 | Above | Below | Needs work | Fast, but API numbers are getting transposed. First month under. Two extra batches a week to QC. |
| Team |   | 916 | 800.34 | 787.945 | 0.9845 |   |   |   |   |   | 0.9036 |   |   |   |   |

**Sheet: Volume**

| Volume and earned hours - January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Earned hours = credited quantity / standard (PS-02 section 1). After corrections. |   |   |   |   |   |   |   |
| Name | Step | Job | Credited qty | Std per hour | Earned hrs | Direct hrs | Speed % |
| Kyle Matthews | PREP | WF | 49523 | 600 | 82.5383 | 76.15 | 1.0839 |
| Kyle Matthews | PREP | MC | 33581 | 800 | 41.9763 | 36.68 | 1.1444 |
| Kyle Matthews | PREP | AP | 33915 | 1100 | 30.8318 | 27.17 | 1.1348 |
| Kyle Matthews total |   |   |   |   | 155.346 | 140 | 1.1096 |
| Graciela Shaw | PREP | WF | 38384 | 600 | 63.9733 | 64.9 | 0.9857 |
| Graciela Shaw | PREP | MC | 12940 | 800 | 16.175 | 17.18 | 0.9415 |
| Graciela Shaw | PREP | AP | 9090 | 1100 | 8.2636 | 8.65 | 0.9553 |
| Graciela Shaw total |   |   |   |   | 88.412 | 90.73 | 0.9745 |
| Matthew Torres | PREP | WF | 32992 | 600 | 54.9867 | 84.35 | 0.6519 |
| Matthew Torres | PREP | MC | 13247 | 800 | 16.5587 | 26.27 | 0.6303 |
| Matthew Torres | PREP | AP | 13378 | 1100 | 12.1618 | 20.7 | 0.5875 |
| Matthew Torres total |   |   |   |   | 83.7072 | 131.32 | 0.6374 |
| Bradley Wallace | PREP | WF | 3348 | 600 | 5.58 | 5.77 | 0.9671 |
| Bradley Wallace | PREP | AP | 1117 | 1100 | 1.0155 | 1.07 | 0.949 |
| Bradley Wallace | SCAN | WF | 146009 | 1700 | 85.8876 | 84.4 | 1.0176 |
| Bradley Wallace | SCAN | MC | 86499 | 2600 | 33.2688 | 32.63 | 1.0196 |
| Bradley Wallace | SCAN | AP | 72550 | 3200 | 22.6719 | 22.03 | 1.0291 |
| Bradley Wallace total |   |   |   |   | 148.424 | 145.9 | 1.0173 |
| Ama Harper | INDEX | WF | 7975 | 100 | 79.75 | 77 | 1.0357 |
| Ama Harper | INDEX | MC | 3423 | 130 | 26.3308 | 26.05 | 1.0108 |
| Ama Harper | INDEX | AP | 6915 | 200 | 34.575 | 39.7 | 0.8709 |
| Ama Harper total |   |   |   |   | 140.656 | 142.75 | 0.9853 |
| Hiroshi Weber | INDEX | WF | 8431 | 100 | 84.31 | 70.47 | 1.1964 |
| Hiroshi Weber | INDEX | WF rework | 0 | 100 | 0 | 0.68 |   |
| Hiroshi Weber | INDEX | MC | 5939 | 130 | 45.6846 | 40.77 | 1.1205 |
| Hiroshi Weber | INDEX | AP | 8281 | 200 | 41.405 | 37.72 | 1.0977 |
| Hiroshi Weber total |   |   |   |   | 171.4 | 149.64 | 1.1454 |
| Team total |   |   |   |   | 787.945 | 800.34 | 0.9845 |

**Sheet: Hours**

| Where the hours went - January 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Clocked = worked hours from the time clock (no PTO or sick). Indirect codes from BatchTrack after corrections. |   |   |   |   |   |   |   |   |   |   |
| Name | Clocked | Direct | MTG | HSK | DOWN | TRN | RWK | Logged | Logged % | Not logged |
| Kyle Matthews | 160 | 140 | 1.3 | 1.2 | 0 | 0 | 0 | 142.5 | 0.8906 | 17.5 |
| Graciela Shaw | 100 | 90.73 | 0.45 | 0 | 0 | 0 | 0 | 91.18 | 0.9118 | 8.82 |
| Matthew Torres | 160 | 131.32 | 1.33 | 1.18 | 0 | 12.53 | 0 | 146.36 | 0.9147 | 13.64 |
| Bradley Wallace | 168 | 145.9 | 1.37 | 1.52 | 1 | 0 | 0 | 149.79 | 0.8916 | 18.21 |
| Ama Harper | 160 | 142.75 | 1.37 | 1.28 | 0 | 0 | 0 | 145.4 | 0.9087 | 14.6 |
| Hiroshi Weber | 168 | 149.64 | 1.33 | 1.53 | 0 | 0 | 0 | 152.5 | 0.9077 | 15.5 |
| Team | 916 | 800.34 | 7.15 | 6.71 | 1 | 12.53 | 0 | 827.73 | 0.9036 | 88.27 |

**Sheet: Quality**

| QC results - January 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Accuracy = 1 - errors / items sampled. Charged to whoever did the original work. |   |   |   |   |   |   |   |   |
| Name | Step | Batches checked | Items sampled | Errors | Accuracy | Target | Rated? | Most of the errors were |
| Kyle Matthews | PREP | 12 | 2400 | 6 | 0.9975 | 0.99 | Yes | Sheets out of order |
| Graciela Shaw | PREP | 9 | 1800 | 4 | 0.9978 | 0.99 | Yes | No pattern |
| Matthew Torres | PREP | 13 | 2600 | 52 | 0.98 | 0.99 | No (week 1-4) | Staples left in; folds not opened |
| Bradley Wallace | SCAN | 15 | 3000 | 7 | 0.9977 | 0.995 | Yes | Skewed pages |
| Ama Harper | INDEX | 13 | 650 | 7 | 0.9892 | 0.985 | Yes | No pattern |
| Hiroshi Weber | INDEX | 15 | 750 | 22 | 0.9707 | 0.985 | Yes | API numbers (digits transposed), well files |

**Sheet: Corrections**

| Corrections made before rating - January 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line for each change to the BatchTrack, QC or hours record. |   |   |   |   |   |   |   |
| No. | Entry / QC no. | Date | Name | Batch | What the record said | What it should say | Why / where it came from |
| 1 | 47768 | 2026-01-12 | Graciela Shaw | WF-1073 | Batch logged twice (47768 and 47786, same times, same count) | Keep 47768, drop 47786 (1,745 sheets, 3.05 hrs) | Second one typed in by hand. Floor log 1/12. |
| 2 | 47811 | 2026-01-13 | Bradley Wallace | MC-0431 | 263 images | 2,633 images | Last digit dropped. Scanner 1 job log. |
| 3 | none | 2026-01-22 | Bradley Wallace |   | Nothing logged 10:15-11:15 | 1.00 hr DOWN | Roller change. Floor log 1/22. |
| 4 | 48083 | 2026-01-27 | Ama Harper | MC-0439 | Count blank | 370 documents | Lot qty on the QC log. |

## qc\_log\_feb2026.xlsx

[Open the file](inputs/qc_log_feb2026.xlsx) · Excel workbook, 11 KB

**Sheet: QC log**

| QC log - February 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Checked by B. Goldberg. Lot = whole batch as received at QC. Sample: 200 sheets (prep), 200 images (scan), 50 documents (index). |   |   |   |   |   |   |   |   |   |   |
| QC no. | QC date | Batch | Step | Lot qty | Sample | Errors | What was wrong | Charged to | Result | Recheck |
| Q26-0131 | 2026-02-02 | MC-0453 | PREP | 2108 | 200 | 2 | 2 staple left in | K. Matthews | Fixed |   |
| Q26-0132 | 2026-02-02 | WF-1116 | SCAN | 1623 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0133 | 2026-02-02 | WF-1099 | INDEX | 198 | 50 | 0 |   | A. Harper | Pass |   |
| Q26-0134 | 2026-02-02 | MC-0445 | INDEX | 325 | 50 | 2 | 1 DOB digits swapped; 1 doc type wrong (lab as progress note) | H. Weber | Fixed |   |
| Q26-0135 | 2026-02-03 | WF-1121 | PREP | 2250 | 200 | 1 | 1 fold not opened | G. Shaw | Fixed |   |
| Q26-0136 | 2026-02-03 | WF-1119 | PREP | 2229 | 200 | 4 | 2 fold not opened; 1 sheets out of order; 1 staple left in | M. Torres | Fixed |   |
| Q26-0137 | 2026-02-03 | MC-0454 | SCAN | 3257 | 200 | 1 | 1 streak on image | B. Wallace | Fixed |   |
| Q26-0138 | 2026-02-03 | MC-0448 | INDEX | 253 | 50 | 1 | 1 DOB digits swapped | H. Weber | Fixed |   |
| Q26-0139 | 2026-02-04 | WF-1123 | PREP | 2348 | 200 | 0 |   | K. Matthews | Pass |   |
| Q26-0140 | 2026-02-04 | WF-1127 | PREP | 1551 | 200 | 3 | 2 staple left in; 1 fold not opened | M. Torres | Fixed |   |
| Q26-0141 | 2026-02-04 | WF-1104 | INDEX | 284 | 50 | 1 | 1 W-2 typed as W-15 | A. Harper | Fixed |   |
| Q26-0142 | 2026-02-04 | WF-1106 | INDEX | 298 | 50 | 3 | 2 API no. digits transposed; 1 W-2 typed as W-15 | H. Weber | Fixed |   |
| Q26-0143 | 2026-02-05 | WF-1129 | PREP | 1818 | 200 | 1 | 1 staple left in | K. Matthews | Fixed |   |
| Q26-0144 | 2026-02-05 | WF-1127 | SCAN | 1873 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0145 | 2026-02-05 | WF-1109 | INDEX | 314 | 50 | 1 | 1 lease name misspelled | A. Harper | Fixed |   |
| Q26-0146 | 2026-02-05 | WF-1108 | INDEX | 215 | 50 | 2 | 1 W-2 typed as W-15; 1 API no. digits transposed | H. Weber | Fixed |   |
| Q26-0147 | 2026-02-06 | MC-0459 | PREP | 2191 | 200 | 0 |   | G. Shaw | Pass |   |
| Q26-0148 | 2026-02-06 | AP-0310 | PREP | 2294 | 200 | 2 | 1 receipt not taped down; 1 staple left in | M. Torres | Fixed |   |
| Q26-0149 | 2026-02-06 | AP-0310 | SCAN | 2863 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0150 | 2026-02-06 | WF-1115 | INDEX | 281 | 50 | 0 |   | H. Weber | Pass |   |
| Q26-0151 | 2026-02-09 | AP-0311 | PREP | 2485 | 200 | 2 | 1 staple left in; 1 receipt not taped down | K. Matthews | Fixed |   |
| Q26-0152 | 2026-02-09 | WF-1138 | PREP | 1720 | 200 | 6 | 5 staple left in; 1 sheets out of order | M. Torres | Fixed |   |
| Q26-0153 | 2026-02-09 | WF-1117 | INDEX | 260 | 50 | 0 |   | A. Harper | Pass |   |
| Q26-0154 | 2026-02-09 | MC-0453 | INDEX | 291 | 50 | 2 | 2 doc type wrong (lab as progress note) | H. Weber | Fixed |   |
| Q26-0155 | 2026-02-10 | WF-1138 | SCAN | 1840 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0156 | 2026-02-10 | WF-1121 | INDEX | 286 | 50 | 1 | 1 W-2 typed as W-15 | A. Harper | Fixed |   |
| Q26-0157 | 2026-02-10 | MC-0454 | INDEX | 311 | 50 | 0 |   | H. Weber | Pass |   |
| Q26-0158 | 2026-02-11 | WF-1143 | PREP | 2013 | 200 | 0 |   | K. Matthews | Pass |   |
| Q26-0159 | 2026-02-11 | WF-1144 | PREP | 2228 | 200 | 0 |   | G. Shaw | Pass |   |
| Q26-0160 | 2026-02-11 | AP-0314 | PREP | 2486 | 200 | 5 | 4 staple left in; 1 sheets out of order | M. Torres | Fixed |   |
| Q26-0161 | 2026-02-11 | WF-1124 | INDEX | 276 | 50 | 2 | 2 API no. digits transposed | H. Weber | Fixed |   |
| Q26-0162 | 2026-02-12 | MC-0462 | PREP | 1821 | 200 | 0 |   | K. Matthews | Pass |   |
| Q26-0163 | 2026-02-12 | WF-1150 | PREP | 2010 | 200 | 3 | 1 staple left in; 1 fold not opened; 1 sheets out of order | M. Torres | Fixed |   |
| Q26-0164 | 2026-02-12 | WF-1143 | SCAN | 2324 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0165 | 2026-02-12 | WF-1128 | INDEX | 277 | 50 | 0 |   | A. Harper | Pass |   |
| Q26-0166 | 2026-02-12 | MC-0456 | INDEX | 274 | 50 | 0 |   | A. Harper | Pass |   |
| Q26-0167 | 2026-02-12 | WF-1130 | INDEX | 262 | 50 | 4 | 2 API no. digits transposed; 1 W-2 typed as W-15; 1 lease name misspelled | H. Weber | Fixed |   |
| Q26-0168 | 2026-02-13 | MC-0464 | PREP | 2413 | 200 | 1 | 1 sheets out of order | G. Shaw | Fixed |   |
| Q26-0169 | 2026-02-13 | WF-1148 | SCAN | 2110 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0170 | 2026-02-13 | MC-0459 | INDEX | 317 | 50 | 0 |   | H. Weber | Pass |   |
| Q26-0171 | 2026-02-16 | MC-0467 | PREP | 2343 | 200 | 1 | 1 sticky note over text | K. Matthews | Fixed |   |
| Q26-0172 | 2026-02-16 | WF-1153 | PREP | 1916 | 200 | 1 | 1 staple left in | M. Torres | Fixed |   |
| Q26-0173 | 2026-02-16 | MC-0465 | SCAN | 3126 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0174 | 2026-02-16 | WF-1135 | INDEX | 347 | 50 | 1 | 1 P-4 typed as W-1 | A. Harper | Fixed |   |
| Q26-0175 | 2026-02-16 | AP-0311 | INDEX | 596 | 50 | 1 | 1 PO no. missing | H. Weber | Fixed |   |
| Q26-0176 | 2026-02-17 | WF-1158 | PREP | 1610 | 200 | 1 | 1 fold not opened | G. Shaw | Fixed |   |
| Q26-0177 | 2026-02-17 | WF-1159 | PREP | 1627 | 200 | 1 | 1 fold not opened | M. Torres | Fixed |   |
| Q26-0178 | 2026-02-17 | AP-0313 | INDEX | 572 | 50 | 1 | 1 PO no. missing | A. Harper | Fixed |   |
| Q26-0179 | 2026-02-17 | WF-1141 | INDEX | 324 | 50 | 2 | 1 lease name misspelled; 1 API no. digits transposed | H. Weber | Fixed |   |
| Q26-0180 | 2026-02-17 | WF-1137 | INDEX | 291 | 50 | 8 | 6 API no. digits transposed; 2 W-2 typed as W-15 | A. Harper | Reject | 2/18 ok |
| Q26-0181 | 2026-02-18 | WF-1162 | PREP | 1679 | 200 | 0 |   | K. Matthews | Pass |   |
| Q26-0182 | 2026-02-18 | MC-0469 | PREP | 2018 | 200 | 5 | 3 staple left in; 2 sticky note over text | M. Torres | Fixed |   |
| Q26-0183 | 2026-02-18 | WF-1156 | SCAN | 2258 | 200 | 0 |   | B. Wallace | Pass |   |
| Q26-0184 | 2026-02-18 | WF-1158 | SCAN | 1765 | 200 | 5 | 5 right edge cut off | B. Wallace | Reject | 2/20 ok |
| Q26-0185 | 2026-02-19 | MC-0470 | PREP | 2391 | 200 | 0 |   | G. Shaw | Pass |   |
| Q26-0186 | 2026-02-19 | WF-1167 | PREP | 1870 | 200 | 4 | 2 staple left in; 2 fold not opened | K. Matthews | Fixed |   |
| Q26-0187 | 2026-02-19 | AP-0318 | SCAN | 2534 | 200 | 2 | 2 skewed | B. Wallace | Fixed |   |

… (27 more rows in the original file)

## scanner1\_job\_log\_2026-02.csv

[Open the file](inputs/scanner1_job_log_2026-02.csv) · CSV table, 8 KB

| Device | JobName | StartTime | EndTime | ImagesKept | Message |
|---|---|---|---|---|---|
| SCANNER1 | MC-0452 | 02/02/2026 08:18 | 02/02/2026 09:00 | 2077 |   |
| SCANNER1 | WF-1118 | 02/02/2026 09:06 | 02/02/2026 10:49 | 2587 |   |
| SCANNER1 | AP-0309 | 02/02/2026 10:52 | 02/02/2026 11:39 | 2569 |   |
| SCANNER1 | WF-1120 | 02/02/2026 11:42 | 02/02/2026 13:15 | 1999 |   |
| SCANNER1 | WF-1119 | 02/02/2026 13:21 | 02/02/2026 14:56 | 2383 |   |
| SCANNER1 | MC-0454 | 02/02/2026 14:59 | 02/02/2026 16:12 | 3257 |   |
| SCANNER1 | WF-1122 | 02/03/2026 08:03 | 02/03/2026 09:32 | 2613 |   |
| SCANNER1 | WF-1121 | 02/03/2026 09:38 | 02/03/2026 11:16 | 2498 |   |
| SCANNER1 | WF-1123 | 02/03/2026 11:21 | 02/03/2026 13:21 | 2714 |   |
| SCANNER1 | WF-1125 | 02/03/2026 13:25 | 02/03/2026 15:09 | 2816 |   |
| SCANNER1 | MC-0455 | 02/03/2026 15:14 | 02/03/2026 16:13 | 2792 |   |
| SCANNER1 | WF-1126 | 02/03/2026 16:16 | 02/03/2026 16:24 | 308 |   |
| SCANNER1 | WF-1126 | 02/04/2026 08:03 | 02/04/2026 08:59 | 1748 |   |
| SCANNER1 | WF-1124 | 02/04/2026 09:03 | 02/04/2026 10:39 | 2342 |   |
| SCANNER1 | WF-1127 | 02/04/2026 10:44 | 02/04/2026 11:47 | 1873 |   |
| SCANNER1 | MC-0457 | 02/04/2026 11:50 | 02/04/2026 13:19 | 2825 |   |
| SCANNER1 | WF-1128 | 02/04/2026 13:24 | 02/04/2026 14:49 | 2237 |   |
| SCANNER1 | WF-1129 | 02/04/2026 14:53 | 02/04/2026 16:06 | 2151 |   |
| SCANNER1 | MC-0456 | 02/04/2026 16:11 | 02/04/2026 16:25 | 765 |   |
| SCANNER1 | MC-0456 | 02/05/2026 08:04 | 02/05/2026 08:42 | 1754 |   |
| SCANNER1 | WF-1130 | 02/05/2026 08:47 | 02/05/2026 10:17 | 2182 |   |
| SCANNER1 | MC-0458 | 02/05/2026 10:20 | 02/05/2026 11:16 | 2574 |   |
| SCANNER1 | WF-1131 | 02/05/2026 11:21 | 02/05/2026 13:20 | 2736 |   |
| SCANNER1 | AP-0310 | 02/05/2026 13:24 | 02/05/2026 14:14 | 2863 |   |
| SCANNER1 | WF-1132 | 02/05/2026 14:20 | 02/05/2026 15:59 | 2514 |   |
| SCANNER1 | WF-1133 | 02/05/2026 16:05 | 02/05/2026 16:26 | 685 |   |
| SCANNER1 | WF-1133 | 02/06/2026 08:04 | 02/06/2026 09:02 | 1867 |   |
| SCANNER1 | MC-0459 | 02/06/2026 09:07 | 02/06/2026 10:32 | 3217 |   |
| SCANNER1 | WF-1134 | 02/06/2026 10:37 | 02/06/2026 11:50 | 2266 |   |
| SCANNER1 | WF-1135 | 02/06/2026 11:56 | 02/06/2026 13:53 | 2545 |   |
| SCANNER1 | WF-1136 | 02/06/2026 13:58 | 02/06/2026 15:25 | 2098 |   |
| SCANNER1 | AP-0311 | 02/06/2026 15:28 | 02/06/2026 16:04 | 2085 |   |
| SCANNER1 | AP-0311 | 02/09/2026 08:17 | 02/09/2026 08:33 | 953 |   |
| SCANNER1 | WF-1138 | 02/09/2026 08:36 | 02/09/2026 09:34 | 1840 |   |
| SCANNER1 | WF-1139 | 02/09/2026 09:39 | 02/09/2026 11:05 | 2081 |   |
| SCANNER1 | AP-0312 | 02/09/2026 11:11 | 02/09/2026 11:54 | 2448 |   |
| SCANNER1 | WF-1140 | 02/09/2026 12:00 | 02/09/2026 13:56 | 2705 |   |
| SCANNER1 | WF-1142 | 02/10/2026 08:04 | 02/10/2026 09:23 | 2278 |   |
| SCANNER1 | WF-1141 | 02/10/2026 09:29 | 02/10/2026 09:54 | 792 |   |
| SCANNER1 | WF-1141 | 02/10/2026 10:20 | 02/10/2026 10:30 | 387 | E-41 FEED ERROR - STOPPED |
| SCANNER1 | WF-1141 | 02/10/2026 13:31 | 02/10/2026 14:21 | 1446 |   |
| SCANNER1 | AP-0313 | 02/10/2026 14:25 | 02/10/2026 15:30 | 3007 |   |
| SCANNER1 | WF-1137 | 02/10/2026 15:33 | 02/10/2026 16:23 | 1535 |   |
| SCANNER1 | WF-1137 | 02/11/2026 08:03 | 02/11/2026 08:26 | 726 |   |
| SCANNER1 | WF-1143 | 02/11/2026 08:30 | 02/11/2026 09:44 | 2324 |   |
| SCANNER1 | AP-0314 | 02/11/2026 09:50 | 02/11/2026 10:57 | 2888 |   |
| SCANNER1 | WF-1145 | 02/11/2026 11:00 | 02/11/2026 12:54 | 2586 |   |
| SCANNER1 | WF-1146 | 02/11/2026 12:59 | 02/11/2026 14:03 | 2028 |   |
| SCANNER1 | WF-1144 | 02/11/2026 14:09 | 02/11/2026 15:44 | 2460 |   |
| SCANNER1 | MC-0460 | 02/11/2026 15:47 | 02/11/2026 16:23 | 1767 |   |
| SCANNER1 | MC-0460 | 02/12/2026 08:03 | 02/12/2026 08:28 | 1173 |   |
| SCANNER1 | WF-1147 | 02/12/2026 08:31 | 02/12/2026 09:24 | 1679 |   |
| SCANNER1 | MC-0461 | 02/12/2026 09:30 | 02/12/2026 11:00 | 3661 |   |
| SCANNER1 | WF-1148 | 02/12/2026 11:06 | 02/12/2026 12:42 | 2110 |   |
| SCANNER1 | MC-0462 | 02/12/2026 12:46 | 02/12/2026 13:46 | 2795 |   |
| SCANNER1 | WF-1149 | 02/12/2026 13:51 | 02/12/2026 15:11 | 2114 |   |
| SCANNER1 | MC-0463 | 02/12/2026 15:15 | 02/12/2026 16:14 | 2735 |   |
| SCANNER1 | WF-1150 | 02/13/2026 08:02 | 02/13/2026 09:20 | 2437 |   |
| SCANNER1 | AP-0315 | 02/13/2026 09:24 | 02/13/2026 10:31 | 2986 |   |

… (75 more rows in the original file)

## time\_clock\_feb2026.xlsx

[Open the file](inputs/time_clock_feb2026.xlsx) · Excel workbook, 12 KB

**Sheet: Feb 2026**

| Harrisburg Imaging &amp; Records - Time clock detail |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 02/01/2026 - 02/28/2026   \|   Dept 20 Production   \|   Hours rounded to the quarter hour   \|   Exported 03/02/2026 |   |   |   |   |   |   |   |   |   |   |
| Emp ID | Name | Date | Day | In | Lunch out | Lunch in | Out | Hours | Code | Note |
| 0117 | Harper, Ama | 2026-02-02 | Mon | 8:00a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-03 | Tue | 8:00a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-04 | Wed | 7:59a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-05 | Thu | 7:57a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-06 | Fri | 8:02a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-09 | Mon | 7:56a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-10 | Tue | 7:59a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-11 | Wed | 7:56a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-12 | Thu | 7:58a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-13 | Fri | 8:01a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-16 | Mon | 7:58a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-17 | Tue | 7:57a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-18 | Wed | 7:57a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-19 | Thu | 8:00a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-20 | Fri | 8:00a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-23 | Mon | 7:58a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-24 | Tue | 8:01a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-25 | Wed | 7:58a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-26 | Thu | 7:57a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0117 | Harper, Ama | 2026-02-27 | Fri | 8:02a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
|   | Harper, Ama - Worked hours |   |   |   |   |   |   | 160 |   |   |
|   | Harper, Ama - PTO / sick hours |   |   |   |   |   |   | 0 |   |   |
| 0114 | Matthews, Kyle | 2026-02-02 | Mon | 8:00a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-03 | Tue | 7:59a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-04 | Wed | 8:00a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-05 | Thu | 8:00a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-06 | Fri | 8:01a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-09 | Mon | 7:59a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-10 | Tue | 7:59a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-11 | Wed | 7:56a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-12 | Thu | 7:56a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-13 | Fri | 7:58a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-16 | Mon | 8:00a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-17 | Tue | 7:58a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-18 | Wed |   |   |   |   | 4 | PTO | AM - dentist |
| 0114 | Matthews, Kyle | 2026-02-18 | Wed | 12:31p |   |   | 4:30p | 4 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-19 | Thu | 7:59a | 12:00p | 12:30p | 4:31p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-20 | Fri | 7:59a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-23 | Mon | 8:00a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-24 | Tue | 7:56a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-25 | Wed | 8:01a | 12:00p | 12:30p | 4:33p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-26 | Thu | 8:02a | 12:00p | 12:30p | 4:32p | 8 | REG |   |
| 0114 | Matthews, Kyle | 2026-02-27 | Fri | 7:58a | 12:00p | 12:30p | 4:30p | 8 | REG |   |
|   | Matthews, Kyle - Worked hours |   |   |   |   |   |   | 156 |   |   |
|   | Matthews, Kyle - PTO / sick hours |   |   |   |   |   |   | 4 |   |   |
| 0121 | Shaw, Graciela | 2026-02-02 | Mon | 12:29p |   |   | 5:32p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-03 | Tue | 12:30p |   |   | 5:33p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-04 | Wed | 12:30p |   |   | 5:32p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-05 | Thu | 12:26p |   |   | 5:30p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-06 | Fri |   |   |   |   | 5 | PTO |   |
| 0121 | Shaw, Graciela | 2026-02-09 | Mon | 12:28p |   |   | 5:31p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-10 | Tue | 12:26p |   |   | 5:33p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-11 | Wed | 12:28p |   |   | 5:30p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-12 | Thu | 12:27p |   |   | 5:32p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-13 | Fri | 12:31p |   |   | 5:33p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-16 | Mon | 12:30p |   |   | 5:30p | 5 | REG |   |
| 0121 | Shaw, Graciela | 2026-02-17 | Tue | 12:30p |   |   | 5:33p | 5 | REG |   |

… (76 more rows in the original file)
