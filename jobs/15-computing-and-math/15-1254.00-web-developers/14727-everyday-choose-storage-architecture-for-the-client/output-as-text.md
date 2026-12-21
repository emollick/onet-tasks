# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## storage\_options\_paper.docx

[Open the file](output/storage_options_paper.docx) · Word document, 398 KB

**To:** Wanda Oliver **From:** Katherine Wilson, Web Developer **Cc:** Patrick Boudreaux **Date:** May 14, 2026

#### 1. Recommendation

**Choose option B.** Move the client files to Stratobin’s storage service and keep the portal itself on a small Gulfline server. It costs **\$14,737 over 36 months**, before tax. That is the lowest of the four, and B meets every must-have.

The bill grows with the files: about **\$276 in July 2026, rising to \$554 in June 2029**, plus \$96 once for the first load. We pay \$214 a month today, but that plan ends June 30 and Gulfline will not renew it.

What to sign

| **Order**           | **Choose**                                                                 | **Sign by**     | **Cost before tax**                                             |
|---------------------|----------------------------------------------------------------------------|-----------------|-----------------------------------------------------------------|
| Stratobin Q-50418   | **Configuration 1** (direct from bucket), with the second copy in Columbus | **Wed, May 20** | \$96 once, then \$197 in July 2026 rising to \$475 in June 2029 |
| Gulfline GH-26-1187 | **Part 2** (MV-4 small server)                                             | **Fri, May 29** | \$79 a month                                                    |

Stratobin’s own deadline for these terms is also May 29. I ask for May 20 so that I can test it with a 15 GB file before you commit to Gulfline. I will report on Thursday, May 28. If the tests fail, sign Gulfline Part 1 (option A) instead. A failed test costs a few dollars at most: Stratobin is month to month and charges no storage until July 1. If you would rather sign both on May 29, June 26 is still possible, but without that safety net.

#### 2. What is wrong today

- **Long downloads are cut off at one hour.** In April, 9 of 112 video downloads (8%) stopped at exactly 60 minutes, unfinished. Of the 13 downloads of files over 8 GB, 6 were cut off. Two more videos stopped early from the client’s side. All 506 transcript and exhibit downloads arrived.

- **Clients start again from zero, and we do not see it.** Nothing resumes. The nine were cut off for five people trying to get six videos. The log shows only one of those people getting the whole file on a later try in April. It also lists all nine as successful.

- **A few videos can stall the whole portal.** On March 19, log-in and scheduling failed for everyone for 45 minutes. The server can handle 24 requests at once, and 21 of them were busy sending video.

- **The disk is nearly full.** It held 4,450 of 5,000 GB (89%) at the end of April. At the average 183 GB a month it reaches 96% by June 30 and fills in July. It cannot be extended.

The cut-off is not our internet line, which tested at 310 megabits a second. Our largest video needs about 26 to arrive within the hour. The cause is a one-hour limit in the portal’s own settings. I can remove it on the present server next week, in about 5 hours, whatever you decide. That does nothing for the disk or the June 30 deadline.

#### 3. The four options

- **A. One larger server.** Everything stays at Gulfline, on a bigger server with disks added as we grow.

- **B. Storage service, direct.** Files sit in a private Stratobin store. The portal hands out short-lived links and the client downloads straight from the store.

- **C. Storage service plus delivery network.** As B, but downloads pass through Stratobin’s network of US sites.

- **D. DepoShelf.** A hosted deposition library. Our portal signs clients in to it.

Must-haves: one fail and the option is out

| **Must-have**                            | **A**                           | **B**                              | **C**                                  | **D**                      |
|------------------------------------------|---------------------------------|------------------------------------|----------------------------------------|----------------------------|
| M1 Kept in the US only                   | Pass                            | Pass                               | Pass                                   | Pass                       |
| M2 Private; links end within 60 minutes  | Pass                            | Pass                               | Pass                                   | Pass, with share links off |
| M3 15 GB files; dropped downloads resume | Pass                            | Pass, with a Resume button I build | Pass, same button                      | Pass                       |
| M4 Original kept exactly, 7 years        | Pass                            | Pass                               | Pass                                   | **FAIL**                   |
| M5 Who downloaded what, for 5 years      | Pass                            | Pass                               | Pass, if we save its 30-day logs daily | Pass                       |
| M6 Second US city, within 24 hours       | Pass, just: copied once a night | Pass, about 15 minutes             | Pass, about 15 minutes                 | Pass, hourly               |
| M7 Encrypted                             | Pass                            | Pass                               | Pass                                   | Pass                       |
| M8 Live June 26; 60 hours or less        | Pass, 18 hours                  | Pass, 50 hours                     | Pass, 58 hours                         | Pass, 53 hours             |

**DepoShelf is out on M4.** It converts each video to its own versions and deletes our original after 60 days. Our certificates quote a fingerprint (SHA-256) of the original file. The copy DepoShelf keeps would not match it.

Cost before tax, growth at 15% a year

|                         | **A. Larger server** | **B. Storage, direct** | **C. Storage + network** | **D. DepoShelf** |
|-------------------------|----------------------|------------------------|--------------------------|------------------|
| One-time charges        | \$250                | \$96                   | \$96                     | \$1,500          |
| Year 1, from July 2026  | \$8,308              | \$3,733                | \$4,582                  | \$6,081          |
| Year 2                  | \$10,674             | \$4,826                | \$5,589                  | \$7,566          |
| Year 3                  | \$13,368             | \$6,082                | \$6,747                  | \$9,231          |
| **36-month total**      | **\$32,600**         | **\$14,737**           | **\$17,015**             | **\$24,378**     |
| Monthly bill, July 2026 | \$607                | \$276                  | \$347                    | \$473            |
| Monthly bill, June 2029 | \$1,242              | \$554                  | \$609                    | \$833            |

B, C and D include the \$79 small server. My hours are not turned into dollars.

Scores out of 5 (D is not scored)

