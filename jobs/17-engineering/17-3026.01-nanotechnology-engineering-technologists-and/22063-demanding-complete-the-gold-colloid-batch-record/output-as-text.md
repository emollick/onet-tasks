# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LC40C-26041\_memo.docx

[Open the file](output/LC40C-26041_memo.docx) · Word document, 39 KB

**Memo: LC40C-26041 for release review**

**To:** Guadalupe Castillo **Copy:** Noah Walsh **From:** \[compiler to add name\] **Date:** October 20, 2026

**Take bottles 46–50, 52–55 and 57–62 into review: 15 bottles. Add bottles 2–22 and 24–45, another 43, only if capsule \#1 passes a bubble point test first. Do not take bottle 51 or bottles 63–107.** That makes 58 bottles at most. Tillamook Bay’s first 50 depend on the capsule test, so it needs to happen on Wednesday.

##### Which bottles, and why

| **Bottles**         | **Count** | **Recommendation**   | **Why**                                                                                                                                                                                                   |
|---------------------|-----------|----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 46–50, 52–55, 57–62 | 15        | Take into review     | All A + B, from one adjusted tank. QC-1 was drawn from that tank and passes every release test. Capsule \#2 passed at 54 psi (minimum 46). Fill weights are in limits.                                    |
| 2–22, 24–45         | 43        | Hold for capsule \#1 | Same tank and same QC-1 as above. Capsule \#1 was swapped out when flow dropped, and no post-use bubble point is recorded. Without it there is no evidence the filter stayed intact.                      |
| 63–107              | 45        | Do not release       | C went into the tank at 14:10, after QC-1 was pulled and with no buffer added. No release sample covers these bottles. Calculated OD is 22.3 against a limit of 21.0. C also has its own problems, below. |
| 51                  | 1         | Do not release       | 19.312 g, under the 19.80 g limit. Not noted on the bench sheet.                                                                                                                                          |
| 1, 56, 108 and 23   | 4         | Not stock            | Three retains, and one bottle scrapped for a cracked cap.                                                                                                                                                 |

**What went wrong with C.** The R-1 agitator stopped for about 4 minutes during the gold feed; the limit is 325–375 rpm. C’s spectrum is broader than A’s and B’s, which is typical of large or joined particles, although its peak (529 nm) is in limits. It had 3.6 diavolumes, not 5.0. Nobody witnessed its gold and citrate weighings. The bench sheet says “Ran clean” and “5 vols done”; the skid log and the equipment log say otherwise.

**Why the line falls at bottle 62.** Bottle 62 was weighed at 14:07, the tank gained 0.64 kg at 14:10, and bottle 63 was weighed at 14:17. The tank weight lost before 14:10 also matches the bottles filled by then, to within 1 g.

##### What Nick can tell Tillamook Bay

- **Now:** 26041 will not cover all 80. The first 50, from one lot, are possible but not confirmed. They will have a firm answer on Thursday.

- **Thursday, if capsule \#1 passes and you release all 58:** 50 bottles can ship Friday the 23rd for Monday the 26th. They all come from one tank at OD 20.1, so they suit a fixed-OD process. Eight are left over. The other 30 need at least 22 bottles from another lot before Thanksgiving; Noah has to give that date, and Nick should check that the second delivery can be from a different lot.

- **Thursday, if capsule \#1 fails or is not tested:** at most 15 bottles, so 26041 cannot supply the first build. Nick should tell them that day. Bottles from 63 on should not be used to make up the number: their OD is about 11 % higher.

##### What is still open

| **Item (exception no. in section 11)**                                                                                                                                                   | **Who closes it**                                              | **When**           |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|--------------------|
| Bubble point on capsule \#1, S/N 0417-22, bagged wet in hood 2 (1). Check that the bag is intact and the capsule still wet, test water-wet, and record the actual date.                  | Noah to arrange; you to accept a test run about two weeks late | Wednesday          |
| B gold weighing has no witness initials (7). Thomas saw it, and the balance print agrees. He should sign as a late entry **with the date he signs, not October 6**.                      | Thomas signs; you accept                                       | Before release     |
| QC-1 OD used a dilution of 20; the prep makes 21 (9). OD is 20.1, not 19.2. It passes either way. The report also has no reviewer.                                                       | Sophia amends; QC reviewer signs                               | Before release     |
| No record found of line and label clearance or of fill room temperature and RH (10).                                                                                                     | Noah looks; you decide if none exist                           | Before release     |
| OD on retains 1 and 56, one from each capsule. Suggested, not a form requirement: QC-1 was taken before filtration, capsule \#1 was clogging, and Tillamook Bay need bottles that match. | Sophia                                                         | Wednesday          |
| Four labels unaccounted for (11).                                                                                                                                                        | Noah checks the roll and fill area                             | Before release     |
| Operator signature, since Jesse is on leave. Lots and second-person checks not written on his sheets (14).                                                                               | You decide; Noah confirms the lots                             | Before release     |
| Bottles 63–107 and 51: keep apart on CR-1 shelf 4 so they cannot be picked, then decide their disposition (2, 3, 4, 8).                                                                  | Noah segregates; you decide                                    | Segregate now      |
| C weighings cannot be witnessed after the fact (5). Thomas was told the number and did not see it, so he should **not** sign for C.                                                      | You                                                            | With C disposition |
| C used gold lot GA-2260521, not the “same lot” on the sheet (6). The issue log line is blank.                                                                                            | M. Porter completes the log; you accept                        | With C disposition |
| Unexplained 12-minute stop at 14:31 (12). Slow clocks on BAL-03 and the skid, and a TT-101 sensor fault (13).                                                                            | Noah (stop); K. Gray (clocks, sensor)                          | After release      |

**My judgment calls, for you to check.** TEM (40.4 nm, CV 7.7 %, n = 264) leaves out particles cut by the image edge and touching particles; the folder has no counting rule. Gold recovery (85.8 %) uses a mass balance for bottles 63–108, because QC-1 does not cover them. I corrected both slow clocks to bench-sheet time. I signed and initialed nothing for anyone.

## LC40C-26041\_workbook.xlsx

[Open the file](output/LC40C-26041_workbook.xlsx) · Excel workbook, 294 KB

**Sheet: Read\_me**

| LC40C-26041: working behind batch record MBR-40C Rev 6 |   |
|---|---|
| Start here. Every calculated number in the record is listed on Record\_map with a live link to its working. |   |
| Record\_map | Each calculated number in the record, its live value, and a link to the working. |
| Bottles | All 108 bottles: time, weight, capsule, what was in the tank, and the recommendation. Type the capsule #1 bubble point in cell E8 and the recommendations for bottles 2–45 update. |
| Clocks | Why 21 min is added to BAL-03 times and 53 min to skid log times. |
| Materials | Charge weights against limits, and the evidence for the gold lot used in C. |
| UV, Growth, TFF, Pool | Sections 3 to 6, and what the tank held when each bottle was filled. |
| QC\_OD, TEM | Section 9 results that needed working. |
| Gold, Reconcile | Sections 8 and 10. |
| d\_BAL03, d\_Skid, d\_UV | The instrument files as supplied. TEM holds the particle table in columns A to H. |
| Colours | Blue = typed or copied from an original. Black = formula. Yellow fill = a number used in the record. |
| Times | All times in the record are local, as on the bench sheets. |
| Assumption: TEM | Particles cut by the image edge and touching particles are left out. The lot folder has no written counting rule. |
| Assumption: gold in 63–108 | No reportable QC sample covers these bottles, so their gold is a mass balance from QC-1 and the C retentate. |
| Assumption: labels | The three labels shredded are taken to be the three spoiled. |

**Sheet: Record\_map**

| Every calculated number in the record |   |   |   |   |
|---|---|---|---|---|
| Value is a live link. "Working" names the sheet and cell. Originals are the files supplied for the lot. |   |   |   |   |
| Step | Quantity | Value | Working | Originals |
| 3.4 | Seed age at last use (C), h | 47.6667 | Growth!D27 | Sheets 1, 3 |
| 3.5 | Seed UV peak, nm | 519 | UV!D5 | UV-1 export 10/05 16:05 |
| 4.6 | A feed time, min | 45 | Growth!B9 | Sheets 2, 3; skid log FP-101 |
| 4.7 | A R-1 lowest, °C | 89.7 | Growth!B10 | Skid log TT-101 |
| 4.7 | A R-1 highest, °C | 90.3 | Growth!B11 | Skid log TT-101 |
| 4.8 | A agitation lowest, rpm | 347 | Growth!B14 | Skid log ST-101 |
| 4.8 | A agitation highest, rpm | 354 | Growth!B15 | Skid log ST-101 |
| 4.9 | A hold, min | 30 | Growth!B22 | Sheets 2, 3 |
| 4.10 | A temperature out of R-1, °C | 28.6 | Growth!B24 | Skid log TT-101 |
| 4.11 | A end-of-growth peak, nm | 526 | UV!D6 | UV-1 export |
| 4.12 | A end-of-growth absorbance | 1.0251 | UV!E6 | UV-1 export |
| 4.6 | B feed time, min | 45 | Growth!C9 | Sheets 2, 3; skid log FP-101 |
| 4.7 | B R-1 lowest, °C | 89.7 | Growth!C10 | Skid log TT-101 |
| 4.7 | B R-1 highest, °C | 90.3 | Growth!C11 | Skid log TT-101 |
| 4.8 | B agitation lowest, rpm | 346 | Growth!C14 | Skid log ST-101 |
| 4.8 | B agitation highest, rpm | 354 | Growth!C15 | Skid log ST-101 |
| 4.9 | B hold, min | 30 | Growth!C22 | Sheets 2, 3 |
| 4.10 | B temperature out of R-1, °C | 28.6 | Growth!C24 | Skid log TT-101 |
| 4.11 | B end-of-growth peak, nm | 526 | UV!D7 | UV-1 export |
| 4.12 | B end-of-growth absorbance | 1.0257 | UV!E7 | UV-1 export |
| 4.6 | C feed time, min | 45 | Growth!D9 | Sheets 2, 3; skid log FP-101 |
| 4.7 | C R-1 lowest, °C | 89.7 | Growth!D10 | Skid log TT-101 |
| 4.7 | C R-1 highest, °C | 90.3 | Growth!D11 | Skid log TT-101 |
| 4.8 | C agitation lowest, rpm | 0 | Growth!D14 | Skid log ST-101 |
| 4.8 | C agitation highest, rpm | 354 | Growth!D15 | Skid log ST-101 |
| 4.9 | C hold, min | 30 | Growth!D22 | Sheets 2, 3 |
| 4.10 | C temperature out of R-1, °C | 28.7 | Growth!D24 | Skid log TT-101 |
| 4.11 | C end-of-growth peak, nm | 529 | UV!D9 | UV-1 export |
| 4.12 | C end-of-growth absorbance | 0.9226 | UV!E9 | UV-1 export |
| 5.1 | A hours from chiller on to TFF | 21.6667 | TFF!B20 | Sheets 2 to 4; skid log |
| 5.2 | A highest TMP, psi | 6.2 | TFF!B9 | Skid log PT-201 |
| 5.3 | A retentate in hold, kg | 0.9005 | TFF!B12 | Skid log WT-201 |
| 5.4 | A permeate in hold, kg | 4.861 | TFF!B15 | Skid log WT-202 |
| 5.5 | A diavolumes | 5.3982 | TFF!B16 | 5.4 ÷ 5.3 |
| 5.8 | A retentate OD | 23.95 | Pool!B19 | UV-1 export; sheets 3, 4 |
| 5.1 | B hours from chiller on to TFF | 21.6833 | TFF!C20 | Sheets 2 to 4; skid log |
| 5.2 | B highest TMP, psi | 6.2 | TFF!C9 | Skid log PT-201 |
| 5.3 | B retentate in hold, kg | 0.8997 | TFF!C12 | Skid log WT-201 |
| 5.4 | B permeate in hold, kg | 4.68 | TFF!C15 | Skid log WT-202 |
| 5.5 | B diavolumes | 5.2015 | TFF!C16 | 5.4 ÷ 5.3 |
| 5.8 | B retentate OD | 24.1775 | Pool!B20 | UV-1 export; sheets 3, 4 |
| 5.1 | C hours from chiller on to TFF | 21.5333 | TFF!D20 | Sheets 2 to 4; skid log |
| 5.2 | C highest TMP, psi | 9.3 | TFF!D9 | Skid log PT-201 |
| 5.3 | C retentate in hold, kg | 0.8998 | TFF!D12 | Skid log WT-201 |
| 5.4 | C permeate in hold, kg | 3.24 | TFF!D15 | Skid log WT-202 |
| 5.5 | C diavolumes | 3.6006 | TFF!D16 | 5.4 ÷ 5.3 |
| 5.8 | C retentate OD | 23.485 | Pool!B21 | UV-1 export; sheets 3, 4 |
| 6.1 | Pool A + B by load cell, kg | 1.4422 | Pool!B7 | Skid log WT-301 |
| 6.1 | C added by load cell, kg | 0.6391 | Pool!B13 | Skid log WT-301 |
| 6.2 | Buffer for A + B, kg | 0.2933 | Pool!B26 | Sheet 4 |
| 6.2 | Buffer if C had been pooled, kg | 0.4049 | Pool!B31 | Form step 6.1 |
| 6.3 | Buffer added by load cell, kg | 0.2926 | Pool!B27 | Skid log WT-301 |
| 6.4 | OD after C went in (bottles 63–108) | 22.3171 | Pool!B34 | Mass balance |
| 7.4 | Bottles through capsule #1 | 45 | Reconcile!B18 | Sheet 4; BAL-03 |
| 7.4 | Bottles through capsule #2 | 63 | Reconcile!B19 | Sheet 4; BAL-03 |
| 7.5 | Buffer addition to last bottle, h | 3.5675 | Pool!B43 | Skid log; BAL-03; sheet 4 |
| 7.6 | Lowest net fill, g | 19.312 | Reconcile!B20 | BAL-03 |

