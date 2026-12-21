# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DW-QA-04\_SVC\_202512.xlsx

[Open the file](output/DW-QA-04_SVC_202512.xlsx) · Excel workbook, 60 KB

**Sheet: Results**

| DW-QA-04 month-end verification: FACT\_REPAIR\_ORDER, December 2025 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forest City Truck &amp; Trailer Group. DMS final close 1/5/2026 18:42 (SVC-410). Extracts pulled Tuesday, January 6, 2026. |   |   |   |   |   |   |   |   |   |   |   |
| Release status |   | HOLD |   |   |   |   |   |   |   |   |   |
| Why |   | 5 of 7 Critical checks fail. The fact is over the register by 76 rows and \$75,170.12, all of it explained. |   |   |   |   |   |   |   |   |   |
| Expected on rerun |   | RELEASE WITH EXCEPTIONS once steps 1 to 4 on Exceptions are done. Only the Source checks stay open, with DMS. |   |   |   |   |   |   |   |   |   |
| No. | Check | Class | Tolerance | Tested | Failed | Unit | Dollars affected | Result | Failed after fixes | Result after fixes | What failed |
| V01 | Register ties to the DMS close control report | Critical | Exact | 5147 | 0 | register lines | 0 | PASS | 0 | PASS | Nothing. Register and SVC-410 agree at 4,284 ROs, 5,114 lines, \$5,811,761.01, and 33 voided lines. |
| V02 | Fact rows and net sales tie to the register, by branch and in total | Critical | Exact | 16 | 15 | branches, incl. Unknown | 75170.1 | FAIL | 0 | PASS | Every branch except Peoria is off. Joliet and Rochelle are short; see Tie-out. |
| V03 | ro\_no + pay\_type is unique in the fact | Critical | 0 surplus rows | 5190 | 100 | fact rows | 105745 | FAIL | 0 | PASS | Second copies from the 12/11 restart. |
| V04 | Every non-void register line is in the fact | Critical | 0 missing | 5114 | 35 | register lines | 39241.3 | FAIL | 0 | PASS | 28 Joliet lines closed 12/19 and 7 lines for three new customers, 12/22. |
| V05 | No fact row is void in or absent from the register | Critical | 0 rows | 5190 | 11 | fact rows | 11370.8 | FAIL | 0 | PASS | All 11 were voided in DMS 1/2 to 1/5. None is absent from the register. |
| V06 | Hours and amounts agree line by line; latest revision | Critical | Exact | 5179 | 34 | fact rows matched to a live line | 39237.9 | FAIL | 0 | PASS | Corrected in DMS 1/2 to 1/5. Net effect on the fact is -2,704.34: 1,583.23 too high on 13 rows, 4,287.57 too low on 18. The other 3 changed the bill-to account only. |
| V07 | net\_sales\_amt equals its components | Critical | Within 0.01 | 5190 | 0 | fact rows | 0 | PASS | 0 | PASS | Nothing. |
| V08 | Branch resolved and matches the register; no -1 keys | Major | 0 rows | 5190 | 10 | fact rows | 12814.3 | FAIL | 0 | PASS | Rochelle lines loaded 12/8 and 12/9, sitting on branch\_key -1. |
| V09 | One current version per account; no gaps or overlaps | Major | 0 accounts | 877 | 3 | accounts | 0 | FAIL | 0 | PASS | Accounts 42376, 42436 and 43044 each have two open versions. No December dollars are on the wrong version because of it. |
| V10 | Fact row points to the right account and version | Major | 0 rows | 5179 | 29 | fact rows matched to a live line | 30481.5 | FAIL | 0 | PASS | 26 lines closed 12/15 and 12/16 are in the old territory. 3 more carry the old bill-to account; they also fail V06. |
| V11 | Required columns filled; types, lengths and codes to spec | Major | 0 rows | 6400 | 0 | rows: fact, customer, branch | 0 | PASS | 0 | PASS | Nothing. |
| V12 | Close date in period; open date not after close date | Source | 0 rows | 5190 | 5 | fact rows | 1722.65 | FAIL | 5 | FAIL | Open date is after close date on 5 lines. Keyed that way in DMS. |
| V13 | Labor rate between \$60 and \$260 an hour | Source | 0 rows | 4932 | 4 | fact rows with hours and labor | 4433.76 | FAIL | 4 | FAIL | 4 lines work out to \$14 to \$17 an hour. Hours look ten times too high, 130.5 hours in all. Dollars are not in question. |
| Dollars affected: net sales on the failed rows as the warehouse holds them. V02 shows the net difference in the total, and V04 the register value of the missing lines. |   |   |   |   |   |   |   |   |   |   |   |
| After fixes: all the checks were rerun on a corrected copy of the extracts, with steps 1 to 3 applied. The live tables were not touched, and the procedure still calls for a rerun on them. |   |   |   |   |   |   |   |   |   |   |   |
| Exceptions has 228 lines. The failed counts here add to 231 for V03 to V13, because 3 rows fail both V06 and V10 and have one line each. V02 is a branch-level check, explained by the same lines. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tie-out**