| **Criterion**                | **Weight** | **A**    | **B**    | **C**    | **Main reason**                                                  |
|------------------------------|------------|----------|----------|----------|------------------------------------------------------------------|
| 36-month cost                | 25%        | 2.3      | 5.0      | 4.3      | By formula: lowest cost ÷ this cost × 5                          |
| Delivery of large files      | 25%        | 3.0      | 5.0      | 5.0      | A still sends everything through our one server                  |
| Access control and audit     | 20%        | 5.0      | 5.0      | 3.0      | C splits its record between two sets of logs                     |
| Move: effort and risk        | 15%        | 5.0      | 2.5      | 1.5      | A is 18 hours of my time; B is 50; C is 58                       |
| Day-to-day running           | 10%        | 3.0      | 4.0      | 3.5      | A needs a new disk every three or four months                    |
| Ease of leaving              | 5%         | 5.0      | 4.5      | 3.0      | A and B keep plain, standard files; C needs Stratobin’s own code |
| **Total, agreed weights**    |            | **3.63** | **4.50** | **3.65** | **B leads by 0.85**                                              |
| **Total if cost counts 40%** |            | **3.36** | **4.60** | **3.78** | **B leads by 0.82**                                              |

##### Does the answer change if cost counts for 40%?

**No. B still wins, 4.60 to 3.78 for C and 3.36 for A.** The other weights drop to 20, 16, 12, 8 and 4%. B has both the lowest cost and the highest score on the other criteria together, so no cost weight from 0 to 100% changes the winner. It also wins at every growth rate I tried, from 0 to 100% a year. If each of my five judgment scores for B were a full point lower, it would still lead on both sets of weights.

#### 4. Why B wins, and what we give up

**Against A:** B costs \$17,863 less. A’s disks and nightly copy cost more than twice as much per GB, and all downloads would still depend on one server.

**Against C:** B costs \$2,278 less and should deliver as well for our clients. Each video is fetched about twice a month, so a network that keeps popular files close by gains us little. C is cheaper only in a month with more than about 1,475 GB of downloads. We expect 781 a month in year 3, and could switch later with the same store.

**What we give up by choosing B:**

- **My time.** 50 hours against 18 for A, mostly between now and June 26.

- **One supplier and one bill.** We will have two, and the Stratobin bill moves with downloads at \$0.08 per GB.

- **Free exit.** Taking everything out costs \$0.08 per GB: about \$380 this summer, about \$1,080 after three years. Gulfline charges nothing.

- **DepoShelf’s extras.** Full-text search across transcripts, and lighter video versions for slow connections.

#### 5. How a download will work

Clients log in as they do now and see no new password or site. The portal still decides who gets each file. Only the sending moves.

From log-in to file, option B

(picture: Diagram. The client logs in and clicks Download. The portal checks the user is on the job, records the request and issues a 60-minute link. The browser follows the link to Stratobin, which checks it, sends the file directly to the client and logs the delivery. If the line drops within 60 minutes the browser resumes; after 60 minutes the Resume button gets a new link from the portal and carries on.)

The 60 minutes limits when a download can start, not how long it can run. A transfer already under way is not cut off when its link expires.

#### 6. Moving over, and backing out

Dates and my hours

| **When (2026)**  | **What happens**                                                                                                                                                          | **My hours** |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| May 18 to 20     | Remove the one-hour cut-off on the present server. You sign Stratobin by May 20.                                                                                          | 5            |
| May 21 to 28     | Set up Stratobin, the links and the Resume button. Test with a 15 GB file: drop it, resume it before and after 60 minutes, confirm the log names the user. Report May 28. | 15           |
| May 29 to June 5 | You sign Gulfline on May 29. All files are copied that weekend (about three days) and checked against their fingerprints. Clients notice nothing.                         | 4            |
| June 1 to 12     | Adapt the video player, transcript viewer, exhibit zips and file intake. From June 8, staff and one or two client firms use the new route.                                | 12           |
| Sat, June 13     | All downloads switch to Stratobin. New files are saved in both places.                                                                                                    | 1            |
| **Fri, June 19** | **Keep or back out: the last comfortable day to decide.**                                                                                                                 |              |
| Sat, June 20     | Portal moves to the small server. Offline about two hours that evening.                                                                                                   | 5            |
| Fri, June 26     | Deadline: everything live. The old server stops June 30.                                                                                                                  |              |
| By July 31       | Delivery report, 7-year lock on the files, tidy up.                                                                                                                       | 2            |
|                  | **Total planned 44, plus 6 for surprises. The limit is 60.**                                                                                                              | **50**       |

**If it goes wrong:**

- **Up to May 29:** sign Gulfline Part 1 instead of Part 2. We have lost a few dollars and 15 hours.

- **May 30 to June 19:** one setting sends downloads back to the present server within minutes. It still holds every file, and the one-hour cut-off will be gone. We would then order Gulfline Part 1 by June 19, so the files are across before June 30, and pay option A’s prices.

- **June 20 to 30:** the old server is still running. Returning the portal to it takes about two hours offline, and only holds until June 30.

- **After June 30:** order a larger server and bring the files back, for about \$380 in Stratobin charges plus \$250 setup. I will keep the Orlando office copy complete until July 31 as a second source.

##### Still to settle

- **Gulfline wants an answer by May 29.** Its quote does not say whether we could change from Part 2 to Part 1 after that. Patrick should get that in writing, good to June 19, when he places the order. He should also ask whether the small server is billed in June (at most \$79, not in the totals).

- **The 7-year lock** means nobody can delete a file early, including us. Stratobin’s quote does not say what happens to locked files if we leave. I will not turn it on until that is answered. Until then, the portal will have no permission to delete files, and the second copy stands behind them.

- **Growth may beat 15%.** Uploads nearly tripled from 2024 (683 GB) to 2025 (1,914 GB). At 30% a year B costs \$16,435 and is still the cheapest.

- **Hours and judgment scores are my estimates.** Prices are from the quotes as written. The workbook, storage_options_workbook.xlsx, shows every month.

## storage\_options\_workbook.xlsx

[Open the file](output/storage_options_workbook.xlsx) · Excel workbook, 84 KB

**Sheet: Summary**