… (19 more rows in the original file)

**Sheet: Bottles**

| Bottle-by-bottle list, all 108 bottles filled |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weights and times link to the BAL-03 print (d\_BAL03). Capsule, pool and recommendation are formulas driven by the times and limits in rows 4 to 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fill low limit, g |   |   |   | 19.8 |   | Form 7.6 |   |   |   |   |   |   |   |   |
| Fill high limit, g |   |   |   | 20.6 |   | Form 7.6 |   |   |   |   |   |   |   |   |
| Capsule swapped, local |   |   |   | 2026-10-08 13:36 |   | Sheet 4 |   |   |   |   |   |   |   |   |
| C into FT-2, local |   |   |   | 2026-10-08 14:10 |   | Skid log, WT-301 rises 0.64 kg |   |   |   |   |   |   |   |   |
| Capsule #1 post-use bubble point, psi |   |   |   | NOT RECORDED |   | Form 7.7, at least 46. Type the result here: 46 or more moves bottles 2–45 to "Take into review". |   |   |   |   |   |   |   |   |
| Bottle | BAL-03 print time | Local time | First net, g | Net of record, g | Fill check | Gap since last, min | Capsule | In the tank | Covered by QC-1? | Calc. OD | Gold, mg | Used as | Recommendation | Why / remark |
| 1 | 2026-10-08 12:11 | 2026-10-08 12:32 | 20.213 | 20.213 | In |   | #1 0417-22 | A+B | Yes | 20.1096 | 19.4111 | Retain | Retain | Retain, QC |
| 2 | 2026-10-08 12:12 | 2026-10-08 12:33 | 20.218 | 20.218 | In | 1.3333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4159 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 3 | 2026-10-08 12:13 | 2026-10-08 12:34 | 20.091 | 20.091 | In | 1.4833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2939 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 4 | 2026-10-08 12:15 | 2026-10-08 12:36 | 20.143 | 20.143 | In | 1.4 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3439 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 5 | 2026-10-08 12:16 | 2026-10-08 12:37 | 20.304 | 20.304 | In | 1.2667 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4985 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 6 | 2026-10-08 12:18 | 2026-10-08 12:39 | 20.367 | 20.367 | In | 1.35 | #1 0417-22 | A+B | Yes | 20.1096 | 19.559 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 7 | 2026-10-08 12:19 | 2026-10-08 12:40 | 20.152 | 20.152 | In | 1.3 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3525 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 8 | 2026-10-08 12:20 | 2026-10-08 12:41 | 20.267 | 20.267 | In | 1.4167 | #1 0417-22 | A+B | Yes | 20.1096 | 19.463 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 9 | 2026-10-08 12:22 | 2026-10-08 12:43 | 20.086 | 20.086 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2891 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 10 | 2026-10-08 12:23 | 2026-10-08 12:44 | 20.288 | 20.288 | In | 1.4333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4831 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 11 | 2026-10-08 12:24 | 2026-10-08 12:45 | 19.991 | 19.991 | In | 1.35 | #1 0417-22 | A+B | Yes | 20.1096 | 19.1979 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 12 | 2026-10-08 12:26 | 2026-10-08 12:47 | 20.27 | 20.27 | In | 1.5 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4658 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 13 | 2026-10-08 12:27 | 2026-10-08 12:48 | 20.413 | 20.413 | In | 1.5333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.6032 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 14 | 2026-10-08 12:29 | 2026-10-08 12:50 | 20.151 | 20.151 | In | 1.3167 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3516 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 15 | 2026-10-08 12:30 | 2026-10-08 12:51 | 20.147 | 20.147 | In | 1.4667 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3477 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 16 | 2026-10-08 12:32 | 2026-10-08 12:53 | 20.269 | 20.269 | In | 1.3333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4649 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 17 | 2026-10-08 12:33 | 2026-10-08 12:54 | 20.302 | 20.302 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4966 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 18 | 2026-10-08 12:34 | 2026-10-08 12:55 | 20.226 | 20.226 | In | 1.35 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4236 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 19 | 2026-10-08 12:36 | 2026-10-08 12:57 | 20.18 | 20.18 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3794 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 20 | 2026-10-08 12:37 | 2026-10-08 12:58 | 20.114 | 20.114 | In | 1.3333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.316 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 21 | 2026-10-08 12:38 | 2026-10-08 12:59 | 20.352 | 20.352 | In | 1.5 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5446 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 22 | 2026-10-08 12:40 | 2026-10-08 13:01 | 20.08 | 20.08 | In | 1.5333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2834 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 23 | 2026-10-08 12:41 | 2026-10-08 13:02 | 20.24 | 20.24 | In | 1.4167 | #1 0417-22 | A+B | Yes | 20.1096 | 19.437 | Scrapped | Scrapped | Cap cracked, scrapped, to Au waste (sheets 4, 5) |
| 24 | 2026-10-08 12:43 | 2026-10-08 13:04 | 20.327 | 20.327 | In | 1.5333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5206 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 25 | 2026-10-08 12:45 | 2026-10-08 13:06 | 20.11 | 20.11 | In | 1.5833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3122 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 26 | 2026-10-08 12:46 | 2026-10-08 13:07 | 20.186 | 20.186 | In | 1.4833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3852 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 27 | 2026-10-08 12:48 | 2026-10-08 13:09 | 20.19 | 20.19 | In | 1.55 | #1 0417-22 | A+B | Yes | 20.1096 | 19.389 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 28 | 2026-10-08 12:49 | 2026-10-08 13:10 | 20.086 | 20.086 | In | 1.3167 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2891 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 29 | 2026-10-08 12:50 | 2026-10-08 13:11 | 20.186 | 20.186 | In | 1.55 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3852 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 30 | 2026-10-08 12:52 | 2026-10-08 13:13 | 20.287 | 20.287 | In | 1.55 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4822 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 31 | 2026-10-08 12:53 | 2026-10-08 13:14 | 20.319 | 20.319 | In | 1.4833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5129 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 32 | 2026-10-08 12:55 | 2026-10-08 13:16 | 20.162 | 20.162 | In | 1.4333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3621 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 33 | 2026-10-08 12:56 | 2026-10-08 13:17 | 20.357 | 20.357 | In | 1.5167 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5494 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 34 | 2026-10-08 12:58 | 2026-10-08 13:19 | 20.097 | 20.097 | In | 1.55 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2997 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 35 | 2026-10-08 12:59 | 2026-10-08 13:20 | 20.049 | 20.049 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2536 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 36 | 2026-10-08 13:01 | 2026-10-08 13:22 | 20.297 | 20.297 | In | 1.45 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4918 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 37 | 2026-10-08 13:03 | 2026-10-08 13:24 | 18.921 | 20.187 | In | 2.1 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3861 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded. First weighing light, topped up, reweighed at 13:24. Final weight in limit. |
| 38 | 2026-10-08 13:04 | 2026-10-08 13:25 | 20.257 | 20.257 | In | 0.95 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4533 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 39 | 2026-10-08 13:05 | 2026-10-08 13:26 | 20.36 | 20.36 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5523 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 40 | 2026-10-08 13:07 | 2026-10-08 13:28 | 20.112 | 20.112 | In | 1.3333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.3141 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 41 | 2026-10-08 13:08 | 2026-10-08 13:29 | 20.341 | 20.341 | In | 1.4333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.534 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 42 | 2026-10-08 13:10 | 2026-10-08 13:31 | 20.226 | 20.226 | In | 1.5333 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4236 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 43 | 2026-10-08 13:11 | 2026-10-08 13:32 | 20.356 | 20.356 | In | 1.3833 | #1 0417-22 | A+B | Yes | 20.1096 | 19.5484 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 44 | 2026-10-08 13:12 | 2026-10-08 13:33 | 20.248 | 20.248 | In | 1.45 | #1 0417-22 | A+B | Yes | 20.1096 | 19.4447 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 45 | 2026-10-08 13:14 | 2026-10-08 13:35 | 20.081 | 20.081 | In | 1.4667 | #1 0417-22 | A+B | Yes | 20.1096 | 19.2843 | Stock | Hold for capsule #1 | Capsule #1 bubble point not recorded |
| 46 | 2026-10-08 13:23 | 2026-10-08 13:44 | 20.16 | 20.16 | In | 8.9833 | #2 0417-23 | A+B | Yes | 20.1096 | 19.3602 | Stock | Take into review | A+B pool, capsule passed, weight in limits. First bottle through capsule #2 |
| 47 | 2026-10-08 13:24 | 2026-10-08 13:45 | 20.167 | 20.167 | In | 1.2667 | #2 0417-23 | A+B | Yes | 20.1096 | 19.3669 | Stock | Take into review | A+B pool, capsule passed, weight in limits |
| 48 | 2026-10-08 13:25 | 2026-10-08 13:46 | 20.205 | 20.205 | In | 1.3333 | #2 0417-23 | A+B | Yes | 20.1096 | 19.4034 | Stock | Take into review | A+B pool, capsule passed, weight in limits |
| 49 | 2026-10-08 13:27 | 2026-10-08 13:48 | 20.096 | 20.096 | In | 1.5167 | #2 0417-23 | A+B | Yes | 20.1096 | 19.2987 | Stock | Take into review | A+B pool, capsule passed, weight in limits |
| 50 | 2026-10-08 13:28 | 2026-10-08 13:49 | 20.105 | 20.105 | In | 1.45 | #2 0417-23 | A+B | Yes | 20.1096 | 19.3074 | Stock | Take into review | A+B pool, capsule passed, weight in limits |
| 51 | 2026-10-08 13:30 | 2026-10-08 13:51 | 19.312 | 19.312 | OUT | 1.6833 | #2 0417-23 | A+B | Yes | 20.1096 | 18.5458 | Stock | Do not release | Net weight 19.312 g is outside limits |
| 52 | 2026-10-08 13:31 | 2026-10-08 13:52 | 20.028 | 20.028 | In | 1.4 | #2 0417-23 | A+B | Yes | 20.1096 | 19.2334 | Stock | Take into review | A+B pool, capsule passed, weight in limits |

