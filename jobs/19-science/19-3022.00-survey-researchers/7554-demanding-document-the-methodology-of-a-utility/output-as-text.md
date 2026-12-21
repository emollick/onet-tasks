# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Appendix\_C1\_REUS2026\_Weighting.xlsx

[Open the file](output/Appendix_C1_REUS2026_Weighting.xlsx) · Excel workbook, 339 KB

**Sheet: Read me**

| Appendix C1. REUS 2026 sample and weighting tables |   |
|---|---|
| Residential End-Use &amp; Storm Readiness Survey 2026. Pontchartrain Light &amp; Power, 2026 Integrated Resource Plan, Docket UR-26-03. June 2026. Read with Appendix C. |   |
| What this workbook is for |   |
| It shows how the survey moved from 147,599 customer accounts to 2,024 weighted questionnaires, one stage per sheet. Formulas are live: change a count and the later stages follow. The final weights on sheet 10 are the weights used for the topline of 5 June 2026. Each matches the weight stored in the … |   |
| To rebuild the weights |   |
| 1. Base weight: frame count / accounts released, by stratum (sheet 3). |   |
| 2. Nonresponse adjustment: multiply by the factor for the stratum and kWh third (sheet 6). |   |
| 3. Group the completes by stratum, kWh third, tenure and age (sheet 8), then rake to the four sets of ACS totals, 14 passes (sheets 7 and 9). |   |
| 4. Cut weights above 2.5 times the median and rescale to 151,830 (sheet 10). |   |
| Sheets |   |
| 1 Summary by stage | One line per stratum, all stages; completes by mode |
| 2 Frame | Extract to frame; households not covered |
| 3 Sample | Draw, replicates, releases, base weight |
| 4 Follow-up | Cases open on 17 April, the follow-up sample, results |
| 5 Final status | Disposition codes by stratum; response rates |
| 6 Nonresponse | 24 adjustment cells |
| 7 Targets | ACS household totals; fit before and after |
| 8 Classes | 175 weighting classes holding all 2,024 completes |
| 9 Raking | 14 passes, four steps each |
| 10 Final weights | Trimming, rescaling, final weight by class |
| 11 Estimates | Topline estimates and margins of error |
| 12 Q22 wording | Generator question: two wordings |
| 13 to 16 Check sheets | What changes if the follow-up sample is counted in the weights |
| 17 Topline trace | Every topline figure and its source |
| One step the final weights leave out |   |
| In-person interviewers visited a sample of the homes still open on 17 April (1 in 5, or 1 in 3), not all of them. The final weights do not multiply those interviews by 5 or 3. Sheets 13 to 16 show the effect. Appendix C, section C.6, explains it. |   |
| Conventions |   |
| Blue numbers are counts or values from project records or the survey data file. Black numbers are formulas. |   |
| Strata: A Uptown/Central City/CBD, B Lakefront/Gentilly/Mid-City, C New Orleans East, D Algiers/West Bank. SF = 1 to 2 units in the building, including doubles. MF = 3 or more units. |   |
| "Completes" means the 1,977 complete questionnaires and 47 accepted partials together. |   |
| No case numbers, addresses or account data appear here. Some weighting classes hold one complete; they show stratum, kWh third, tenure and age group only. |   |

**Sheet: 1 Summary by stage**

| From frame count to final weight: one line per stratum |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Read across. Each column is one stage; the sheet named under each group holds the detail. After raking and trimming, sums by stratum are not controlled to a target; only the four margins on sheet 7 are. |   |   |   |   |   |   |   |   |   |   |   |
| Stratum | Frame count (sheet 2, 3) | Drawn (3) | Released (3) | Base weight (3) | Completes (5) | Sum of base weights, all released (3) | Sum after nonresponse adjustment (6) | Sum after raking (9, 10) | Sum of final weights (10) | Average final weight | Final share of households |
| A-SF | 37412 | 2000 | 1400 | 26.7229 | 309 | 37412 | 36182.7 | 37070.2 | 36754.1 | 118.945 | 0.2421 |
| A-MF | 19866 | 1600 | 1600 | 12.4162 | 321 | 19866 | 18612 | 23239.8 | 23303.8 | 72.5976 | 0.1535 |
| B-SF | 33958 | 1800 | 1260 | 26.9508 | 330 | 33958 | 32906.9 | 33489.2 | 33581.5 | 101.762 | 0.2212 |
| B-MF | 10247 | 1200 | 840 | 12.1988 | 168 | 10247 | 9783.45 | 12200.8 | 12234.4 | 72.8236 | 0.0806 |
| C-SF | 19574 | 1600 | 1600 | 12.2338 | 398 | 19574 | 19023.5 | 19395.6 | 19449 | 48.8669 | 0.1281 |
| C-MF | 6183 | 1000 | 1000 | 6.183 | 153 | 6183 | 5762.56 | 7214.39 | 7234.26 | 47.2827 | 0.0476 |
| D-SF | 15021 | 1200 | 840 | 17.8821 | 204 | 15021 | 14627.6 | 13355 | 13391.8 | 65.6459 | 0.0882 |
| D-MF | 5338 | 800 | 800 | 6.6725 | 141 | 5338 | 5017.72 | 5865.03 | 5881.19 | 41.7105 | 0.0387 |
| Total | 147599 | 11200 | 9340 |   | 2024 | 147599 | 141916 | 151830 | 151830 | 75.0148 | 1 |
| Completes by mode |   |   |   |   |   |   |   |   |   |   |   |
| Mode | Completes | Share | Settled by 17 April | After 17 April |   |   |   |   |   |   |   |
| Web | 764 | 0.3775 | 755 | 9 |   |   |   |   |   |   |   |
| Paper | 683 | 0.3375 | 647 | 36 |   |   |   |   |   |   |   |
| In person | 577 | 0.2851 | 0 | 577 |   |   |   |   |   |   |   |
| Total | 2024 | 1 | 1402 | 622 |   |   |   |   |   |   |   |

**Sheet: 2 Frame**

| Frame: from the customer extract to the sampling frame |   |   |   |
|---|---|---|---|
| Extract of residential accounts dated 12 January 2026. One row in the frame is one metered dwelling. Blue figures are source counts; black figures are formulas. |   |   |   |
| Step | Accounts |   |   |
| Active residential accounts in the extract | 156204 |   |   |
| Less: meters that do not serve a dwelling (garages, boat houses, common areas) | -3118 |   |   |
| Less: second meter at the same dwelling | -1964 |   |   |
| Less: temporary and construction service | -642 |   |   |
| Less: PL&amp;P employees, directors and their households | -1204 |   |   |
| Less: customers on the do-not-contact list or under litigation hold | -1377 |   |   |
| Less: accounts used in the web pilot | -300 |   |   |
| Frame | 147599 |   |   |
| Occupied households with no chance of selection: apartments behind one master meter |   |   |   |
| These buildings are billed to the owner on a commercial account (188 accounts), so they are not in the residential extract. All have three or more units. |   |   |   |
| Area | Occupied households (ACS) | Master-metered apartments, occupied | Share of households not covered |
| Area A Uptown/Central City/CBD | 60310 | 5212 | 0.0864 |
| Area B Lakefront/Gentilly/Mid-City | 45690 | 2488 | 0.0545 |
| Area C New Orleans East | 26610 | 1946 | 0.0731 |
| Area D Algiers/West Bank | 19220 | 1294 | 0.0673 |
| All households | 151830 | 10940 | 0.0721 |
| Multifamily households only (3 or more units) | 48520 | 10940 | 0.2255 |
| Rough reconciliation of the frame to the ACS household total |   |   |   |
| Item | Households |   |   |
| Estimated occupied share of frame accounts (weighted, sheet 5) | 0.9409 |   |   |
| Frame accounts estimated to be occupied | 138877 |   |   |
| Plus: master-metered apartments | 10940 |   |   |
| Plus: employee, do-not-contact, litigation-hold and pilot accounts (not adjusted for vacancy) | 2881 |   |   |
| Total | 152698 |   |   |
| ACS occupied housing units | 151830 |   |   |
| Difference, share of ACS | 0.0057 |   |   |

**Sheet: 3 Sample**

| Sample draw, release and base weight |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The draw was cut into 20 equal replicates per stratum. Release 1 (19 February 2026) was replicates 1 to 14 in every stratum. Release 2 (16 March 2026) was replicates 15 to 20 in A-MF, C-SF, C-MF and D-MF only. Accounts in unreleased replicates received nothing. |   |   |   |   |   |   |   |   |   |   |   |   |
| Base weight = frame count / accounts released. SF = 1 to 2 units; MF = 3 or more units. |   |   |   |   |   |   |   |   |   |   |   |   |
| Stratum | Frame count | Drawn | Interval (frame / drawn) | Random start | Replicate size | Replicates released | Release 1 | Release 2 | Released | Released share of frame | Base weight | Sum of base weights |
| A-SF | 37412 | 2000 | 18.706 | 7.214 | 100 | 14 | 1400 | 0 | 1400 | 0.0374 | 26.7229 | 37412 |
| A-MF | 19866 | 1600 | 12.4162 | 11.083 | 80 | 20 | 1120 | 480 | 1600 | 0.0805 | 12.4162 | 19866 |
| B-SF | 33958 | 1800 | 18.8656 | 2.951 | 90 | 14 | 1260 | 0 | 1260 | 0.0371 | 26.9508 | 33958 |
| B-MF | 10247 | 1200 | 8.5392 | 6.44 | 60 | 14 | 840 | 0 | 840 | 0.082 | 12.1988 | 10247 |
| C-SF | 19574 | 1600 | 12.2338 | 9.702 | 80 | 20 | 1120 | 480 | 1600 | 0.0817 | 12.2338 | 19574 |
| C-MF | 6183 | 1000 | 6.183 | 1.377 | 50 | 20 | 700 | 300 | 1000 | 0.1617 | 6.183 | 6183 |
| D-SF | 15021 | 1200 | 12.5175 | 10.918 | 60 | 14 | 840 | 0 | 840 | 0.0559 | 17.8821 | 15021 |
| D-MF | 5338 | 800 | 6.6725 | 4.065 | 40 | 20 | 560 | 240 | 800 | 0.1499 | 6.6725 | 5338 |
| Total | 147599 | 11200 |   |   |   |   | 7840 | 1500 | 9340 | 0.0633 |   | 147599 |

**Sheet: 4 Follow-up**

| In-person follow-up: who was open on 17 April, who was assigned, what happened |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every case, in both releases, that at close of business on 17 April 2026 had sent nothing back or had broken off on the web was "open". From the open cases in each stratum, 1 in 5 (A-SF, B-SF, D-SF) or 1 in 3 (the other five) were assigned to interviewers, in ZIP order with a random start. Cases … |   |   |   |   |   |   |   |   |   |   |
| The exact follow-up factor is open cases / assigned cases. It is NOT in the final weights used for the topline. It is used only in the follow-up checks (sheets 13 to 16). |   |   |   |   |   |   |   |   |   |   |
| Status at close of business, 17 April 2026 |   |   |   |   |   |   |   |   |   |   |
| Stratum | Released | Complete or accepted partial | Refused | Known vacant | Web break-off | Nothing returned | Open cases | Assigned | Stated rate: 1 in | Follow-up factor (open / assigned) |
| A-SF | 1400 | 251 | 11 | 41 | 18 | 1079 | 1097 | 219 | 5 | 5.0091 |
| A-MF | 1600 | 176 | 20 | 79 | 19 | 1306 | 1325 | 442 | 3 | 2.9977 |
| B-SF | 1260 | 263 | 10 | 33 | 12 | 942 | 954 | 190 | 5 | 5.0211 |
| B-MF | 840 | 92 | 13 | 29 | 9 | 697 | 706 | 235 | 3 | 3.0043 |
| C-SF | 1600 | 297 | 20 | 34 | 10 | 1239 | 1249 | 416 | 3 | 3.0024 |
| C-MF | 1000 | 79 | 13 | 56 | 8 | 844 | 852 | 284 | 3 | 3 |
| D-SF | 840 | 166 | 7 | 19 | 4 | 644 | 648 | 130 | 5 | 4.9846 |
| D-MF | 800 | 78 | 14 | 34 | 6 | 668 | 674 | 225 | 3 | 2.9956 |
| Total | 9340 | 1402 | 108 | 325 | 86 | 7419 | 7505 | 2141 |   |   |
| What happened after 17 April 2026 |   |   |   |   |   |   |   |   |   |   |
| Stratum | Assigned | Completed in person | Came in by mail or web (assigned) | Refused | No contact, occupied | Language | Removed at verification | Could not reach or tell if occupied | Not a home, vacant or seasonal | Not assigned: came in by mail or web |
| A-SF | 219 | 50 | 2 | 68 | 86 | 0 | 1 | 7 | 5 | 6 |
| A-MF | 442 | 141 | 1 | 109 | 149 | 0 | 1 | 19 | 22 | 3 |
| B-SF | 190 | 56 | 3 | 56 | 66 | 0 | 0 | 3 | 6 | 8 |
| B-MF | 235 | 72 | 0 | 58 | 78 | 0 | 4 | 14 | 9 | 4 |
| C-SF | 416 | 94 | 1 | 112 | 149 | 24 | 2 | 23 | 11 | 6 |
| C-MF | 284 | 71 | 0 | 77 | 90 | 10 | 1 | 23 | 12 | 3 |
| D-SF | 130 | 33 | 1 | 32 | 51 | 4 | 0 | 6 | 3 | 4 |
| D-MF | 225 | 60 | 1 | 59 | 80 | 1 | 0 | 10 | 14 | 2 |
| Total | 2141 | 577 | 9 | 571 | 749 | 39 | 9 | 105 | 82 | 36 |