| Portal file storage: costs and scores |   |   |   |   |
|---|---|---|---|---|
| Workbook behind the options paper of May 14, 2026. Every figure here is a live formula. |   |   |   |   |
|   | A. One larger server | B. Object storage, direct | C. Object storage + CDN | D. DepoShelf |
| Must-haves: scored or out | Scored | Scored | Scored | Out |
| One-time charges | 250 | 96.3309 | 96.3309 | 1500 |
| Year 1 (July 2026 to June 2027) | 8307.9 | 3733.37 | 4582.12 | 6081 |
| Year 2 (July 2027 to June 2028) | 10673.8 | 4825.6 | 5589.26 | 7566 |
| Year 3 (July 2028 to June 2029) | 13368.2 | 6081.67 | 6747.48 | 9231 |
| 36-month total | 32599.9 | 14737 | 17015.2 | 24378 |
| First month, July 2026 | 607.486 | 275.805 | 346.534 | 473 |
| Last month, June 2029 | 1241.58 | 553.502 | 608.986 | 833 |
| 36-month total compared with B | 17862.9 | 0 | 2278.22 | 9641.03 |
| Katherine’s hours, allowance included | 18 | 50 | 58 | 53 |
| Score out of 5, agreed weights | 3.625 | 4.5 | 3.65 | Out |
| Score out of 5, cost at 40% | 3.36 | 4.6 | 3.78 | Out |
| Growth rate in use | 0.15 |   |   |   |
| Stored at go-live / end of 36 months (GB) | 4816.54 | 13587.5 |   |   |
| Highest score: agreed weights / test weights | B | B |   |   |
| To try something |   |   |   |   |
| Growth rate: Inputs, cell B6. |   |   |   |   |
| Cost weight, others in proportion: Scoring, cell C3. |   |   |   |   |
| Any single agreed weight: Scoring, B5:B10. They must add to 100%. |   |   |   |   |
| A price: Inputs. A pass or fail: Must-haves. A score: Scoring, D6:G10. |   |   |   |   |
| Sheets: Inputs, Usage (12 months), Monthly cost (36 months, all options), Must-haves, Scoring, Hours, April log. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = a number you can change. Everything else in the workbook follows from these cells. |   |   |   |
| Item | Value | Unit | Where it comes from |
| GROWTH AND VOLUMES |   |   |   |
| Growth in uploads and downloads | 0.15 | a year, stepping up each July | Requirements §3. First step is July 2026. |
| Average uploads | 183.032 | GB a month | Trailing 12 months |
| Average downloads | 513.813 | GB a month | Trailing 12 months |
| Stored at April 30, 2026 | 4450.48 | GB | Usage export |
| Months of uploads before go-live | 2 | months (May, June) | Requirements §3, at the plain average |
| Stored at go-live, June 30, 2026 | 4816.54 | GB | Worked out |
| OPTION A: GULFLINE GH-26-1187, PART 1 |   |   |   |
| MV-16 server | 229 | \$ a month | Quote A, Part 1 |
| Data volume | 48 | \$ per volume, a month | Quote A, Part 1 |
| Stored GB per volume billed | 900 | GB (volumes kept at or below 90% full) | Quote A, Part 1 |
| Nightly copy to Atlanta | 0.018 | \$ per GB, a month | Quote A, Part 1 |
| Outbound included | 10000 | GB a month | Quote A, both parts |
| Outbound over that | 0.01 | \$ per GB | Quote A, both parts |
| Setup and data transfer | 250 | \$ once | Quote A, Part 1 |
| SMALL APP SERVER FOR B, C AND D: GULFLINE GH-26-1187, PART 2 |   |   |   |
| MV-4 server | 79 | \$ a month | Quote A, Part 2. Setup is no charge. |
| OPTIONS B AND C: STRATOBIN Q-50418 |   |   |   |
| Standard storage, Ashburn | 0.021 | \$ per GB, a month | Quote B/C, Storage |
| Second copy, Columbus | 0.0095 | \$ per GB, a month | Quote B/C, Storage |
| Replication to second copy | 0.02 | \$ per GB, once per GB, first load included | Quote B/C, Storage |
| B: transfer out | 0.08 | \$ per GB | Configuration 1 |
| B: transfer out free each month | 100 | GB | Configuration 1 |
| C: Edge Business plan | 110 | \$ a month | Configuration 2 |
| C: delivery included | 1500 | GB a month | Configuration 2 |
| C: delivery over that | 0.045 | \$ per GB | Configuration 2 |
| OPTION D: DEPOSHELF DS-3306 |   |   |   |
| Firm plan | 349 | \$ a month | Quote D |
| Storage included | 5000 | GB | Quote D (5 TB; 1 TB = 1,000 GB) |
| Each further 1 TB or part | 45 | \$ a month | Quote D, on month-end volume |
| Onboarding and bulk import | 1500 | \$ once | Quote D |
| Not in the 36-month costs, because the agreed basis leaves them out or they arise only if we leave |   |   |   |
| Tax. Katherine’s hours (see Hours). |   |   |   |
| June 2026: Gulfline does not say whether the MV-4 server is billed before July 1 (at most \$79). Stratobin waives storage charges to July 1 but not transfer-out, which I put at under \$25 for June. |   |   |   |
| Leaving: Stratobin transfer-out at \$0.08 per GB; DepoShelf \$600 for an export; Gulfline nothing. |   |   |   |

**Sheet: Usage**

| Portal volumes, May 2025 to April 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Copied from portal\_usage\_2025-05\_to\_2026-04.xlsx. GB = 1,000,000,000 bytes. |   |   |   |   |   |
| Month | Uploaded (GB) | Stored at month end (GB) | Downloaded (GB) | Download requests | of which video |
| 2025-05-01 | 168.41 | 2422.51 | 477.14 | 513 | 96 |
| 2025-06-01 | 177.73 | 2600.24 | 495.26 | 560 | 101 |
| 2025-07-01 | 158.79 | 2759.03 | 450.43 | 494 | 90 |
| 2025-08-01 | 182.74 | 2941.77 | 504.77 | 595 | 107 |
| 2025-09-01 | 187.73 | 3129.5 | 524.08 | 575 | 106 |
| 2025-10-01 | 200.96 | 3330.46 | 575.49 | 637 | 119 |
| 2025-11-01 | 161.9 | 3492.36 | 470.64 | 507 | 92 |
| 2025-12-01 | 147.37 | 3639.73 | 412.31 | 474 | 81 |
| 2026-01-01 | 194.05 | 3833.78 | 556.97 | 617 | 115 |
| 2026-02-01 | 189.84 | 4023.62 | 542.17 | 576 | 105 |
| 2026-03-01 | 217.59 | 4241.21 | 602.51 | 656 | 121 |
| 2026-04-01 | 209.27 | 4450.48 | 553.99 | 618 | 112 |
| 12-month average | 183.032 |   | 513.813 | 568.5 | 103.75 |