… (56 more rows in the original file)

**Sheet: Clocks**

| Instrument clocks against local time |   |   |   |   |
|---|---|---|---|---|
| BAL-03 and the skid logger both run slow by a fixed amount. All times in the record are local (bench sheet) time. |   |   |   |   |
| BAL-03 print against bench sheet |   |   |   |   |
| Event | BAL-03 print | Bench sheet / log (local) | Slow by, min | Where the local time comes from |
| 100 g check 10/05 | 2026-10-05 07:20 | 2026-10-05 07:41 | 20.7 | Sheet 1 |
| Seed HAuCl4 | 2026-10-05 08:51 | 2026-10-05 09:12 | 20.5 | Sheet 1 |
| A HAuCl4 | 2026-10-06 07:31 | 2026-10-06 07:52 | 20.8 | Sheet 2 |
| B HAuCl4 | 2026-10-06 12:21 | 2026-10-06 12:42 | 20.7 | Sheet 2; T. Rogers email: "about quarter to one" |
| C HAuCl4 | 2026-10-07 08:37 | 2026-10-07 08:58 | 20.5 | Sheet 3 |
| LC20C-26040 K2CO3 | 2026-10-05 14:09 | 2026-10-05 14:30 | 20.8 | Equipment log, TR |
| First bottle | 2026-10-08 12:11 | 2026-10-08 12:32 | 20.8 | Sheet 4 |
| Last bottle | 2026-10-08 15:11 | 2026-10-08 15:32 | 20.5 | Sheet 4 |
| Skid log against bench sheet |   |   |   |   |
| Event | Skid log | Bench sheet / log (local) | Slow by, min | Where the local time comes from |
| A gold feed on | 2026-10-06 08:27 | 2026-10-06 09:20 | 53 | Sheet 2 |
| B gold feed on | 2026-10-06 13:11 | 2026-10-06 14:04 | 53 | Sheet 2 |
| C gold feed on | 2026-10-07 09:40 | 2026-10-07 10:33 | 53 | Sheet 3 |
| C agitator stopped | 2026-10-07 10:02 | 2026-10-07 10:56 | 54 | Equipment log, KG 10:56 |
| TFF A start | 2026-10-07 07:22 | 2026-10-07 08:15 | 53 | Sheet 3 |
| QC-1 pulled (tank drops 0.06 kg) | 2026-10-08 11:17 | 2026-10-08 12:10 | 53 | Sheet 4 |
| Offset used | Minutes to add |   |   |   |
| Skid log, minutes to add | 53 |   |   | Also matches the 53 min at fill start and capsule restart. |
| BAL-03, minutes to add | 21 |   |   | The PEG weighings for 26040 on 10/07 fit the same offset. |
| UV-1 | 0 |   |   | UV-1 10/06 11:41:22 = sheet 2 11:41. 10/07 10:41:09 = sheet 3 10:41. No correction. |

**Sheet: Materials**

| Charge weights and which gold lot went into C |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sheet 3 says C used the "same lot". The issue log and cycle counts say it did not. |   |   |   |   |   |   |
| Charge | Required, g | Tolerance ±, g | BAL-03 net, g | Difference, g | In limit? | Source / remark |
| HAuCl4 seed | 0.315 | 0.003 | 0.315 | 0 | Yes | Sheet 1, 09:12 |
| HAuCl4 A | 1.678 | 0.01 | 1.678 | 0 | Yes | Sheet 2, 07:52 |
| HAuCl4 B | 1.678 | 0.01 | 1.679 | 0.001 | Yes | Sheet 2, 12:42 |
| HAuCl4 C | 1.678 | 0.01 | 1.677 | -0.001 | Yes | Sheet 3, 08:58 |
| Citrate seed | 2.07 | 0.02 | 2.071 | 0.001 | Yes | Sheet 1, 09:19 |
| Citrate A | 11.64 | 0.1 | 11.642 | 0.002 | Yes | Sheet 2, 07:58 |
| Citrate B | 11.64 | 0.1 | 11.638 | -0.002 | Yes | Sheet 2, 12:47 |
| Citrate C | 11.64 | 0.1 | 11.645 | 0.005 | Yes | Sheet 3, 09:04 |
| Which gold lot went into C? |   |   |   |   |   |   |
| Quantity | Value |   |   |   |   | Source / remark |
| GA-2260388 left after B, g | 0.415 |   |   |   |   | Gold salt issues log, 10/06 B, JB |
| C charge, g | 1.677 |   |   |   |   | BAL-03 |
| Could GA-2260388 supply C? | NO |   |   |   |   | Short by more than 1.2 g |
| GA-2260388 at cycle count 10/14, g | 0.41 |   |   |   |   | Log, MP. Unchanged since B, so none went to C. |
| GA-2260521 as received, g | 10 |   |   |   |   | Receipts log; log line 10/07 JB "opened", no quantity written |
| GA-2260521 at cycle count 10/14, g | 8.32 |   |   |   |   | Log, MP |
| Gone from GA-2260521, g | 1.68 |   |   |   |   | Matches the C charge within the count |
| Less the C charge, g | 0.003 |   |   |   |   |   |
| Lot used for C (by evidence) | GA-2260521 |   |   |   |   | Contradicts "same lot" on sheet 3. Assay 49.3 %, not 49.7 %. |
| BUF-26-119 citrate, mM | 2 |   |   |   |   | 17.646 g dihydrate (294.1 g/mol) in 30 kg, sheet 4 |

**Sheet: UV**

| Peaks and ratios read from the UV-1 export |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Formulas read d\_UV. Peak = highest reading between 480 and 580 nm. |   |   |   |   |   |   |   |   |
| Sample | Acquired | Dilution entered | Peak, nm | Absorbance at peak | OD = absorbance × dilution entered | A400 | A650 ÷ peak | Remark |
| 26041-SEED | 2026-10-05 16:05 | 1 | 519 | 0.8943 | 0.8943 | 0.5957 | 0.0234 |   |
| 26041-A EOG | 2026-10-06 11:41 | 1 | 526 | 1.0251 | 1.0251 | 0.5956 | 0.0253 |   |
| 26041-B EOG | 2026-10-06 16:24 | 1 | 526 | 1.0257 | 1.0257 | 0.5961 | 0.0252 |   |
| 26041-A RET | 2026-10-07 10:41 | 25 | 526 | 0.958 | 23.95 | 0.5575 | 0.0254 |   |
| 26041-C EOG | 2026-10-07 12:55 | 1 | 529 | 0.9226 | 0.9226 | 0.5907 | 0.1587 | Peak is inside 522–530 nm but A650 is about six times A and B: the band is broad, with red-side absorbance typical of large or joined particles. |
| 26041-B RET | 2026-10-07 15:24 | 25 | 526 | 0.9671 | 24.1775 | 0.5622 | 0.0253 |   |
| 26041-QC-1 r1 | 2026-10-08 12:31 | 20 | 526 | 0.958 | 19.16 | 0.5575 | 0.0246 | Dilution is really 21; see QC\_OD. |
| 26041-QC-1 r2 | 2026-10-08 12:34 | 20 | 526 | 0.9534 | 19.068 | 0.5548 | 0.0251 |   |
| 26041-QC-1 r3 | 2026-10-08 12:36 | 20 | 526 | 0.9614 | 19.228 | 0.5593 | 0.0256 |   |
| 26041-C RET | 2026-10-08 14:01 | 25 | 529 | 0.9394 | 23.485 | 0.602 | 0.1583 | Same shape carried through TFF. |
| 26041-RET-108 | 2026-10-08 15:58 | 20 | 527 | 1.0639 | 21.278 | 0.663 | 0.117 | Marked "lamp still warm, not for report SW". Used here only as a cross-check. Dilution is really 21. |

(1 chart on this sheet)

**Sheet: Growth**