**Sheet: 5 Final status**

| Final status of all released cases, and response rates |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Codes follow the AAPOR Standard Definitions scheme used for the project. A partial was accepted when 80 percent or more of the items were answered. |   |   |   |   |   |   |   |   |   |
| Final status | A-SF | A-MF | B-SF | B-MF | C-SF | C-MF | D-SF | D-MF | All |
| 1.1 Complete | 302 | 312 | 320 | 164 | 392 | 150 | 200 | 137 | 1977 |
| 1.2 Partial, accepted | 7 | 9 | 10 | 4 | 6 | 3 | 4 | 4 | 47 |
| 2.11 Refusal | 79 | 129 | 66 | 71 | 132 | 90 | 39 | 73 | 679 |
| 2.12 Break-off, web | 15 | 11 | 10 | 4 | 7 | 4 | 2 | 3 | 56 |
| 2.20 No contact, home known to be occupied | 86 | 149 | 66 | 78 | 149 | 90 | 51 | 80 | 749 |
| 2.33 Language | 0 | 0 | 0 | 0 | 24 | 10 | 4 | 1 | 39 |
| 2.90 Removed at verification | 1 | 1 | 0 | 4 | 2 | 1 | 0 | 0 | 9 |
| 3.17 Could not reach or tell if occupied | 7 | 19 | 3 | 14 | 23 | 23 | 6 | 10 | 105 |
| 3.19 Nothing returned | 857 | 869 | 746 | 463 | 820 | 561 | 512 | 444 | 5272 |
| 4.5 Not a home | 1 | 2 | 1 | 0 | 2 | 3 | 0 | 0 | 9 |
| 4.6 Vacant | 45 | 97 | 38 | 36 | 41 | 64 | 21 | 46 | 388 |
| 4.9 Seasonal or other | 0 | 2 | 0 | 2 | 2 | 1 | 1 | 2 | 10 |
| Total released | 1400 | 1600 | 1260 | 840 | 1600 | 1000 | 840 | 800 | 9340 |
| Unweighted response rate (the rate in the topline): AAPOR Response Rate 4 |   |   |   |   |   |   |   |   |   |
| Quantity | A-SF | A-MF | B-SF | B-MF | C-SF | C-MF | D-SF | D-MF | All |
| I + P: complete or accepted partial | 309 | 321 | 330 | 168 | 398 | 153 | 204 | 141 | 2024 |
| Known eligible (codes 1 and 2) | 490 | 611 | 472 | 325 | 712 | 348 | 300 | 298 | 3556 |
| Eligibility unknown (codes 3) | 864 | 888 | 749 | 477 | 843 | 584 | 518 | 454 | 5377 |
| Known not eligible (codes 4) | 46 | 101 | 39 | 38 | 45 | 68 | 22 | 48 | 407 |
| e = eligible / (eligible + not eligible) | 0.9142 | 0.8581 | 0.9237 | 0.8953 | 0.9406 | 0.8365 | 0.9317 | 0.8613 | 0.8973 |
| RR4 = (I + P) / (eligible + e x unknown) | 0.2414 | 0.2338 | 0.2835 | 0.2234 | 0.2645 | 0.1829 | 0.2607 | 0.2046 | 0.2415 |
| RR2 = (I + P) / (eligible + unknown) | 0.2282 | 0.2141 | 0.2703 | 0.2095 | 0.2559 | 0.1642 | 0.2494 | 0.1875 | 0.2266 |
| Weighted response rate, which takes account of the follow-up sample |   |   |   |   |   |   |   |   |   |
| Each released case counts at its base weight. Open cases that were assigned also count at the follow-up factor; open cases that were not assigned count zero, because the assigned cases stand in for them. The 36 questionnaires that came in late from unassigned homes are therefore left out. |   |   |   |   |   |   |   |   |   |
| Quantity | A-SF | A-MF | B-SF | B-MF | C-SF | C-MF | D-SF | D-MF | All |
| Settled by 17 April: I + P | 251 | 176 | 263 | 92 | 297 | 79 | 166 | 78 | 1402 |
| Settled by 17 April: known eligible | 262 | 196 | 273 | 105 | 317 | 92 | 173 | 92 | 1510 |
| Settled by 17 April: not eligible | 41 | 79 | 33 | 29 | 34 | 56 | 19 | 34 | 325 |
| Assigned: I + P | 52 | 142 | 59 | 72 | 95 | 71 | 34 | 61 | 586 |
| Assigned: known eligible | 207 | 401 | 181 | 212 | 382 | 249 | 121 | 201 | 1954 |
| Assigned: eligibility unknown | 7 | 19 | 3 | 14 | 23 | 23 | 6 | 10 | 105 |
| Assigned: not eligible | 5 | 22 | 6 | 9 | 11 | 12 | 3 | 14 | 82 |
| Base weight | 26.7229 | 12.4162 | 26.9508 | 12.1988 | 12.2338 | 6.183 | 17.8821 | 6.6725 |   |
| Follow-up factor | 5.0091 | 2.9977 | 5.0211 | 3.0043 | 3.0024 | 3 | 4.9846 | 2.9956 |   |
| Weighted I + P | 13668.1 | 7470.59 | 15072 | 3760.97 | 7122.84 | 1805.44 | 5999.05 | 1739.71 | 56638.7 |
| Weighted known eligible | 34710.1 | 17359.1 | 31850.7 | 9050.32 | 17909.2 | 5187.54 | 13879 | 4631.43 | 134577 |
| Weighted eligibility unknown | 937.008 | 707.192 | 405.964 | 513.077 | 844.805 | 426.627 | 534.814 | 199.878 | 4569.37 |
| Weighted not eligible | 1764.93 | 1799.74 | 1701.3 | 683.601 | 819.985 | 568.836 | 607.168 | 506.695 | 8452.25 |
| e, weighted | 0.9516 | 0.9061 | 0.9493 | 0.9298 | 0.9562 | 0.9012 | 0.9581 | 0.9014 | 0.9409 |
| Weighted RR4 | 0.3839 | 0.415 | 0.4676 | 0.3948 | 0.3806 | 0.324 | 0.4168 | 0.3616 | 0.4078 |

**Sheet: 6 Nonresponse**

| Nonresponse adjustment, 24 cells |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A cell is a stratum by a third of annual kWh (cut on the frame within stratum, calendar 2025 usage: 1 = lowest). Within each cell the completes carry the base weight of every released case not found to be ineligible (codes 4.5, 4.6, 4.9). Cases whose occupancy was never learned are carried as if … |   |   |   |   |   |   |   |   |   |   |   |
| Factor = carried base weight / base weight of completes. Weight after adjustment = base weight x factor. No cells were combined; the smallest has 39 completes. |   |   |   |   |   |   |   |   |   |   |   |
| Cell | Stratum | kWh third | Released | Found ineligible | Completes | Base weight | Base weight carried | Base weight of completes | Factor | Weight after adjustment | Sum over completes |
| A-SF-1 | A-SF | 1 | 467 | 38 | 85 | 26.7229 | 11464.1 | 2271.44 | 5.0471 | 134.872 | 11464.1 |
| A-SF-2 | A-SF | 2 | 466 | 7 | 103 | 26.7229 | 12265.8 | 2752.45 | 4.4563 | 119.085 | 12265.8 |
| A-SF-3 | A-SF | 3 | 467 | 1 | 121 | 26.7229 | 12452.9 | 3233.47 | 3.8512 | 102.916 | 12452.9 |
| A-MF-1 | A-MF | 1 | 534 | 82 | 82 | 12.4162 | 5612.15 | 1018.13 | 5.5122 | 68.4408 | 5612.15 |
| A-MF-2 | A-MF | 2 | 533 | 14 | 121 | 12.4162 | 6444.03 | 1502.37 | 4.2893 | 53.2565 | 6444.03 |
| A-MF-3 | A-MF | 3 | 533 | 5 | 118 | 12.4162 | 6555.78 | 1465.12 | 4.4746 | 55.5575 | 6555.78 |
| B-SF-1 | B-SF | 1 | 420 | 32 | 97 | 26.9508 | 10456.9 | 2614.23 | 4 | 107.803 | 10456.9 |
| B-SF-2 | B-SF | 2 | 420 | 6 | 110 | 26.9508 | 11157.6 | 2964.59 | 3.7636 | 101.433 | 11157.6 |
| B-SF-3 | B-SF | 3 | 420 | 1 | 123 | 26.9508 | 11292.4 | 3314.95 | 3.4065 | 91.808 | 11292.4 |
| B-MF-1 | B-MF | 1 | 280 | 31 | 51 | 12.1988 | 3037.5 | 622.139 | 4.8824 | 59.5589 | 3037.5 |
| B-MF-2 | B-MF | 2 | 280 | 6 | 58 | 12.1988 | 3342.47 | 707.531 | 4.7241 | 57.6289 | 3342.47 |
| B-MF-3 | B-MF | 3 | 280 | 1 | 59 | 12.1988 | 3403.47 | 719.73 | 4.7288 | 57.6859 | 3403.47 |
| C-SF-1 | C-SF | 1 | 534 | 39 | 109 | 12.2338 | 6055.71 | 1333.48 | 4.5413 | 55.5569 | 6055.71 |
| C-SF-2 | C-SF | 2 | 533 | 6 | 143 | 12.2338 | 6447.19 | 1749.43 | 3.6853 | 45.0852 | 6447.19 |
| C-SF-3 | C-SF | 3 | 533 | 0 | 146 | 12.2338 | 6520.59 | 1786.13 | 3.6507 | 44.6616 | 6520.59 |
| C-MF-1 | C-MF | 1 | 334 | 55 | 43 | 6.183 | 1725.06 | 265.869 | 6.4884 | 40.1176 | 1725.06 |
| C-MF-2 | C-MF | 2 | 333 | 11 | 47 | 6.183 | 1990.93 | 290.601 | 6.8511 | 42.3601 | 1990.93 |
| C-MF-3 | C-MF | 3 | 333 | 2 | 63 | 6.183 | 2046.57 | 389.529 | 5.254 | 32.4853 | 2046.57 |
| D-SF-1 | D-SF | 1 | 280 | 18 | 42 | 17.8821 | 4685.12 | 751.05 | 6.2381 | 111.55 | 4685.12 |
| D-SF-2 | D-SF | 2 | 280 | 3 | 77 | 17.8821 | 4953.35 | 1376.92 | 3.5974 | 64.3293 | 4953.35 |
| D-SF-3 | D-SF | 3 | 280 | 1 | 85 | 17.8821 | 4989.12 | 1519.98 | 3.2824 | 58.6955 | 4989.12 |
| D-MF-1 | D-MF | 1 | 267 | 40 | 39 | 6.6725 | 1514.66 | 260.228 | 5.8205 | 38.8374 | 1514.66 |
| D-MF-2 | D-MF | 2 | 266 | 7 | 44 | 6.6725 | 1728.18 | 293.59 | 5.8864 | 39.2768 | 1728.18 |
| D-MF-3 | D-MF | 3 | 267 | 1 | 58 | 6.6725 | 1774.88 | 387.005 | 4.5862 | 30.6015 | 1774.88 |
| Total |   |   | 9340 | 407 | 2024 |   | 141916 | 33590 |   |   | 141916 |

**Sheet: 7 Targets**

| Raking targets, and how closely the weights meet them |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Targets: occupied housing units in the service territory, American Community Survey (ACS) 2020-2024 five-year estimates, tabulated by census tract and summed to PL&amp;P planning areas on 18 May 2026. They include master-metered apartments, which are not in the frame. |   |   |   |   |   |   |   |   |   |
| Raking meets the targets exactly. Trimming came after raking and the weights were not raked again, so the final weights miss the targets by up to 1.1 percent. |   |   |   |   |   |   |   |   |   |
| Margin | Category | ACS table | Target | Completes | Before raking | After raking | Final weights | Final / target - 1 | Label used in lookups |
| Area | A Uptown/Central City/CBD | B25003 | 60310 | 630 | 54794.7 | 60310 | 60057.9 | -0.0042 | A |
| Area | B Lakefront/Gentilly/Mid-City | B25003 | 45690 | 498 | 42690.4 | 45690 | 45815.8 | 0.0028 | B |
| Area | C New Orleans East | B25003 | 26610 | 551 | 24786 | 26610 | 26683.3 | 0.0028 | C |
| Area | D Algiers/West Bank | B25003 | 19220 | 345 | 19645.3 | 19220 | 19272.9 | 0.0028 | D |
| Dwelling type | SF 1 to 2 units, incl. mobile homes | B25032 | 103310 | 1241 | 102741 | 103310 | 103176 | -0.0013 | SF |
| Dwelling type | MF 3 or more units | B25032 | 48520 | 783 | 39175.7 | 48520 | 48653.6 | 0.0028 | MF |
| Tenure | Own | B25003 | 76220 | 1052 | 80721.8 | 76220 | 76418.7 | 0.0026 | Own |
| Tenure | Rent, incl. no cash rent | B25003 | 75610 | 972 | 61194.6 | 75610 | 75411.3 | -0.0026 | Rent |
| Age of householder | Under 35 | B25007 | 29610 | 314 | 20265.7 | 29610 | 29273.3 | -0.0114 | Under 35 |
| Age of householder | 35 to 54 | B25007 | 50860 | 662 | 46355.2 | 50860 | 51000.1 | 0.0028 | 35 to 54 |
| Age of householder | 55 to 64 | B25007 | 28850 | 389 | 27803.7 | 28850 | 28929.5 | 0.0028 | 55 to 64 |
| Age of householder | 65 or older | B25007 | 42510 | 659 | 47491.8 | 42510 | 42627.1 | 0.0028 | 65 or older |

