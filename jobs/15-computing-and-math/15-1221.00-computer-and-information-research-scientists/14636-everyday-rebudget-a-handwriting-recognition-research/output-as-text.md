# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Budget\_Justification\_UMRC-2025-03.docx

[Open the file](output/Budget_Justification_UMRC-2025-03.docx) · Word document, 41 KB

**Agreement UMRC-2025-03, handwriting recognition for county land records**

**To:** Board of the Upper Mississippi Records Consortium, for its meeting of January 28, 2026

**From:** Joshua Cox, Principal Scientist, Turkey River Computing Research, LLC

The revised budget is \$433,206, which is \$1,364 under the \$434,570 ceiling. The end date stays at September 30, 2026, and the three remaining deliverables keep their due dates. Five budget lines now differ from the approved budget by more than 10%, and Exhibit C.5 requires UMRC’s approval for each. **We ask the board to approve these five changes.**

Our full computing plan would have gone \$7,508 over the ceiling, so we took out four optional computing runs. The last section says what the board loses by that.

#### Lines that change by more than 10%

Line 4 is explained on page 2, the others below the table.

| **Line**                    | **Approved, \$** | **Revised, \$** | **Change, \$** | **Change** | **Main cause**                                                         |
|-----------------------------|------------------|-----------------|----------------|------------|------------------------------------------------------------------------|
| 3 Equipment                 | 17,000           | 9,745           | −7,255         | −42.7%     | Scanning station for Task 6 will not be bought                         |
| 4 Cloud computing           | 38,000           | 44,874          | +6,874         | +18.1%     | Training step repeated without Allamakee; studies for the final report |
| 5 Transcription subcontract | 38,000           | 43,700          | +5,700         | +15.0%     | 600 Allamakee pages added                                              |
| 6 Consultant                | 6,000            | 6,750           | +750           | +12.5%     | 10 more hours, Allamakee review                                        |
| 7 Travel                    | 7,400            | 5,361           | −2,039         | −27.6%     | Task 6 visits deleted                                                  |

**Line 3, equipment.** Modification 1 deleted the reading-room pilot (Task 6), so the \$7,200 scanning station will not be bought. The only equipment is the workstation bought in April 2025: \$8,615, plus \$1,130 for memory and drives that are part of it, for a total of \$9,745. That was \$55 under its budget. No other equipment is planned.

**Line 5, transcription.** Modification 1 added 600 pages of Allamakee County books at the existing price of \$9.50 a page, or \$5,700. The revised amount is 4,600 pages at \$9.50. Driftless Transcription Services had delivered 2,350 pages by December 31. The last 1,650 pages of the original order come in January through March, and the Allamakee pages in April (350) and May (250). The added pages carry no indirect cost, because Exhibit C.3 charges none on a subcontract above \$25,000.

**Line 6, consultant.** Jerry Gilbert, who reviews difficult old handwriting, worked 44 hours in 2025, and we plan 46 hours in 2026. That makes 90 hours at \$75, against 80 approved. April and May are his heaviest months (18 hours together) because they include the Allamakee pages.

**Line 7, travel.** Deleting Task 6 removes \$1,900 of pilot visits. Of what remains, county visits come to \$471 (approved \$1,100), UMRC meetings to \$251 (approved \$600) and two workshops to \$4,640 (approved \$3,800). We had spent \$3,230 by December 31. The other \$2,131 covers four round trips to the Waukon courthouse for Allamakee, a June workshop in Madison for two people (\$1,825), and the September presentation to this board. Mileage is at the 2026 IRS rate of 72.5 cents.

The other lines stay within 10%: salaries and wages (−3.1%), fringe benefits (+1.8%), other direct (−5.3%) and indirect (0.0%). Staff hours end 332 below the approved 4,830, mostly the part-time data technician’s. That is our January 8 staffing plan, and we made no cuts to it.

#### Line 4, cloud computing: what the money buys

The recognizer is a computer program that learns to read handwriting by studying example pages. Teaching it takes many hours on powerful machines, which we rent by the hour from Northfield GPU Cloud. Each teaching session or test is called a “run.” From January through September we plan these:

| **What it pays for**                                                    | **Runs on tab R-2C** | **When**           | **Cost, \$** |
|-------------------------------------------------------------------------|----------------------|--------------------|--------------|
| Finding the lines of writing on a page; reading index tables            | RP-01, 08            | Jan, Apr           | 2,118        |
| Teaching the recognizer, up to final version 2                          | RP-02, 03, 04, 11    | Jan, Feb, Jun      | 9,546        |
| Repeating one training step without Allamakee images                    | RP-09                | May                | 2,441        |
| Accuracy tests, and a check that version 2 can be rebuilt from its code | RP-05, 13, 18        | Mar, Jul, Sep      | 1,897        |
| Four studies that support results in the final report                   | RP-06, 10, 14, 16    | Mar, May, Jul, Aug | 4,681        |
| File storage, and a small machine for testing code                      |                      | Every month        | 3,546        |
| **Total, January to September 2026**                                    |                      |                    | **24,229**   |