| Section 4: growth windows read from the skid log |   |   |   |   |
|---|---|---|---|---|
| Formulas read d\_Skid between feed on and feed off. |   |   |   |   |
| Quantity | A | B | C | Source / remark |
| Search window from (local) | 2026-10-06 07:00 | 2026-10-06 12:30 | 2026-10-07 09:00 | Typed; brackets one sub-batch |
| Search window to (local) | 2026-10-06 12:00 | 2026-10-06 18:00 | 2026-10-07 14:00 |   |
| Feed on, local | 2026-10-06 09:20 | 2026-10-06 14:04 | 2026-10-07 10:33 | First FP-101 reading above 5 mL/min. Matches sheets 2 and 3. |
| Last reading with feed on, local | 2026-10-06 10:04 | 2026-10-06 14:48 | 2026-10-07 11:17 | Feed off is the next 30 s reading. |
| Feed time, min (4.6) | 45 | 45 | 45 | Limit 45 ±2 |
| Lowest TT-101 during feed, °C (4.7) | 89.7 | 89.7 | 89.7 | Limit 88–92 |
| Highest TT-101 during feed, °C, valid readings (4.7) | 90.3 | 90.3 | 90.3 | Readings of 150 °C or more left out; see next two rows |
| Highest TT-101 as logged, °C | 90.3 | 850 | 90.3 | B shows 850.0 twice, 14:26:00 and 14:26:30 local. Readings either side are 90 °C. Water cannot reach it; a sensor fault value. |
| Count of readings at 150 °C or more | 0 | 2 | 0 |   |
| Lowest ST-101 during feed, rpm (4.8) | 347 | 346 | 0 | Limit 325–375. C: drive tripped (KG, equipment log 10/07 10:56). |
| Highest ST-101 during feed, rpm (4.8) | 354 | 354 | 354 |   |
| Readings below 325 rpm | 0 | 0 | 8 | 30 s apart |
| Time below 325 rpm, min | 0 | 0 | 4 |   |
| First reading below 325 rpm, local | n/a | n/a | 2026-10-07 10:55 | Back at speed at 10:59:00 |
| Gold feed pumped while below 325 rpm, mL | n/a | n/a | 80 | At the 20 mL/min set rate |
| Feed off, local (bench sheet) | 2026-10-06 10:05 | 2026-10-06 14:49 | 2026-10-07 11:18 | Sheets 2 and 3 |
| Chiller on, local (bench sheet) | 2026-10-06 10:35 | 2026-10-06 15:19 | 2026-10-07 11:48 | Sheets 2 and 3 |
| Hold, min (4.9) | 30 | 30 | 30 | Limit 30 ±2 |
| Out of R-1, local (bench sheet) | 2026-10-06 11:34 | 2026-10-06 16:19 | 2026-10-07 12:50 | Sheets 2 and 3 |
| TT-101 at that time, °C (4.10) | 28.6 | 28.6 | 28.7 | Below 30 |
| Seed in, local (bench sheet) | 2026-10-06 09:08 | 2026-10-06 13:53 | 2026-10-07 10:20 | Sheets 2 and 3 |
| Seed heat off, local (bench sheet) | 2026-10-05 10:40 | 2026-10-05 10:40 | 2026-10-05 10:40 | Sheet 1 |
| Seed age at use, h (3.4) | 22.4667 | 27.2167 | 47.6667 | Limit 72 |

**Sheet: TFF**

| Section 5: diavolumes and pressure from the skid log |   |   |   |   |
|---|---|---|---|---|
| Constant-weight hold = readings with WT-201 between 0.89 and 0.91 kg. |   |   |   |   |
| Quantity | A | B | C | Source / remark |
| Search window from (local) | 2026-10-07 07:30 | 2026-10-07 12:30 | 2026-10-08 09:00 | Typed; brackets one run |
| Search window to (local) | 2026-10-07 11:00 | 2026-10-07 16:00 | 2026-10-08 14:30 |   |
| Pump on, local (5.1) | 2026-10-07 08:15 | 2026-10-07 13:00 | 2026-10-08 09:20 | First PT-201 reading above 0.5 psi. Matches sheets 3 and 4. |
| Pump off, local (5.6) | 2026-10-07 10:27 | 2026-10-07 15:14 | 2026-10-08 13:54 | Last reading above 0.5 psi. No end time is written for C on sheet 4. |
| Highest TMP, psi (5.2) | 6.2 | 6.2 | 9.3 | Limit 10.0. Cartridge fouling by C: flux 71 % of new at CIP 10/09 (equipment log). |
| Constant-weight hold starts, local | 2026-10-07 09:55 | 2026-10-07 14:42 | 2026-10-08 13:02 | First reading at 0.89–0.91 kg |
| Constant-weight hold ends, local | 2026-10-07 10:24 | 2026-10-07 15:10 | 2026-10-08 13:46 | Last reading at 0.89–0.91 kg; after it the retentate is drawn down |
| Retentate during hold, kg (5.3) | 0.9005 | 0.8997 | 0.8998 | Average WT-201 |
| Permeate at hold start, kg | 17.031 | 17.01 | 16.982 | WT-202 |
| Permeate at hold end, kg | 21.892 | 21.69 | 20.222 | WT-202 |
| Permeate collected during hold, kg (5.4) | 4.861 | 4.68 | 3.24 |   |
| Diavolumes (5.5) | 5.3982 | 5.2015 | 3.6006 | 5.4 ÷ 5.3. Sheets 3 and 4 say "5 vols done" for all three. |
| Limit, diavolumes | 5 | 5 | 5 | Form step 5.5 |
| Meets limit? | Yes | Yes | NO |   |
| Permeate short of 5.0 diavolumes, kg | 0 | 0 | 1.2592 |   |
| Hours from chiller on to TFF start (5.1) | 21.6667 | 21.6833 | 21.5333 | Limit 72 |
| Permeate rate during hold, kg/h | 10.0572 | 10.0286 | 4.4182 | Average. C ran at about half the rate of A and B. |

**Sheet: Pool**

| Section 6: pool, buffer and what C did to the tank |   |   |   |
|---|---|---|---|
| Weights read from WT-301 in d\_Skid; ODs from UV. |   |   |   |
| Quantity | Value | Local time | Source / remark |
| FT-2 load cell, step by step |   |   |   |
| A into tank: tank weight, kg | 0.7261 | 2026-10-08 11:20 | WT-301 average to next change |
| A + B in tank, kg | 1.4422 | 2026-10-08 11:24 |   |
| After buffer, kg | 1.7348 | 2026-10-08 11:58 | Time is the buffer addition that starts the 4 h fill clock |
| After QC-1 pulled, kg | 1.6745 |   | Sheet 4: 12:10 |
| Before capsule #2 is primed, kg | 0.7101 |   |   |
| Just before C goes in, kg | 0.3386 |   | A + B product left after bottle 62 |
| Just after C goes in, kg | 0.9777 | 2026-10-08 14:10 | Bottle 62 was weighed at 14:07 and bottle 63 at 14:17 |
| C added by load cell, kg | 0.6391 |   | BAL-05 on sheet 4: 0.640 kg |
| Retentates |   |   |   |
| A retentate, kg | 0.728 |   | Sheet 3, BAL-05 |
| B retentate, kg | 0.716 |   | Sheet 3 |
| C retentate, kg | 0.64 |   | Sheet 4, corrected from 0.650 and initialed JB 10/8 |
| A retentate OD (5.8) | 23.95 |   | 20 µL + 480 µL = 1:25. Sheet 3 reads 23.9. |
| B retentate OD (5.8) | 24.1775 |   | Sheet 3 reads 24.2 |
| C retentate OD (5.8) | 23.485 |   | Sheet 4 reads 23.5 |
| Buffer calculation as done: A + B only (6.2) |   |   |   |
| Target OD | 20 |   | Form step 6.2 |
| Weight-average OD of A + B | 24.0628 |   | Sheet 4: 24.05 |
| Buffer to bring A + B to target, kg | 0.2933 |   | Sheet 4: 0.293 kg |
| Buffer added by load cell, kg | 0.2926 |   | Agrees with 0.293 kg on sheet 4 |
| OD expected after buffer | 20.0083 |   | Supports QC-1 = 20.1, not 19.2 (see QC\_OD) |
| Buffer the form calls for: A + B + C |   |   |   |
| Buffer to bring A + B + C to target, kg | 0.4049 |   | Not what was done. C went in with no buffer. |
| What is in bottles 63 to 108 |   |   |   |
| OD after C went in, by mass balance | 22.3171 |   | Tank remainder at QC-1 OD, plus C retentate |
| OD upper limit | 21 |   | Form section 9 |
| OD read on retain 108, dilution 21 | 22.3419 |   | Marked "not for report". Cross-check only. Agrees with the mass balance. |
| Same reading at the dilution entered (20) | 21.278 |   | Over 21.0 either way |
| Share of C in the mixed tank, by weight | 0.654 |   |   |
| OD step from bottle 62 to bottle 63 | 0.1098 |   | Customer conjugates at fixed OD |
| Fill clock and checks |   |   |   |
| Last bottle weighed, local | 2026-10-08 15:32 |   |   |
| Buffer addition to last bottle, h (7.5) | 3.5675 |   | Limit 4 h 00 min |
| Tank loss 12:27–13:42 less bottles 1–45, kg | 0.0007 |   | Near zero: bottle weights and tank agree |
| Tank loss 13:42–14:10 less 30 mL prime and bottles 46–62, kg | -0.0008 |   | Near zero: all of bottles 46–62 left the tank before C went in |

**Sheet: QC\_OD**

| Section 9: OD of QC-1 with the dilution actually made |   |   |   |   |   |
|---|---|---|---|---|---|
| The report multiplies by 20. 50 µL into 1.00 mL is 21. |   |   |   |   |   |
| Quantity | Value |   |   |   | Source / remark |
| Sample taken, mL | 0.05 |   |   |   | UV-1 export comment and QC-26-0307: 50 µL |
| Citrate added, mL | 1 |   |   |   | "into 1.00 mL", "+ 1.00 mL cit" |
| Dilution factor on the report | 20 |   |   |   | QC-26-0307 and UV-1 "entered" |
| Dilution factor actually made | 21 |   |   |   | 1.05 ÷ 0.05. The TFF samples (20 µL + 480 µL) are a true 25. |
|   | Mean / result | Prep 1 | Prep 2 | Prep 3 | Source / remark |
| Absorbance at peak | 0.9576 | 0.958 | 0.9534 | 0.9614 | Report: 0.9580, 0.9534, 0.9614, mean 0.9576 |
| OD at peak, dilution 21 (recalculated) | 20.1096 | 20.118 | 20.0214 | 20.1894 | Limit 19.0–21.0: passes |
| OD at peak, dilution 20 (as reported) | 19.152 | 19.16 | 19.068 | 19.228 | Report: 19.2. Passes, but is 5 % low |
| A400 | 0.5572 | 0.5575 | 0.5548 | 0.5593 | Used for gold on sheet Gold |
| OD expected from the pool weights | 20.0083 |   |   |   | Independent check: agrees with dilution 21 |

**Sheet: TEM**