**Sheet: 8 Classes**

| Weighting classes: every complete, grouped by the things that set its weight |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 2,024 completes fall into 175 classes: stratum, third of annual kWh, tenure and age of householder. Completes in the same class have the same weight at every stage, so these rows are enough to rebuild every final weight. They carry no survey answers beyond tenure and age, and no case numbers. |   |   |   |   |   |   |   |   |   |   |
| Tenure and age are shown after missing answers were filled. Tenure was missing for 23 completes: 14 SF were set to Own and 9 MF to Rent. Age was then missing for 72: 38 owners were set to 65 or older and 34 renters to 35 to 54, the most common group among completes of the same tenure who answered. |   |   |   |   |   |   |   |   |   |   |
| Class | Stratum | Area | Dwelling type | kWh third | Tenure | Age of householder | Completes | Weight after nonresponse adjustment | Sum of weights | Raking cell |
| 1 | A-SF | A | SF | 1 | Own | Under 35 | 2 | 134.872 | 269.744 | A-SF Own Under 35 |
| 2 | A-SF | A | SF | 1 | Own | 35 to 54 | 13 | 134.872 | 1753.33 | A-SF Own 35 to 54 |
| 3 | A-SF | A | SF | 1 | Own | 55 to 64 | 13 | 134.872 | 1753.33 | A-SF Own 55 to 64 |
| 4 | A-SF | A | SF | 1 | Own | 65 or older | 14 | 134.872 | 1888.21 | A-SF Own 65 or older |
| 5 | A-SF | A | SF | 1 | Rent | Under 35 | 12 | 134.872 | 1618.46 | A-SF Rent Under 35 |
| 6 | A-SF | A | SF | 1 | Rent | 35 to 54 | 15 | 134.872 | 2023.08 | A-SF Rent 35 to 54 |
| 7 | A-SF | A | SF | 1 | Rent | 55 to 64 | 8 | 134.872 | 1078.97 | A-SF Rent 55 to 64 |
| 8 | A-SF | A | SF | 1 | Rent | 65 or older | 8 | 134.872 | 1078.97 | A-SF Rent 65 or older |
| 9 | A-SF | A | SF | 2 | Own | Under 35 | 6 | 119.085 | 714.512 | A-SF Own Under 35 |
| 10 | A-SF | A | SF | 2 | Own | 35 to 54 | 21 | 119.085 | 2500.79 | A-SF Own 35 to 54 |
| 11 | A-SF | A | SF | 2 | Own | 55 to 64 | 12 | 119.085 | 1429.02 | A-SF Own 55 to 64 |
| 12 | A-SF | A | SF | 2 | Own | 65 or older | 31 | 119.085 | 3691.65 | A-SF Own 65 or older |
| 13 | A-SF | A | SF | 2 | Rent | Under 35 | 3 | 119.085 | 357.256 | A-SF Rent Under 35 |
| 14 | A-SF | A | SF | 2 | Rent | 35 to 54 | 22 | 119.085 | 2619.88 | A-SF Rent 35 to 54 |
| 15 | A-SF | A | SF | 2 | Rent | 55 to 64 | 4 | 119.085 | 476.341 | A-SF Rent 55 to 64 |
| 16 | A-SF | A | SF | 2 | Rent | 65 or older | 4 | 119.085 | 476.341 | A-SF Rent 65 or older |
| 17 | A-SF | A | SF | 3 | Own | Under 35 | 3 | 102.916 | 308.748 | A-SF Own Under 35 |
| 18 | A-SF | A | SF | 3 | Own | 35 to 54 | 32 | 102.916 | 3293.32 | A-SF Own 35 to 54 |
| 19 | A-SF | A | SF | 3 | Own | 55 to 64 | 20 | 102.916 | 2058.32 | A-SF Own 55 to 64 |
| 20 | A-SF | A | SF | 3 | Own | 65 or older | 54 | 102.916 | 5557.47 | A-SF Own 65 or older |
| 21 | A-SF | A | SF | 3 | Rent | Under 35 | 1 | 102.916 | 102.916 | A-SF Rent Under 35 |
| 22 | A-SF | A | SF | 3 | Rent | 35 to 54 | 4 | 102.916 | 411.664 | A-SF Rent 35 to 54 |
| 23 | A-SF | A | SF | 3 | Rent | 55 to 64 | 1 | 102.916 | 102.916 | A-SF Rent 55 to 64 |
| 24 | A-SF | A | SF | 3 | Rent | 65 or older | 6 | 102.916 | 617.497 | A-SF Rent 65 or older |
| 25 | A-MF | A | MF | 1 | Own | 35 to 54 | 2 | 68.4408 | 136.882 | A-MF Own 35 to 54 |
| 26 | A-MF | A | MF | 1 | Own | 55 to 64 | 1 | 68.4408 | 68.4408 | A-MF Own 55 to 64 |
| 27 | A-MF | A | MF | 1 | Own | 65 or older | 2 | 68.4408 | 136.882 | A-MF Own 65 or older |
| 28 | A-MF | A | MF | 1 | Rent | Under 35 | 23 | 68.4408 | 1574.14 | A-MF Rent Under 35 |
| 29 | A-MF | A | MF | 1 | Rent | 35 to 54 | 25 | 68.4408 | 1711.02 | A-MF Rent 35 to 54 |
| 30 | A-MF | A | MF | 1 | Rent | 55 to 64 | 16 | 68.4408 | 1095.05 | A-MF Rent 55 to 64 |
| 31 | A-MF | A | MF | 1 | Rent | 65 or older | 13 | 68.4408 | 889.73 | A-MF Rent 65 or older |
| 32 | A-MF | A | MF | 2 | Own | Under 35 | 3 | 53.2565 | 159.769 | A-MF Own Under 35 |
| 33 | A-MF | A | MF | 2 | Own | 35 to 54 | 3 | 53.2565 | 159.769 | A-MF Own 35 to 54 |
| 34 | A-MF | A | MF | 2 | Own | 55 to 64 | 5 | 53.2565 | 266.282 | A-MF Own 55 to 64 |
| 35 | A-MF | A | MF | 2 | Own | 65 or older | 4 | 53.2565 | 213.026 | A-MF Own 65 or older |
| 36 | A-MF | A | MF | 2 | Rent | Under 35 | 32 | 53.2565 | 1704.21 | A-MF Rent Under 35 |
| 37 | A-MF | A | MF | 2 | Rent | 35 to 54 | 45 | 53.2565 | 2396.54 | A-MF Rent 35 to 54 |
| 38 | A-MF | A | MF | 2 | Rent | 55 to 64 | 12 | 53.2565 | 639.078 | A-MF Rent 55 to 64 |
| 39 | A-MF | A | MF | 2 | Rent | 65 or older | 17 | 53.2565 | 905.36 | A-MF Rent 65 or older |
| 40 | A-MF | A | MF | 3 | Own | Under 35 | 3 | 55.5575 | 166.672 | A-MF Own Under 35 |
| 41 | A-MF | A | MF | 3 | Own | 35 to 54 | 8 | 55.5575 | 444.46 | A-MF Own 35 to 54 |
| 42 | A-MF | A | MF | 3 | Own | 55 to 64 | 12 | 55.5575 | 666.689 | A-MF Own 55 to 64 |
| 43 | A-MF | A | MF | 3 | Own | 65 or older | 17 | 55.5575 | 944.477 | A-MF Own 65 or older |
| 44 | A-MF | A | MF | 3 | Rent | Under 35 | 15 | 55.5575 | 833.362 | A-MF Rent Under 35 |
| 45 | A-MF | A | MF | 3 | Rent | 35 to 54 | 27 | 55.5575 | 1500.05 | A-MF Rent 35 to 54 |
| 46 | A-MF | A | MF | 3 | Rent | 55 to 64 | 18 | 55.5575 | 1000.03 | A-MF Rent 55 to 64 |
| 47 | A-MF | A | MF | 3 | Rent | 65 or older | 18 | 55.5575 | 1000.03 | A-MF Rent 65 or older |
| 48 | B-SF | B | SF | 1 | Own | Under 35 | 4 | 107.803 | 431.213 | B-SF Own Under 35 |
| 49 | B-SF | B | SF | 1 | Own | 35 to 54 | 17 | 107.803 | 1832.65 | B-SF Own 35 to 54 |
| 50 | B-SF | B | SF | 1 | Own | 55 to 64 | 11 | 107.803 | 1185.83 | B-SF Own 55 to 64 |
| 51 | B-SF | B | SF | 1 | Own | 65 or older | 15 | 107.803 | 1617.05 | B-SF Own 65 or older |
| 52 | B-SF | B | SF | 1 | Rent | Under 35 | 16 | 107.803 | 1724.85 | B-SF Rent Under 35 |
| 53 | B-SF | B | SF | 1 | Rent | 35 to 54 | 15 | 107.803 | 1617.05 | B-SF Rent 35 to 54 |
| 54 | B-SF | B | SF | 1 | Rent | 55 to 64 | 9 | 107.803 | 970.229 | B-SF Rent 55 to 64 |
| 55 | B-SF | B | SF | 1 | Rent | 65 or older | 10 | 107.803 | 1078.03 | B-SF Rent 65 or older |
| 56 | B-SF | B | SF | 2 | Own | Under 35 | 6 | 101.433 | 608.598 | B-SF Own Under 35 |

… (121 more rows in the original file)

**Sheet: 9 Raking**