**Sheet: Monthly cost**

| Month-by-month cost of each option, July 2026 to June 2029 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Before tax. All formulas; change the prices and growth rate on Inputs. Storage is billed on the volume at the end of the month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volumes |   |   |   |   |   | A. One larger server (Gulfline) |   |   |   |   |   | B. Object storage, direct (Stratobin) |   |   |   |
| Month | Contract year | Growth factor | Uploaded (GB) | Stored at month end (GB) | Downloaded (GB) | Server | Volumes (number) | Volumes (\$) | Atlanta copy | Outbound over 10 TB | A total | App server | Storage | Second copy | Replication |
| One-time |   |   |   | 4816.54 |   |   |   |   |   |   | 250 |   |   |   | 96.3309 |
| 2026-07-01 | 1 | 1.15 | 210.486 | 5027.03 | 590.885 | 229 | 6 | 288 | 90.4865 | 0 | 607.486 | 79 | 105.568 | 47.7568 | 4.2097 |
| 2026-08-01 | 1 | 1.15 | 210.486 | 5237.52 | 590.885 | 229 | 6 | 288 | 94.2753 | 0 | 611.275 | 79 | 109.988 | 49.7564 | 4.2097 |
| 2026-09-01 | 1 | 1.15 | 210.486 | 5448 | 590.885 | 229 | 7 | 336 | 98.064 | 0 | 663.064 | 79 | 114.408 | 51.756 | 4.2097 |
| 2026-10-01 | 1 | 1.15 | 210.486 | 5658.49 | 590.885 | 229 | 7 | 336 | 101.853 | 0 | 666.853 | 79 | 118.828 | 53.7556 | 4.2097 |
| 2026-11-01 | 1 | 1.15 | 210.486 | 5868.98 | 590.885 | 229 | 7 | 336 | 105.642 | 0 | 670.642 | 79 | 123.249 | 55.7553 | 4.2097 |
| 2026-12-01 | 1 | 1.15 | 210.486 | 6079.46 | 590.885 | 229 | 7 | 336 | 109.43 | 0 | 674.43 | 79 | 127.669 | 57.7549 | 4.2097 |
| 2027-01-01 | 1 | 1.15 | 210.486 | 6289.95 | 590.885 | 229 | 7 | 336 | 113.219 | 0 | 678.219 | 79 | 132.089 | 59.7545 | 4.2097 |
| 2027-02-01 | 1 | 1.15 | 210.486 | 6500.43 | 590.885 | 229 | 8 | 384 | 117.008 | 0 | 730.008 | 79 | 136.509 | 61.7541 | 4.2097 |
| 2027-03-01 | 1 | 1.15 | 210.486 | 6710.92 | 590.885 | 229 | 8 | 384 | 120.797 | 0 | 733.797 | 79 | 140.929 | 63.7538 | 4.2097 |
| 2027-04-01 | 1 | 1.15 | 210.486 | 6921.41 | 590.885 | 229 | 8 | 384 | 124.585 | 0 | 737.585 | 79 | 145.35 | 65.7534 | 4.2097 |
| 2027-05-01 | 1 | 1.15 | 210.486 | 7131.89 | 590.885 | 229 | 8 | 384 | 128.374 | 0 | 741.374 | 79 | 149.77 | 67.753 | 4.2097 |
| 2027-06-01 | 1 | 1.15 | 210.486 | 7342.38 | 590.885 | 229 | 9 | 432 | 132.163 | 0 | 793.163 | 79 | 154.19 | 69.7526 | 4.2097 |
| 2027-07-01 | 2 | 1.3225 | 242.059 | 7584.44 | 679.518 | 229 | 9 | 432 | 136.52 | 0 | 797.52 | 79 | 159.273 | 72.0522 | 4.8412 |
| 2027-08-01 | 2 | 1.3225 | 242.059 | 7826.5 | 679.518 | 229 | 9 | 432 | 140.877 | 0 | 801.877 | 79 | 164.357 | 74.3517 | 4.8412 |
| 2027-09-01 | 2 | 1.3225 | 242.059 | 8068.56 | 679.518 | 229 | 9 | 432 | 145.234 | 0 | 806.234 | 79 | 169.44 | 76.6513 | 4.8412 |
| 2027-10-01 | 2 | 1.3225 | 242.059 | 8310.62 | 679.518 | 229 | 10 | 480 | 149.591 | 0 | 858.591 | 79 | 174.523 | 78.9509 | 4.8412 |
| 2027-11-01 | 2 | 1.3225 | 242.059 | 8552.68 | 679.518 | 229 | 10 | 480 | 153.948 | 0 | 862.948 | 79 | 179.606 | 81.2504 | 4.8412 |
| 2027-12-01 | 2 | 1.3225 | 242.059 | 8794.74 | 679.518 | 229 | 10 | 480 | 158.305 | 0 | 867.305 | 79 | 184.69 | 83.55 | 4.8412 |
| 2028-01-01 | 2 | 1.3225 | 242.059 | 9036.8 | 679.518 | 229 | 11 | 528 | 162.662 | 0 | 919.662 | 79 | 189.773 | 85.8496 | 4.8412 |
| 2028-02-01 | 2 | 1.3225 | 242.059 | 9278.86 | 679.518 | 229 | 11 | 528 | 167.019 | 0 | 924.019 | 79 | 194.856 | 88.1491 | 4.8412 |
| 2028-03-01 | 2 | 1.3225 | 242.059 | 9520.91 | 679.518 | 229 | 11 | 528 | 171.376 | 0 | 928.376 | 79 | 199.939 | 90.4487 | 4.8412 |
| 2028-04-01 | 2 | 1.3225 | 242.059 | 9762.97 | 679.518 | 229 | 11 | 528 | 175.733 | 0 | 932.734 | 79 | 205.023 | 92.7483 | 4.8412 |
| 2028-05-01 | 2 | 1.3225 | 242.059 | 10005 | 679.518 | 229 | 12 | 576 | 180.091 | 0 | 985.091 | 79 | 210.106 | 95.0478 | 4.8412 |
| 2028-06-01 | 2 | 1.3225 | 242.059 | 10247.1 | 679.518 | 229 | 12 | 576 | 184.448 | 0 | 989.448 | 79 | 215.189 | 97.3474 | 4.8412 |
| 2028-07-01 | 3 | 1.5209 | 278.368 | 10525.5 | 781.446 | 229 | 12 | 576 | 189.458 | 0 | 994.458 | 79 | 221.035 | 99.9919 | 5.5674 |
| 2028-08-01 | 3 | 1.5209 | 278.368 | 10803.8 | 781.446 | 229 | 13 | 624 | 194.469 | 0 | 1047.47 | 79 | 226.88 | 102.636 | 5.5674 |
| 2028-09-01 | 3 | 1.5209 | 278.368 | 11082.2 | 781.446 | 229 | 13 | 624 | 199.48 | 0 | 1052.48 | 79 | 232.726 | 105.281 | 5.5674 |
| 2028-10-01 | 3 | 1.5209 | 278.368 | 11360.6 | 781.446 | 229 | 13 | 624 | 204.49 | 0 | 1057.49 | 79 | 238.572 | 107.925 | 5.5674 |
| 2028-11-01 | 3 | 1.5209 | 278.368 | 11638.9 | 781.446 | 229 | 13 | 624 | 209.501 | 0 | 1062.5 | 79 | 244.418 | 110.57 | 5.5674 |
| 2028-12-01 | 3 | 1.5209 | 278.368 | 11917.3 | 781.446 | 229 | 14 | 672 | 214.511 | 0 | 1115.51 | 79 | 250.263 | 113.214 | 5.5674 |
| 2029-01-01 | 3 | 1.5209 | 278.368 | 12195.7 | 781.446 | 229 | 14 | 672 | 219.522 | 0 | 1120.52 | 79 | 256.109 | 115.859 | 5.5674 |
| 2029-02-01 | 3 | 1.5209 | 278.368 | 12474 | 781.446 | 229 | 14 | 672 | 224.533 | 0 | 1125.53 | 79 | 261.955 | 118.503 | 5.5674 |
| 2029-03-01 | 3 | 1.5209 | 278.368 | 12752.4 | 781.446 | 229 | 15 | 720 | 229.543 | 0 | 1178.54 | 79 | 267.801 | 121.148 | 5.5674 |
| 2029-04-01 | 3 | 1.5209 | 278.368 | 13030.8 | 781.446 | 229 | 15 | 720 | 234.554 | 0 | 1183.55 | 79 | 273.646 | 123.792 | 5.5674 |
| 2029-05-01 | 3 | 1.5209 | 278.368 | 13309.1 | 781.446 | 229 | 15 | 720 | 239.565 | 0 | 1188.56 | 79 | 279.492 | 126.437 | 5.5674 |
| 2029-06-01 | 3 | 1.5209 | 278.368 | 13587.5 | 781.446 | 229 | 16 | 768 | 244.575 | 0 | 1241.58 | 79 | 285.338 | 129.081 | 5.5674 |
| Total |   |   | 8770.97 |   | 24622.2 | 8244 |   | 18240 | 5865.9 | 0 | 32599.9 | 2844 | 6843.55 | 3095.89 | 271.75 |