| Section 9: core diameter from the ImageJ table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Area is in pixels; scale is per image. d = 2·√(area/π)·nm per px. Edge-cut and touching particles are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No | Image | Area | BX | BY | Width | Height | Circ. | nm per px | Diameter, nm | Touches edge? | Touching / cluster? | Counted diameter, nm | At 0.312 for all, nm | Image / quantity | Value |
| 1 | QC1\_g1\_001 | 13232 | 1794 | 109 | 129 | 133 | 0.901 | 0.312 | 40.497 |   |   | 40.497 | 40.497 | QC1\_g1\_001 | 0.312 |
| 2 | QC1\_g1\_001 | 13336 | 1667 | 931 | 135 | 127 | 0.918 | 0.312 | 40.6558 |   |   | 40.6558 | 40.6558 | QC1\_g1\_002 | 0.312 |
| 3 | QC1\_g1\_001 | 15175 | 417 | 1119 | 135 | 145 | 0.94 | 0.312 | 43.3685 |   |   | 43.3685 | 43.3685 | QC1\_g1\_003 | 0.312 |
| 4 | QC1\_g1\_001 | 10898 | 1584 | 1692 | 121 | 117 | 0.892 | 0.312 | 36.7522 |   |   | 36.7522 | 36.7522 | QC1\_g2\_004 | 0.208 |
| 5 | QC1\_g1\_001 | 12884 | 1314 | 1482 | 133 | 125 | 0.915 | 0.312 | 39.9609 |   |   | 39.9609 | 39.9609 | QC1\_g2\_005 | 0.208 |
| 6 | QC1\_g1\_001 | 14390 | 1055 | 1254 | 131 | 143 | 0.93 | 0.312 | 42.2318 |   |   | 42.2318 | 42.2318 | QC1\_g2\_006 | 0.312 |
| 7 | QC1\_g1\_001 | 14933 | 1078 | 873 | 144 | 133 | 0.919 | 0.312 | 43.0213 |   |   | 43.0213 | 43.0213 | QC1\_g2\_007 | 0.312 |
| 8 | QC1\_g1\_001 | 5839 | 1990 | 1422 | 58 | 137 | 0.624 | 0.312 | 26.9016 | edge | cluster |   |   | Image width and height, px | 2048 |
| 9 | QC1\_g1\_001 | 11420 | 612 | 1602 | 123 | 121 | 0.922 | 0.312 | 37.6221 |   |   | 37.6221 | 37.6221 | Circularity cut-off | 0.8 |
| 10 | QC1\_g1\_001 | 14332 | 185 | 809 | 135 | 137 | 0.91 | 0.312 | 42.1466 |   |   | 42.1466 | 42.1466 |   |   |
| 11 | QC1\_g1\_001 | 16613 | 717 | 748 | 149 | 144 | 0.916 | 0.312 | 45.3768 |   |   | 45.3768 | 45.3768 | Objects in table | 316 |
| 12 | QC1\_g1\_001 | 12010 | 1817 | 388 | 129 | 121 | 0.919 | 0.312 | 38.5817 |   |   | 38.5817 | 38.5817 | Left out: cut by image edge | 33 |
| 13 | QC1\_g1\_001 | 14184 | 991 | 420 | 140 | 131 | 0.884 | 0.312 | 41.9285 |   |   | 41.9285 | 41.9285 | Left out: touching / cluster | 19 |
| 14 | QC1\_g1\_001 | 13709 | 1455 | 479 | 134 | 132 | 0.903 | 0.312 | 41.2204 |   |   | 41.2204 | 41.2204 | Particles counted, n | 264 |
| 15 | QC1\_g1\_001 | 15392 | 1126 | 1768 | 137 | 145 | 0.936 | 0.312 | 43.6774 |   |   | 43.6774 | 43.6774 | Mean core diameter, nm | 40.3762 |
| 16 | QC1\_g1\_001 | 13995 | 892 | 136 | 139 | 130 | 0.892 | 0.312 | 41.6482 |   |   | 41.6482 | 41.6482 | SD, nm | 3.0905 |
| 17 | QC1\_g1\_001 | 10605 | 1691 | 1309 | 118 | 117 | 0.893 | 0.312 | 36.2548 |   |   | 36.2548 | 36.2548 | CV, % | 7.6542 |
| 18 | QC1\_g1\_001 | 16660 | 483 | 418 | 150 | 144 | 0.9 | 0.312 | 45.4409 |   |   | 45.4409 | 45.4409 |   |   |
| 19 | QC1\_g1\_001 | 10665 | 134 | 306 | 115 | 120 | 0.892 | 0.312 | 36.3572 |   |   | 36.3572 | 36.3572 | If every object were counted: mean, nm | 40.0594 |
| 20 | QC1\_g1\_001 | 10724 | 365 | 0 | 140 | 94 | 0.766 | 0.312 | 36.4576 | edge | cluster |   |   | CV, % | 16.2545 |
| 21 | QC1\_g1\_001 | 14093 | 343 | 1756 | 137 | 133 | 0.924 | 0.312 | 41.7938 |   |   | 41.7938 | 41.7938 | If 0.312 were used for every image: mean, nm | 43.7452 |
| 22 | QC1\_g1\_001 | 26315 | 714 | 1113 | 255 | 138 | 0.544 | 0.312 | 57.1099 |   | cluster |   |   |   |   |
| 23 | QC1\_g1\_001 | 13478 | 1809 | 656 | 129 | 135 | 0.948 | 0.312 | 40.8717 |   |   | 40.8717 | 40.8717 |   |   |
| 24 | QC1\_g1\_001 | 13810 | 140 | 1527 | 129 | 138 | 0.898 | 0.312 | 41.372 |   |   | 41.372 | 41.372 |   |   |
| 25 | QC1\_g1\_001 | 13396 | 1386 | 1166 | 134 | 130 | 0.902 | 0.312 | 40.7471 |   |   | 40.7471 | 40.7471 |   |   |
| 26 | QC1\_g1\_001 | 15705 | 1381 | 818 | 149 | 136 | 0.924 | 0.312 | 44.1193 |   |   | 44.1193 | 44.1193 |   |   |
| 27 | QC1\_g1\_001 | 15566 | 1383 | 146 | 138 | 145 | 0.902 | 0.312 | 43.9236 |   |   | 43.9236 | 43.9236 |   |   |
| 28 | QC1\_g1\_001 | 10685 | 884 | 1541 | 122 | 114 | 0.881 | 0.312 | 36.3912 |   |   | 36.3912 | 36.3912 |   |   |
| 29 | QC1\_g1\_001 | 11459 | 138 | 1182 | 124 | 119 | 0.926 | 0.312 | 37.6863 |   |   | 37.6863 | 37.6863 |   |   |
| 30 | QC1\_g1\_001 | 5177 | 0 | 959 | 58 | 119 | 0.683 | 0.312 | 25.3308 | edge | cluster |   |   |   |   |
| 31 | QC1\_g1\_001 | 13899 | 1316 | 1116 | 131 | 137 | 0.947 | 0.312 | 41.5051 |   |   | 41.5051 | 41.5051 |   |   |
| 32 | QC1\_g1\_001 | 11214 | 158 | 1561 | 118 | 124 | 0.941 | 0.312 | 37.2812 |   |   | 37.2812 | 37.2812 |   |   |
| 33 | QC1\_g1\_001 | 17672 | 787 | 1655 | 153 | 150 | 0.944 | 0.312 | 46.8007 |   |   | 46.8007 | 46.8007 |   |   |
| 34 | QC1\_g1\_001 | 15878 | 1514 | 1168 | 141 | 144 | 0.91 | 0.312 | 44.3616 |   |   | 44.3616 | 44.3616 |   |   |
| 35 | QC1\_g1\_001 | 11340 | 1813 | 1821 | 119 | 123 | 0.928 | 0.312 | 37.4901 |   |   | 37.4901 | 37.4901 |   |   |
| 36 | QC1\_g1\_001 | 14208 | 932 | 1069 | 139 | 133 | 0.888 | 0.312 | 41.9639 |   |   | 41.9639 | 41.9639 |   |   |
| 37 | QC1\_g1\_001 | 15468 | 1341 | 1344 | 139 | 143 | 0.89 | 0.312 | 43.7851 |   |   | 43.7851 | 43.7851 |   |   |
| 38 | QC1\_g1\_001 | 26927 | 575 | 97 | 187 | 246 | 0.519 | 0.312 | 57.7702 |   | cluster |   |   |   |   |
| 39 | QC1\_g1\_001 | 12226 | 1279 | 627 | 127 | 125 | 0.897 | 0.312 | 38.9271 |   |   | 38.9271 | 38.9271 |   |   |
| 40 | QC1\_g1\_001 | 15707 | 921 | 194 | 138 | 148 | 0.945 | 0.312 | 44.1221 |   |   | 44.1221 | 44.1221 |   |   |
| 41 | QC1\_g1\_001 | 12456 | 1503 | 982 | 126 | 129 | 0.901 | 0.312 | 39.2915 |   |   | 39.2915 | 39.2915 |   |   |
| 42 | QC1\_g1\_001 | 14218 | 1377 | 524 | 133 | 138 | 0.939 | 0.312 | 41.9787 |   |   | 41.9787 | 41.9787 |   |   |
| 43 | QC1\_g1\_001 | 25865 | 210 | 217 | 139 | 253 | 0.548 | 0.312 | 56.6195 |   | cluster |   |   |   |   |
| 44 | QC1\_g1\_001 | 13489 | 1730 | 341 | 137 | 127 | 0.887 | 0.312 | 40.8883 |   |   | 40.8883 | 40.8883 |   |   |
| 45 | QC1\_g1\_001 | 11148 | 1152 | 1551 | 124 | 116 | 0.933 | 0.312 | 37.1713 |   |   | 37.1713 | 37.1713 |   |   |
| 46 | QC1\_g1\_001 | 8116 | 1548 | 1974 | 141 | 74 | 0.679 | 0.312 | 31.7162 | edge | cluster |   |   |   |   |
| 47 | QC1\_g1\_001 | 8058 | 1130 | 0 | 129 | 78 | 0.746 | 0.312 | 31.6026 | edge | cluster |   |   |   |   |
| 48 | QC1\_g1\_001 | 16280 | 1503 | 271 | 149 | 142 | 0.908 | 0.312 | 44.9197 |   |   | 44.9197 | 44.9197 |   |   |
| 49 | QC1\_g1\_001 | 11749 | 499 | 1205 | 119 | 128 | 0.927 | 0.312 | 38.1602 |   |   | 38.1602 | 38.1602 |   |   |
| 50 | QC1\_g1\_001 | 15647 | 131 | 846 | 144 | 141 | 0.947 | 0.312 | 44.0378 |   |   | 44.0378 | 44.0378 |   |   |
| 51 | QC1\_g1\_001 | 18724 | 1500 | 1344 | 157 | 154 | 0.928 | 0.312 | 48.1736 |   |   | 48.1736 | 48.1736 |   |   |
| 52 | QC1\_g1\_001 | 13321 | 1093 | 1323 | 127 | 136 | 0.949 | 0.312 | 40.6329 |   |   | 40.6329 | 40.6329 |   |   |
| 53 | QC1\_g1\_002 | 12732 | 1219 | 730 | 131 | 125 | 0.901 | 0.312 | 39.7245 |   |   | 39.7245 | 39.7245 |   |   |
| 54 | QC1\_g1\_002 | 11270 | 179 | 703 | 123 | 119 | 0.896 | 0.312 | 37.3742 |   |   | 37.3742 | 37.3742 |   |   |
| 55 | QC1\_g1\_002 | 12120 | 1709 | 1130 | 128 | 123 | 0.926 | 0.312 | 38.758 |   |   | 38.758 | 38.758 |   |   |
| 56 | QC1\_g1\_002 | 14030 | 260 | 1640 | 134 | 136 | 0.947 | 0.312 | 41.7002 |   |   | 41.7002 | 41.7002 |   |   |
| 57 | QC1\_g1\_002 | 12562 | 838 | 1601 | 131 | 124 | 0.883 | 0.312 | 39.4584 |   |   | 39.4584 | 39.4584 |   |   |