| Raking, pass by pass |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each step multiplies the weights so that one margin meets its target: area, then dwelling type, then tenure, then age of householder. Four steps make a pass. The program stopped at pass 14, when no weight changed by more than 1 part in 100 million. Every step below is a live formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Two of the 64 possible raking cells had no completes (C-MF and D-MF owners under 35). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass |   |   |   |   |   |   |   |   | 1 | 1 | 1 | 1 | 2 | 2 | 2 |
| Margin fitted |   |   |   |   |   |   |   |   | area | dwelling | tenure | age | area | dwelling | tenure |
| Raking cell | Stratum | Area | Dwelling type | Tenure | Age of householder | Completes | Starting sum of weights | Raking factor (last / start) | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Step 6 | Step 7 |
| A-SF Own Under 35 | A-SF | A | SF | Own | Under 35 | 11 | 1293 | 1.2848 | 1423.15 | 1339.3 | 1236.51 | 1533.02 | 1498.19 | 1570.74 | 1577.89 |
| A-SF Own 35 to 54 | A-SF | A | SF | Own | 35 to 54 | 66 | 7547.44 | 1.0121 | 8307.12 | 7817.67 | 7217.66 | 7255.9 | 7091.09 | 7434.46 | 7468.29 |
| A-SF Own 55 to 64 | A-SF | A | SF | Own | 55 to 64 | 45 | 5240.68 | 0.9814 | 5768.17 | 5428.32 | 5011.69 | 4945.56 | 4833.22 | 5067.26 | 5090.32 |
| A-SF Own 65 or older | A-SF | A | SF | Own | 65 or older | 99 | 11137.3 | 0.8648 | 12258.3 | 11536.1 | 10650.7 | 9409.13 | 9195.41 | 9640.68 | 9684.55 |
| A-SF Rent Under 35 | A-SF | A | SF | Rent | Under 35 | 16 | 2078.63 | 1.4786 | 2287.86 | 2153.06 | 2349.99 | 2913.5 | 2847.33 | 2985.2 | 2971.63 |
| A-SF Rent 35 to 54 | A-SF | A | SF | Rent | 35 to 54 | 41 | 5054.62 | 1.1647 | 5563.39 | 5235.59 | 5714.47 | 5744.75 | 5614.26 | 5886.12 | 5859.36 |
| A-SF Rent 55 to 64 | A-SF | A | SF | Rent | 55 to 64 | 13 | 1658.23 | 1.1293 | 1825.14 | 1717.6 | 1874.7 | 1849.97 | 1807.95 | 1895.49 | 1886.87 |
| A-SF Rent 65 or older | A-SF | A | SF | Rent | 65 or older | 18 | 2172.81 | 0.9952 | 2391.51 | 2250.61 | 2456.46 | 2170.11 | 2120.82 | 2223.51 | 2213.41 |
| A-MF Own Under 35 | A-MF | A | MF | Own | Under 35 | 6 | 326.442 | 1.3727 | 359.299 | 414.564 | 382.746 | 474.527 | 463.748 | 422.226 | 424.147 |
| A-MF Own 35 to 54 | A-MF | A | MF | Own | 35 to 54 | 13 | 741.111 | 1.0813 | 815.706 | 941.172 | 868.937 | 873.541 | 853.699 | 777.262 | 780.799 |
| A-MF Own 55 to 64 | A-MF | A | MF | Own | 55 to 64 | 18 | 1001.41 | 1.0485 | 1102.21 | 1271.74 | 1174.14 | 1158.64 | 1132.32 | 1030.94 | 1035.63 |
| A-MF Own 65 or older | A-MF | A | MF | Own | 65 or older | 23 | 1294.38 | 0.9239 | 1424.67 | 1643.8 | 1517.64 | 1340.73 | 1310.27 | 1192.96 | 1198.39 |
| A-MF Rent Under 35 | A-MF | A | MF | Rent | Under 35 | 70 | 4111.71 | 1.5797 | 4525.57 | 5221.65 | 5699.26 | 7065.91 | 6905.42 | 6287.13 | 6258.55 |
| A-MF Rent 35 to 54 | A-MF | A | MF | Rent | 35 to 54 | 97 | 5607.61 | 1.2444 | 6172.04 | 7121.38 | 7772.74 | 7813.92 | 7636.44 | 6952.7 | 6921.09 |
| A-MF Rent 55 to 64 | A-MF | A | MF | Rent | 55 to 64 | 46 | 2734.16 | 1.2066 | 3009.37 | 3472.25 | 3789.84 | 3739.83 | 3654.88 | 3327.64 | 3312.51 |
| A-MF Rent 65 or older | A-MF | A | MF | Rent | 65 or older | 48 | 2795.12 | 1.0632 | 3076.46 | 3549.66 | 3874.34 | 3422.7 | 3344.96 | 3045.46 | 3031.62 |
| B-SF Own Under 35 | B-SF | B | SF | Own | Under 35 | 13 | 1315.23 | 1.2772 | 1407.65 | 1324.71 | 1223.04 | 1516.32 | 1542.95 | 1617.66 | 1625.02 |
| B-SF Own 35 to 54 | B-SF | B | SF | Own | 35 to 54 | 72 | 7151.59 | 1.0061 | 7654.1 | 7203.12 | 6650.28 | 6685.52 | 6802.92 | 7132.34 | 7164.79 |
| B-SF Own 55 to 64 | B-SF | B | SF | Own | 55 to 64 | 59 | 5765.87 | 0.9755 | 6171.01 | 5807.41 | 5361.69 | 5290.94 | 5383.85 | 5644.55 | 5670.24 |
| B-SF Own 65 or older | B-SF | B | SF | Own | 65 or older | 103 | 10033 | 0.8596 | 10738 | 10105.3 | 9329.73 | 8242.16 | 8386.9 | 8793.02 | 8833.03 |
| B-SF Rent Under 35 | B-SF | B | SF | Rent | Under 35 | 23 | 2415.63 | 1.4697 | 2585.37 | 2433.04 | 2655.58 | 3292.37 | 3350.19 | 3512.41 | 3496.45 |
| B-SF Rent 35 to 54 | B-SF | B | SF | Rent | 35 to 54 | 27 | 2814.99 | 1.1578 | 3012.79 | 2835.28 | 3094.61 | 3111 | 3165.64 | 3318.93 | 3303.84 |
| B-SF Rent 55 to 64 | B-SF | B | SF | Rent | 55 to 64 | 13 | 1366.34 | 1.1226 | 1462.34 | 1376.18 | 1502.05 | 1482.23 | 1508.26 | 1581.3 | 1574.11 |
| B-SF Rent 65 or older | B-SF | B | SF | Rent | 65 or older | 20 | 2044.24 | 0.9892 | 2187.87 | 2058.97 | 2247.29 | 1985.32 | 2020.19 | 2118.01 | 2108.38 |
| B-MF Own Under 35 | B-MF | B | MF | Own | Under 35 | 1 | 57.6289 | 1.3645 | 61.6781 | 71.165 | 65.7031 | 81.4584 | 82.8888 | 75.4673 | 75.8107 |
| B-MF Own 35 to 54 | B-MF | B | MF | Own | 35 to 54 | 7 | 403.744 | 1.0749 | 432.113 | 498.578 | 460.312 | 462.751 | 470.877 | 428.716 | 430.667 |
| B-MF Own 55 to 64 | B-MF | B | MF | Own | 55 to 64 | 6 | 347.874 | 1.0422 | 372.318 | 429.585 | 396.614 | 391.38 | 398.253 | 362.595 | 364.245 |
| B-MF Own 65 or older | B-MF | B | MF | Own | 65 or older | 13 | 753.549 | 0.9184 | 806.497 | 930.546 | 859.126 | 758.978 | 772.306 | 703.157 | 706.356 |
| B-MF Rent Under 35 | B-MF | B | MF | Rent | Under 35 | 39 | 2280.74 | 1.5703 | 2440.99 | 2816.45 | 3074.05 | 3811.2 | 3878.13 | 3530.89 | 3514.84 |
| B-MF Rent 35 to 54 | B-MF | B | MF | Rent | 35 to 54 | 58 | 3385.85 | 1.237 | 3623.75 | 4181.13 | 4563.56 | 4587.74 | 4668.31 | 4250.32 | 4231 |
| B-MF Rent 55 to 64 | B-MF | B | MF | Rent | 55 to 64 | 20 | 1155.13 | 1.1994 | 1236.3 | 1426.46 | 1556.93 | 1536.38 | 1563.36 | 1423.39 | 1416.92 |
| B-MF Rent 65 or older | B-MF | B | MF | Rent | 65 or older | 24 | 1398.93 | 1.0569 | 1497.23 | 1727.52 | 1885.53 | 1665.73 | 1694.98 | 1543.22 | 1536.21 |
| C-SF Own Under 35 | C-SF | C | SF | Own | Under 35 | 18 | 872.67 | 1.2887 | 936.888 | 881.687 | 814.017 | 1009.21 | 1030.6 | 1080.5 | 1085.42 |
| C-SF Own 35 to 54 | C-SF | C | SF | Own | 35 to 54 | 72 | 3325.13 | 1.0152 | 3569.82 | 3359.49 | 3101.65 | 3118.08 | 3184.15 | 3338.34 | 3353.53 |
| C-SF Own 55 to 64 | C-SF | C | SF | Own | 55 to 64 | 64 | 3019.77 | 0.9843 | 3241.99 | 3050.97 | 2816.81 | 2779.64 | 2838.54 | 2975.99 | 2989.53 |
| C-SF Own 65 or older | C-SF | C | SF | Own | 65 or older | 147 | 6860.94 | 0.8674 | 7365.82 | 6931.83 | 6399.81 | 5653.78 | 5773.58 | 6053.15 | 6080.7 |
| C-SF Rent Under 35 | C-SF | C | SF | Rent | Under 35 | 26 | 1381.23 | 1.483 | 1482.87 | 1395.5 | 1523.14 | 1888.38 | 1928.39 | 2021.77 | 2012.58 |
| C-SF Rent 35 to 54 | C-SF | C | SF | Rent | 35 to 54 | 33 | 1642.77 | 1.1682 | 1763.66 | 1659.74 | 1811.55 | 1821.15 | 1859.74 | 1949.8 | 1940.93 |
| C-SF Rent 55 to 64 | C-SF | C | SF | Rent | 55 to 64 | 13 | 647.667 | 1.1327 | 695.328 | 654.359 | 714.211 | 704.786 | 719.72 | 754.571 | 751.141 |
| C-SF Rent 65 or older | C-SF | C | SF | Rent | 65 or older | 25 | 1273.31 | 0.9982 | 1367.01 | 1286.47 | 1404.14 | 1240.46 | 1266.74 | 1328.08 | 1322.04 |
| C-MF Own 35 to 54 | C-MF | C | MF | Own | 35 to 54 | 7 | 227.397 | 1.0846 | 244.131 | 281.681 | 260.062 | 261.44 | 266.98 | 243.075 | 244.181 |
| C-MF Own 55 to 64 | C-MF | C | MF | Own | 55 to 64 | 3 | 107.331 | 1.0516 | 115.229 | 132.953 | 122.749 | 121.129 | 123.695 | 112.62 | 113.132 |
| C-MF Own 65 or older | C-MF | C | MF | Own | 65 or older | 7 | 244.904 | 0.9267 | 262.926 | 303.368 | 280.084 | 247.435 | 252.678 | 230.054 | 231.101 |
| C-MF Rent Under 35 | C-MF | C | MF | Rent | Under 35 | 30 | 1149.63 | 1.5845 | 1234.23 | 1424.07 | 1554.32 | 1927.04 | 1967.87 | 1791.68 | 1783.53 |
| C-MF Rent 35 to 54 | C-MF | C | MF | Rent | 35 to 54 | 51 | 1949.89 | 1.2481 | 2093.38 | 2415.36 | 2636.29 | 2650.25 | 2706.41 | 2464.09 | 2452.89 |
| C-MF Rent 55 to 64 | C-MF | C | MF | Rent | 55 to 64 | 27 | 1049.03 | 1.2102 | 1126.22 | 1299.45 | 1418.31 | 1399.59 | 1429.24 | 1301.28 | 1295.36 |
| C-MF Rent 65 or older | C-MF | C | MF | Rent | 65 or older | 28 | 1034.38 | 1.0664 | 1110.5 | 1281.31 | 1398.5 | 1235.48 | 1261.66 | 1148.69 | 1143.47 |
| D-SF Own Under 35 | D-SF | D | SF | Own | Under 35 | 6 | 416.296 | 1.1567 | 407.283 | 383.286 | 353.869 | 438.725 | 440.123 | 461.436 | 463.535 |
| D-SF Own 35 to 54 | D-SF | D | SF | Own | 35 to 54 | 47 | 3135.64 | 0.9112 | 3067.75 | 2887 | 2665.42 | 2679.55 | 2688.09 | 2818.26 | 2831.08 |
| D-SF Own 55 to 64 | D-SF | D | SF | Own | 55 to 64 | 34 | 2327.53 | 0.8835 | 2277.14 | 2142.97 | 1978.5 | 1952.39 | 1958.61 | 2053.45 | 2062.8 |
| D-SF Own 65 or older | D-SF | D | SF | Own | 65 or older | 74 | 5188.33 | 0.7785 | 5076 | 4776.93 | 4410.3 | 3896.19 | 3908.61 | 4097.88 | 4116.52 |
| D-SF Rent Under 35 | D-SF | D | SF | Rent | Under 35 | 11 | 932.461 | 1.3311 | 912.273 | 858.522 | 937.048 | 1161.75 | 1165.45 | 1221.89 | 1216.33 |
| D-SF Rent 35 to 54 | D-SF | D | SF | Rent | 35 to 54 | 19 | 1571.86 | 1.0486 | 1537.83 | 1447.22 | 1579.59 | 1587.96 | 1593.02 | 1670.16 | 1662.57 |
| D-SF Rent 55 to 64 | D-SF | D | SF | Rent | 55 to 64 | 9 | 709.36 | 1.0167 | 694.002 | 653.112 | 712.849 | 703.442 | 705.685 | 739.856 | 736.493 |

… (9 more rows and more columns in the original file)

**Sheet: 10 Final weights**