… (more columns in the original file)

**Sheet: Must-haves**

| Must-haves: pass or fail |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One “Fail” takes an option out of the scoring. Change a cell and the Scoring sheet follows. |   |   |   |   |   |   |   |   |   |
| No. | Requirement | A | Why | B | Why | C | Why | D | Why |
| M1 | US only: stored, cached, backed up | Pass | Tampa; copy in Atlanta. | Pass | Ashburn VA and Columbus OH. No replication outside the US. | Pass | As B; edge network limited to 22 US sites, setting on in this quote. | Pass | Dallas and Chicago. |
| M2 | Private; links die within 60 minutes | Pass | No link to share. The portal checks every request. | Pass | Signed links, life set by us to 60 minutes. Checked when a request starts; a transfer already running is not cut off. | Pass | Edge tokens, life set by us. Bucket answers only the edge once origin lock is on. | Pass | Portal sets matters by API. Share links must be switched off (or held to 15–60 minutes). |
| M3 | 15 GB files; dropped download resumes | Pass | Once nginx sends the files instead of PHP. | Pass | Objects to 5 TB, range requests supported. After 60 minutes a resume needs a new link, so the portal must issue one. Build item; tested before May 29. | Pass | As B. Files over 10 GB are not cached but still pass through. | Pass | Uploads to 15 GB; interrupted downloads resume. |
| M4 | Original kept byte for byte, 7 years | Pass | Plain files on our disks; nothing deletes them. 14 daily versions in Atlanta. No lock. | Pass | Returned exactly as uploaded. Object lock can hold each file to a date. | Pass | As B. | Fail | Converts every video and deletes the source file after 60 days. The copy that is left will not match the SHA-256 on our certificate. |
| M5 | Who downloaded what and when, 5 years | Pass | Portal download record, never pruned; nginx log can carry the user ID. We keep the logs. | Pass | Portal record plus bucket log tagged with user and download number, kept as long as we like. | Pass | Edge logs kept only 30 days; passes only if we push them daily to our own bucket. | Pass | Kept for the life of the account. Must be exported before leaving. |
| M6 | Second copy, another US city, within 24 hours | Pass | Just. Atlanta copy runs once a night, so a file can wait close to the full 24 hours. | Pass | Columbus, normally within 15 minutes. | Pass | As B. | Pass | Chicago, hourly. |
| M7 | Encrypted at rest; TLS 1.2+ | Pass | AES-256 on volumes and Atlanta copy. TLS is our own web server setting. | Pass | AES-256; TLS 1.2 and 1.3. | Pass | As B; certificate included. | Pass | AES-256; TLS 1.2 or later. |
| M8 | Live by June 26; 60 hours or less | Pass | 18 hours. | Pass | 50 hours. | Pass | 58 hours. Almost no slack. | Pass | 53 hours. Three-week import from a May 29 signature ends June 19. |
|   | Result | Scored |   | Scored |   | Scored |   | Out |   |