| Tie-out: DMS register against FACT\_REPAIR\_ORDER by branch |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Voids excluded. Branch is read through branch\_key. December 2025 close dates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | DMS register |   | Fact as loaded |   |   |   | Fact once the listed fixes are in |   |   |   |   |   |   |   |
| Branch | Name | Rows | Net sales | Rows | Net sales | Rows, fact less register | Net sales, fact less register | Rows | Net sales | Rows, fact less register | Net sales, fact less register | Ties now? | Ties after fixes? |   |   |
| BLM | Bloomington | 286 | 303882 | 298 | 312678 | 12 | 8795.88 | 286 | 303882 | 0 | 0 | No | Yes |   |   |
| CDR | Cedar Rapids | 349 | 379924 | 361 | 397247 | 12 | 17322.6 | 349 | 379924 | 0 | 0 | No | Yes |   |   |
| DBQ | Dubuque | 219 | 231190 | 226 | 237598 | 7 | 6408.19 | 219 | 231190 | 0 | 0 | No | Yes |   |   |
| DEK | DeKalb | 224 | 248069 | 236 | 260962 | 12 | 12892.5 | 224 | 248069 | 0 | 0 | No | Yes |   |   |
| ELG | Elgin | 477 | 559212 | 504 | 584281 | 27 | 25069.5 | 477 | 559212 | 0 | 0 | No | Yes |   |   |
| FRE | Freeport | 199 | 235008 | 207 | 241536 | 8 | 6528.57 | 199 | 235008 | 0 | 0 | No | Yes |   |   |
| JNV | Janesville | 276 | 289712 | 286 | 304346 | 10 | 14633.8 | 276 | 289712 | 0 | 0 | No | Yes |   |   |
| JOL | Joliet | 582 | 705899 | 566 | 688284 | -16 | -17614.4 | 582 | 705899 | 0 | 0 | No | Yes |   |   |
| MAD | Madison | 392 | 421474 | 394 | 424267 | 2 | 2792.58 | 392 | 421474 | 0 | 0 | No | Yes |   |   |
| MKE | Milwaukee South | 473 | 580180 | 474 | 581193 | 1 | 1012.83 | 473 | 580180 | 0 | 0 | No | Yes |   |   |
| MOL | Moline | 378 | 462222 | 380 | 463851 | 2 | 1628.3 | 378 | 462222 | 0 | 0 | No | Yes |   |   |
| PEO | Peoria | 326 | 380890 | 326 | 380890 | 0 | 0 | 326 | 380890 | 0 | 0 | Yes | Yes |   |   |
| RCH | Rochelle | 102 | 110939 | 90 | 95582.1 | -12 | -15357.3 | 102 | 110939 | 0 | 0 | No | Yes |   |   |
| RKB | Rockford Body &amp; Paint | 192 | 176188 | 194 | 176959 | 2 | 770.78 | 192 | 176188 | 0 | 0 | No | Yes |   |   |
| RKF | Rockford Sales &amp; Service | 639 | 726970 | 638 | 724442 | -1 | -2528.16 | 639 | 726970 | 0 | 0 | No | Yes |   |   |
| UNK | Unknown (branch\_key -1) | 0 | 0 | 10 | 12814.3 | 10 | 12814.3 | 0 | 0 | 0 | 0 | No | Yes |   |   |
| Total |   | 5114 | 5,811,761.01 | 5190 | 5,886,931.13 | 76 | 75170.1 | 5114 | 5,811,761.01 | 0 | 0 | No | Yes |   |   |
| The "after fixes" figures are the loaded figures plus the row and net sales changes listed on Exceptions. Belvidere (closed) has no December rows in either source. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Company totals, every measure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure |   | SVC-410 report | DMS register | Register less SVC-410 | Fact as loaded |   | Fact less register |   | Fact after fixes |   | After fixes less register |   |   |   |   |
| Repair orders |   | 4284 | 4284 | 0 | 4264 |   | -20 |   | 4284 |   | 0 |   |   |   |   |
| Lines (RO + pay type) |   | 5114 | 5114 | 0 | 5190 |   | 76 |   | 5114 |   | 0 |   |   |   |   |
| Labor hours |   | 18363.4 | 18363.4 | 0 | 18582 |   | 218.6 |   | 18363.4 |   | 0 |   |   |   |   |
| Labor |   | 3,060,433.22 | 3,060,433.22 | 0 | 3,098,706.43 |   | 38273.2 |   | 3,060,433.22 |   | 0 |   |   |   |   |
| Parts |   | 2,471,634.36 | 2,471,634.36 | 0 | 2,506,869.22 |   | 35234.9 |   | 2,471,634.36 |   | 0 |   |   |   |   |
| Sublet |   | 185867 | 185867 | 0 | 184980 |   | -887.36 |   | 185867 |   | 0 |   |   |   |   |
| Misc |   | 129175 | 129175 | 0 | 131026 |   | 1850.19 |   | 129175 |   | 0 |   |   |   |   |
| Discount |   | 35349.1 | 35349.1 | 0 | 34649.8 |   | -699.22 |   | 35349.1 |   | 0 |   |   |   |   |
| Net sales |   | 5,811,761.01 | 5,811,761.01 | 0 | 5,886,931.13 |   | 75170.1 |   | 5,811,761.01 |   | 0 |   |   |   |   |
| The register also agrees with SVC-410 on every measure for each of the 15 branches and 3 pay types, and on the 25 voided ROs (33 lines). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why each branch is off, fact less register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Rows |   |   |   |   |   | Net sales |   |   |   |   |   |   |   |
| Branch | Name | A Restart duplicates | B Joliet 12/19 not loaded | C New-customer rejects | D January voids ignored | E January corrections ignored | F Rochelle on Unknown | A Restart duplicates | B Joliet 12/19 not loaded | C New-customer rejects | D January voids ignored | E January corrections ignored | F Rochelle on Unknown | Unexplained rows | Unexplained net sales |
| BLM | Bloomington | 11 | 0 | 0 | 1 | 0 | 0 | 8568.86 | 0 | 0 | 500.15 | -273.13 | 0 | 0 | 0 |
| CDR | Cedar Rapids | 12 | 0 | 0 | 0 | 0 | 0 | 17153.7 | 0 | 0 | 0 | 168.94 | 0 | 0 | 0 |
| DBQ | Dubuque | 7 | 0 | 0 | 0 | 0 | 0 | 6683.54 | 0 | 0 | 0 | -275.35 | 0 | 0 | 0 |
| DEK | DeKalb | 13 | 0 | -1 | 0 | 0 | 0 | 13333.5 | 0 | -580.85 | 0 | 139.84 | 0 | 0 | 0 |
| ELG | Elgin | 27 | 0 | 0 | 0 | 0 | 0 | 25665.2 | 0 | 0 | 0 | -595.72 | 0 | 0 | 0 |
| FRE | Freeport | 8 | 0 | 0 | 0 | 0 | 0 | 7279.99 | 0 | 0 | 0 | -751.42 | 0 | 0 | 0 |
| JNV | Janesville | 10 | 0 | 0 | 0 | 0 | 0 | 14589.8 | 0 | 0 | 0 | 44.03 | 0 | 0 | 0 |
| JOL | Joliet | 12 | -28 | -3 | 3 | 0 | 0 | 12470.4 | -32480.9 | -1675.03 | 4184.31 | -113.11 | 0 | 0 | 0 |
| MAD | Madison | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2814.35 | -21.77 | 0 | 0 | 0 |
| MKE | Milwaukee South | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1032.44 | -19.61 | 0 | 0 | 0 |
| MOL | Moline | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2212.65 | -584.35 | 0 | 0 | 0 |
| PEO | Peoria | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RCH | Rochelle | 0 | 0 | -2 | 0 | 0 | -10 | 0 | 0 | -2542.93 | 0 | 0 | -12814.3 | 0 | 0 |
| RKB | Rockford Body &amp; Paint | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 626.86 | 143.92 | 0 | 0 | 0 |
| RKF | Rockford Sales &amp; Service | 0 | 0 | -1 | 0 | 0 | 0 | 0 | 0 | -1961.55 | 0 | -566.61 | 0 | 0 | 0 |
| UNK | Unknown (branch\_key -1) | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 12814.3 | 0 | 0 |
| Total |   | 100 | -28 | -7 | 11 | 0 | 0 | 105745 | -32480.9 | -6760.36 | 11370.8 | -2704.34 | 0 | 0 | 0 |