| Trimming, rescaling and the final weight |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The raked weight is the weight after nonresponse adjustment times the raking factor. Raked weights above 2.5 times the median were cut to that value. All weights were then multiplied by one constant so that they sum to 151,830 households. Final weights were stored to four decimals. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trimming |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Median raked weight (average of the 1,012th and 1,013th of 2,024) |   |   |   |   |   |   | 67.0768 |   |   |   |   |   |   |   |   |
| Cap = 2.5 x median |   |   |   |   |   |   | 167.692 |   |   |   |   |   |   |   |   |
| Completes cut to the cap |   |   |   |   |   |   | 17 |   |   |   |   |   |   |   |   |
| Sum of weights after the cut |   |   |   |   |   |   | 151413 |   |   |   |   |   |   |   |   |
| Rescaling constant = 151,830 / sum after the cut |   |   |   |   |   |   | 1.0028 |   |   |   |   |   |   |   |   |
| Smallest final weight |   |   |   |   |   |   | 25.5241 |   |   |   |   |   |   |   |   |
| Median final weight |   |   |   |   |   |   | 67.2615 |   |   |   |   |   |   |   |   |
| Largest final weight |   |   |   |   |   |   | 168.154 |   |   |   |   |   |   |   |   |
| Sum of final weights |   |   |   |   |   |   | 151830 |   |   |   |   |   |   |   |   |
| Unequal weighting effect = n x sum of w squared / (sum of w) squared |   |   |   |   |   |   | 1.175 |   |   |   |   |   |   |   |   |
| Class | Stratum | Area | Dwelling type | kWh third | Tenure | Age of householder | Completes | Weight after nonresponse adjustment | Raking factor | Raked weight | Completes at or below this weight | After cap | Final weight | Sum, raked | Sum, final |
| 1 | A-SF | A | SF | 1 | Own | Under 35 | 2 | 134.872 | 1.2848 | 173.289 | 2009 | 167.692 | 168.154 | 346.579 | 336.308 |
| 2 | A-SF | A | SF | 1 | Own | 35 to 54 | 13 | 134.872 | 1.0121 | 136.505 | 1925 | 136.505 | 136.881 | 1774.57 | 1779.46 |
| 3 | A-SF | A | SF | 1 | Own | 55 to 64 | 13 | 134.872 | 0.9814 | 132.359 | 1898 | 132.359 | 132.723 | 1720.66 | 1725.4 |
| 4 | A-SF | A | SF | 1 | Own | 65 or older | 14 | 134.872 | 0.8648 | 116.634 | 1789 | 116.634 | 116.956 | 1632.88 | 1637.38 |
| 5 | A-SF | A | SF | 1 | Rent | Under 35 | 12 | 134.872 | 1.4786 | 199.418 | 2024 | 167.692 | 168.154 | 2393.02 | 2017.85 |
| 6 | A-SF | A | SF | 1 | Rent | 35 to 54 | 15 | 134.872 | 1.1647 | 157.088 | 1991 | 157.088 | 157.52 | 2356.32 | 2362.81 |
| 7 | A-SF | A | SF | 1 | Rent | 55 to 64 | 8 | 134.872 | 1.1293 | 152.316 | 1970 | 152.316 | 152.736 | 1218.53 | 1221.88 |
| 8 | A-SF | A | SF | 1 | Rent | 65 or older | 8 | 134.872 | 0.9952 | 134.22 | 1906 | 134.22 | 134.59 | 1073.76 | 1076.72 |
| 9 | A-SF | A | SF | 2 | Own | Under 35 | 6 | 119.085 | 1.2848 | 153.006 | 1976 | 153.006 | 153.428 | 918.037 | 920.566 |
| 10 | A-SF | A | SF | 2 | Own | 35 to 54 | 21 | 119.085 | 1.0121 | 120.528 | 1851 | 120.528 | 120.86 | 2531.08 | 2538.05 |
| 11 | A-SF | A | SF | 2 | Own | 55 to 64 | 12 | 119.085 | 0.9814 | 116.867 | 1801 | 116.867 | 117.188 | 1402.4 | 1406.26 |
| 12 | A-SF | A | SF | 2 | Own | 65 or older | 31 | 119.085 | 0.8648 | 102.983 | 1672 | 102.983 | 103.266 | 3192.46 | 3201.25 |
| 13 | A-SF | A | SF | 2 | Rent | Under 35 | 3 | 119.085 | 1.4786 | 176.077 | 2012 | 167.692 | 168.154 | 528.23 | 504.461 |
| 14 | A-SF | A | SF | 2 | Rent | 35 to 54 | 22 | 119.085 | 1.1647 | 138.701 | 1951 | 138.701 | 139.083 | 3051.42 | 3059.83 |
| 15 | A-SF | A | SF | 2 | Rent | 55 to 64 | 4 | 119.085 | 1.1293 | 134.488 | 1910 | 134.488 | 134.858 | 537.951 | 539.433 |
| 16 | A-SF | A | SF | 2 | Rent | 65 or older | 4 | 119.085 | 0.9952 | 118.51 | 1826 | 118.51 | 118.837 | 474.041 | 475.347 |
| 17 | A-SF | A | SF | 3 | Own | Under 35 | 3 | 102.916 | 1.2848 | 132.231 | 1885 | 132.231 | 132.595 | 396.694 | 397.786 |
| 18 | A-SF | A | SF | 3 | Own | 35 to 54 | 32 | 102.916 | 1.0121 | 104.163 | 1705 | 104.163 | 104.45 | 3333.21 | 3342.39 |
| 19 | A-SF | A | SF | 3 | Own | 55 to 64 | 20 | 102.916 | 0.9814 | 100.999 | 1602 | 100.999 | 101.277 | 2019.97 | 2025.54 |
| 20 | A-SF | A | SF | 3 | Own | 65 or older | 54 | 102.916 | 0.8648 | 88.9997 | 1436 | 88.9997 | 89.2448 | 4805.98 | 4819.22 |
| 21 | A-SF | A | SF | 3 | Rent | Under 35 | 1 | 102.916 | 1.4786 | 152.169 | 1962 | 152.169 | 152.588 | 152.169 | 152.588 |
| 22 | A-SF | A | SF | 3 | Rent | 35 to 54 | 4 | 102.916 | 1.1647 | 119.868 | 1830 | 119.868 | 120.199 | 479.474 | 480.794 |
| 23 | A-SF | A | SF | 3 | Rent | 55 to 64 | 1 | 102.916 | 1.1293 | 116.227 | 1775 | 116.227 | 116.547 | 116.227 | 116.547 |
| 24 | A-SF | A | SF | 3 | Rent | 65 or older | 6 | 102.916 | 0.9952 | 102.419 | 1641 | 102.419 | 102.701 | 614.515 | 616.207 |
| 25 | A-MF | A | MF | 1 | Own | 35 to 54 | 2 | 68.4408 | 1.0813 | 74.0084 | 1161 | 74.0084 | 74.2123 | 148.017 | 148.425 |
| 26 | A-MF | A | MF | 1 | Own | 55 to 64 | 1 | 68.4408 | 1.0485 | 71.7603 | 1121 | 71.7603 | 71.958 | 71.7603 | 71.958 |
| 27 | A-MF | A | MF | 1 | Own | 65 or older | 2 | 68.4408 | 0.9239 | 63.235 | 902 | 63.235 | 63.4092 | 126.47 | 126.818 |
| 28 | A-MF | A | MF | 1 | Rent | Under 35 | 23 | 68.4408 | 1.5797 | 108.117 | 1751 | 108.117 | 108.415 | 2486.7 | 2493.55 |
| 29 | A-MF | A | MF | 1 | Rent | 35 to 54 | 25 | 68.4408 | 1.2444 | 85.1675 | 1315 | 85.1675 | 85.4021 | 2129.19 | 2135.05 |
| 30 | A-MF | A | MF | 1 | Rent | 55 to 64 | 16 | 68.4408 | 1.2066 | 82.5804 | 1258 | 82.5804 | 82.8078 | 1321.29 | 1324.92 |
| 31 | A-MF | A | MF | 1 | Rent | 65 or older | 13 | 68.4408 | 1.0632 | 72.7696 | 1134 | 72.7696 | 72.97 | 946.005 | 948.61 |
| 32 | A-MF | A | MF | 2 | Own | Under 35 | 3 | 53.2565 | 1.3727 | 73.1073 | 1137 | 73.1073 | 73.3086 | 219.322 | 219.926 |
| 33 | A-MF | A | MF | 2 | Own | 35 to 54 | 3 | 53.2565 | 1.0813 | 57.5889 | 783 | 57.5889 | 57.7475 | 172.767 | 173.243 |
| 34 | A-MF | A | MF | 2 | Own | 55 to 64 | 5 | 53.2565 | 1.0485 | 55.8395 | 720 | 55.8395 | 55.9933 | 279.198 | 279.966 |
| 35 | A-MF | A | MF | 2 | Own | 65 or older | 4 | 53.2565 | 0.9239 | 49.2056 | 492 | 49.2056 | 49.3412 | 196.822 | 197.365 |
| 36 | A-MF | A | MF | 2 | Rent | Under 35 | 32 | 53.2565 | 1.5797 | 84.1304 | 1290 | 84.1304 | 84.3622 | 2692.17 | 2699.59 |
| 37 | A-MF | A | MF | 2 | Rent | 35 to 54 | 45 | 53.2565 | 1.2444 | 66.2722 | 989 | 66.2722 | 66.4547 | 2982.25 | 2990.46 |
| 38 | A-MF | A | MF | 2 | Rent | 55 to 64 | 12 | 53.2565 | 1.2066 | 64.259 | 924 | 64.259 | 64.436 | 771.109 | 773.232 |
| 39 | A-MF | A | MF | 2 | Rent | 65 or older | 17 | 53.2565 | 1.0632 | 56.6249 | 764 | 56.6249 | 56.7809 | 962.623 | 965.275 |
| 40 | A-MF | A | MF | 3 | Own | Under 35 | 3 | 55.5575 | 1.3727 | 76.2659 | 1166 | 76.2659 | 76.476 | 228.798 | 229.428 |
| 41 | A-MF | A | MF | 3 | Own | 35 to 54 | 8 | 55.5575 | 1.0813 | 60.077 | 854 | 60.077 | 60.2425 | 480.616 | 481.94 |
| 42 | A-MF | A | MF | 3 | Own | 55 to 64 | 12 | 55.5575 | 1.0485 | 58.2521 | 804 | 58.2521 | 58.4126 | 699.025 | 700.951 |
| 43 | A-MF | A | MF | 3 | Own | 65 or older | 17 | 55.5575 | 0.9239 | 51.3316 | 575 | 51.3316 | 51.473 | 872.637 | 875.041 |
| 44 | A-MF | A | MF | 3 | Rent | Under 35 | 15 | 55.5575 | 1.5797 | 87.7653 | 1382 | 87.7653 | 88.0071 | 1316.48 | 1320.11 |
| 45 | A-MF | A | MF | 3 | Rent | 35 to 54 | 27 | 55.5575 | 1.2444 | 69.1355 | 1066 | 69.1355 | 69.3259 | 1866.66 | 1871.8 |
| 46 | A-MF | A | MF | 3 | Rent | 55 to 64 | 18 | 55.5575 | 1.2066 | 67.0354 | 1012 | 67.0354 | 67.22 | 1206.64 | 1209.96 |

… (129 more rows and more columns in the original file)

**Sheet: 11 Estimates**