**Why the line goes up.** We had spent \$20,645 by December 31, which left \$17,355 of the approved amount. The work the deliverables depend on, including storage, costs \$19,548. Part of that is new: Modification 1 says no Allamakee image may be used to train version 2, so that the county is a fair test. We will therefore repeat one large training step in May with those images removed, for \$2,441. Without that repeat, the deliverable work would have fit in the approved amount. The other \$4,681 is for the four studies. They test whether having pages transcribed twice is worth it, how accuracy grows with more pages, how well the program reads a county it has not studied, and when it should flag a doubtful reading for a person. Modification 1 allows money released from Task 6 to be used for this remaining work.

**How we worked it out.** For each run we multiplied the number of machines, the hours and the number of repeats, added 10% for failed and restarted jobs (about what we saw in 2025), and applied Northfield’s prices, which are held through December 2026. Where a run can be interrupted and resumed, we used the lower “spot” price, for example \$1.74 an hour in place of \$2.89. Storage is \$21 per terabyte a month for 12 to 18 terabytes. Tab R-2C lists every run.

#### What we took out, and what the board loses

We removed optional (priority 3) runs first, as UMRC asked, and all four had to go. Together they cost \$6,931, or \$8,872 with indirect. Putting back even the cheapest would take \$1,764 with indirect, more than the \$1,364 left. We did not cut any priority 1 or 2 run, any Allamakee work or anyone’s hours.

| **Run removed**                          | **Cost, \$** | **What the board loses**                                                                                                                        |
|------------------------------------------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| RP-15, smaller recognizer for office PCs | 1,695        | A version made to run on office PCs that have no graphics processor. No deliverable promised one, but county offices may notice this loss most. |
| RP-07, training for damaged pages        | 2,021        | Findings on which training methods help most with faded ink, bleed-through and crooked pages.                                                   |
| RP-12, larger recognizer                 | 1,837        | An answer on whether a larger program would read more accurately.                                                                               |
| RP-17, language model comparison         | 1,378        | A comparison of three language models, the part that helps pick the likely word when letters are unclear.                                       |

The board still receives the interim benchmark report (March 31), Recognizer version 2 with its code (June 30), and the final report with the full transcribed set and four-county results (September 30).

## Form\_R-2\_UMRC-2025-03\_Revised\_Budget.xlsx

[Open the file](output/Form_R-2_UMRC-2025-03_Revised_Budget.xlsx) · Excel workbook, 18 KB

**Sheet: R-2 Summary**