**Sheet: Variance bridge**

| Variance bridge: DMS register to FACT\_REPAIR\_ORDER |   |   |   |   |   |
|---|---|---|---|---|---|
| Each cause is counted from its lines on Exceptions. Positive means the fact is higher than the register. |   |   |   |   |   |
| Code | Cause | What happened in the load | Rows | Net sales | Job log evidence |
|   | DMS register, voids excluded |   | 5114 | 5,811,761.01 |   |
| A | Restart inserted 100 rows twice | 12/11 run 2025121101 committed 100 rows, then hit a deadlock and abended. It was restarted from step 30 (run 2025121102) without removing them, and the restart inserted the whole night again. | 100 | 105745 | 12/11 23:31:26 "commit 100 rows", 23:31:36 deadlock, ABEND RC=12; 23:56:53 "operator restart, from step 30"; 23:58:31 ins=224 |
| B | Joliet 12/19 extract never loaded | 12/19 run 2025121901 did not find the Joliet file (JOL\_RO.csv), skipped the branch and ended RC=4. The 12/20 run picked up only its own day, so the 28 Joliet lines closed 12/19 were never loaded. | -28 | -32480.9 | 12/19 23:31:18 "extract not found: /dms/out/20251219/JOL\_RO.csv - branch skipped", extracts=14/15, RC=4 |
| C | New-customer lines rejected 12/22 | 12/22 run used a customer extract dated 12/20, so accounts opened 12/22 (48372, 48378, 48386) were not in DIM\_CUSTOMER and their lines were rejected to ERR\_REPAIR\_ORDER. The accounts loaded 12/23, but auto-reprocess is off. | -7 | -6760.36 | 12/22 23:30:19 CUSTMAST extract stale; 23:31:51 seven rejects, rej=7; pending=7 every night since |
| D | January voids ignored | Voided in DMS 1/2 to 1/5, before final close. From 1/2 the nightly job took only January close dates, so it ignored the void and the row was never deleted. | 11 | 11370.8 | 1/2, 1/3 and 1/5 runs: CLOSE\_FROM=2026-01-01, "rows outside close window ignored" 16 + 4 + 25 = 45. These 11 are the voids. |
| E | January corrections ignored | Corrected in DMS 1/2 to 1/5, before final close. From 1/2 the nightly job took only January close dates, so it ignored the correction and the fact still holds the earlier revision. | 0 | -2704.34 | Same log lines. These 34 are the corrections: the fact is too high on 13, too low on 18, and 3 changed only the bill-to account. |
|   | Register plus all causes |   | 5190 | 5,886,931.13 |   |
|   | Fact as loaded |   | 5190 | 5,886,931.13 |   |
|   | Total difference, fact less register |   | 76 | 75170.1 |   |
|   | Unexplained balance |   | 0 | 0 |   |
| Causes that do not move the company total |   |   |   |   |   |
| Code | Cause | What happened | Rows affected | Net sales on those rows | Job log evidence |
| F | Rochelle loaded before its branch row | Rochelle opened 12/8 but its DIM\_BRANCH row was not added until 12/10, so lines loaded 12/8 and 12/9 defaulted to branch\_key -1 (Unknown). Nothing went back to re-key them. | 10 | 12814.3 | 12/8 and 12/9 23:31: "branch code RCH not in DIM\_BRANCH, 5 rows defaulted to key -1" each night; 12/10 23:30:06 DIM\_BRANCH ins=1 |
| G | Realignment versions loaded late | The customer step was skipped 12/15 and 12/16 because the realignment batch had CUSTMAST locked. The new versions, effective 12/15, loaded 12/17, so lines closed 12/15 and 12/16 were keyed to the old territory. | 26 | 28300.4 | 12/15 23:30:19 and 12/16 23:30:21 "DIM\_CUSTOMER skipped - DMS CUSTMAST locked by territory realignment batch"; 12/17 chg=25 |
| H | Old customer version not closed | 12/4 run 2025120401 inserted the new version, but the update to close the old one hit a lock timeout (3 rows not updated), so the account has two open versions. | 3 | 0 | 12/4 23:30:24 "expire update lock timeout, 3 rows not updated" |
| I | Open date keyed after close date | Keyed at the branch. The fact matches the register. | 5 | 1722.65 | None. Source data. |
| J | Labor hours keyed ten times too high | Keyed at the branch, apparently with the decimal point dropped. The fact matches the register. | 4 | 4433.76 | None. Source data. |
| F moves rows and sales from Rochelle to the Unknown branch. G puts sales in the old territory. H is three DIM\_CUSTOMER rows; December fact rows on those accounts already point to the right version. |   |   |   |   |   |