| Topline estimates, rebuilt from the final weights |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Estimate = sum of final weights of completes answering Yes / sum of final weights of completes with an answer. Missing answers are left out. Households = estimate x 151,830, rounded to the nearest 100. |   |   |   |   |   |   |   |   |   |
| Margin of error (95 percent) with weighting = 1.96 x square root of \[effect x p x (1 - p) / answers\]. The effect is worked out for the completes that answered the item. It allows for unequal final weights. It does not allow for the follow-up sample (see sheet 16). |   |   |   |   |   |   |   |   |   |
| Table A. Summary |   |   |   |   |   |   |   |   |   |
| Measure | Item | Answers | Missing | Estimate | Households | Households, rounded | Weighting effect | Margin, simple random sample | Margin, with weighting |
| Own a generator in working order | Q22 | 2004 | 20 | 0.4018 | 60999.2 | 61000 | 1.1748 | 0.0215 | 0.0233 |
| Have someone who depends on plug-in medical equipment | Q27 | 1995 | 29 | 0.1235 | 18754.8 | 18800 | 1.1741 | 0.0144 | 0.0156 |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | 1998 | 26 | 0.3372 | 51201.3 | 51200 | 1.1753 | 0.0207 | 0.0225 |
| Cool mainly with a central system | Q11 | 2012 | 12 | 0.82 | 124508 | 124500 | 1.175 | 0.0168 | 0.0182 |
| Have a connected thermostat | Q14 | 1995 | 29 | 0.3016 | 45791.3 | 45800 | 1.1761 | 0.0201 | 0.0218 |
| Likely to evacuate for a Category 3 or stronger hurricane | Q29 | 1979 | 45 | 0.6142 | n/a | n/a | 1.1727 | 0.0214 | 0.0232 |
| Table B. Margin of error for a 50 percent estimate from all completes |   |   |   |   |   |   |   |   |   |
| Completes (n) | 2024 |   |   |   |   |   |   |   |   |
| Simple random sample: 1.96 x square root of (0.25 / n). This is the ±2.2 points in the topline | 0.0218 |   |   |   |   |   |   |   |   |
| Unequal weighting effect of the final weights | 1.175 |   |   |   |   |   |   |   |   |
| With the weighting effect | 0.0236 |   |   |   |   |   |   |   |   |
| Table C. Sums behind each estimate, by stratum |   |   |   |   |   |   |   |   |   |
| Measure | Item | Stratum | Answers | Answered Yes | Sum of weights, answers | Sum of weights, Yes | Sum of squared weights, answers | Estimate |   |
| Own a generator in working order | Q22 | A-SF | 305 | 152 | 36268.6 | 17620.8 | 4,480,149.65 | 0.4858 |   |
| Own a generator in working order | Q22 | A-MF | 317 | 82 | 23024.5 | 5744.98 | 1,741,632.77 | 0.2495 |   |
| Own a generator in working order | Q22 | B-SF | 328 | 160 | 33364.5 | 15860 | 3,528,939.36 | 0.4754 |   |
| Own a generator in working order | Q22 | B-MF | 167 | 38 | 12162.9 | 2643.94 | 910313 | 0.2174 |   |
| Own a generator in working order | Q22 | C-SF | 392 | 192 | 19171.8 | 9265.43 | 986970 | 0.4833 |   |
| Own a generator in working order | Q22 | C-MF | 151 | 32 | 7157.1 | 1504.39 | 353379 | 0.2102 |   |
| Own a generator in working order | Q22 | D-SF | 203 | 99 | 13305.9 | 6342.67 | 989526 | 0.4767 |   |
| Own a generator in working order | Q22 | D-MF | 141 | 34 | 5881.19 | 1416.94 | 257911 | 0.2409 |   |
| Own a generator in working order | Q22 | All | 2004 | 789 | 150336 | 60399.2 | 13,248,821.85 | 0.4018 |   |
| Have someone who depends on plug-in medical equipment | Q27 | A-SF | 305 | 31 | 36249.6 | 3703.15 | 4,475,575.34 | 0.1022 |   |
| Have someone who depends on plug-in medical equipment | Q27 | A-MF | 319 | 50 | 23157.6 | 3501.71 | 1,750,791.43 | 0.1512 |   |
| Have someone who depends on plug-in medical equipment | Q27 | B-SF | 324 | 34 | 33002.8 | 3396.98 | 3,496,555.72 | 0.1029 |   |
| Have someone who depends on plug-in medical equipment | Q27 | B-MF | 167 | 27 | 12181.2 | 1882.29 | 912600 | 0.1545 |   |
| Have someone who depends on plug-in medical equipment | Q27 | C-SF | 390 | 47 | 19067.9 | 2236.1 | 980473 | 0.1173 |   |
| Have someone who depends on plug-in medical equipment | Q27 | C-MF | 151 | 31 | 7149.31 | 1436.81 | 352666 | 0.201 |   |
| Have someone who depends on plug-in medical equipment | Q27 | D-SF | 202 | 21 | 13224.3 | 1322.11 | 982210 | 0.1 |   |
| Have someone who depends on plug-in medical equipment | Q27 | D-MF | 137 | 24 | 5759.01 | 1023.91 | 254159 | 0.1778 |   |
| Have someone who depends on plug-in medical equipment | Q27 | All | 1995 | 265 | 149792 | 18503.1 | 13,205,030.26 | 0.1235 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | A-SF | 304 | 95 | 36185 | 11338.7 | 4,474,153.18 | 0.3134 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | A-MF | 317 | 107 | 23016.2 | 7777.66 | 1,740,558.15 | 0.3379 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | B-SF | 327 | 118 | 33295.5 | 11956.1 | 3,524,772.92 | 0.3591 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | B-MF | 165 | 57 | 12025.3 | 4208.4 | 899939 | 0.35 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | C-SF | 394 | 147 | 19186.5 | 6804.97 | 981771 | 0.3547 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | C-MF | 149 | 52 | 7052.64 | 2318.53 | 348053 | 0.3287 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | D-SF | 202 | 64 | 13293.9 | 4343.41 | 992095 | 0.3267 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | D-MF | 140 | 44 | 5843.49 | 1802.24 | 256490 | 0.3084 |   |
| Lost power for 24 hours or more since June 1, 2025 | Q19 | All | 1998 | 684 | 149899 | 50550 | 13,217,832.48 | 0.3372 |   |
| Cool mainly with a central system | Q11 | A-SF | 307 | 263 | 36546 | 31182.9 | 4,519,609.48 | 0.8533 |   |
| Cool mainly with a central system | Q11 | A-MF | 320 | 253 | 23244.6 | 18374.6 | 1,757,981.52 | 0.7905 |   |
| Cool mainly with a central system | Q11 | B-SF | 329 | 280 | 33472.7 | 28167.2 | 3,540,823.30 | 0.8415 |   |
| Cool mainly with a central system | Q11 | B-MF | 168 | 132 | 12234.4 | 9594.31 | 915422 | 0.7842 |   |
| Cool mainly with a central system | Q11 | C-SF | 395 | 320 | 19315.4 | 15440.8 | 994053 | 0.7994 |   |
| Cool mainly with a central system | Q11 | C-MF | 152 | 115 | 7166.96 | 5322.69 | 351864 | 0.7427 |   |
| Cool mainly with a central system | Q11 | D-SF | 201 | 175 | 13242.1 | 11267.3 | 989401 | 0.8509 |   |
| Cool mainly with a central system | Q11 | D-MF | 140 | 109 | 5825.17 | 4516.5 | 254774 | 0.7753 |   |
| Cool mainly with a central system | Q11 | All | 2012 | 1647 | 151047 | 123866 | 13,323,928.53 | 0.82 |   |
| Have a connected thermostat | Q14 | A-SF | 307 | 119 | 36547.6 | 13987.7 | 4,519,998.52 | 0.3827 |   |
| Have a connected thermostat | Q14 | A-MF | 312 | 79 | 22596.1 | 5645.43 | 1,703,406.30 | 0.2498 |   |
| Have a connected thermostat | Q14 | B-SF | 325 | 97 | 33017.5 | 9932.81 | 3,486,561.92 | 0.3008 |   |
| Have a connected thermostat | Q14 | B-MF | 165 | 39 | 12011.1 | 2826.61 | 898391 | 0.2353 |   |
| Have a connected thermostat | Q14 | C-SF | 394 | 120 | 19247.9 | 5754.12 | 989622 | 0.2989 |   |
| Have a connected thermostat | Q14 | C-MF | 149 | 30 | 6998.59 | 1388.07 | 342326 | 0.1983 |   |

… (12 more rows in the original file)

… (6 more sheets in the original file: 12 Q22 wording, 13 Check factors, 14 Check A raking, 15 Check B raking, 16 Check results, 17 Topline trace)

## Appendix\_C\_REUS2026\_Methodology.docx

[Open the file](output/Appendix_C_REUS2026_Methodology.docx) · Word document, 345 KB

**Methodology of the Residential End-Use & Storm Readiness Survey (REUS 2026)**

Pontchartrain Light & Power, Customer Research & Load Analytics. June 2026. The sample and weighting tables behind this appendix are in the workbook Appendix C1.

**Contents**

C.1 The survey at a glance 1

C.2 Who the survey covers 2

C.3 How the sample was drawn 3

C.4 How the questionnaire was developed 4

C.5 How the data were collected 8

C.6 How the weights were made 11

C.7 The topline figures and their precision 14

C.8 Where the survey departed from its plan 15

Attachment: questionnaire wording 16

#### C.1 The survey at a glance

In spring 2026 Pontchartrain Light & Power (PL&P) asked a sample of New Orleans households what electrical equipment they use and how they prepare for storms. The survey replaces one done in 2019. Its results have three uses: the residential end-use forecast in this Integrated Resource Plan, the study of demand-side management potential, and planning for customers who depend on powered medical equipment.

This appendix describes the survey as it was carried out. It gives the reason for each decision where the project records state one, and says so where they do not. A “complete” means a questionnaire that was counted: 1,977 finished questionnaires and 47 partly finished ones with at least 80 percent of the items answered.

Table C-1. Key facts

| **Item**             | **REUS 2026**                                                                                             |
|----------------------|-----------------------------------------------------------------------------------------------------------|
| Population           | Occupied households in PL&P’s New Orleans service territory, about 151,830                                |
| Source of the sample | 147,599 residential customer accounts (the sampling frame)                                                |
| Sample               | 11,200 accounts drawn at random in eight strata; 9,340 released and contacted                             |
| Completes            | 2,024: web 764, paper 683, in person 577                                                                  |
| Languages            | Web and paper: English, Spanish, Vietnamese. In person: English and Spanish only                          |
| Dates                | First mailing 19 February 2026; last in-person interview 24 May; last day for any form 29 May             |
| Response rate        | 24.2% unweighted (AAPOR Response Rate 4), as in the topline; 40.8% when weighted for the follow-up sample |
| Weights              | One weight per complete, four steps, summing to 151,830 households                                        |
| Margin of error      | ±2.2 points in the topline, for a simple random sample; ±2.4 points once unequal weights are counted      |

[TABLE]

#### C.2 Who the survey covers

##### C.2.1 From customer accounts to the sampling frame

The survey aims to describe every occupied household in the New Orleans service territory. No list of households exists, so PL&P used its list of residential customer accounts, extracted on 12 January 2026. After the removals in Table C-2, each account left on the list stands for one metered dwelling. That list is the sampling frame.

Table C-2. From the customer extract to the frame

| **Step**                                       | **Accounts** | **Reason for removal**                                     |
|------------------------------------------------|--------------|------------------------------------------------------------|
| Active residential accounts in the extract     | 156,204      |                                                            |
| Meters that do not serve a dwelling            | 3,118        | Garages, boat houses and common areas are not homes        |
| Second meter at the same dwelling              | 1,964        | A home with two meters would have two chances of selection |
| Temporary and construction service             | 642          | No household is served                                     |
| PL&P employees, directors and their households | 1,204        | Reason not recorded                                        |
| Do-not-contact list or litigation hold         | 1,377        | Not to be contacted                                        |
| Accounts used in the web pilot                 | 300          | Already asked the questions                                |
| **Sampling frame**                             | **147,599**  |                                                            |

The last three removals took out real homes: 2,881 accounts, or 1.9 percent of the accounts that serve a dwelling. The survey cannot show how those homes differ from the rest.

An active account does not prove that someone lives at the address. In 2019 about 5 percent of accounts in buildings of 1 to 2 units and 9 percent in larger buildings turned out to be vacant. Vacant homes could not be spotted in advance, so they stayed in the frame and were identified during data collection.

##### C.2.2 Households the frame leaves out

Some apartment buildings have one master meter. The owner is billed on a commercial account, so the tenants are not in the residential list. Billing records show 188 such accounts with 10,940 occupied apartments, all in buildings of three or more units. None of them could be selected.

Table C-3. Households with no chance of selection

| **Area**                                 | **Occupied households** | **Master-metered apartments** | **Share not covered** |
|------------------------------------------|-------------------------|-------------------------------|-----------------------|
| A Uptown/Central City/CBD                | 60,310                  | 5,212                         | 8.6%                  |
| B Lakefront/Gentilly/Mid-City            | 45,690                  | 2,488                         | 5.4%                  |
| C New Orleans East                       | 26,610                  | 1,946                         | 7.3%                  |
| D Algiers/West Bank                      | 19,220                  | 1,294                         | 6.7%                  |
| **All households**                       | **151,830**             | **10,940**                    | **7.2%**              |
| Of which in buildings of 3 or more units | 48,520                  | 10,940                        | 22.5%                 |

Occupied households: American Community Survey (ACS), 2020-2024 five-year estimates.

The household totals used in weighting do include these apartments. In effect, the survey’s answers from separately metered apartments are stretched to speak for master-metered ones. The survey holds no information on whether the two groups are alike. The topline statement that results “represent all 151,830 households” rests on that assumption.

The frame otherwise matches the census total closely. The occupied share of the frame (an estimated 138,900 homes), the master-metered apartments and the 2,881 removed accounts add to about 152,700, within 1 percent of 151,830 (Appendix C1, sheet 2).

#### C.3 How the sample was drawn

##### C.3.1 Strata and sampling rates

The frame was split into eight groups, called strata: four planning areas, each divided by type of building. “SF” means 1 to 2 units in the building, which includes shotgun doubles. “MF” means 3 or more units. A separate random sample was drawn in each stratum. The areas are PL&P’s planning areas, so that results line up with the rest of the plan.

**Why the rates differ.** Apartments and both strata in New Orleans East were sampled at higher rates so that each could be reported separately. An account in C-MF was more than four times as likely to be released as one in A-SF. The base weight (section C.6.1) corrects for this. The survey was not designed to give results for any area smaller than a stratum.

**How accounts were picked.** Within each stratum, accounts were sorted by ZIP code and then by annual electricity use, and every so-many-th account was taken from a random starting point. This spreads the sample across neighborhoods and levels of use. The average use of the sampled accounts was within 1.1 percent of the frame average in every stratum.

Table C-4. Frame, sample and base weight by stratum

| **Stratum** | **Frame count** | **Drawn**  | **Release 1 (19 Feb)** | **Release 2 (16 Mar)** | **Released in all** | **Base weight** |
|-------------|-----------------|------------|------------------------|------------------------|---------------------|-----------------|
| A-SF        | 37,412          | 2,000      | 1,400                  | 0                      | 1,400               | 26.72           |
| A-MF        | 19,866          | 1,600      | 1,120                  | 480                    | 1,600               | 12.42           |
| B-SF        | 33,958          | 1,800      | 1,260                  | 0                      | 1,260               | 26.95           |
| B-MF        | 10,247          | 1,200      | 840                    | 0                      | 840                 | 12.20           |
| C-SF        | 19,574          | 1,600      | 1,120                  | 480                    | 1,600               | 12.23           |
| C-MF        | 6,183           | 1,000      | 700                    | 300                    | 1,000               | 6.18            |
| D-SF        | 15,021          | 1,200      | 840                    | 0                      | 840                 | 17.88           |
| D-MF        | 5,338           | 800        | 560                    | 240                    | 800                 | 6.67            |
| **Total**   | **147,599**     | **11,200** | **7,840**              | **1,500**              | **9,340**           |                 |

A Uptown/Central City/CBD; B Lakefront/Gentilly/Mid-City; C New Orleans East; D Algiers/West Bank. Base weight = frame count / accounts released.

##### C.3.2 Two releases

The 11,200 accounts were dealt into 20 equal parts per stratum, called replicates. Each replicate is a small random sample in its own right, so any number of them can be used without harming the design. Replicates 1 to 14 were released at launch. Replicates 15 to 20 were held in reserve.