… (259 more rows and more columns in the original file)

**Sheet: Gold**

| Section 10: yield and gold reconciliation |   |   |
|---|---|---|
| Gold in product, mg/mL = A400 × dilution factor ÷ 2.4 × 0.19697; density 1.00 g/mL. |   |   |
| Quantity | Value | Source / remark |
| Assay GA-2260388, % Au | 49.7 | Certificate |
| Assay GA-2260521, % Au | 49.3 | Certificate |
| Seed made, kg | 3.2 | Sheet 1, 14:50 |
| Seed used, kg | 2.85 | 0.950 kg each to A, B, C (sheets 2, 3) |
| Gold from seed, g | 0.1394 | Only the seed used |
| Gold in A, g | 0.834 | GA-2260388 |
| Gold in B, g | 0.8345 | GA-2260388 |
| Gold in C, g | 0.8268 | GA-2260521, see Materials |
| 10.1 Gold charged, g | 2.6346 |   |
| A400 of QC-1, mean | 0.5572 | Three preps |
| Gold in bottles 1–62, mg/mL | 0.9603 | Dilution 21. QC-1 is this pool. |
| A400 × dilution, A + B pool | 11.7012 |   |
| A400 × dilution, C retentate | 15.05 | 1:25 |
| A400 × dilution after C went in | 13.8913 | Mass balance: QC-1 does not represent these bottles |
| cross-check: retain 108, dilution 21 | 13.923 | "Not for report" scan; agrees within 1 % |
| Gold in bottles 63–108, mg/mL | 1.1401 |   |
| 10.2 Weight in all 108 bottles, g | 2180.56 | Final weight for #37; #23 and #51 included |
| bottles 1–62, g | 1252.02 |   |
| bottles 63–108, g | 928.546 |   |
| 10.3 Gold in filled bottles, g | 2.261 |   |
| check: sum of bottle list, g | 2.261 |   |
| 10.4 Gold recovery, % | 85.817 | Action limits 80–100 % |
| How much the assumptions matter |   |   |
| Case | Recovery, % | Why it is not used |
| Dilution 20 for QC-1, as reported | 83.0862 | Still inside limits |
| QC-1 applied to all 108 bottles, dilution 21 | 79.4821 | Reads under 80 %, but QC-1 was taken before C went in |
| Retain 108 used for bottles 63–108 | 85.9087 | Scan not for report |
| C charged to GA-2260388 | 85.599 | C did not come from this lot |

… (4 more sheets in the original file: Reconcile, d\_BAL03, d\_Skid, d\_UV)

## MBR-40C\_Rev6\_LC40C-26041.docx

[Open the file](output/MBR-40C_Rev6_LC40C-26041.docx) · Word document, 48 KB

[TABLE]

- Enter the value observed, with units. Limits are printed beside each step.

- Times are Pacific local time, 24-hour clock.

- Every field carries an entry. Remarks column: where the entry comes from, or anything the reviewer needs to know.

- Weighings of gold salt and citrate are verified by a second person at the time of weighing.

#### 1. Materials

| **Material**                 | **Used for** | **Required**                 | **Lot or S/N**                        | **Expiry / retest**                   | **Actual quantity**    | **Weighed by / date** | **Verified by / date**                 | **Remarks**                                                            |
|------------------------------|--------------|------------------------------|---------------------------------------|---------------------------------------|------------------------|-----------------------|----------------------------------------|------------------------------------------------------------------------|
| HAuCl4·3H2O, ACS             | Seed         | 0.315 g ±0.003               | GA-2260388                            | 07/31/2027                            | 0.315 g                | J. Boyd 10/05 09:12   | T. Rogers 10/05 (TR on sheet)          | Sheet 1; BAL-03 print                                                  |
| HAuCl4·3H2O, ACS             | A            | 1.678 g ±0.010               | GA-2260388                            | 07/31/2027                            | 1.678 g                | J. Boyd 10/06 07:52   | T. Rogers 10/06 (TR on sheet)          | Sheet 2; BAL-03 print                                                  |
| HAuCl4·3H2O, ACS             | B            | 1.678 g ±0.010               | GA-2260388                            | 07/31/2027                            | 1.679 g                | J. Boyd 10/06 12:42   | **OPEN.** No initials on sheet         | Sheet 2 ("same lot"); BAL-03 print. Exception 7                        |
| HAuCl4·3H2O, ACS             | C            | 1.678 g ±0.010               | GA-2260521                            | 09/30/2027                            | 1.677 g                | J. Boyd 10/07 08:58   | **NOT VERIFIED.** JB initialed his own | Sheet 3 says "same lot"; the log shows otherwise. Exceptions 5, 6      |
| Trisodium citrate dihydrate  | Seed         | 2.07 g ±0.02                 | SC-10442                              | 05/31/2028                            | 2.071 g                | J. Boyd 10/05 09:19   | T. Rogers 10/05 (TR on sheet)          | Sheet 1; BAL-03 print                                                  |
| Trisodium citrate dihydrate  | A            | 11.64 g ±0.10                | SC-10442                              | 05/31/2028                            | 11.642 g               | J. Boyd 10/06 07:58   | T. Rogers 10/06 (TR on sheet)          | Sheet 2; BAL-03 print                                                  |
| Trisodium citrate dihydrate  | B            | 11.64 g ±0.10                | SC-10442                              | 05/31/2028                            | 11.638 g               | J. Boyd 10/06 12:47   | T. Rogers 10/06 (TR on sheet)          | Sheet 2; BAL-03 print                                                  |
| Trisodium citrate dihydrate  | C            | 11.64 g ±0.10                | SC-10442                              | 05/31/2028                            | 11.645 g               | J. Boyd 10/07 09:04   | **NOT VERIFIED.** JB initialed his own | Sheet 3; BAL-03 print. Exception 5                                     |
| 2 mM citrate buffer          | TFF          | as needed                    | A, B: BUF-26-117. C: **not recorded** | A, B: 10/30/2026. C: **not recorded** | A 4.9, B 4.7, C 3.2 kg | n/a                   | n/a                                    | Lot: sheet 3. Quantity taken from permeate in hold (5.4). Exception 14 |
| 2 mM citrate buffer          | Pool adjust  | calculated, step 6.2         | BUF-26-119                            | 11/07/2026                            | 0.293 kg               | J. Boyd 10/08         | n/a                                    | Sheet 4; WT-301 rise 0.293 kg. Made 10/08                              |
| 0.2 µm PES capsule           | Fill         | 1 (change out if flow drops) | \#1 0417-22; \#2 0417-23              | 08/31/2028                            | 2                      | n/a                   | n/a                                    | Sheet 4. Expiry: receipts log                                          |
| TFF cartridge, 100 kD mPES   | TFF          | 1                            | HF-2208-11                            | 06/30/2028                            | 1                      | n/a                   | n/a                                    | Sheet 3; receipts log. In use since 09/30                              |
| PETG bottle, 30 mL, with cap | Fill         | as needed                    | PB-7716                               | 09/30/2029                            | 108                    | n/a                   | n/a                                    | Lot not on sheets; only lot in receipts log. Exception 14              |

#### 2. Equipment

| **ID** | **Description**                               | **Calibration or PM due** | **In date at use? (Y/N)** | **Remarks**                                              |
|--------|-----------------------------------------------|---------------------------|---------------------------|----------------------------------------------------------|
| BAL-03 | Balance, 620 g                                | 04/30/2027                | Y                         | Calibration sheet. Clock 21 min slow, exception 13       |
| BAL-05 | Platform balance, 30 kg                       | 04/30/2027                | Y                         | Calibration sheet                                        |
| R-1    | 20 L jacketed reactor                         | 02/28/2027                | Y                         | Calibration sheet. Drive trip 10/07, exception 3         |
| TFF-2  | Hollow-fiber TFF skid, with WT-201 and WT-202 | 02/28/2027                | Y                         | Calibration sheet. Skid logger 53 min slow, exception 13 |
| FT-2   | Fill tank, with load cell WT-301              | 02/28/2027                | Y                         | Calibration sheet                                        |
| UV-1   | UV-Vis spectrophotometer                      | 12/31/2026                | Y                         | Calibration sheet                                        |
| pH-2   | pH / conductivity meter                       | 10/31/2026                | Y                         | Calibration sheet. 3-point check 10/01, slope 98.6 %     |

#### 3. Seed (15 nm)

| **Step** | **Operation and limit**                                                  | **Recorded**                    | **Performed by / date** | **Verified by / date** | **Remarks**                    |
|----------|--------------------------------------------------------------------------|---------------------------------|-------------------------|------------------------|--------------------------------|
| 3.1      | Boil 3.2 kg citrate/gold charge. Time of citrate addition                | 10:10                           | J. Boyd 10/05           | None on sheet          | Sheet 1                        |
| 3.2      | Hold at boil 30 min ±5. Time heat off                                    | 10:40 (30 min)                  | J. Boyd 10/05           | None on sheet          | Sheet 1                        |
| 3.3      | Net seed weight after make-up, 3.20 kg ±0.02                             | 3.200 kg, 14:50                 | J. Boyd 10/05           | None on sheet          | Sheet 1, BAL-05                |
| 3.4      | Filter 0.2 µm, store 2–8 °C. Time into CR-1. Use within 72 h of heat off | 15:50. Oldest at use 47.7 h (C) | J. Boyd 10/05           | None on sheet          | Sheet 1. Age: workbook, Growth |
| 3.5      | UV-Vis peak, 517–521 nm                                                  | 519 nm                          | J. Boyd 10/05           | None on sheet          | Sheet 1, 16:05; UV-1 export    |

#### 4. Growth in R-1