**Sheet: Scoring**

| Scoring |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue cells can be changed. Cost is worked out from Monthly cost; the other scores are judgment, with the reason beside each. |   |   |   |   |   |   |   |   |   |
| Cost weight to test → |   | 0.4 | The other weights shrink or grow in proportion. |   |   |   |   |   |   |
| Criterion | Agreed weight | Test weight | A | B | C | D | A: reason | B: reason | C: reason |
| 36-month cost | 0.25 | 0.4 | 2.3 | 5 | 4.3 | not scored | 5 × lowest cost among scored options ÷ this cost | Lowest of the scored options. | As A, by formula. |
| Delivery of large files | 0.25 | 0.2 | 3 | 5 | 5 |   | Resumes and frees PHP, but everything still goes through our one server. | Resumes, frees PHP, and does not use our server’s connection. | As B. Nearer to clients, but each video is fetched about twice a month, so a cache gains little. |
| Access control and audit | 0.2 | 0.16 | 5 | 5 | 3 |   | Portal grants every request; the web server log can carry the user ID. | Portal grants every link; the bucket log carries the user and download number. | Bucket log shows the edge as the client. Edge log, pushed daily, has to be matched to the portal record. |
| Move: effort and risk | 0.15 | 0.12 | 5 | 2.5 | 1.5 |   | 16 hours planned. Gulfline copies the files. | 44 hours planned, 50 with allowance. Can be undone. | 52 planned, 58 with allowance. Can be undone, but little slack. |
| Day-to-day running | 0.1 | 0.08 | 3 | 4 | 3.5 |   | A volume to order every three or four months (6 rising to 16). | No disk to size. Small server still to watch. | As B, plus a token key to rotate and a log push to check. |
| Ease of leaving | 0.05 | 0.04 | 5 | 4.5 | 3 |   | Plain files, no exit fee. | Standard S3 interface; only the log tag is Stratobin’s own. \$0.08 per GB to take files out. | Edge tokens are Stratobin’s own code. Same transfer-out fee. |
| Weighted total, agreed weights | 1 |   | 3.625 | 4.5 | 3.65 | Out |   |   |   |
| Weighted total, test weights |   | 1 | 3.36 | 4.6 | 3.78 | Out |   |   |   |
| 36-month cost |   |   | 32599.9 | 14737 | 17015.2 | 24378 |   |   |   |
| Must-haves |   |   | Scored | Scored | Scored | Out |   |   |   |
| Cost counted for “lowest” |   |   | 32599.9 | 14737 | 17015.2 |   |   |   |   |
| Highest score, agreed weights |   |   | B |   |   |   |   |   |   |
| Highest score, test weights |   |   | B |   |   |   |   |   |   |
| Weights add to 100%? |   |   | Yes |   |   |   |   |   |   |
| D fails M4, so its judgment scores are left blank. If you set M4 to Pass on Must-haves, fill in G6:G10 and it joins the ranking. |   |   |   |   |   |   |   |   |   |
| Cross-check: each of B’s five judgment scores one point lower |   |   |   |   |   |   |   |   |   |
| B would score, agreed weights |   |   | 3.75 | against best other | 3.65 |   |   |   |   |
| B would score, test weights |   |   | 4 | against best other | 3.78 |   |   |   |   |

**Sheet: Hours**

| Katherine’s hours: estimate for each option |   |   |   |   |   |
|---|---|---|---|---|---|
| Not turned into dollars. The limit is 60 hours (M8). Change a blue number and the totals follow. |   |   |   |   |   |
| Task | A | B | C | D | Note |
| Present server: nginx sends files, PHP only checks | 5 | 5 | 5 | 5 | First job under every option. It also gives us a safe place to fall back to. |
| Set up storage: accounts, keys, second copy, logs | 3 | 3 | 3 | 0 | A: volumes and mounts. B, C: buckets, access rules, log delivery. |
| Issue links, tagged with user and download number | 0 | 3 | 5 | 0 | C uses Stratobin edge tokens instead of standard signed links. |
| Resume after 60 minutes with a fresh link | 0 | 6 | 6 | 0 | Page script that asks the portal for a new link and carries on. |
| Tests before the May 29 orders | 0 | 3 | 3 | 0 | 15 GB file, resume, expiry, log tag. |
| Video player and transcript viewer | 0 | 5 | 5 | 0 | Both must fetch from the new address and renew expired links. |
| File intake and exhibit zips; save to both places | 0 | 5 | 5 | 0 | Files over 5 GB go up in parts. |
| First load and SHA-256 check / import feed | 0 | 4 | 4 | 5 | D: feeding drives or SFTP, then the API. |
| Edge network: host name, origin lock, cache, token key | 0 | 0 | 3 | 0 |   |
| Sign-on from our portal | 0 | 0 | 0 | 22 | DepoShelf says two to four days (16 to 32 hours). |
| Matters and users sent to DepoShelf by API | 0 | 0 | 0 | 8 |   |
| Pilot and testing | 2 | 2 | 2 | 0 | D: inside the sign-on estimate. |
| Switch-over | 4 | 1 | 1 | 0 | A: one night, about two hours offline. |
| Move the portal to the small server | 0 | 5 | 5 | 5 |   |
| Logs, audit report, file lock, tidy up | 2 | 2 | 5 | 2 | C: edge log push and matching it to the portal record. |
| Planned | 16 | 44 | 52 | 47 |   |
| Allowance for surprises | 2 | 6 | 6 | 6 |   |
| Total to hold against 60 | 18 | 50 | 58 | 53 |   |
| Left under the limit | 42 | 10 | 2 | 7 |   |

**Sheet: April log**