On 11 March 2026 the reserve was opened in four strata: A-MF, C-SF, C-MF and D-MF. **Reason:** web returns were running behind in the apartments outside area B and in both New Orleans East strata. The plan had been to open the reserve everywhere or not at all. Opening it in four strata changed the chance of selection there, and the base weights take that into account. The reserve accounts in the other four strata were never contacted.

##### C.3.3 Who in the household was asked

One questionnaire was accepted per home. It was to be filled in by the adult, age 18 or older, who knows the most about the home’s energy use. No adult was picked at random. Section C.4.4 gives the reason and what it means for the evacuation question.

#### C.4 How the questionnaire was developed

##### C.4.1 Steps and versions

The 2019 questionnaire was the starting point. An internal working group cut it from 58 items to 31 and drafted new storm items. The storm-readiness questions were added at the request of Emergency Operations after the 2024 and 2025 storm seasons. The final questionnaire has 35 numbered questions. The records do not list the items in every early version, so the step from the first counts to 35 cannot be traced item by item.

Table C-5. Questionnaire versions

| **Version** | **Date**         | **Used for**                                                                                                     |
|-------------|------------------|------------------------------------------------------------------------------------------------------------------|
| 1.0         | 17 October 2025  | First round of cognitive interviews                                                                              |
| 2.0         | 21 November 2025 | Second round of cognitive interviews                                                                             |
| 2.1         | 19 December 2025 | Programming and translation                                                                                      |
| 2.2         | 14 January 2026  | Web pilot, 26 January to 8 February 2026                                                                         |
| 2.3         | 13 February 2026 | Launch on 19 February; all paper forms                                                                           |
| 2.4         | 2 March 2026     | Q22 and Q23 reworded; web from 4 March (English, Spanish) or 20 March (Vietnamese), and all in-person interviews |

##### C.4.2 Cognitive interviews

In a cognitive interview a person fills in the draft questionnaire while thinking aloud, and an interviewer asks how each question was understood. Two rounds were held: 10 people in English (20 to 31 October 2025), then 12 people (1 to 12 December 2025), six in English and six in Spanish. Participants were chosen to vary in tenure, age, dwelling type and outage experience, and were paid \$60. Groups this small show that a problem exists, not how common it is.

Table C-6. What testing found and what changed

| **Question**          | **What was found**                                                                   | **What was done**                                                                                             |
|-----------------------|--------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Q1, Q2 Occupancy      | Three of 10 stumbled on “premises”                                                   | “Home” used instead                                                                                           |
| Q6 Year built         | Renters guessed                                                                      | Ranges and “Don’t know” added                                                                                 |
| Q11 Main cooling      | “Heat pump” not understood; two people with ducted heat pumps chose “something else” | Ducts described instead. All 12 in round 2 answered correctly                                                 |
| Q14 Thermostat        | Four of 10 read “smart thermostat” as any digital model                              | Described by what it does. Worked for 11 of 12                                                                |
| Q19 Long outage       | “Past 12 months” drew in the 2024 storm season for 3 of 10                           | Anchored to 1 June 2025. Spanish text uses “apagón”, because “corte de luz” suggested a cutoff for nonpayment |
| Generator fuel cost   | Nobody could answer without guessing                                                 | Deleted                                                                                                       |
| Q27 Medical equipment | People counted blood pressure cuffs and glucose meters                               | Examples added; small-battery devices excluded. All 12 applied it correctly                                   |
| Q29 Evacuation        | “Major hurricane” meant different things                                             | “Category 3 or stronger” used. See also section C.4.4                                                         |
| Q33 Income            | Two people refused                                                                   | Two-range follow-up considered and not adopted: it adds a screen, and few refusals were expected              |
| Who answers           | Six of 10 misapplied or said they would ignore the “next birthday” rule              | Changed to the adult who knows most about energy use                                                          |

In round 2 one person of 12 answered Yes to the generator question (Q22) because of a battery power station. No change was made then; the advice was to watch the answers in the pilot. The records do not show that this was done. The paper layout was not tested.

##### C.4.3 Web pilot

The pilot ran from 26 January to 8 February 2026, on the web only, in English and Spanish. It used 300 accounts drawn apart from the main sample. There were 61 completes, with a median time of 14 minutes against a target of 15. Three changes followed. “One side of a double, or a townhouse” was added to the building question (Q4), because 9 of the 61 had typed “double” under “Something else”. “A public cooling or resilience center” was added to Q21. The length limit for the open question Q30 was cut to save time.

##### C.4.4 Who answers, and the evacuation question (Q29)

The first version asked for the adult with the next birthday. That is a common way to pick one adult at random. In testing, six of 10 people misapplied it or said they would ignore it. Three said the person it pointed to would not know the equipment in the home. Most questions are about the home, so the rule was changed to the adult who knows most about its energy use.

Most of the survey gains from this. Q29 does not, because it asks how likely “you personally” would be to evacuate. With no random choice of adult, and no weight for persons, the answers cannot be projected to all adults. **The 61.4 percent should be read as the share of households whose responding adult says he or she is very or somewhat likely to evacuate.** The topline wording, “six in ten New Orleans adults”, goes further than the survey supports.

A second point concerns the answer choices. In round 2, seven of 12 people said it would depend on the storm’s track, and five of the seven picked “Somewhat likely” only because nothing else fit. A fifth answer, “It would depend on the storm’s track”, was recommended, and the project’s change record shows it as adopted in version 2.1. Yet the final questionnaire text for web and tablet and the printed English form both show only four answers. The records do not explain the difference. This appendix treats Q29 as a four-answer question. The 61.4 percent may therefore include people who would have said “it depends”, and the survey cannot say how many.

##### C.4.5 The generator question (Q22) changed during data collection

Q22 was reworded less than two weeks after the survey began. The survey opened with the first wording below.

| **First wording (version 2.3)**                                                                                     | **Second wording (version 2.4)**                                                                                                                                                                                                                          |
|---------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “Does your home have a backup source of electricity that you can use when the power goes out, such as a generator?” | “Does your household own a generator in working order that runs on gasoline, natural gas, propane or diesel? Count portable and whole-house (standby) generators. Do not count battery packs, portable power stations, solar equipment or car inverters.” |

**Reason.** Between 22 February and 1 March, 19 people typed comments into the web survey saying they had answered Yes for a battery power station, solar equipment or a car inverter. The new wording names the fuels and says what not to count. Q23, on fuel type, was changed to match. The new wording was not tested with members of the public. It was read to six people in the office, and all six understood it as intended. The records do not say how the Spanish version of the new text was reviewed.

**Who answered which wording.** A web session keeps the version it was opened with, so web completes are assigned by the time they were opened. All paper forms had been printed in one run, finished on 24 February, and were mailed with the first wording. The records hold the English form only; the Spanish and Vietnamese forms came from the same run.

Table C-7. Q22 by wording and mode, final weights

| **Mode**          | **Wording** | **Completes** | **Answers** | **Answered Yes** | **Margin (points)** |
|-------------------|-------------|---------------|-------------|------------------|---------------------|
| Web               | First       | 314           | 312         | 50.1%            | ±6.0                |
| Paper             | First       | 683           | 677         | 53.0%            | ±4.1                |
| Web               | Second      | 450           | 444         | 37.9%            | ±4.9                |
| In person         | Second      | 577           | 571         | 20.5%            | ±3.6                |
| **All**           | **First**   | **997**       | **989**     | **52.1%**        | **±3.4**            |
| **All**           | **Second**  | **1,027**     | **1,015**   | **28.3%**        | **±3.0**            |
| **All (topline)** | **Both**    | **2,024**     | **2,004**   | **40.2%**        | **±2.3**            |

Figure C-1. Share answering Yes to Q22, by mode and wording

(picture: Bar chart. Weighted percent answering Yes to Q22: paper first wording 53.0, web first wording 50.1, web second wording 37.9, in person second wording 20.5. The topline figure is 40.2.)

Lines on the bars show 95 percent margins of error. Among web respondents, the share saying Yes fell by 12 points (±8) when the wording changed. It is 10 points (±8) after allowing for differences in stratum, electricity use, tenure, age and language. None of the other five topline items, whose wording did not change, moved by more than its margin of error between the same two groups (Appendix C1, sheet 12). The wording is the likely main cause.

**What this means.** The topline prints the second wording beside 40.2 percent and 61,000 households. But 49 percent of completes (997 of 2,024) never saw that wording. The 28.3 percent among those who did is not a replacement, because it leaves out everyone who answered on paper and leans on the in-person interviews. The survey gives a range of answers by mode and wording. It does not give one estimate of fuel-burning generator ownership for all households.

##### C.4.6 Translation

**Spanish.** Two translators worked independently, met to review both versions, and the questionnaire lead settled the differences. This was finished on 9 January 2026. A Spanish text of version 2.0 had been tested in six cognitive interviews, and the Spanish web version was part of the pilot.

**Vietnamese.** One agency translator produced the text. It was translated back into English and compared, and one community partner read it through. The plan had called for the same process as Spanish. Four Vietnamese cognitive interviews were arranged; all four were cancelled and could not be rescheduled. The pilot did not include Vietnamese. The Vietnamese questionnaire therefore went into use without being tested with respondents. Forty completes were in Vietnamese, too few to report separately.

#### C.5 How the data were collected

Homes were first asked to answer on the web, then offered a paper form. A sample of those that had still not answered was visited by interviewers. Figure C-2 shows the timing, and Figure C-3 shows how the accounts moved through these stages.

Figure C-2. Data collection calendar and Q22 wording, 2026

(picture: Calendar of data collection, 19 February to 29 May 2026, by mode, showing when each wording of Q22 was in use and the dates of the four mailings in each release.)

##### C.5.1 Mailings and payments

Table C-8. Mailings

| **Mailing** | **Content**                                                                     | **Release 1** | **Pieces** | **Release 2** | **Pieces** |
|-------------|---------------------------------------------------------------------------------|---------------|------------|---------------|------------|
| 1           | Letter, web link and access code, \$2 in cash, insert in Spanish and Vietnamese | 19 Feb        | 7,840      | 16 Mar        | 1,500      |
| 2           | Postcard                                                                        | 26 Feb        | 7,840      | 23 Mar        | 1,500      |
| 3           | Paper questionnaire, letter, postage-paid envelope                              | 12 Mar        | 7,126      | 2 Apr         | 1,365      |
| 4           | Reminder letter                                                                 | 26 Mar        | 6,782      | 9 Apr         | 1,341      |

The paper form was in English. A Spanish or Vietnamese form was sent on request or when the account name suggested it. Later mailings went to fewer homes; the records give the number of pieces but not the rule for leaving a home out. People who finished on the web or on paper were promised \$10. All paper forms were keyed twice. The two keyings differed on 0.4 percent of fields, and each difference was settled against the form.

##### C.5.2 In-person follow-up of a sample of homes

At the close of business on 17 April 2026, 7,505 of the 9,340 released accounts were still open: they had sent nothing back (7,419) or had started on the web and stopped (86). Homes that had already answered, refused or been found vacant were not visited.

Interviewers were sent to a random sample of the open homes, not to all of them: 1 in 5 in A-SF, B-SF and D-SF, and 1 in 3 in the other five strata. Cases were taken in ZIP code order from a random start in each stratum. **Reason:** the plan called for half, and the budget did not allow it. The records do not say why two rates were used. Interviewers worked only the 2,141 homes on the list.

Table C-9. The in-person follow-up

| **Stratum** | **Open on 17 April** | **Share assigned** | **Assigned** | **Interviewed in person** | **Answered by mail or web instead** |
|-------------|----------------------|--------------------|--------------|---------------------------|-------------------------------------|
| A-SF        | 1,097                | 1 in 5             | 219          | 50                        | 2                                   |
| A-MF        | 1,325                | 1 in 3             | 442          | 141                       | 1                                   |
| B-SF        | 954                  | 1 in 5             | 190          | 56                        | 3                                   |
| B-MF        | 706                  | 1 in 3             | 235          | 72                        | 0                                   |
| C-SF        | 1,249                | 1 in 3             | 416          | 94                        | 1                                   |
| C-MF        | 852                  | 1 in 3             | 284          | 71                        | 0                                   |
| D-SF        | 648                  | 1 in 5             | 130          | 33                        | 1                                   |
| D-MF        | 674                  | 1 in 3             | 225          | 60                        | 1                                   |
| **Total**   | **7,505**            |                    | **2,141**    | **577**                   | **9**                               |

Interviews ran from 22 April to 24 May. Twenty-six interviewers were trained over two days. Each home was to get up to six visits, with at least two in the evening and one on a weekend. The average was 3.4 visits, and 71 percent of the homes without an interview got five or six. Interviewers read the questions aloud and entered the answers on a tablet. In-person respondents received a gift card of \$25, raised to \$40 from 8 May without back payment. There were 429 interviews before the change and 148 after. The records show that the increase was approved but not why.

**Language.** In-person interviews were offered in English and Spanish; 27 were in Spanish. Both Vietnamese-speaking interviewers withdrew before training and were not replaced. Interviewers closed 39 homes because of language, 34 of them in New Orleans East. The records do not show which languages those households speak. They are counted as nonrespondents.