**Sheet: Exceptions**

| Exceptions: 228 bad rows, one line each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Make the fixes in step order. Order matters in three places: step 1 before step 3, step 4 after step 3, step 6 last. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1  DIM\_CUSTOMER: close 3 old versions. Do this before any reload, because the reload looks customers up again and these accounts have two open versions. (None of the step 3 keys bills to them, so this is a safeguard.) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 2  Delete the 100 second copies. They are exactly the rows with load\_batch\_id 2025121101; leave run 2025121102 alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 3  Run DW\_SVC\_RO\_RELOAD once for the 116 RO + pay type keys marked step 3. It also drops the 11 voids and repairs the branch and customer keys. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4  Delete the 7 reloaded lines from ERR\_REPAIR\_ORDER. If that queue is ever reprocessed they would go in twice; the table has no unique index. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 5  DMS corrections (Kathryn Nelson). These do not block release. A later DMS change to a December line needs its own reload, because the nightly job now ignores December. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 6  Pull the fact and DIM\_CUSTOMER again and rerun all 13 checks before release. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Fix step | Check | Also fails | RO number | Pay type | customer\_key (dimension rows) | ro\_fact\_key | Close date | What the warehouse has | What it should have | Cause: what happened | Fix | Owner | Cause code | Branch in warehouse |
| 1 | 1 | V09 |   |   |   | 2171 |   |   | Account 42376 Mendota Lumber LLC: eff\_end 9999-12-31, is\_current Y (newer version 3129 is also open) | eff\_end 2025-12-03, is\_current N. Version 3129 (from 2025-12-04) is right as it stands. | The 12/4 update to close this version hit a lock timeout. | Update DIM\_CUSTOMER where customer\_key = 2171: set eff\_end = 2025-12-03, is\_current = N. | Minh Morales | H |   |
| 2 | 1 | V09 |   |   |   | 2576 |   |   | Account 43044 WAGNER, ART: eff\_end 9999-12-31, is\_current Y (newer version 3132 is also open) | eff\_end 2025-12-03, is\_current N. Version 3132 (from 2025-12-04) is right as it stands. | The 12/4 update to close this version hit a lock timeout. | Update DIM\_CUSTOMER where customer\_key = 2576: set eff\_end = 2025-12-03, is\_current = N. | Minh Morales | H |   |
| 3 | 1 | V09 |   |   |   | 2673 |   |   | Account 42436 LARSON, CARLOS: eff\_end 9999-12-31, is\_current Y (newer version 3130 is also open) | eff\_end 2025-12-03, is\_current N. Version 3130 (from 2025-12-04) is right as it stands. | The 12/4 update to close this version hit a lock timeout. | Update DIM\_CUSTOMER where customer\_key = 2673: set eff\_end = 2025-12-03, is\_current = N. | Minh Morales | H |   |
| 4 | 2 | V03 |   | BL70540 | I |   | 2283285 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283385) | No row. Keep ro\_fact\_key 2283385 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283285. | Minh Morales | A | BLM |
| 5 | 2 | V03 |   | BL70541 | C |   | 2283286 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283386) | No row. Keep ro\_fact\_key 2283386 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283286. | Minh Morales | A | BLM |
| 6 | 2 | V03 |   | BL70542 | I |   | 2283287 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283387) | No row. Keep ro\_fact\_key 2283387 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283287. | Minh Morales | A | BLM |
| 7 | 2 | V03 |   | BL70543 | C |   | 2283288 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283388) | No row. Keep ro\_fact\_key 2283388 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283288. | Minh Morales | A | BLM |
| 8 | 2 | V03 |   | BL70544 | W |   | 2283289 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283389) | No row. Keep ro\_fact\_key 2283389 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283289. | Minh Morales | A | BLM |
| 9 | 2 | V03 |   | BL70545 | C |   | 2283290 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283390) | No row. Keep ro\_fact\_key 2283390 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283290. | Minh Morales | A | BLM |
| 10 | 2 | V03 |   | BL70546 | I |   | 2283291 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283391) | No row. Keep ro\_fact\_key 2283391 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283291. | Minh Morales | A | BLM |
| 11 | 2 | V03 |   | BL70547 | I |   | 2283292 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283392) | No row. Keep ro\_fact\_key 2283392 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283292. | Minh Morales | A | BLM |
| 12 | 2 | V03 |   | BL70549 | C |   | 2283293 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283393) | No row. Keep ro\_fact\_key 2283393 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283293. | Minh Morales | A | BLM |
| 13 | 2 | V03 |   | BL70550 | W |   | 2283294 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283394) | No row. Keep ro\_fact\_key 2283394 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283294. | Minh Morales | A | BLM |
| 14 | 2 | V03 |   | BL70551 | C |   | 2283295 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283395) | No row. Keep ro\_fact\_key 2283395 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283295. | Minh Morales | A | BLM |
| 15 | 2 | V03 |   | CR54863 | C |   | 2283296 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283396) | No row. Keep ro\_fact\_key 2283396 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283296. | Minh Morales | A | CDR |
| 16 | 2 | V03 |   | CR54864 | C |   | 2283297 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283397) | No row. Keep ro\_fact\_key 2283397 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283297. | Minh Morales | A | CDR |
| 17 | 2 | V03 |   | CR54865 | I |   | 2283298 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283398) | No row. Keep ro\_fact\_key 2283398 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283298. | Minh Morales | A | CDR |
| 18 | 2 | V03 |   | CR54866 | C |   | 2283299 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283399) | No row. Keep ro\_fact\_key 2283399 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283299. | Minh Morales | A | CDR |
| 19 | 2 | V03 |   | CR54867 | C |   | 2283300 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283400) | No row. Keep ro\_fact\_key 2283400 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283300. | Minh Morales | A | CDR |
| 20 | 2 | V03 |   | CR54867 | I |   | 2283301 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283401) | No row. Keep ro\_fact\_key 2283401 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283301. | Minh Morales | A | CDR |
| 21 | 2 | V03 |   | CR54869 | C |   | 2283302 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283402) | No row. Keep ro\_fact\_key 2283402 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283302. | Minh Morales | A | CDR |
| 22 | 2 | V03 |   | CR54870 | C |   | 2283303 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283403) | No row. Keep ro\_fact\_key 2283403 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283303. | Minh Morales | A | CDR |
| 23 | 2 | V03 |   | CR54872 | C |   | 2283304 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283404) | No row. Keep ro\_fact\_key 2283404 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283304. | Minh Morales | A | CDR |
| 24 | 2 | V03 |   | CR54873 | W |   | 2283305 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283405) | No row. Keep ro\_fact\_key 2283405 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283305. | Minh Morales | A | CDR |
| 25 | 2 | V03 |   | CR54874 | C |   | 2283306 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283406) | No row. Keep ro\_fact\_key 2283406 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283306. | Minh Morales | A | CDR |
| 26 | 2 | V03 |   | CR54875 | C |   | 2283307 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283407) | No row. Keep ro\_fact\_key 2283407 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283307. | Minh Morales | A | CDR |
| 27 | 2 | V03 |   | DQ48975 | W |   | 2283308 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283408) | No row. Keep ro\_fact\_key 2283408 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283308. | Minh Morales | A | DBQ |
| 28 | 2 | V03 |   | DQ48976 | W |   | 2283309 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283409) | No row. Keep ro\_fact\_key 2283409 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283309. | Minh Morales | A | DBQ |
| 29 | 2 | V03 |   | DQ48978 | C |   | 2283310 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283410) | No row. Keep ro\_fact\_key 2283410 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283310. | Minh Morales | A | DBQ |
| 30 | 2 | V03 |   | DQ48979 | C |   | 2283311 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283411) | No row. Keep ro\_fact\_key 2283411 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283311. | Minh Morales | A | DBQ |
| 31 | 2 | V03 |   | DQ48980 | C |   | 2283312 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283412) | No row. Keep ro\_fact\_key 2283412 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283312. | Minh Morales | A | DBQ |
| 32 | 2 | V03 |   | DQ48981 | W |   | 2283313 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283413) | No row. Keep ro\_fact\_key 2283413 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283313. | Minh Morales | A | DBQ |
| 33 | 2 | V03 |   | DQ48983 | C |   | 2283314 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283414) | No row. Keep ro\_fact\_key 2283414 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283314. | Minh Morales | A | DBQ |
| 34 | 2 | V03 |   | DK77199 | C |   | 2283315 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283415) | No row. Keep ro\_fact\_key 2283415 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283315. | Minh Morales | A | DEK |
| 35 | 2 | V03 |   | DK77200 | C |   | 2283316 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283416) | No row. Keep ro\_fact\_key 2283416 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283316. | Minh Morales | A | DEK |
| 36 | 2 | V03 |   | DK77200 | W |   | 2283317 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283417) | No row. Keep ro\_fact\_key 2283417 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283317. | Minh Morales | A | DEK |
| 37 | 2 | V03 |   | DK77201 | C |   | 2283318 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283418) | No row. Keep ro\_fact\_key 2283418 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283318. | Minh Morales | A | DEK |
| 38 | 2 | V03 |   | DK77201 | W |   | 2283319 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283419) | No row. Keep ro\_fact\_key 2283419 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283319. | Minh Morales | A | DEK |
| 39 | 2 | V03 |   | DK77202 | C |   | 2283320 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283420) | No row. Keep ro\_fact\_key 2283420 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283320. | Minh Morales | A | DEK |
| 40 | 2 | V03 |   | DK77202 | W |   | 2283321 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283421) | No row. Keep ro\_fact\_key 2283421 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283321. | Minh Morales | A | DEK |
| 41 | 2 | V03 |   | DK77203 | C |   | 2283322 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283422) | No row. Keep ro\_fact\_key 2283422 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283322. | Minh Morales | A | DEK |
| 42 | 2 | V03 |   | DK77204 | W |   | 2283323 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283423) | No row. Keep ro\_fact\_key 2283423 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283323. | Minh Morales | A | DEK |
| 43 | 2 | V03 |   | DK77205 | C |   | 2283324 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283424) | No row. Keep ro\_fact\_key 2283424 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283324. | Minh Morales | A | DEK |
| 44 | 2 | V03 |   | DK77205 | W |   | 2283325 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283425) | No row. Keep ro\_fact\_key 2283425 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283325. | Minh Morales | A | DEK |
| 45 | 2 | V03 |   | DK77207 | C |   | 2283326 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283426) | No row. Keep ro\_fact\_key 2283426 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283326. | Minh Morales | A | DEK |
| 46 | 2 | V03 |   | DK77208 | C |   | 2283327 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283427) | No row. Keep ro\_fact\_key 2283427 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283327. | Minh Morales | A | DEK |
| 47 | 2 | V03 |   | EL120541 | I |   | 2283328 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283428) | No row. Keep ro\_fact\_key 2283428 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283328. | Minh Morales | A | ELG |
| 48 | 2 | V03 |   | EL120542 | C |   | 2283329 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283429) | No row. Keep ro\_fact\_key 2283429 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283329. | Minh Morales | A | ELG |
| 49 | 2 | V03 |   | EL120542 | W |   | 2283330 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283430) | No row. Keep ro\_fact\_key 2283430 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283330. | Minh Morales | A | ELG |
| 50 | 2 | V03 |   | EL120544 | C |   | 2283331 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283431) | No row. Keep ro\_fact\_key 2283431 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283331. | Minh Morales | A | ELG |
| 51 | 2 | V03 |   | EL120546 | C |   | 2283332 | 2025-12-11 | Second copy, from run 2025121101 (same values as ro\_fact\_key 2283432) | No row. Keep ro\_fact\_key 2283432 from run 2025121102. | 12/11 run abended after committing 100 rows. The restart inserted the whole night again. | Delete FACT\_REPAIR\_ORDER row ro\_fact\_key 2283332. | Minh Morales | A | ELG |

… (177 more rows and more columns in the original file)