| Upper Mississippi Records Consortium |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form R-2: Revised Budget and Spending Forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agreement no. | UMRC-2025-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Contractor | Turkey River Computing Research, LLC |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period of performance | 1 April 2025 to 30 September 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Actuals through | 31 December 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by / date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Whole dollars. Shaded cells are yours to complete. Costs incurred by the cut-off date but not yet posted go in column C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Budget line | Approved budget (Exhibit B) | Actual to 12/31/2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Estimate to complete | Estimate at completion | Change from approved, \$ | Change from approved, % |
| 1  Salaries and wages | 192690 | 88732 | 10936 | 10936 | 11600 | 11545 | 11261 | 11773 | 9832 | 10094 | 10050 | 98027 | 186759 | -5931 | -0.0308 |
| 2  Fringe benefits | 41780 | 19752 | 2507 | 2507 | 2648 | 2609 | 2551 | 2769 | 2303 | 2428 | 2475 | 22797 | 42549 | 769 | 0.0184 |
| 3  Equipment | 17000 | 9745 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9745 | -7255 | -0.4268 |
| 4  Cloud computing | 38000 | 20645 | 2210 | 4309 | 2059 | 1665 | 3979 | 5014 | 3166 | 754 | 1073 | 24229 | 44874 | 6874 | 0.1809 |
| 5  Transcription subcontract | 38000 | 22325 | 4750 | 4750 | 6175 | 3325 | 2375 | 0 | 0 | 0 | 0 | 21375 | 43700 | 5700 | 0.15 |
| 6  Consultant | 6000 | 3300 | 300 | 300 | 450 | 600 | 750 | 300 | 300 | 300 | 150 | 3450 | 6750 | 750 | 0.125 |
| 7  Travel | 7400 | 3230 | 55 | 0 | 110 | 0 | 55 | 1825 | 0 | 0 | 86 | 2131 | 5361 | -2039 | -0.2755 |
| 8  Other direct | 5200 | 2462 | 95 | 95 | 95 | 95 | 95 | 95 | 95 | 1345 | 455 | 2465 | 4927 | -273 | -0.0525 |
| 9  Total direct | 346070 | 170191 | 20853 | 22897 | 23137 | 19839 | 21066 | 21776 | 15696 | 14921 | 14289 | 174474 | 344665 | -1405 | -0.0041 |
| 10 Indirect | 88500 | 44925 | 5258 | 5081 | 4749 | 4624 | 5233 | 6097 | 4395 | 4178 | 4001 | 43616 | 88541 | 41 | 0.0005 |
| 11 Total | 434570 | 215116 | 26111 | 27978 | 27886 | 24463 | 26299 | 27873 | 20091 | 19099 | 18290 | 218090 | 433206 | -1364 | -0.0031 |
| Agreement ceiling | 434570 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ceiling less estimate at completion | 1364 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Indirect base (memo, Exhibit C.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total direct | 346070 | 170191 | 20853 | 22897 | 23137 | 19839 | 21066 | 21776 | 15696 | 14921 | 14289 | 174474 | 344665 |   |   |
| Less equipment | -17000 | -9745 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -9745 |   |   |
| Less subcontract above \$25,000 | -13000 | 0 | -2075 | -4750 | -6175 | -3325 | -2375 | 0 | 0 | 0 | 0 | -18700 | -18700 |   |   |
| Indirect base | 316070 | 160446 | 18778 | 18147 | 16962 | 16514 | 18691 | 21776 | 15696 | 14921 | 14289 | 155774 | 316220 |   |   |

… (more columns in the original file)

**Sheet: R-2P Personnel**

| R-2P: Personnel hours and wages |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hours by person. Wages must agree with line 1 of the summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Approved | Actual to 12/31/2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Total at completion | Change from approved |
| Joshua Cox | 700 | 340 | 36 | 36 | 44 | 36 | 36 | 44 | 36 | 40 | 52 | 700 | 0 |
| Kavita Bennett | 1560 | 762 | 88 | 88 | 92 | 88 | 84 | 96 | 80 | 88 | 92 | 1558 | -2 |
| James Warren | 1170 | 550 | 72 | 72 | 68 | 72 | 72 | 72 | 60 | 60 | 46 | 1144 | -26 |
| Andrew Washington | 1400 | 484 | 80 | 80 | 88 | 92 | 88 | 64 | 56 | 40 | 24 | 1096 | -304 |
| Total | 4830 | 2136 | 276 | 276 | 292 | 288 | 280 | 276 | 232 | 228 | 214 | 4498 | -332 |
| Wages, \$ |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | Approved | Actual to 12/31/2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 | Jun 2026 | Jul 2026 | Aug 2026 | Sep 2026 | Total at completion | Change from approved |
| Joshua Cox | 40600 | 19720 | 2088 | 2088 | 2552 | 2151 | 2151 | 2629 | 2151 | 2390 | 3107 | 41027 | 427 |
| Kavita Bennett | 73320 | 35814 | 4136 | 4136 | 4324 | 4259 | 4066 | 4646 | 3872 | 4259 | 4453 | 73965 | 645 |
| James Warren | 47970 | 22550 | 2952 | 2952 | 2788 | 3042 | 3042 | 3042 | 2535 | 2535 | 1944 | 47382 | -588 |
| Andrew Washington | 30800 | 10648 | 1760 | 1760 | 1936 | 2093 | 2002 | 1456 | 1274 | 910 | 546 | 24385 | -6415 |
| Total | 192690 | 88732 | 10936 | 10936 | 11600 | 11545 | 11261 | 11773 | 9832 | 10094 | 10050 | 186759 | -5931 |

**Sheet: R-2C Computing**

| R-2C: Cloud computing, January to September 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One row per run, then storage and other cloud charges. Total must agree with line 4, estimate to complete. |   |   |   |   |   |   |   |
| A. Included in this budget |   |   |   |   |   |   |   |
| Run ID or item | Month | Purpose | Priority | GPU type | GPU-hours incl. allowance | Rate, \$ | Cost, \$ |
| RP-01 | Jan 2026 | Retrain the model that finds the lines of writing on a page, using all 2025 transcribed pages | 1 | A100 spot | 792 | 1.07 | 847 |
| RP-02 | Jan 2026 | Retrain the handwriting recognizer on all 2025 transcribed pages (new baseline) | 1 | H100 spot | 580.8 | 1.74 | 1011 |
| RP-03 | Feb 2026 | Pretraining: general practice on 410,000 page images with no transcription | 1 | H100 on-demand | 844.8 | 2.89 | 2441 |
| RP-04 | Feb 2026 | Train the recognizer again, starting from the result of RP-03 | 1 | H100 spot | 871.2 | 1.74 | 1516 |
| RP-05 | Mar 2026 | Interim benchmark: accuracy test on Clayton, Fayette and Delaware | 1 | A100 on-demand | 237.6 | 1.79 | 425 |
| RP-06 | Mar 2026 | Compare training on pages transcribed once with pages transcribed twice and compared | 2 | H100 spot | 712.8 | 1.74 | 1240 |
| RP-08 | Apr 2026 | Train the model that reads grantor/grantee index tables | 1 | A100 spot | 1188 | 1.07 | 1271 |
| RP-09 | May 2026 | Repeat the pretraining with all Allamakee images removed, so the county stays a fair test | 1 | H100 on-demand | 844.8 | 2.89 | 2441 |
| RP-10 | May 2026 | Train on 25%, 50% and 75% of the pages to see how accuracy grows | 2 | H100 spot | 633.6 | 1.74 | 1102 |
| RP-11 | Jun 2026 | Final training of Recognizer v2 for release | 1 | H100 on-demand | 1584 | 2.89 | 4578 |
| RP-13 | Jul 2026 | Four-county accuracy test, including the held-out Allamakee pages | 1 | A100 on-demand | 396 | 1.79 | 709 |
| RP-14 | Jul 2026 | Leave out one county at a time, four rounds (test models only, not v2) | 2 | H100 spot | 1161.6 | 1.74 | 2021 |
| RP-16 | Aug 2026 | Set confidence scores so doubtful readings are flagged for a person to check | 2 | A100 spot | 297 | 1.07 | 318 |
| RP-18 | Sep 2026 | Rebuild v2 once from the released code to confirm it can be reproduced | 1 | H100 on-demand | 264 | 2.89 | 763 |
| Storage | Jan 2026 | Online file storage, 14 TB for the month (rate is per TB-month) | n/a | n/a | 14 TB-months | 21 | 294 |
| Storage | Feb 2026 | Online file storage, 14 TB for the month (rate is per TB-month) | n/a | n/a | 14 TB-months | 21 | 294 |
| Storage | Mar 2026 | Online file storage, 16 TB for the month (rate is per TB-month) | n/a | n/a | 16 TB-months | 21 | 336 |
| Storage | Apr 2026 | Online file storage, 16 TB for the month (rate is per TB-month) | n/a | n/a | 16 TB-months | 21 | 336 |
| Storage | May 2026 | Online file storage, 18 TB for the month (rate is per TB-month) | n/a | n/a | 18 TB-months | 21 | 378 |
| Storage | Jun 2026 | Online file storage, 18 TB for the month (rate is per TB-month) | n/a | n/a | 18 TB-months | 21 | 378 |
| Storage | Jul 2026 | Online file storage, 18 TB for the month (rate is per TB-month) | n/a | n/a | 18 TB-months | 21 | 378 |
| Storage | Aug 2026 | Online file storage, 18 TB for the month (rate is per TB-month) | n/a | n/a | 18 TB-months | 21 | 378 |
| Storage | Sep 2026 | Online file storage, 12 TB for the month (rate is per TB-month) | n/a | n/a | 12 TB-months | 21 | 252 |
| Dev machine | Jan 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Feb 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Mar 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Apr 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | May 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Jun 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Jul 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Aug 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Dev machine | Sep 2026 | Small machine for writing and testing code (no 10% allowance) | n/a | L4 on-demand | 100 | 0.58 | 58 |
| Total |   |   |   |   |   |   | 24229 |
| B. Removed from the contractor run plan |   |   |   |   |   |   |   |
| Run ID or item | Month | Purpose | Priority | GPU type | GPU-hours incl. allowance | Rate, \$ | Cost, \$ |
| RP-07 | Apr 2026 | Compare ways of training for damaged pages (ink fade, bleed-through, skew) | 3 | H100 spot | 1161.6 | 1.74 | 2021 |
| RP-12 | Jun 2026 | Try a recognizer with a main network twice as wide | 3 | H100 spot | 1056 | 1.74 | 1837 |
| RP-15 | Jul 2026 | Make a smaller recognizer that runs on office PCs with no graphics processor | 3 | A100 spot | 1584 | 1.07 | 1695 |
| RP-17 | Aug 2026 | Compare three language models (they help choose the likely word) | 3 | H100 spot | 792 | 1.74 | 1378 |
| Total |   |   |   |   |   |   | 6931 |