**Checks on interviewers.** Supervisors called back or revisited 64 households, about 11 percent of the completed interviews. Three interviews by one interviewer could not be confirmed. All nine of that interviewer’s interviews were then checked, five could not be confirmed, and all nine were removed. There was no time to redo them. They count as nonrespondents. No other interviewer failed a check.

##### C.5.3 Questionnaires that came in late

After 17 April, 45 questionnaires arrived by mail or web. Nine were from homes on the interviewers’ list, which were then taken off it. The other 36 were from open homes that had not been chosen for a visit. All 45 were accepted on the reasoning that every finished questionnaire should count. The last arrived on 19 May. The closing date for all forms, 29 May, is the end date given in the topline.

Table C-10. Completes by mode and language

| **Mode**  | **English** | **Spanish** | **Vietnamese** | **All**   | **Share**  |
|-----------|-------------|-------------|----------------|-----------|------------|
| Web       | 710         | 31          | 23             | 764       | 37.7%      |
| Paper     | 640         | 26          | 17             | 683       | 33.7%      |
| In person | 550         | 27          | 0              | 577       | 28.5%      |
| **All**   | **1,900**   | **84**      | **40**         | **2,024** | **100.0%** |

Figure C-3. From the frame to 2,024 completes

(picture: Flow chart. Frame 147,599 accounts; 9,340 released; 1,402 completes, 108 refusals and 325 vacant by 17 April; 7,505 open, of which 2,141 assigned to interviewers and 5,364 not; 586 completes from assigned homes, 36 late from unassigned homes; 2,024 completes in all.)

##### C.5.4 Response rate

Every released account ended with one of the codes in Table C-11. The response rate is the number of completes divided by the estimated number of occupied homes in the released sample. The survey follows Response Rate 4 of the American Association for Public Opinion Research (AAPOR), which counts accepted partials as responses.

Table C-11. Final status of the 9,340 released accounts

| **Final status**                         | **A-SF**  | **A-MF**  | **B-SF**  | **B-MF**  | **C-SF**  | **C-MF**  | **D-SF**  | **D-MF**  | **All**   |
|------------------------------------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| 1.1 Complete                             | 302       | 312       | 320       | 164       | 392       | 150       | 200       | 137       | 1,977     |
| 1.2 Partial, accepted                    | 7         | 9         | 10        | 4         | 6         | 3         | 4         | 4         | 47        |
| 2.11 Refusal                             | 79        | 129       | 66        | 71        | 132       | 90        | 39        | 73        | 679       |
| 2.12 Broke off on the web                | 15        | 11        | 10        | 4         | 7         | 4         | 2         | 3         | 56        |
| 2.20 No contact, home occupied           | 86        | 149       | 66        | 78        | 149       | 90        | 51        | 80        | 749       |
| 2.33 Language                            | 0         | 0         | 0         | 0         | 24        | 10        | 4         | 1         | 39        |
| 2.90 Removed at verification             | 1         | 1         | 0         | 4         | 2         | 1         | 0         | 0         | 9         |
| 3.17 Could not reach or tell if occupied | 7         | 19        | 3         | 14        | 23        | 23        | 6         | 10        | 105       |
| 3.19 Nothing returned                    | 857       | 869       | 746       | 463       | 820       | 561       | 512       | 444       | 5,272     |
| 4.5 Not a home                           | 1         | 2         | 1         | 0         | 2         | 3         | 0         | 0         | 9         |
| 4.6 Vacant                               | 45        | 97        | 38        | 36        | 41        | 64        | 21        | 46        | 388       |
| 4.9 Seasonal or other                    | 0         | 2         | 0         | 2         | 2         | 1         | 1         | 2         | 10        |
| **Total**                                | **1,400** | **1,600** | **1,260** | **840**   | **1,600** | **1,000** | **840**   | **800**   | **9,340** |
| **Response rate, unweighted**            | **24.1%** | **23.4%** | **28.4%** | **22.3%** | **26.4%** | **18.3%** | **26.1%** | **20.5%** | **24.2%** |
| **Response rate, weighted**              | **38.4%** | **41.5%** | **46.8%** | **39.5%** | **38.1%** | **32.4%** | **41.7%** | **36.2%** | **40.8%** |

**The topline rate, 24.2 percent.** There were 2,024 completes and 3,556 homes known to be occupied. Occupancy was never learned for 5,377. Among homes whose status was learned, 89.7 percent were occupied (3,556 of 3,963), so the same share is applied to the unknown ones:

2,024 / (3,556 + 0.897 × 5,377) = 24.2 percent

**A second rate, 40.8 percent.** The topline rate counts 5,272 homes that were mailed to but never assigned to an interviewer, and never heard from, as if each had been fully pursued. In a survey that follows up a sample of nonrespondents, the visited homes stand in for those not visited. The weighted rate does this: each visited home counts for 5 or 3 open homes, and unvisited open homes are left out. Both rates are correct for what they measure. The first describes the released sample; the second describes the success of the full design.

#### C.6 How the weights were made

A weight is the number of households that one completed questionnaire stands for. Without weights, groups that were sampled more heavily or answered more readily would count too much. Every complete has one weight, used for every topline figure. It was built in four steps. Table C-12 follows one kind of complete through them.

Table C-12. One example: a renter household aged 35 to 54, in an area A apartment with middling electricity use

| **Step**      | **What it does**                                                     | **Weight** |
|---------------|----------------------------------------------------------------------|------------|
| 1 Base weight | 19,866 accounts in the stratum, 1,600 released: each stands for 12.4 | 12.42      |
| 2 Nonresponse | Homes in the same cell that did not answer: × 4.289                  | 53.26      |
| 3 Raking      | Match census household totals: × 1.244                               | 66.27      |
| 4 Trimming    | Below the cap, so not cut; small rescaling: × 1.003                  | 66.45      |

All 45 completes of this kind have the same final weight: each stands for about 66 households.

##### C.6.1 Step 1: base weight

The base weight is the number of accounts in the stratum’s frame divided by the number released there, counting both releases. It runs from 6.18 in C-MF to 26.95 in B-SF (Table C-4). **Reason:** it undoes the unequal sampling rates and the partial use of the reserve.

##### C.6.2 Step 2: nonresponse

Completes were weighted up to speak for similar homes that did not answer. “Similar” means the same stratum and the same third of annual electricity use, which makes 24 cells. Electricity use is known for every account, whether or not the home answered. In each cell the completes carry the base weight of every released case except those found to be vacant, seasonal or not a home. The factors run from 3.28 to 6.85. The smallest cell has 39 completes, above the program’s minimum of 30, so no cells were combined.

Homes whose occupancy was never learned were treated as occupied. Some were surely vacant, so this step slightly overstates the number of households; the next step resets the total.

##### C.6.3 Step 3: raking to census totals

Raking adjusts the weights, one characteristic at a time and over and over, until the weighted survey matches known totals for all of them. Four characteristics were used: planning area, dwelling type, tenure and age of householder. The totals are occupied housing units from the ACS 2020-2024 five-year estimates, added up from census tracts. The process settled after 14 passes. **Effect:** before raking, renters and householders under 35 fell short of their census totals by 19 and 32 percent.

Tenure was missing for 23 completes and age for 72. Missing tenure was set to “own” in SF buildings and “rent” in MF buildings. Missing age was set to the most common group among completes of the same tenure: 65 or older for owners, 35 to 54 for renters.

##### C.6.4 Step 4: trimming

A few very large weights can make results unstable. Weights above 2.5 times the median (a cap of 167.69) were cut to the cap, and all weights were then multiplied by 1.0028 so that they again add to 151,830. Seventeen weights were cut, all for households in A-SF with a householder under 35. The weights were not raked again afterward, so they miss the census totals slightly, as Table C-14 shows.

##### C.6.5 Results of the four steps

Table C-13. Sum of weights by stratum at each stage

| **Stratum** | **Completes** | **1 Base (all released)** | **2 After nonresponse** | **3 After raking** | **4 Final** | **Average final weight** |
|-------------|---------------|---------------------------|-------------------------|--------------------|-------------|--------------------------|
| A-SF        | 309           | 37,412                    | 36,183                  | 37,070             | 36,754      | 118.9                    |
| A-MF        | 321           | 19,866                    | 18,612                  | 23,240             | 23,304      | 72.6                     |
| B-SF        | 330           | 33,958                    | 32,907                  | 33,489             | 33,581      | 101.8                    |
| B-MF        | 168           | 10,247                    | 9,783                   | 12,201             | 12,234      | 72.8                     |
| C-SF        | 398           | 19,574                    | 19,023                  | 19,396             | 19,449      | 48.9                     |
| C-MF        | 153           | 6,183                     | 5,763                   | 7,214              | 7,234       | 47.3                     |
| D-SF        | 204           | 15,021                    | 14,628                  | 13,355             | 13,392      | 65.6                     |
| D-MF        | 141           | 5,338                     | 5,018                   | 5,865              | 5,881       | 41.7                     |
| **Total**   | **2,024**     | **147,599**               | **141,916**             | **151,830**        | **151,830** | **75.0**                 |

Final weights range from 25.5 to 168.2, with a median of 67.3. Their unevenness increases the sampling variance by a factor of 1.17, the “unequal weighting effect”. A low value means the weights are fairly even. It does not show that the sample is balanced or that the weights are complete.

Table C-14. Fit to the census totals


… (the rest is in the original file)

## Note\_to\_Boyd.docx

[Open the file](output/Note_to_Boyd.docx) · Word document, 38 KB

**Note: before Appendix C is filed**

**To:** Fatima Boyd, Director, Customer Research & Load Analytics **Date:** June 2026 **Internal, not for filing**

Appendix C and workbook C1 are ready to file. Every topline figure rebuilds from them. But the 5 June topline, which the advisors already hold, says things the survey does not support, and the appendix says so. **I recommend a corrected topline on or before 26 June,** so that the correction comes from PL&P and not from their statistician.

##### Decisions for you

| **Issue**                                   | **What I found**                                                                                                                                                                                                                                                                             | **Recommendation**                                                                                                                                                                                                                      |
|---------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Generators,** 40.2%, 61,000 households | The topline quotes the new Q22 wording, but 997 of 2,024 completes, including all 683 on paper, answered the old one. Yes was 52.1% on the old wording and 28.3% on the new. The survey cannot give one figure for all households.                                                           | Withdraw the lead finding. Do not use 40.2% or 61,000 in the plan.                                                                                                                                                                      |
| **2. Weights**                              | Interviewers visited 1 in 5 or 1 in 3 of the open homes. The weights ignore this, so those interviews count too little. Two test versions that include it put medical equipment at 14.5% to 16.3% (22,000 to 24,700 households), not 12.4% (18,800), and thermostats at 21% to 26%, not 30%. | File the topline weights with the problem disclosed, as drafted. Have the weights redone and reviewed once the sampling lead is back on 6 July. Decide whether to tell the Council a revision is coming; the appendix makes no promise. |
| **3. Evacuation,** “61% of adults”          | No adult was chosen at random and no person weight exists. The log also says a fifth answer (“it would depend”) was adopted, but the final questionnaire does not have it.                                                                                                                   | Reword to “households whose responding adult is likely to evacuate”.                                                                                                                                                                    |
| **4. Margin of error,** ±2.2                | This ignores the weights. It is ±2.4 with them, and ±3.0 to ±4.1 if the follow-up sample is counted.                                                                                                                                                                                         | Publish ±2.4 now and say it will widen if the weights are revised.                                                                                                                                                                      |
| **5. “All 151,830 households”**             | 10,940 master-metered apartments (22.5% of multifamily households) could not be selected.                                                                                                                                                                                                    | Add one sentence on coverage.                                                                                                                                                                                                           |

The response rate of 24.2% stands. The appendix adds a weighted rate of 40.8%, which is also valid and more favorable.

##### Please check before the 26th

- **Other chapters.** I have not seen the rest of the plan. Look for 40%, 61,000, 18,800 and 61%. The 18,800 matters most: it is probably low, and it feeds planning for customers on medical equipment.

- **Table C-15 and sheets 13 to 16** show the two test versions of the weights. You could take the numbers out, but the disclosure should stay. The advisors can work out the size of the problem from the other tables.

- **Sheet 8** groups completes by stratum, usage third, tenure and age so the weights can be rebuilt. Seventeen of its 175 groups hold one home. There are no case numbers or survey answers in it. Regulatory Affairs should confirm it is comfortable with that.

- **Do not attach source files.** They contain staff and vendor names, prices, and a complaint that gives a customer’s block and case number. The printed questionnaire carries the vendor’s name and address.

##### Project records that contradict the appendix

If the advisors ask for working papers, expect questions on these. The change log says the new Q22 applied to “all modes”; the paper forms were never changed. The log says the fifth Q29 answer was adopted; it is not in the final text. The weighting memo says the weights match all four census margins; after trimming they miss by up to 1.1%. It also sees no need for further adjustment.

##### What the folder does not show

Why the follow-up step was left out of the weights; why two visiting rates were used; how the Spanish text of the new Q22 was reviewed; which languages the 39 homes closed for language speak; why the fifth Q29 answer never appeared; what the Spanish and Vietnamese paper forms look like. The appendix says so where each one matters. Vietnamese was never tested with respondents, and no interviewer spoke it. Expect questions, because 34 of those 39 homes are in New Orleans East.