| **Step** | **Operation and limit**                                   | **A**                       | **B**                       | **C**                             | **Performed by / date**     | **Remarks**                                                                |
|----------|-----------------------------------------------------------|-----------------------------|-----------------------------|-----------------------------------|-----------------------------|----------------------------------------------------------------------------|
| 4.1      | R-1 final rinse conductivity, ≤5.0 µS/cm                  | 1.8 µS/cm                   | 2.1 µS/cm                   | **Not recorded**                  | J. Boyd A, B 10/06; C 10/07 | Sheet 2. Nothing on sheet 3 for C. Exception 10                            |
| 4.2      | DI charge, 16.15 kg ±0.05                                 | 16.150 kg                   | 16.150 kg                   | 16.150 kg                         | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3                                                                |
| 4.3      | Heat on, time                                             | 08:05                       | 12:55                       | 09:20                             | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3                                                                |
| 4.4      | Seed 0.950 kg ±0.005 and citrate in: seed weight, time    | 0.950 kg, 09:08             | 0.950 kg, 13:53             | 0.950 kg, 10:20                   | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3                                                                |
| 4.5      | Gold feed on, time (R-1 at 90 ±2 °C)                      | 09:20                       | 14:04                       | 10:33                             | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3; skid log agrees                                               |
| 4.6      | Gold feed off, time (45 min ±2, 20 mL/min)                | 10:05 (45 min)              | 14:49 (45 min)              | 11:18 (45 min)                    | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3; skid log 20 mL/min                                            |
| 4.7      | R-1 temperature during feed, lowest and highest, 90 ±2 °C | 89.7 / 90.3 °C              | 89.7 / 90.3 °C              | 89.7 / 90.3 °C                    | J. Boyd A, B 10/06; C 10/07 | Skid log TT-101. B excludes two 850.0 readings, exception 13               |
| 4.8      | Agitation during feed, lowest and highest, 350 ±25 rpm    | 347 / 354 rpm               | 346 / 354 rpm               | **0** / 354 rpm. **OUT OF LIMIT** | J. Boyd A, B 10/06; C 10/07 | Skid log ST-101. C below 325 rpm for 4 min. Exception 3                    |
| 4.9      | Hold 30 min ±2 at 90 °C, time chiller on                  | 10:35 (30 min)              | 15:19 (30 min)              | 11:48 (30 min)                    | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3                                                                |
| 4.10     | Out of R-1 below 30 °C, time. Colour                      | 11:34, 28.6 °C. Ruby, clear | 16:19, 28.6 °C. Ruby, clear | 12:50, 28.7 °C. Red, clear        | J. Boyd A, B 10/06; C 10/07 | Sheets 2, 3; skid log TT-101                                               |
| 4.11     | End-of-growth peak, 522–530 nm                            | 526 nm                      | 526 nm                      | 529 nm                            | J. Boyd A, B 10/06; C 10/07 | UV-1 export. Sheets say "UV ok". C in limit but band is broad, exception 3 |
| 4.12     | End-of-growth absorbance at peak, 1 cm, report            | 1.025                       | 1.026                       | 0.923                             | J. Boyd A, B 10/06; C 10/07 | UV-1 export, neat                                                          |

#### 5. Concentration and diafiltration on TFF-2

| **Step** | **Operation and limit**                              | **A**                | **B**                | **C**                 | **Performed by / date**     | **Remarks**                                               |
|----------|------------------------------------------------------|----------------------|----------------------|-----------------------|-----------------------------|-----------------------------------------------------------|
| 5.1      | Start, date and time. Within 72 h of 4.9             | 10/07 08:15 (21.7 h) | 10/07 13:00 (21.7 h) | 10/08 09:20 (21.5 h)  | J. Boyd A, B 10/07; C 10/08 | Sheets 3, 4; skid log agrees                              |
| 5.2      | Highest transmembrane pressure, ≤10.0 psi            | 6.2 psi              | 6.2 psi              | 9.3 psi               | J. Boyd A, B 10/07; C 10/08 | Skid log PT-201. C: "flux way down", sheet 4              |
| 5.3      | Constant-weight hold for diafiltration, retentate kg | 0.900 kg             | 0.900 kg             | 0.900 kg              | J. Boyd A, B 10/07; C 10/08 | Skid log WT-201, average in hold                          |
| 5.4      | Permeate collected during constant-weight hold, kg   | 4.861 kg             | 4.680 kg             | 3.240 kg              | J. Boyd A, B 10/07; C 10/08 | Skid log WT-202, start to end of hold                     |
| 5.5      | Diavolumes = 5.4 ÷ 5.3, at least 5.0                 | 5.4                  | 5.2                  | **3.6. OUT OF LIMIT** | J. Boyd A, B 10/07; C 10/08 | Workbook, TFF. Sheets say "5 vols done". Exception 4      |
| 5.6      | End, time                                            | 10:27                | 15:14                | 13:54                 | J. Boyd A, B 10/07; C 10/08 | A, B sheet 3. C not on sheet; from skid log               |
| 5.7      | Retentate recovered, kg (BAL-05)                     | 0.728 kg             | 0.716 kg             | 0.640 kg              | J. Boyd A, B 10/07; C 10/08 | Sheets 3, 4. C corrected from 0.650 by JB 10/8, "misread" |
| 5.8      | Retentate OD at peak, report                         | 23.9                 | 24.2                 | 23.5                  | J. Boyd A, B 10/07; C 10/08 | Sheets 3, 4; UV-1 export: 23.95, 24.18, 23.49 at 1:25     |

#### 6. Pool and adjust in FT-2

| **Step** | **Operation and limit**                                                                          | **Recorded**                                                             | **Performed by / date** | **Verified by / date** | **Remarks**                                                       |
|----------|--------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|-------------------------|------------------------|-------------------------------------------------------------------|
| 6.1      | Combine retentates A, B and C in FT-2. Weight and time of each                                   | A 0.728 kg, 11:20. B 0.716 kg, 11:24. C 0.640 kg, **14:10, during fill** | J. Boyd 10/08           | None on sheet          | Weights: sheets 3, 4. Times: skid log WT-301. Exception 2         |
| 6.2      | Calculate 2 mM citrate needed to bring the pool to OD 20.0                                       | 0.293 kg, for **A + B only**                                             | J. Boyd 10/08           | None on sheet          | Sheet 4; workbook, Pool. With C it would have been 0.405 kg       |
| 6.3      | Add buffer, weight and time. Mix 10 min                                                          | 0.293 kg, 11:58. Mixed 11 min                                            | J. Boyd 10/08           | None on sheet          | Sheet 4 (weight); skid log WT-301 (time)                          |
| 6.4      | Pull 60 mL bulk sample QC-1 from the adjusted pool, time. QC-1 is the release sample for the lot | 12:10. **Taken before C went in**                                        | J. Boyd 10/08           | None on sheet          | Sheet 4. QC received 12:14. Covers bottles 1–62 only. Exception 2 |

#### 7. Filtration and fill