| April 2026 downloads |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From portal\_downloads\_2026-04.csv (618 rows; account and state left out). The figures in the paper come from the counts on the right. |   |   |   |   |   |   |   |   |   |   |   |   |
| Started (ET) | Job | Type | File | Size (bytes) | Sent (bytes) | Seconds | Status | User | Finished? | Cut at 60 min? | Count |   |
| 2026-04-01 07:14 | 26-0318 | TRANSCRIPT | 26-0318\_Bonilla\_full.pdf | 554723 | 554723 | 1 | 200 | u1129 | Yes |   | All downloads | 618 |
| 2026-04-01 08:14 | 26-0278 | VIDEO | 26-0278\_Mabry\_V1\_sync.mp4 | 5514066190 | 5514066190 | 2483 | 200 | u1166 | Yes |   | Exhibits and transcripts | 506 |
| 2026-04-01 08:36 | 25-0791 | EXHIBITS | 25-0791\_Jessup\_exhibits.zip | 180363580 | 180363580 | 90 | 200 | u1166 | Yes |   | of which unfinished | 0 |
| 2026-04-01 09:17 | 26-0239 | TRANSCRIPT | 26-0239\_Sizemore.ptx | 120348 | 120348 | 1 | 200 | u1088 | Yes |   | Video downloads | 112 |
| 2026-04-01 09:26 | 26-0319 | EXHIBITS | 26-0319\_Whitcomb\_exhibits.zip | 6935898 | 6935898 | 3 | 200 | u1017 | Yes |   | of which unfinished | 11 |
| 2026-04-01 09:59 | 26-0324 | TRANSCRIPT | 26-0324\_Kimble\_full.pdf | 2018405 | 2018405 | 1 | 200 | u1134 | Yes |   | cut at exactly 3,600 seconds | 9 |
| 2026-04-01 10:11 | 26-0021 | VIDEO | 26-0021\_Ocasio\_V1\_sync.mp4 | 3840464902 | 3840464902 | 582 | 200 | u1134 | Yes |   | cut at 60 min but logged as success (200) | 9 |
| 2026-04-01 11:01 | 25-0849 | EXHIBITS | 25-0849\_Tran-Le\_exhibits.zip | 166753074 | 166753074 | 31 | 200 | u1061 | Yes |   | ended from the client’s side (499) | 2 |
| 2026-04-01 11:08 | 26-0318 | TRANSCRIPT | 26-0318\_Bonilla\_full.pdf | 554723 | 554723 | 1 | 200 | u1061 | Yes |   | Share of video cut at 60 minutes | 0.0804 |
| 2026-04-01 11:14 | 26-0024 | TRANSCRIPT | 26-0024\_Abbott.ptx | 359832 | 359832 | 1 | 200 | u1017 | Yes |   | Video files over 8 GB | 13 |
| 2026-04-01 11:26 | 26-0353 | EXHIBITS | 26-0353\_Upchurch\_exhibits.zip | 18490420 | 18490420 | 4 | 200 | u1009 | Yes |   | cut at 60 minutes | 6 |
| 2026-04-01 12:10 | 26-0227 | TRANSCRIPT | 26-0227\_Bonilla\_full.pdf | 1194288 | 1194288 | 1 | 200 | u1171 | Yes |   | Longest video that did finish (seconds) | 3570 |
| 2026-04-01 12:10 | 26-0272 | EXHIBITS | 26-0272\_Ibarra\_exhibits.zip | 166552286 | 166552286 | 44 | 200 | u1166 | Yes |   | GB sent in unfinished downloads | 65.689 |
| 2026-04-01 12:14 | 26-0371 | TRANSCRIPT | 26-0371\_Gaines\_full.pdf | 1817819 | 1817819 | 1 | 200 | u1158 | Yes |   | GB sent, all downloads | 553.968 |
| 2026-04-01 12:54 | 26-0194 | TRANSCRIPT | 26-0194\_Rivas.ptx | 460443 | 460443 | 1 | 200 | u1103 | Yes |   | Speed needed to fit 11.9 GB in 60 min (Mbps) | 26.4461 |
| 2026-04-01 12:59 | 26-0236 | TRANSCRIPT | 26-0236\_Quarles\_cond.pdf | 893028 | 893028 | 1 | 200 | u1088 | Yes |   |   |   |
| 2026-04-01 13:08 | 26-0323 | EXHIBITS | 26-0323\_Jessup\_exhibits.zip | 78321546 | 78321546 | 14 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 13:09 | 26-0324 | TRANSCRIPT | 26-0324\_Kimble\_cond.pdf | 203769 | 203769 | 1 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 13:35 | 26-0324 | TRANSCRIPT | 26-0324\_Kimble\_full.pdf | 2018405 | 2018405 | 1 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 13:38 | 26-0194 | TRANSCRIPT | 26-0194\_Rivas.ptx | 460443 | 460443 | 1 | 200 | u1134 | Yes |   |   |   |
| 2026-04-01 13:52 | 26-0194 | TRANSCRIPT | 26-0194\_Rivas\_cond.pdf | 277026 | 277026 | 1 | 200 | u1134 | Yes |   |   |   |
| 2026-04-01 14:03 | 26-0059 | EXHIBITS | 26-0059\_Vance\_exhibits.zip | 47495431 | 47495431 | 8 | 200 | u1180 | Yes |   |   |   |
| 2026-04-01 14:07 | 26-0297 | TRANSCRIPT | 26-0297\_Zamora\_cond.pdf | 509811 | 509811 | 1 | 200 | u1111 | Yes |   |   |   |
| 2026-04-01 14:22 | 25-0849 | VIDEO | 25-0849\_Tran-Le\_V1\_sync.mp4 | 4842376727 | 4842376727 | 1044 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 14:37 | 26-0282 | TRANSCRIPT | 26-0282\_Espinal\_cond.pdf | 231826 | 231826 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-01 14:40 | 26-0339 | TRANSCRIPT | 26-0339\_Desrosiers\_full.pdf | 1776084 | 1776084 | 1 | 200 | u1093 | Yes |   |   |   |
| 2026-04-01 14:40 | 26-0282 | VIDEO | 26-0282\_Espinal\_V1\_sync.mp4 | 6857530740 | 6857530740 | 992 | 200 | u0003 | Yes |   |   |   |
| 2026-04-01 15:01 | 26-0283 | EXHIBITS | 26-0283\_Farrow\_exhibits.zip | 71913337 | 71913337 | 31 | 200 | u1129 | Yes |   |   |   |
| 2026-04-01 15:25 | 26-0088 | TRANSCRIPT | 26-0088\_Ibarra\_full.pdf | 1249001 | 1249001 | 1 | 200 | u1093 | Yes |   |   |   |
| 2026-04-01 16:26 | 26-0304 | EXHIBITS | 26-0304\_Abbott\_exhibits.zip | 45368796 | 45368796 | 11 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 16:29 | 25-0795 | TRANSCRIPT | 25-0795\_Desrosiers\_full.pdf | 1460711 | 1460711 | 1 | 200 | u1022 | Yes |   |   |   |
| 2026-04-01 16:34 | 26-0324 | VIDEO | 26-0324\_Kimble\_V1\_sync.mp4 | 2194243996 | 2194243996 | 498 | 200 | u1061 | Yes |   |   |   |
| 2026-04-01 16:39 | 26-0323 | TRANSCRIPT | 26-0323\_Jessup\_full.pdf | 1274861 | 1274861 | 1 | 200 | u1103 | Yes |   |   |   |
| 2026-04-01 17:01 | 26-0342 | EXHIBITS | 26-0342\_Vance\_exhibits.zip | 212553925 | 212553925 | 32 | 200 | u1180 | Yes |   |   |   |
| 2026-04-01 17:44 | 26-0194 | TRANSCRIPT | 26-0194\_Rivas.ptx | 460443 | 460443 | 1 | 200 | u1061 | Yes |   |   |   |
| 2026-04-02 07:09 | 26-0372 | TRANSCRIPT | 26-0372\_Ocasio\_cond.pdf | 505651 | 505651 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 07:15 | 25-0884 | TRANSCRIPT | 25-0884\_Abbott.ptx | 476787 | 476787 | 1 | 200 | u1088 | Yes |   |   |   |
| 2026-04-02 07:21 | 26-0323 | TRANSCRIPT | 26-0323\_Jessup\_full.pdf | 1274861 | 1274861 | 1 | 200 | u1103 | Yes |   |   |   |
| 2026-04-02 07:42 | 26-0151 | TRANSCRIPT | 26-0151\_Upchurch\_cond.pdf | 536222 | 536222 | 1 | 200 | u1134 | Yes |   |   |   |
| 2026-04-02 07:55 | 25-0949 | TRANSCRIPT | 25-0949\_Mabry\_full.pdf | 1974623 | 1974623 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 09:07 | 26-0284 | EXHIBITS | 26-0284\_Rivas\_exhibits.zip | 23636169 | 23636169 | 9 | 200 | u1093 | Yes |   |   |   |
| 2026-04-02 09:29 | 25-0949 | VIDEO | 25-0949\_Mabry\_V1\_sync.mp4 | 2289944714 | 2289944714 | 579 | 200 | u1129 | Yes |   |   |   |
| 2026-04-02 09:43 | 26-0353 | TRANSCRIPT | 26-0353\_Upchurch\_cond.pdf | 196348 | 196348 | 1 | 200 | u1022 | Yes |   |   |   |
| 2026-04-02 09:53 | 25-0849 | TRANSCRIPT | 25-0849\_Tran-Le\_cond.pdf | 696521 | 696521 | 1 | 200 | u1129 | Yes |   |   |   |
| 2026-04-02 10:00 | 26-0239 | TRANSCRIPT | 26-0239\_Sizemore.ptx | 120348 | 120348 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 10:03 | 25-0884 | VIDEO | 25-0884\_Abbott\_V1\_sync.mp4 | 3364712956 | 3364712956 | 1996 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 10:06 | 26-0342 | TRANSCRIPT | 26-0342\_Vance\_full.pdf | 815234 | 815234 | 1 | 200 | u1180 | Yes |   |   |   |
| 2026-04-02 11:12 | 26-0339 | TRANSCRIPT | 26-0339\_Desrosiers\_full.pdf | 1776084 | 1776084 | 1 | 200 | u1103 | Yes |   |   |   |
| 2026-04-02 12:17 | 25-1007 | TRANSCRIPT | 25-1007\_Ibarra\_cond.pdf | 304791 | 304791 | 1 | 200 | u1158 | Yes |   |   |   |
| 2026-04-02 12:45 | 25-0884 | TRANSCRIPT | 25-0884\_Abbott\_cond.pdf | 366667 | 366667 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 12:53 | 26-0227 | EXHIBITS | 26-0227\_Bonilla\_exhibits.zip | 127948317 | 127948317 | 60 | 200 | u1022 | Yes |   |   |   |
| 2026-04-02 13:12 | 26-0123 | VIDEO | 26-0123\_Espinal\_V1\_sync.mp4 | 6335104788 | 6335104788 | 1536 | 200 | u1166 | Yes |   |   |   |
| 2026-04-02 13:14 | 26-0276 | TRANSCRIPT | 26-0276\_Chu\_full.pdf | 1644173 | 1644173 | 1 | 200 | u1150 | Yes |   |   |   |
| 2026-04-02 13:15 | 26-0059 | EXHIBITS | 26-0059\_Vance\_exhibits.zip | 47495431 | 47495431 | 7 | 200 | u1180 | Yes |   |   |   |
| 2026-04-02 13:20 | 26-0342 | TRANSCRIPT | 26-0342\_Vance\_cond.pdf | 741297 | 741297 | 1 | 200 | u1180 | Yes |   |   |   |
| 2026-04-02 13:30 | 26-0318 | VIDEO | 26-0318\_Bonilla\_V1\_sync.mp4 | 2997685844 | 2997685844 | 1683 | 200 | u1171 | Yes |   |   |   |
| 2026-04-02 13:37 | 25-0795 | TRANSCRIPT | 25-0795\_Desrosiers\_full.pdf | 1460711 | 1460711 | 1 | 200 | u1146 | Yes |   |   |   |

… (561 more rows in the original file)