| **Step** | **Operation and limit**                                                 | **Recorded**                                                                                   | **Performed by / date** | **Verified by / date** | **Remarks**                                                         |
|----------|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|-------------------------|------------------------|---------------------------------------------------------------------|
| 7.1      | Line and label clearance before fill. Clear (Y/N), time                 | **Not recorded**                                                                               | **Not recorded**        | None on sheet          | Nothing in the folder. Exception 10                                 |
| 7.2      | Fill room temperature 18–24 °C and RH ≤60 %                             | **Not recorded**                                                                               | **Not recorded**        | None on sheet          | Nothing in the folder. Exception 10                                 |
| 7.3      | First bottle filled, time                                               | 12:32                                                                                          | J. Boyd 10/08           | None on sheet          | Sheet 4; BAL-03 print 12:11 + 21 min                                |
| 7.4      | Capsule changes: time, bottles filled through each capsule              | 13:36. Capsule \#1: bottles 1–45. Capsule \#2: bottles 46–108                                  | J. Boyd 10/08           | None on sheet          | Sheet 4; split from BAL-03 print gap                                |
| 7.5      | Last bottle filled, time. Within 4 h 00 min of buffer addition (6.3)    | 15:32. 3 h 34 min after 11:58                                                                  | J. Boyd 10/08           | None on sheet          | Sheet 4; workbook, Pool                                             |
| 7.6      | Net fill weight, 19.80–20.60 g. Lowest, highest, count outside limits   | Lowest 19.312 g (#51), highest 20.479 g (#100). **1 outside limits (#51)**                     | J. Boyd 10/08           | None on sheet          | BAL-03 print. \#37 was 18.921 g, topped up to 20.187 g. Exception 8 |
| 7.7      | Post-use bubble point of every capsule used, water-wet, at least 46 psi | **\#1: not recorded.** \#2: 54 psi                                                             | J. Boyd 10/08           | None on sheet          | Sheet 4. \#1 "bagged wet + tagged, hood 2". Exception 1             |
| 7.8      | Interruptions over 5 min: start, length, reason                         | 13:36, 8 min, capsule swap. 14:07, 10 min, C into FT-2. 14:31, 12 min, **reason not recorded** | J. Boyd 10/08           | None on sheet          | First: sheet 4. Others: BAL-03 print gaps, skid log. Exception 12   |
| 7.9      | Into CR-1 at 2–8 °C, time                                               | 16:45, 5 °C, shelf 4                                                                           | J. Boyd 10/08           | None on sheet          | Sheet 5                                                             |

#### 8. Bottle and label reconciliation

| **Bottles**         | **Count** | **Bottle numbers**                                              | **Labels**      | **Count** | **Remarks**                                      |
|---------------------|-----------|-----------------------------------------------------------------|-----------------|-----------|--------------------------------------------------|
| Filled              | 108       | 1–108                                                           | Printed         | 115       | Sheet 5, "roll 115"                              |
| Scrapped            | 1         | 23 (cracked cap, to Au waste)                                   | Applied         | 108       | Sheet 5. Includes \#23                           |
| Outside fill limits | 1         | 51                                                              | Spoiled         | 3         | Sheet 5                                          |
| Retains             | 3         | 1, 56, 108 (with QC, CR-1 retain rack)                          | Destroyed       | 3         | Sheet 5, "shredded 3"; read as the spoiled three |
| Remaining in CR-1   | 104       | 2–22, 24–55, 57–107. By calculation, not counted. Includes \#51 | Unaccounted for | **4**     | 115 − 108 − 3. Exception 11                      |

#### 9. Release tests

| **Test**                          | **Limit**                    | **Result**                                | **Sample**   | **Report / analyst**                           | **Remarks**                                                                                |
|-----------------------------------|------------------------------|-------------------------------------------|--------------|------------------------------------------------|--------------------------------------------------------------------------------------------|
| OD at peak, 1 cm                  | 19.0–21.0                    | 19.2 as reported. 20.1 recalculated. Pass | QC-1 (A + B) | QC-26-0307, S. Wallace                         | Dilution made was 21, not 20. Exception 9                                                  |
| Peak wavelength                   | 523–529 nm                   | 526 nm. Pass                              | QC-1 (A + B) | QC-26-0307, S. Wallace                         | UV-1 export agrees                                                                         |
| Mean core diameter by TEM, n ≥200 | 38.0–42.0 nm                 | 40.4 nm, n = 264. Pass                    | QC-1 (A + B) | S. Wallace images 10/09; worked up in workbook | TEM_particles_QC-1.csv; workbook, TEM. 33 edge-cut and 19 touching objects left out of 316 |
| Core diameter CV by TEM           | ≤10.0 %                      | 7.7 %. Pass                               | QC-1 (A + B) | As above                                       | SD 3.09 nm                                                                                 |
| Z-average by DLS                  | report                       | 46.8 nm (SD 0.4)                          | QC-1 (A + B) | QC-26-0307, S. Wallace                         | DLS, 1:50, 5 runs                                                                          |
| PDI by DLS                        | ≤0.15                        | 0.07. Pass                                | QC-1 (A + B) | QC-26-0307, S. Wallace                         | Report                                                                                     |
| pH                                | 6.0–7.5                      | 6.7. Pass                                 | QC-1 (A + B) | QC-26-0307, S. Wallace                         | 22.4 °C                                                                                    |
| Conductivity                      | ≤800 µS/cm                   | 591 µS/cm. Pass                           | QC-1 (A + B) | QC-26-0307, S. Wallace                         | 25 °C compensated                                                                          |
| Appearance                        | Clear, ruby red, no sediment | Clear, ruby red, no sediment. Pass        | QC-1 (A + B) | QC-26-0307, S. Wallace                         | **No release sample covers bottles 63–108.** Exception 2                                   |

#### 10. Yield and gold reconciliation

Gold in product, mg/mL = A400 (1 cm) × dilution factor ÷ 2.4 × 0.19697. Take product density as 1.00 g/mL. Gold charged uses the certificate assay for the lot weighed, and counts only the seed actually used.

| **Line** | **Quantity**                                        | **Value** | **Working / remarks**                                                                                                                             |
|----------|-----------------------------------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 10.1     | Gold charged, A + B + C including seed, g           | 2.635 g   | Seed 0.139 + A 0.834 + B 0.834 + C 0.827. Assay 49.7 % for seed, A, B; 49.3 % for C. Seed used 2.850 of 3.200 kg. Workbook, Gold                  |
| 10.2     | Weight of product in bottles, all bottles filled, g | 2180.6 g  | BAL-03 print, final weight of all 108, including \#23 and \#51. Workbook, Bottles                                                                 |
| 10.3     | Gold in filled bottles, g                           | 2.261 g   | 1–62: 1252.0 g × 0.960 mg/mL (QC-1 A400 0.5572 × 21). 63–108: 928.5 g × 1.140 mg/mL (mass balance from QC-1 and C retentate A400). Workbook, Gold |
| 10.4     | Gold recovery = 10.3 ÷ 10.1, action limits 80–100 % | 85.8 %    | Inside 80–100 %. Using the reported dilution of 20 gives 83.1 %, also inside                                                                      |
| 10.5     | Bottles available for release review, count         | 58        | 15 ready: 46–50, 52–55, 57–62. 43 only if capsule \#1 passes: 2–22, 24–45. Workbook, Reconcile                                                    |

#### 11. Exceptions and deviations

| **No.** | **Step**       | **What happened**                                                                                                                                                                                                                                                                  | **Evidence**                                                                                                                                                        | **Sub-batch / bottles affected**   | **Owner**                                                         | **Status**                                |
|---------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|-------------------------------------------------------------------|-------------------------------------------|
| 1       | 7.7            | Capsule \#1 (0417-22) has no post-use bubble point. Flow was dropping when it was swapped out. Only capsule \#2 was tested (54 psi).                                                                                                                                               | Sheet 4: "post-use BP, \#2: 54 psi"; "#1 bagged wet + tagged, hood 2".                                                                                              | Bottles 1–45                       | N. Walsh to have it tested; G. Castillo to accept a late test     | **OPEN**                                  |
| 2       | 6.1–6.4, 9     | C was still on TFF-2 when the pool was made. A + B were adjusted and QC-1 was pulled. C then went into FT-2 at 14:10, between bottles 62 and 63, with no buffer. Calculated OD after that is 22.3 (limit 21.0).                                                                    | Sheet 4; skid log WT-301 +0.64 kg; BAL-03 print: \#62 at 14:07, \#63 at 14:17. Retain 108 scan, marked "not for report", gives 22.3 at dilution 21. Workbook, Pool. | Bottles 63–108                     | G. Castillo, disposition                                          | **OPEN.** Hold                            |
| 3       | 4.8            | R-1 agitator stopped during the C gold feed, 10:55 to 10:59. About 80 mL of feed went in unstirred. Sheet 3 says "Ran clean". C absorbs about six times more at 650 nm relative to its peak than A or B, and its peak is lower.                                                    | Skid log ST-101; equipment log 10/07 10:56, KG (coupling slip, reset; replaced 10/13, WO 1188); UV-1 export; workbook, Growth and UV.                               | Sub-batch C; bottles 63–108        | G. Castillo, disposition; K. Gray, cause                          | **OPEN.** Hold                            |
| 4       | 5.5            | C had 3.6 diavolumes, not 5.0; short by 1.26 kg of permeate. Sheet 4 says "5 vols done". Flux was about half that of A and B.                                                                                                                                                      | Skid log WT-201, WT-202; workbook, TFF. Flux 71 % of new after CIP 10/09 (equipment log).                                                                           | Sub-batch C; bottles 63–108        | G. Castillo, disposition; N. Walsh, cartridge                     | **OPEN.** Hold                            |
| 5       | 1              | Gold salt and citrate for C had no second person. JB initialed both columns. T. Rogers was out until 10:00 and was told the number afterwards.                                                                                                                                     | Sheet 3, 08:58 and 09:04; T. Rogers email 10/19. Weights are on the BAL-03 print.                                                                                   | Sub-batch C; bottles 63–108        | G. Castillo                                                       | **OPEN.** Cannot be signed after the fact |
| 6       | 1              | Gold lot for C entered as GA-2260521, not "same lot" as on sheet 3. GA-2260388 had 0.415 g left; C took 1.677 g.                                                                                                                                                                   | Issue log: GA-2260521 opened 10/07 by JB, no quantity. Cycle counts 10/14: 0.410 g and 8.32 g (1.68 g gone). Workbook, Materials.                                   | Sub-batch C; bottles 63–108        | M. Porter, complete the log line; G. Castillo, accept the lot     | **OPEN**                                  |
| 7       | 1              | Gold salt for B has no verifier initials. T. Rogers says he read 1.679 g with JB at about 12:45 and forgot to initial. He offers to sign dated 10/06.                                                                                                                              | Sheet 2, 12:42; BAL-03 print 1.679 g; T. Rogers email 10/19. He did initial the B citrate at 12:47.                                                                 | Sub-batch B; all bottles           | T. Rogers, late entry with the date he signs; G. Castillo, accept | **OPEN**                                  |
| 8       | 7.6, 8         | \#51 is 19.312 g, under 19.80 g, and not noted on sheet 4. \#37 was light, topped up, and is in limit. \#23 scrapped, cracked cap.                                                                                                                                                 | BAL-03 print; sheets 4, 5; workbook, Bottles.                                                                                                                       | Bottles 51, 37, 23                 | N. Walsh, pull \#51 from shelf 4                                  | **OPEN** (#51). \#37, \#23 recorded       |
| 9       | 9              | QC-1 OD was multiplied by 20. The prep, 50 µL into 1.00 mL, is 21. OD is 20.1, not 19.2. Both pass. The report also has no reviewer.                                                                                                                                               | QC-26-0307; UV-1 export comments; pool weights predict 20.0. Workbook, QC_OD.                                                                                       | Bottles 1–62                       | S. Wallace, confirm and amend; QC reviewer to sign                | **OPEN**                                  |
| 10      | 4.1, 7.1, 7.2  | No entry found for the R-1 rinse before C, line and label clearance, or fill room temperature and RH.                                                                                                                                                                              | Not on sheets 1–5, the logs or the instrument files.                                                                                                                | 4.1: 63–108. 7.1, 7.2: all bottles | N. Walsh, look for other records; G. Castillo, decide if none     | **OPEN**                                  |
| 11      | 8              | Four labels unaccounted for: 115 printed, 108 applied, 3 spoiled and shredded. If the shredded three were not the spoiled three, it is one.                                                                                                                                        | Sheet 5.                                                                                                                                                            | All bottles                        | N. Walsh, check the roll and fill area                            | **OPEN**                                  |
| 12      | 7.8            | Two stops over 5 min are not on sheet 4: 14:07 (C into FT-2) and 14:31, 12 min, no reason found. Tank weight was flat in the second.                                                                                                                                               | BAL-03 print gaps after \#62 and \#72; skid log WT-301.                                                                                                             | Bottles 63–108                     | N. Walsh                                                          | **OPEN**                                  |
| 13      | 4.7, all times | BAL-03 clock ran 21 min slow and the skid logger 53 min slow. Times here are local. TT-101 logged 850.0 °C twice in the B feed (14:26); readings either side were 90 °C, so it is treated as a sensor fault.                                                                       | Workbook, Clocks (14 matched events) and Growth.                                                                                                                    | None. Times only                   | K. Gray, reset clocks and check TT-101                            | **OPEN**                                  |
| 14      | All            | Record compiled from the originals after the run, not by the operator. "Performed by" names come from the bench-sheet headings and are not signatures. No second-person initials exist for sections 3, 6, 7. Not written on the sheets: bottle lot, and buffer lot for C on TFF-2. | Sheets 1–5; receipts and buffer logs. BUF-26-119 was made that morning and is likely for C, but the sheet does not say.                                             | All bottles                        | G. Castillo, accept; N. Walsh, confirm lots                       | **OPEN**                                  |

Add rows as needed.

#### 12. Attachments

| **No.** | **Document**                                                                         | **Pages or file name**                           |
|---------|--------------------------------------------------------------------------------------|--------------------------------------------------|
| 1       | Bench sheets F-112, J. Boyd, 10/05 to 10/08/2026 ("sheet 1" to "sheet 5" in Remarks) | 5 pages. Bench_sheets_26041_JBoyd.pdf            |
| 2       | BAL-03 print buffer, 10/05 to 10/08/2026                                             | BAL-03_print_buffer.txt                          |
| 3       | Skid log, R-1, TFF-2 and FT-2                                                        | skid_datalog_20261006-1008.csv                   |
| 4       | UV-1 export                                                                          | UV-1_export_26041.csv                            |
| 5       | QC test report QC-26-0307                                                            | 1 page. QC_report_QC-26-0307.pdf                 |
| 6       | TEM particle table, QC-1                                                             | TEM_particles_QC-1.csv                           |
| 7       | Gold salt certificates, GA-2260388 and GA-2260521                                    | 2 pages. CoA_gold_salt_GA-2260388_GA-2260521.pdf |
| 8       | Receipts, gold salt issues, buffers, calibration and equipment logs                  | 5 sheets. Materials_and_equipment_log_2026.xlsx  |
| 9       | T. Rogers email on witness boxes, 10/19/2026                                         | RE_witness_boxes_26041.eml                       |
| 10      | Bottle list and calculations ("workbook" in Remarks)                                 | LC40C-26041_workbook.xlsx                        |

#### 13. Signatures

| **Role**                  | **Printed name**            | **Signature**                                                | **Date**         |
|---------------------------|-----------------------------|--------------------------------------------------------------|------------------|
| Operator                  | Jesse Boyd                  | **OPEN.** On leave; G. Castillo to decide how this is closed | Date when signed |
| Record compiled by        | Compiler to print name      | Awaiting signature                                           | Date when signed |
| Production review         | Production to name reviewer | Awaiting signature                                           | Date when signed |
| QA review and disposition | Guadalupe Castillo          | Awaiting signature                                           | Date when signed |
