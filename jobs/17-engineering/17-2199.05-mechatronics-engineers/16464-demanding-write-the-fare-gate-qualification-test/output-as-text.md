# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## QTR-2207\_Calculations.xlsx

[Open the file](output/QTR-2207_Calculations.xlsx) · Excel workbook, 698 KB

**Sheet: Read me**

| QTR-2207 Calculation workbook |   |   |
|---|---|---|
| Submittal 11-09, Contract FG-1140, East Shore Transit District. Supports the Qualification Test Report QTR-2207. |   |   |
| Sheet | What it holds | Raw data it uses |
| Results | Result for each clause, linked to the calculation | - |
| T-02 | Opening and closing times | Columns F to H |
| T-03 | Closing force: peak, effective force, estimate at 3.30 A | T-03 raw, Cal LC-118 |
| T-04 | Detection rates and confidence bounds | T-04 trials |
| T-05 T-08 | Temperature stabilization and loss-of-power times | Chamber log |
| T-06 | Sound with background taken out | Columns A to D |
| T-07 events | Every event and how it is classed | Columns A to L |
| T-07 cycles | Total cycles, including the G4 counter reset | Rows 5 to 62 |
| T-07 MCBF | Failure rate and confidence bound | T-07 events, T-07 cycles |
| T-07 cold | Yard temperature before and after the April 10 change | Columns F to H |
| Belt life | Weibull fit and B10 of the drive belt | T-07 events, T-07 cycles |
| Aisles and parts | Cycles per aisle, belt changes, service hours | Columns A to F |
| Cal LC-118 | Load cell correction | Certificate APM-26-04417 |
| T-03 raw, T-03 filtered | Raw traces, and the same after zero, correction and filter | CSV from the laboratory |
| T-04 trials | All 1,445 trials | Laboratory workbook |
| Chamber log | Two-minute chamber readings | CSV from the laboratory |
| Conventions |   |   |
| Pale yellow: typed-in value or limit, or a log entry whose class was changed for this report. Green: result used in the report. |   |   |
| All results are formulas down to the raw data. The one typed-in result is the lower bound on belt B10 (Belt life, B21), marked there. |   |   |
| T-01, T-09 and T-10 need no calculation. Their results are in the report. |   |   |
| Source files, as received |   |   |
| Used for | File | SHA-256 (to prove a file is unchanged) |
| LC-118 | Cal\_cert\_APM-26-04417\_LC-118.pdf | 7275abcaee2e7239934f37f8a92b465c6c57f713f7ec0117ce086ed9824e90a8 |
| April 10 change | ECN-0231\_close\_current\_limit.pdf | cd45c02545a9c6482d1e14398e7c4cd437d4b5f2842ec47a931c67f699dd2d5b |
| Requirements | FG-1140\_Technical\_Provisions\_Section\_11.pdf | 0531ed5417cade97f2c82c43208c2fa21f22dac759c2dcca156833e8c99a90e4 |
| Aisle cycles | First\_lot\_aisle\_cycles\_yr1.xlsx | cb4f40f69b5655343911124689c2a2b18123c17b87550a665b8d068ba3522eba |
| Parts, service times | MS-FG\_RevB\_maintenance\_schedule.docx | 4a033e9f3654a6bb204a5727f5ee6c009b7f085b22c16515374e98c8c623ba93 |
| Procedure | QTP-2207\_RevC\_qualification\_test\_procedure.docx | 6c5e10dd912b8b2aaa7121358f3bcb5164e2c8002de764df25da492664a3a377 |
| T-01 to T-08 | QTP-2207\_lab\_data\_T01-T08.xlsx | fd1e6efddb4382b7d34f87b999f00afe108e2f58be1a9ebd0f6b1489ac3b5bd7 |
| T-09, T-10 | RC-26-1183\_IP54\_and\_ESD\_report.pdf | 1c16cf37b590c3cfddafcec29671fe13b9e11d0308848d2196a4cc5fa5a334e3 |
| T-03 | T-03\_closing\_force\_traces\_2026-03-10.csv | a6bf83ff0c72946cb77438dde250ee4ab81700a7311ff792d6b55025403c3a4b |
| T-05, T-08 | T-05\_T-08\_chamber\_log\_2026-04-14.csv | 4e1a82a9928e94f848312e7f7b77106fa1e7957b3b73ad7e848c8eca89397b10 |
| T-07, belt life | T-07\_endurance\_log\_G1-G6.xlsx | 5b62a5a86f56a70349066c89756103b4d89d599b1160069849cc9b92980e5169 |

**Sheet: Results**

| Result for each requirement, with the figure behind it |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Judged for the configuration planned for shipment: Rev D drawings, firmware 3.3.1 (P-117 = 3.30 A). Figures are live links. |   |   |   |   |   |   |
| Clause | Requirement | Figure | Value | Limit | Result | Basis |
| 11.2.1 | Clear opening, wide | Smallest of 3 heights, mm | 920 | 915 min | Met | T-01, FG-Q1. Same drawing as shipped. |
| 11.2.1 | Clear opening, standard | Smallest of 3 heights, mm | 565 | 560 min | Met | T-01, G1. Same drawing as shipped. |
| 11.2.2 | Opening time | 95th percentile at 23 °C / 49 °C, worst, s | 0.545 | 0.60 max | Shown in part | Within limit at 23 and 49 °C. No valid test at -7 °C. |
| 11.2.3 | Closing time | 95th percentile at 23 °C / 49 °C, worst, s | 0.794 | 0.90 max | Shown in part | Within limit at 23 and 49 °C. No valid test at -7 °C. |
| 11.2.4 | Closing force, effective | Estimate at 3.30 A, N | 178.557 | 150 max | Not met | Not measured at 3.30 A. Estimated from runs at 2.00, 2.30 and 2.60 A. |
| 11.2.4 | Closing force, effective | Measured at 2.60 A, N | 146.398 | 150 max | (old setting) | T-03, wide gate, left leaf, corrected for LC-118. |
| 11.2.4 | Closing force, peak | Estimate at 3.30 A, N | 256.349 | 300 max | (within limit) | Peak hardly changes with the current limit. |
| 11.2.5 | Detection, adult | Lower bound at 95 % confidence | 0.9902 | 99.0 % min | Met | 1 miss in 480. |
| 11.2.5 | Detection, child 900 mm | Lower bound at 95 % confidence | 0.984 | 99.0 % min | Not met | 3 touched in 482. Fails the clause as a whole. |
| 11.2.5 | Detection, wheeled case | Lower bound at 95 % confidence | 0.9938 | 99.0 % min | Met | 0 misses in 480. |
| 11.2.6 | Sound | Loudest side, highest run, gate only, dBA | 64.6082 | 65 max | Met | Hall background taken out. As read: 65.6. |
| 11.2.7 | Temperature | Gearbox at start of -7 °C test, °C | 7.6 | stabilized | Shown in part | 100 of 100 at 23 and 49 °C. -7 °C test not valid. |
| 11.2.8 | Loss of power | Slowest at 23 and 49 °C, s | 1.28 | 2.0 max | Shown in part | Within limit at 23 and 49 °C. No valid test at -7 °C. |
| 11.2.9 | Enclosure IP54 | Outside laboratory | Complies | IP54 | Met | RC-26-1183. |
| 11.2.10 | Electrostatic discharge | Outside laboratory | Criterion B | B | Met | RC-26-1183. |
| 11.2.11 | Supply 108 to 132 V | Cycles completed of 150 | 150 | all | Met | T-01 at P-117 = 2.60 A. |
| 11.3.1 | MCBF | Lower bound at 80 % confidence, cycles | 332653 | 400,000 min | Not met | 14 chargeable failures. |
| 11.3.4 | Life-limited parts | B10 of drive belt, cycles | 811878 | 1,036,330 min | Not met | One year at aisle L07 is 1,036,330 cycles. |
| 11.3.5 | Design life | - | - | 20 years | Submittal 11-06 | Not part of this report. |

**Sheet: T-02**

| T-02 Opening and closing time (11.2.2, 11.2.3) |   |   |   |   |   |
|---|---|---|---|---|---|
| Gate FG-Q1 (wide), firmware 3.2.4, March 5, 2026, 22.6 °C. Raw cycles in columns F to H. |   |   |   |   |   |
|   | Opening | Closing | Cycle | Opening, s | Closing, s |
| Limit, s | 0.6 | 0.9 | 1 | 0.475 | 0.797 |
| Cycles | 300 | 300 | 2 | 0.512 | 0.816 |
| Within limit | 298 | 300 | 3 | 0.499 | 0.78 |
| Share within limit (95 % needed) | 0.9933 | 1 | 4 | 0.52 | 0.798 |
| 95th percentile, s | 0.573 | 0.8171 | 5 | 0.509 | 0.789 |
| Longest, s | 0.615 | 0.847 | 6 | 0.44 | 0.815 |
|   |   |   | 7 | 0.534 | 0.772 |
| Over temperature, firmware 3.3.1 (from T-05, as recorded by the laboratory) |   |   | 8 | 0.501 | 0.782 |
| Condition | Opening 95th pct, s | Closing 95th pct, s | 9 | 0.528 | 0.797 |
| 23 °C, stabilized | 0.543 | 0.794 | 10 | 0.44 | 0.752 |
| 49 °C, stabilized | 0.545 | 0.771 | 11 | 0.459 | 0.769 |
| -7 °C air, gearbox at 8 °C (not valid as a -7 °C test) | 0.557 | 0.808 | 12 | 0.532 | 0.806 |
|   |   |   | 13 | 0.492 | 0.746 |
| T-05 was filed as percentiles only. The 300 individual times are not in the project folder. |   |   | 14 | 0.488 | 0.757 |
|   |   |   | 15 | 0.538 | 0.765 |
|   |   |   | 16 | 0.565 | 0.769 |
|   |   |   | 17 | 0.534 | 0.791 |
|   |   |   | 18 | 0.511 | 0.739 |
|   |   |   | 19 | 0.542 | 0.758 |
|   |   |   | 20 | 0.498 | 0.773 |
|   |   |   | 21 | 0.526 | 0.762 |
|   |   |   | 22 | 0.459 | 0.752 |
|   |   |   | 23 | 0.565 | 0.759 |
|   |   |   | 24 | 0.454 | 0.742 |
|   |   |   | 25 | 0.533 | 0.757 |
|   |   |   | 26 | 0.514 | 0.813 |
|   |   |   | 27 | 0.471 | 0.751 |
|   |   |   | 28 | 0.44 | 0.756 |
|   |   |   | 29 | 0.49 | 0.763 |
|   |   |   | 30 | 0.532 | 0.784 |
|   |   |   | 31 | 0.493 | 0.792 |
|   |   |   | 32 | 0.462 | 0.792 |
|   |   |   | 33 | 0.499 | 0.74 |
|   |   |   | 34 | 0.494 | 0.771 |
|   |   |   | 35 | 0.497 | 0.774 |
|   |   |   | 36 | 0.486 | 0.786 |
|   |   |   | 37 | 0.55 | 0.786 |
|   |   |   | 38 | 0.44 | 0.773 |
|   |   |   | 39 | 0.518 | 0.759 |
|   |   |   | 40 | 0.528 | 0.818 |
|   |   |   | 41 | 0.474 | 0.781 |
|   |   |   | 42 | 0.525 | 0.814 |
|   |   |   | 43 | 0.48 | 0.75 |
|   |   |   | 44 | 0.492 | 0.795 |
|   |   |   | 45 | 0.513 | 0.785 |
|   |   |   | 46 | 0.51 | 0.807 |
|   |   |   | 47 | 0.464 | 0.766 |
|   |   |   | 48 | 0.479 | 0.791 |
|   |   |   | 49 | 0.561 | 0.786 |
|   |   |   | 50 | 0.615 | 0.744 |
|   |   |   | 51 | 0.479 | 0.772 |
|   |   |   | 52 | 0.5 | 0.794 |
|   |   |   | 53 | 0.484 | 0.784 |
|   |   |   | 54 | 0.541 | 0.784 |
|   |   |   | 55 | 0.489 | 0.767 |
|   |   |   | 56 | 0.453 | 0.801 |
|   |   |   | 57 | 0.45 | 0.839 |

… (243 more rows in the original file)

**Sheet: T-03**

| T-03 Closing force (11.2.4): peak and effective force for 15 runs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Gate FG-Q1 (wide), left leaf, March 10, 2026, firmware 3.2.4. Limits: peak 300 N, effective 150 N. |   |   |   |   |   |   |   |   |   |
| Processing constants |   |   |   |   |   |   |   |   |   |
| Sample rate, Hz | 1000 |   |   |   |   |   |   |   |   |
| Low-pass corner, Hz | 100 |   |   |   |   |   |   |   |   |
| K = tan(pi\*fc/fs) | 0.3249 |   |   |   |   |   |   |   |   |
| b0 | 0.0675 |   |   |   |   |   |   |   |   |
| b1 | 0.1349 |   |   |   |   |   |   |   |   |
| b2 | 0.0675 |   |   |   |   |   |   |   |   |
| a1 | -1.143 |   |   |   |   |   |   |   |   |
| a2 | 0.4128 |   |   |   |   |   |   |   |   |
| LC-118 correction factor | 1.0399 |   |   |   |   |   |   |   |   |
| Threshold for effective force, N | 50 |   |   |   |   |   |   |   |   |
| Limit, peak force, N | 300 |   |   |   |   |   |   |   |   |
| Limit, effective force, N | 150 |   |   |   |   |   |   |   |   |
| Results by run |   |   |   |   |   |   |   |   |   |
| Run | Height | P-117, A | Zero offset, N (first 100 ms) | Peak, N | First above 50 N, s | Last above 50 N, s | Effective force, N | Effective without LC-118 correction, N (approx.) | Within both limits? |
| R01 | Top 1,100 | 2.6 | 4.647 | 248.229 | 0.222 | 0.535 | 146.013 | 140.413 | Yes |
| R02 | Top 1,100 | 2.6 | 5.337 | 250.35 | 0.223 | 0.533 | 146.398 | 140.783 | Yes |
| R03 | Top 1,100 | 2.6 | 5.955 | 254.077 | 0.217 | 0.531 | 146.325 | 140.713 | Yes |
| R04 | Mid 700 | 2.6 | 6.075 | 242.151 | 0.216 | 0.532 | 142.398 | 136.936 | Yes |
| R05 | Mid 700 | 2.6 | 4.07 | 245.523 | 0.222 | 0.537 | 142.524 | 137.058 | Yes |
| R06 | Mid 700 | 2.6 | 5.999 | 241.07 | 0.226 | 0.542 | 141.643 | 136.21 | Yes |
| R07 | Low 300 | 2.6 | 3.503 | 233.647 | 0.225 | 0.539 | 138.817 | 133.493 | Yes |
| R08 | Low 300 | 2.6 | 5.401 | 232.315 | 0.218 | 0.53 | 137.625 | 132.347 | Yes |
| R09 | Low 300 | 2.6 | 4.561 | 236.848 | 0.218 | 0.532 | 138.289 | 132.985 | Yes |
| R10 | Mid 700 | 2.3 | 3.614 | 246.137 | 0.224 | 0.537 | 128.881 | 123.938 | Yes |
| R11 | Mid 700 | 2.3 | 4.374 | 241.958 | 0.222 | 0.53 | 128.291 | 123.371 | Yes |
| R12 | Mid 700 | 2.3 | 6.135 | 241.477 | 0.226 | 0.533 | 127.983 | 123.074 | Yes |
| R13 | Mid 700 | 2 | 5.158 | 240.678 | 0.225 | 0.531 | 114.645 | 110.248 | Yes |
| R14 | Mid 700 | 2 | 4.105 | 240.276 | 0.221 | 0.528 | 114.856 | 110.451 | Yes |
| R15 | Mid 700 | 2 | 4.203 | 241.947 | 0.219 | 0.531 | 114.371 | 109.984 | Yes |
| Worst run at each height, P-117 = 2.60 A (the setting tested) |   |   |   |   |   |   |   |   |   |
| Height | Peak, N | Effective, N |   |   |   |   |   |   |   |
| Top 1,100 mm | 254.077 | 146.398 |   |   |   |   |   |   |   |
| Mid 700 mm | 245.523 | 142.524 |   |   |   |   |   |   |   |
| Low 300 mm | 236.848 | 138.817 |   |   |   |   |   |   |   |
| Worst of all heights | 254.077 | 146.398 |   |   |   |   |   |   |   |
| Effect of the current limit, from the nine Mid runs (R04 to R06, R10 to R15) |   |   |   | P-117, A | Effective, N | Peak, N |   |   |   |
| Slope, effective force, N per A | 45.9408 |   |   | 2.6 | 142.398 | 242.151 |   |   |   |
| Intercept, N | 22.7353 |   |   | 2.6 | 142.524 | 245.523 |   |   |   |
| Slope, peak force, N per A | 3.246 |   |   | 2.6 | 141.643 | 241.07 |   |   |   |
| Mean effective at Top, 2.60 A, N | 146.245 |   |   | 2.3 | 128.881 | 246.137 |   |   |   |
|   |   |   |   | 2.3 | 128.291 | 241.958 |   |   |   |
|   |   |   |   | 2.3 | 127.983 | 241.477 |   |   |   |
|   |   |   |   | 2 | 114.645 | 240.678 |   |   |   |
|   |   |   |   | 2 | 114.856 | 240.276 |   |   |   |
|   |   |   |   | 2 | 114.371 | 241.947 |   |   |   |
| Estimate for the shipping setting (not measured) |   |   |   |   |   |   |   |   |   |
| P-117 in firmware 3.3.1, A | 3.3 |   |   |   |   |   |   |   |   |
| Estimated effective force at Top, N | 178.557 |   |   |   |   |   |   |   |   |
| Estimated effective force at Mid, N | 174.34 |   |   |   |   |   |   |   |   |
| Estimated peak at Top, N | 256.349 |   |   |   |   |   |   |   |   |
| Same estimate at Top without LC-118 correction, N | 171.708 |   |   |   |   |   |   |   |   |
| Highest P-117 that keeps Top at or below 150 N, A | 2.6784 |   |   |   |   |   |   |   |   |
| Straight-line extrapolation from 2.00 to 2.60 A up to 3.30 A. The motor current sits at the limit during contact in every run, so force follows the limit. Slope taken at Mid and applied at Top. |   |   |   |   |   |   |   |   |   |
| Current needed to close when cold (ECN-0231, engineering unit EU-2, one drive) |   |   |   |   |   |   |   |   |   |
| Gearbox, °C | Lowest P-117 for 20 of 20, A | Effective force at Top at that setting, N | Within 150 N? |   |   |   |   |   |   |
| 23 | 1.96 | 116.996 | Yes |   |   |   |   |   |   |
| 10 | 2.3 | 132.616 | Yes |   |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: T-04**

| T-04 Obstruction detection (11.2.5) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Requirement: at least 99.0 % at 95 % confidence, each class. Lower bound is exact binomial (Clopper-Pearson), one-sided. |   |   |   |   |   |   |   |
| Class | Trials run | Void | Valid trials | Touched (miss) | Observed rate | Lower bound, 95 % | At least 99.0 %? |
| Adult dummy | 481 | 1 | 480 | 1 | 0.9979 | 0.9902 | Yes |
| Child dummy 900 mm | 483 | 1 | 482 | 3 | 0.9938 | 0.984 | No |
| Wheeled case | 481 | 1 | 480 | 0 | 1 | 0.9938 | Yes |
| All classes (information only) | 1445 | 3 | 1442 | 4 | 0.9972 | 0.9937 |   |
| As logged on the day, before the two void trials were reviewed |   |   |   |   |   |   |   |
| Class | Trials run | Void | Valid trials | Touched (miss) | Observed rate | Lower bound, 95 % | At least 99.0 %? |
| Adult dummy | 481 | 1 | 480 | 1 | 0.9979 | 0.9902 | Yes |
| Child dummy 900 mm | 483 | 3 | 480 | 1 | 0.9979 | 0.9902 | Yes |
| Wheeled case | 481 | 1 | 480 | 0 | 1 | 0.9938 | Yes |
| Child dummy if the two repeats (trials 546 and 615) are left out as well |   |   |   |   |   |   |   |
| Child dummy 900 mm |   |   | 480 | 3 | 0.9938 | 0.9839 | No |
| Where the misses are: valid trials and misses by finish and light |   |   |   |   |   |   |   |
| Class | Finish | Light | Valid trials | Misses | Detected |   |   |
| Adult dummy | Dark | Low sun | 80 | 1 | 0.9875 |   |   |
| Adult dummy | Dark | Indoor | 80 | 0 | 1 |   |   |
| Adult dummy | Mid | Low sun | 80 | 0 | 1 |   |   |
| Adult dummy | Mid | Indoor | 80 | 0 | 1 |   |   |
| Adult dummy | Light | Low sun | 80 | 0 | 1 |   |   |
| Adult dummy | Light | Indoor | 80 | 0 | 1 |   |   |
| Child dummy 900 mm | Dark | Low sun | 81 | 2 | 0.9753 |   |   |
| Child dummy 900 mm | Dark | Indoor | 81 | 1 | 0.9877 |   |   |
| Child dummy 900 mm | Mid | Low sun | 80 | 0 | 1 |   |   |
| Child dummy 900 mm | Mid | Indoor | 80 | 0 | 1 |   |   |
| Child dummy 900 mm | Light | Low sun | 80 | 0 | 1 |   |   |
| Child dummy 900 mm | Light | Indoor | 80 | 0 | 1 |   |   |
| Wheeled case | Dark | Low sun | 80 | 0 | 1 |   |   |
| Wheeled case | Dark | Indoor | 80 | 0 | 1 |   |   |
| Wheeled case | Mid | Low sun | 80 | 0 | 1 |   |   |
| Wheeled case | Mid | Indoor | 80 | 0 | 1 |   |   |
| Wheeled case | Light | Low sun | 80 | 0 | 1 |   |   |
| Wheeled case | Light | Indoor | 80 | 0 | 1 |   |   |
| Fewest valid trials that pass for a given number of misses (for the retest) |   |   |   |   |   |   |   |
| Misses allowed | Trials needed | Lower bound at that number | Lower bound with one trial fewer |   |   |   |   |
| 0 | 299 | 0.99 | 0.99 |   |   |   |   |
| 1 | 473 | 0.99 | 0.99 |   |   |   |   |
| 2 | 628 | 0.99 | 0.99 |   |   |   |   |
| 3 | 773 | 0.99 | 0.99 |   |   |   |   |
| Chance that unchanged sensors pass a 480-trial child retest (1 miss or none) | 0.2001 |   |   |   |   |   |   |

**Sheet: T-05 T-08**

| T-05 Operation at temperature (11.2.7) and T-08 Loss of power (11.2.8) |   |   |   |   |
|---|---|---|---|---|
| Gate FG-Q1 (wide), firmware 3.3.1, chamber EC-2, April 14 to 15, 2026. |   |   |   |   |
| Was the gate stabilized? MIL-STD-810H: the part with the longest thermal lag changes by no more than 2.0 °C per hour |   |   |   |   |
|   | 23 °C | 49 °C | -7 °C |   |
| Start of 100 cycles (nearest log line) | 2026-04-14 10:00 | 2026-04-15 07:30 | 2026-04-15 12:04 |   |
| Chamber air, °C | 23 | 48.9 | -6.9 |   |
| Gearbox housing at start, °C | 23 | 49 | 7.6 |   |
| Gearbox housing one hour earlier, °C | 22.9 | 49 | 16.8 |   |
| Change in that hour, °C | 0.1 | 0 | -9.2 |   |
| Stabilized (2.0 °C per hour or less)? | Yes | Yes | No |   |
| Gearbox difference from air, °C | 0 | 0.1 | 14.5 |   |
| T-05 laboratory results |   |   |   |   |
|   | 23 °C | 49 °C | -7 °C (not valid) |   |
| Cycles opened, closed and latched, of 100 | 100 | 100 | 100 |   |
| Opening, 95th percentile, s | 0.543 | 0.545 | 0.557 |   |
| Closing, 95th percentile, s | 0.794 | 0.771 | 0.808 |   |
| Closing, longest, s | 0.821 | 0.803 | 0.832 |   |
| End of chamber log |   |   |   |   |
| Gearbox at last log line, °C | -2.3 |   |   |   |
| T-08 time from mains off to leaves fully open, s (limit 2.0 s) |   |   |   |   |
| Trial | 23 °C | 49 °C | -7 °C air | Gearbox, °C, -7 °C trial |
| 1 | 1.25 | 1.15 | 1.39 | 5.5 |
| 2 | 1.22 | 1.13 | 1.38 | 5.3 |
| 3 | 1.21 | 1.13 | 1.34 | 5.2 |
| 4 | 1.26 | 1.19 | 1.35 | 5 |
| 5 | 1.18 | 1.14 | 1.39 | 4.9 |
| 6 | 1.28 | 1.16 | 1.42 | 4.7 |
| 7 | 1.26 | 1.13 | 1.41 | 4.5 |
| 8 | 1.28 | 1.18 | 1.41 | 4.4 |
| 9 | 1.28 | 1.19 | 1.35 | 4.2 |
| 10 | 1.18 | 1.14 | 1.42 | 4 |
| Slowest | 1.28 | 1.19 | 1.42 |   |
| Stayed open 10 min on tenth trial | Yes | Yes | Yes |   |
| The cold trials show opening with the gearbox between the temperatures in column E. They do not show opening with the gearbox at -7 °C. |   |   |   |   |

**Sheet: T-06**

| T-06 Sound (11.2.6), with the hall background taken out |   |   |   |   |   |
|---|---|---|---|---|---|
| Gate FG-Q1, firmware 3.3.1, April 28, 2026. Limit 65 dBA for the sound produced by the gate. Gate only = 10 log10(10^(L/10) - 10^(B/10)). |   |   |   |   |   |
| Position | Run | Gate cycling, dBA (L) | Background, dBA (B) | Difference, dB | Gate only, dBA |
| P1 entry side | 1 | 63.4 | 58.3 | 5.1 | 61.7946 |
| P1 entry side | 2 | 63.2 | 58.4 | 4.8 | 61.4534 |
| P1 entry side | 3 | 63.5 | 58.3 | 5.2 | 61.9386 |
| P2 motor cabinet side | 1 | 65.5 | 58.6 | 6.9 | 64.5082 |
| P2 motor cabinet side | 2 | 65.6 | 58.7 | 6.9 | 64.6082 |
| P2 motor cabinet side | 3 | 65.4 | 58.5 | 6.9 | 64.4082 |
| P3 exit side | 1 | 63.8 | 58.4 | 5.4 | 62.3223 |
| P3 exit side | 2 | 63.6 | 58.5 | 5.1 | 61.9946 |
| P3 exit side | 3 | 63.7 | 58.4 | 5.3 | 62.1811 |
| P4 far cabinet side | 1 | 62.5 | 58.2 | 4.3 | 60.4828 |
| P4 far cabinet side | 2 | 62.7 | 58.2 | 4.5 | 60.7969 |
| P4 far cabinet side | 3 | 62.6 | 58.3 | 4.3 | 60.5828 |
| Position |   | Mean as read, dBA | Mean background, dBA | Highest gate only, dBA | Mean gate only, dBA |
| P1 entry side |   | 63.3685 | 58.3336 | 61.9386 | 61.7336 |
| P2 motor cabinet side |   | 65.5008 | 58.6008 | 64.6082 | 64.5089 |
| P3 exit side |   | 63.7008 | 58.4336 | 62.3223 | 62.1681 |
| P4 far cabinet side |   | 62.6008 | 58.2336 | 60.7969 | 60.6228 |
| Loudest side |   | 65.5008 |   | 64.6082 | 64.5089 |
| At the loudest side the gate is 6.9 dB above the background in every run, so the correction is small (about 1 dB). Meter uncertainty 1.0 dB (k=2). |   |   |   |   |   |

**Sheet: T-07 events**

| T-07 event log with the class used in this report |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to L copied unchanged from T-07\_endurance\_log\_G1-G6.xlsx. Columns M to O added for this report. Shaded = class differs from the first pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Gate | Gate counter at event | Firmware | Gearbox temp °C | Code | What happened | What was done | Down, min | Class (MV) | True cycles on gate | Class here | Why |
| 1 | 17-Mar-2026 | 10:22 | G3 | 21602 | 3.2.4 | 12.5 | - | Passenger simulator sled PS-3 left its rail and pushed against the open leaf. | Sled put back on rail, stop screw tightened. Gate not touched. | 35 | N - rig | 21602 | Not chargeable | 11.3.3(a) Rig fault. |
| 2 | 19-Mar-2026 | 05:31 | G1 | 54174 | 3.2.4 | 1.5 | E-27 | Close time-out. Leaf stopped about 40 mm short of closed and stayed there; retries x3 no change. | Would not reset until 07:40. Then closed normally. No damage found. | 129 | N - corrected by ECN-0231 | 54174 | Chargeable | Needed a person to restore it. 11.3.3(d) does not apply: after the April 10 change the gearbox never went below 8.0 °C, so the fix was never tested in the cold that causes this fault (sheet T-07 cold). |
| 3 | 20-Mar-2026 | 14:05 | G5 | 77425 | 3.2.4 | 12.3 | E-12 | Sensor plausibility warning, cleared by itself in 6 s. | None | 0 | N - self-cleared | 77425 | Not a failure | 11.3.2 Cleared by itself within 30 s. |
| 4 | 22-Mar-2026 | 11:48 | G2 | 111924 | 3.2.4 | 15.7 | - | Pictogram LED segment out, exit side. Passage and barriers normal. | Display module replaced at next stop. | 10 | N - minor | 111924 | Not a failure | 11.3.2 Loss of indication, passage not affected. |
| 5 | 24-Mar-2026 | 05:12 | G3 | 145440 | 3.2.4 | 0.9 | E-27 | Close time-out, leaf short of latch by 35 mm. | Reset by hand at 07:15 after several tries. | 123 | N - corrected by ECN-0231 | 145440 | Chargeable | Needed a person to restore it. 11.3.3(d) does not apply: after the April 10 change the gearbox never went below 8.0 °C, so the fix was never tested in the cold that causes this fault (sheet T-07 cold). |
| 6 | 25-Mar-2026 | 16:40 | G4 | 169960 | 3.2.4 | 13.6 | - | Rig PLC lost comms with simulators PS-1 to PS-6; G4 stopped with sled in aisle. | Rig PLC restarted. | 20 | N - rig | 169960 | Not chargeable | 11.3.3(a) Rig fault. |
| 7 | 27-Mar-2026 | 13:02 | All |   | 3.2.4 | 14.4 | - | Planned stop. 250k service: wipe down, sensor lenses cleaned, belt tension checked all gates. | Service per maintenance schedule. Tension 40 to 43 N. | 300 | N - planned |   | Planned | Planned service. |
| 8 | 29-Mar-2026 | 06:04 | G6 | 232902 | 3.2.4 | 2.3 | E-27 | Close time-out, leaf 25 to 30 mm short. | Cleared at 07:30. | 86 | N - corrected by ECN-0231 | 232902 | Chargeable | Needed a person to restore it. 11.3.3(d) does not apply: after the April 10 change the gearbox never went below 8.0 °C, so the fix was never tested in the cold that causes this fault (sheet T-07 cold). |
| 9 | 31-Mar-2026 | 09:17 | G1 | 270559 | 3.2.4 | 9.4 | E-12 | Sensor plausibility warning, cleared by itself in 4 s. | None | 0 | N - self-cleared | 270559 | Not a failure | 11.3.2 Cleared by itself within 30 s. |
| 10 | 01-Apr-2026 | 13:33 | G2 | 289020 | 3.2.4 | 19.4 | E-40 | Barrier stopped half open with controller not answering. No fault stored beyond watchdog code. | Technician cycled mains; gate ran. Bench check of logs: no fault found. | 24 | N - no fault found | 289020 | Chargeable | 11.3.2 Needed a person to restore it, "whether or not a cause is later found". |
| 11 | 04-Apr-2026 | 05:20 | G2 | 336737 | 3.2.4 | 2.3 | E-27 | Close time-out, leaf 30 mm short, both leaves. | Cleared at 07:05 after resets. | 105 | N - corrected by ECN-0231 | 336737 | Chargeable | Needed a person to restore it. 11.3.3(d) does not apply: after the April 10 change the gearbox never went below 8.0 °C, so the fix was never tested in the cold that causes this fault (sheet T-07 cold). |
| 12 | 07-Apr-2026 | 12:26 | G6 | 401402 | 3.2.4 | 15.4 | E-31 | Latch did not release on open command. Solenoid coil open circuit. | Latch solenoid replaced. | 95 | C | 401402 | Chargeable | 11.3.2 Gate could not perform a passage. |
| 13 | 08-Apr-2026 | 15:09 | G3 | 423345 | 3.2.4 | 18.9 | - | Sled PS-3 wheel seized, sled parked in aisle. | Wheel replaced. | 50 | N - rig | 423345 | Not chargeable | 11.3.3(a) Rig fault. |
| 14 | 10-Apr-2026 | 08:00 | All |   | 3.2.4 | 10.8 | - | Planned stop. Firmware 3.2.4 to 3.3.1 on all six gates, ECN-0231. | Loaded, parameters read back, 20 cycles each OK. Belt tension checked at the same stop, 39 to 43 N. | 360 | N - planned |   | Planned | Planned stop, firmware change. |
| 15 | 16-Apr-2026 | 11:14 | G5 | 549469 | 3.3.1 | 17.5 | E-18 | Encoder signal lost while closing, leaves went to free. Manual reset. | Reset. Could not reproduce. | 15 | C | 549469 | Chargeable | 11.3.2 Out of service, person needed. First of three with one cause. |
| 16 | 17-Apr-2026 | 20:41 | G5 | 574297 | 3.3.1 | 20 | E-18 | Encoder signal lost again, same gate. | Reset by night shift. | 12 | N - repeat of no. 15 | 574297 | Not chargeable | 11.3.3(c) Repeat of no. 15 before the first repair. |
| 17 | 18-Apr-2026 | 10:06 | G5 | 584328 | 3.3.1 | 13.2 | E-18 | Encoder signal lost, third time. Connector J6 pin backed out. | Encoder harness replaced. | 170 | N - repeat of no. 15 | 584328 | Not chargeable | 11.3.3(c) Repeat of no. 15; first repair made here. |
| 18 | 20-Apr-2026 | 03:52 | G4 | 620250 | 3.3.1 | 9 | E-12 | Sensor plausibility warning, cleared by itself in 9 s. | None | 0 | N - self-cleared | 620250 | Not a failure | 11.3.2 Cleared by itself within 30 s. |
| 19 | 22-Apr-2026 | 15:18 | G2 | 662863 | 3.3.1 | 23.7 | E-12 | Exit side sensor bar dead. Gate held open, would not go back in service. | Sensor bar SB-2 replaced. | 165 | C | 662863 | Chargeable | 11.3.2 Gate went out of service. |
| 20 | 23-Apr-2026 | 13:05 | All |   | 3.3.1 | 20.3 | - | Planned stop. Service and belt tension check. | Tension 39 to 42 N on all gates. | 45 | N - planned |   | Planned | Planned service. |
| 21 | 24-Apr-2026 | 09:40 | G1 | 700417 | 3.3.1 | 14.4 | - | Forklift caught mains lead of G1 and pulled plug. | Plug refitted, lead re-routed. | 18 | N - external | 700417 | Not chargeable | 11.3.3(a) Outside interference. |
| 22 | 27-Apr-2026 | 09:42 | G4 | 750007 | 3.3.1 | 13.1 | E-02 | Control board would not boot after watchdog reset. 24 V rail OK, processor dead. | Control board replaced (new S/N CB-26-0388). See gate notes. | 225 | C | 750007 | Chargeable | 11.3.2 Gate went out of service. |
| 23 | 29-Apr-2026 | 02:37 | G5 | 772345 | 3.3.1 | 9.4 | E-40 | Both leaves stopped mid travel, controller not answering. | Night shift cycled mains, gate restarted. Logs show nothing. No fault found. | 31 | N - no fault found | 772345 | Chargeable | 11.3.2 Needed a person to restore it, "whether or not a cause is later found". |
| 24 | 30-Apr-2026 | 04:23 | G3 | 811634 | 3.3.1 | 10.8 | E-22 | Leaf lost drive, motor turning. Drive belt teeth sheared over about 60 mm. | Belt FA-41207 replaced, tension set. | 180 | C | 811634 | Chargeable | 11.3.2 and 11.3.4 Belt failed before its published interval of 1,500,000 cycles. |
| 25 | 30-Apr-2026 | 17:12 | G6 | 816525 | 3.3.1 | 24.2 | - | Rig PLC comms drop, G6 sled in aisle. | Rig PLC restarted, switch replaced. | 25 | N - rig | 816525 | Not chargeable | 11.3.3(a) Rig fault. |
| 26 | 02-May-2026 | 02:10 | All |   | 3.3.1 | 9.5 | - | Utility outage at yard, all gates went open and stayed open. Restarted on return of supply. | None needed | 240 | N - external |   | Not chargeable | 11.3.3(a) Yard supply. All six gates opened and stayed open. |
| 27 | 04-May-2026 | 11:26 | G4 | 121234 | 3.3.1 | 15.8 | E-22 | Jerky closing then no drive. Belt teeth stripped at motor pulley. | Belt FA-41207 replaced. | 165 | C | 871241 | Chargeable | 11.3.2 and 11.3.4 Belt failed before its published interval. |
| 28 | 06-May-2026 | 12:15 | G3 | 921833 | 3.3.1 | 20.3 | E-12 | Sensor plausibility warning, cleared by itself in 5 s. | None | 0 | N - self-cleared | 921833 | Not a failure | 11.3.2 Cleared by itself within 30 s. |
| 29 | 06-May-2026 | 13:51 | G1 | 918026 | 3.3.1 | 23.7 | E-22 | Loud bang, leaf stuck open. Belt parted, loose end wound into pulley. | Belt FA-41207 replaced, pulley cleaned. | 195 | C | 918026 | Chargeable | 11.3.2 and 11.3.4 Belt failed before its published interval. |
| 30 | 06-May-2026 | 13:52 | G1 | 918039 | 3.3.1 | 23.7 | E-05 | Drive fuse F2 open on G1. Happened as belt jammed (event before). | Fuse replaced with belt. | 0 | N - result of belt | 918039 | Not chargeable | 11.3.3(b) Caused directly by no. 29. |
| 31 | 07-May-2026 | 13:05 | All |   | 3.3.1 | 19.9 | - | Planned stop. Service and belt tension check. | Tension 39 to 43 N on all gates. | 45 | N - planned |   | Planned | Planned service. |
| 32 | 09-May-2026 | 00:54 | G6 | 963895 | 3.3.1 | 15.1 | E-22 | Leaf position wandering against encoder, then drive lost. Belt teeth worn and sheared. | Belt FA-41207 replaced, tension set. | 170 | C | 963895 | Chargeable | 11.3.2 and 11.3.4 Belt failed before its published interval. |
| 33 | 09-May-2026 | 10:30 | G2 | 957727 | 3.3.1 | 17.4 | - | Simulator PS-2 belt slipping, sled stalled in aisle. | Simulator belt tightened. | 40 | N - rig | 957727 | Not chargeable | 11.3.3(a) Rig fault. |

**Sheet: T-07 cycles**

| T-07 gate counters and total cycles |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rows 5 to 62 copied unchanged from T-07\_endurance\_log\_G1-G6.xlsx. |   |   |   |   |   |   |   |
| Date | Time | G1 | G2 | G3 | G4 | G5 | G6 |
| 16-Mar-2026 | 06:00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17-Mar-2026 | 06:00 | 18201 | 17998 | 18269 | 18031 | 18008 | 18175 |
| 18-Mar-2026 | 06:00 | 36351 | 35887 | 36471 | 35987 | 35791 | 36376 |
| 19-Mar-2026 | 06:00 | 54532 | 53785 | 54633 | 53980 | 53661 | 54590 |
| 20-Mar-2026 | 06:00 | 72690 | 71720 | 72893 | 72009 | 71430 | 72768 |
| 21-Mar-2026 | 06:00 | 90838 | 89690 | 91236 | 89986 | 89265 | 90979 |
| 22-Mar-2026 | 06:00 | 108988 | 107606 | 109541 | 107965 | 107157 | 109192 |
| 23-Mar-2026 | 06:00 | 127006 | 125585 | 127809 | 125942 | 125070 | 127364 |
| 24-Mar-2026 | 06:00 | 145076 | 143455 | 146054 | 144027 | 142884 | 145620 |
| 25-Mar-2026 | 06:00 | 163202 | 161400 | 164335 | 161973 | 160805 | 163864 |
| 26-Mar-2026 | 06:00 | 181363 | 179372 | 182652 | 179984 | 178686 | 182038 |
| 27-Mar-2026 | 06:00 | 199482 | 197314 | 200957 | 197966 | 196530 | 200341 |
| 28-Mar-2026 | 06:00 | 213797 | 211531 | 215391 | 212203 | 210679 | 214691 |
| 29-Mar-2026 | 06:00 | 231971 | 229451 | 233619 | 230284 | 228588 | 232852 |
| 30-Mar-2026 | 06:00 | 250018 | 247416 | 251874 | 248273 | 246384 | 251044 |
| 31-Mar-2026 | 06:00 | 268081 | 265402 | 270112 | 266233 | 264165 | 269264 |
| 01-Apr-2026 | 06:00 | 286189 | 283383 | 288443 | 284213 | 281982 | 287390 |
| 02-Apr-2026 | 06:00 | 304277 | 301285 | 306639 | 302213 | 299859 | 305611 |
| 03-Apr-2026 | 06:00 | 322422 | 319249 | 324967 | 320207 | 317723 | 323738 |
| 04-Apr-2026 | 06:00 | 340495 | 337236 | 343267 | 338159 | 335577 | 341962 |
| 05-Apr-2026 | 06:00 | 358615 | 355195 | 361552 | 356205 | 353382 | 360156 |
| 06-Apr-2026 | 06:00 | 376694 | 373202 | 379785 | 374206 | 371246 | 378343 |
| 07-Apr-2026 | 06:00 | 394895 | 391124 | 398026 | 392201 | 389091 | 396542 |
| 08-Apr-2026 | 06:00 | 412899 | 409071 | 416324 | 410259 | 407011 | 413272 |
| 09-Apr-2026 | 06:00 | 430981 | 427074 | 434608 | 428302 | 424998 | 431483 |
| 10-Apr-2026 | 06:00 | 449016 | 444959 | 452838 | 446257 | 442820 | 449685 |
| 11-Apr-2026 | 06:00 | 462631 | 458405 | 466567 | 459793 | 456210 | 463287 |
| 12-Apr-2026 | 06:00 | 480768 | 476296 | 484772 | 477827 | 474136 | 481443 |
| 13-Apr-2026 | 06:00 | 498898 | 494229 | 503081 | 495872 | 492002 | 499674 |
| 14-Apr-2026 | 06:00 | 517092 | 512244 | 521311 | 513857 | 509869 | 517798 |
| 15-Apr-2026 | 06:00 | 535196 | 530220 | 539577 | 531854 | 527719 | 535916 |
| 16-Apr-2026 | 06:00 | 553346 | 548139 | 557813 | 549799 | 545573 | 554119 |
| 17-Apr-2026 | 06:00 | 571498 | 566093 | 576107 | 567752 | 563426 | 572285 |
| 18-Apr-2026 | 06:00 | 589628 | 584066 | 594433 | 585769 | 581216 | 590433 |
| 19-Apr-2026 | 06:00 | 607746 | 602013 | 612706 | 603811 | 596935 | 608582 |
| 20-Apr-2026 | 06:00 | 625969 | 619990 | 630945 | 621841 | 614762 | 626873 |
| 21-Apr-2026 | 06:00 | 644019 | 637931 | 649231 | 639885 | 632635 | 645078 |
| 22-Apr-2026 | 06:00 | 662161 | 655926 | 667470 | 657916 | 650536 | 663289 |
| 23-Apr-2026 | 06:00 | 680270 | 671645 | 685742 | 675962 | 668426 | 681527 |
| 24-Apr-2026 | 06:00 | 697645 | 688849 | 703215 | 693156 | 685478 | 698934 |
| 25-Apr-2026 | 06:00 | 715870 | 706802 | 721487 | 711132 | 703413 | 717128 |
| 26-Apr-2026 | 06:00 | 733938 | 724783 | 739741 | 729209 | 721266 | 735279 |
| 27-Apr-2026 | 06:00 | 752039 | 742756 | 758095 | 747208 | 739079 | 753450 |
| 28-Apr-2026 | 06:00 | 770112 | 760724 | 776349 | 12233 | 757005 | 771614 |
| 29-Apr-2026 | 06:00 | 788314 | 778648 | 794604 | 30262 | 774871 | 789843 |
| 30-Apr-2026 | 06:00 | 806416 | 796542 | 812106 | 48195 | 792721 | 808027 |
| 01-May-2026 | 06:00 | 824593 | 814534 | 828832 | 66216 | 810612 | 826288 |
| 02-May-2026 | 06:00 | 840422 | 830246 | 844802 | 81927 | 826294 | 842123 |
| 03-May-2026 | 06:00 | 857785 | 847443 | 862319 | 99175 | 843414 | 859488 |
| 04-May-2026 | 06:00 | 875851 | 865321 | 880599 | 117157 | 861217 | 877720 |
| 05-May-2026 | 06:00 | 894006 | 883221 | 898854 | 132918 | 879113 | 895904 |
| 06-May-2026 | 06:00 | 912095 | 901237 | 917085 | 150947 | 896981 | 914070 |
| 07-May-2026 | 06:00 | 928036 | 919268 | 935323 | 168991 | 914837 | 932133 |
| 08-May-2026 | 06:00 | 945430 | 936438 | 952846 | 186276 | 931915 | 949535 |
| 09-May-2026 | 06:00 | 963540 | 954368 | 971077 | 204281 | 949774 | 965497 |
| 10-May-2026 | 06:00 | 981631 | 972318 | 989328 | 222226 | 967649 | 983606 |
| 11-May-2026 | 06:00 | 999714 | 990228 | 1007550 | 240249 | 985536 | 1001838 |

… (10 more rows in the original file)

**Sheet: T-07 MCBF**

| T-07 Mean cycles between chargeable failures (11.3.1) |   |   |   |   |
|---|---|---|---|---|
| Fixed-length test. Lower 80 % one-sided bound = 2T / chi-square(80 %, 2r + 2). Required: 400,000 cycles. |   |   |   |   |
| Total cycles, T | 6029364 |   |   |   |
| Required, cycles | 400000 |   |   |   |
| Case | Failures, r | Point value T / r | Lower bound at 80 % | Meets 400,000? |
| This report: all chargeable failures | 14 | 430669 | 332653 | No |
| First pass in the yard log (class C) | 8 | 753670 | 529832 | Yes |
| First pass plus the two E-40 stops | 10 | 602936 | 441688 | Yes |
| This report if the four E-27 cold stops could be excluded | 10 | 602936 | 441688 | Yes |
| Chargeable failures by code |   |   |   |   |
| Code | Failures |   |   |   |
| E-27 | 4 | close time-out in the cold |   |   |
| E-22 | 4 | drive belt |   |   |
| E-40 | 2 | controller not answering, no fault found |   |   |
| E-31 | 1 | latch solenoid |   |   |
| E-18 | 1 | encoder harness |   |   |
| E-12 | 1 | sensor bar SB-2 dead |   |   |
| E-02 | 1 | control board |   |   |
| Total | 14 |   |   |   |
| Most chargeable failures that still pass, for a given test length |   |   |   |   |
| Test | Cycles | Most failures | Lower bound at that number | Lower bound with one more |
| This test | 6029364 | 11 | 408033 | 379270 |
| This test plus 2,000,000 cycles | 8029364 | 15 | 417475 | 394800 |
| New test of 7,500,000 cycles | 7500000 | 14 | 413791 | 389952 |
| What this means for the first lot (48 gates, year 1) |   |   |   |   |
| Forecast cycles, year 1 | 27151940 |   |   |   |
| Chargeable failures a year at the rate seen in the yard | 63.046 |   |   |   |
| Same, without cold stops (E-27) and belts replaced before they fail (E-22) | 27.0197 |   |   |   |
| Expected failures a year of a part that failed once in the yard | 4.5033 |   |   |   |

**Sheet: T-07 cold**

| Was it ever cold enough after April 10 to test the E-27 fix? |   |   |   |   |   |
|---|---|---|---|---|---|
| Hourly yard readings in columns F to H, copied unchanged. E-27 stops happened with the gearbox between 0.9 and 2.3 °C. |   |   |   |   |   |
|   |   |   | Time | Ambient, °C | Gearbox, °C |
| Firmware change, restart after the stop | 2026-04-10 14:00 |   | 2026-03-16 06:00 | 6.8 | 8.8 |
| Gearbox temperature needed to bring on E-27, °C (highest of four events) | 2.3 |   | 2026-03-16 07:00 | 7.4 | 8.6 |
|   |   |   | 2026-03-16 08:00 | 8.4 | 9.1 |
|   | Before change | After change | 2026-03-16 09:00 | 9.8 | 10.1 |
| Hours logged | 608 | 749 | 2026-03-16 10:00 | 11.1 | 11.3 |
| Hours with gearbox at or below 2.3 °C | 15 | 0 | 2026-03-16 11:00 | 12.4 | 12.5 |
| Lowest gearbox, °C | 0.9 | 8 | 2026-03-16 12:00 | 14.1 | 14 |
| Lowest ambient, °C | -0.4 | 6.7 | 2026-03-16 13:00 | 15.6 | 15.5 |
| E-27 stops | 4 | 0 | 2026-03-16 14:00 | 16.4 | 16.6 |
|   |   |   | 2026-03-16 15:00 | 17.4 | 17.6 |
| At 8 °C the old 2.60 A limit would have closed the gate too (ECN-0231 bench table), |   |   | 2026-03-16 16:00 | 17.6 | 18.2 |
| so "no E-27 since April 10" says nothing about the fix. |   |   | 2026-03-16 17:00 | 16.6 | 18 |
|   |   |   | 2026-03-16 18:00 | 16.6 | 17.8 |
|   |   |   | 2026-03-16 19:00 | 15.6 | 17.2 |
|   |   |   | 2026-03-16 20:00 | 14.4 | 16.2 |
|   |   |   | 2026-03-16 21:00 | 12.5 | 14.8 |
|   |   |   | 2026-03-16 22:00 | 11 | 13.3 |
|   |   |   | 2026-03-16 23:00 | 9.7 | 11.9 |
|   |   |   | 2026-03-17 | 9.7 | 11.3 |
|   |   |   | 2026-03-17 01:00 | 8.6 | 10.4 |
|   |   |   | 2026-03-17 02:00 | 8 | 9.7 |
|   |   |   | 2026-03-17 03:00 | 7.6 | 9.1 |
|   |   |   | 2026-03-17 04:00 | 7.5 | 8.9 |
|   |   |   | 2026-03-17 05:00 | 7.6 | 8.8 |
|   |   |   | 2026-03-17 06:00 | 8 | 8.9 |
|   |   |   | 2026-03-17 07:00 | 8.6 | 9.3 |
|   |   |   | 2026-03-17 08:00 | 9.7 | 10.1 |
|   |   |   | 2026-03-17 09:00 | 10.8 | 11.1 |
|   |   |   | 2026-03-17 10:00 | 12.5 | 12.5 |
|   |   |   | 2026-03-17 11:00 | 13.9 | 13.8 |
|   |   |   | 2026-03-17 12:00 | 15.4 | 15.3 |
|   |   |   | 2026-03-17 13:00 | 16.8 | 16.7 |
|   |   |   | 2026-03-17 14:00 | 17.9 | 17.9 |
|   |   |   | 2026-03-17 15:00 | 18.1 | 18.6 |
|   |   |   | 2026-03-17 16:00 | 19 | 19.4 |
|   |   |   | 2026-03-17 17:00 | 18.4 | 19.4 |
|   |   |   | 2026-03-17 18:00 | 18 | 19.3 |
|   |   |   | 2026-03-17 19:00 | 16.4 | 18.3 |
|   |   |   | 2026-03-17 20:00 | 15.7 | 17.4 |
|   |   |   | 2026-03-17 21:00 | 13.7 | 16 |
|   |   |   | 2026-03-17 22:00 | 12.3 | 14.6 |
|   |   |   | 2026-03-17 23:00 | 10.8 | 13.1 |
|   |   |   | 2026-03-18 | 9.1 | 11.5 |
|   |   |   | 2026-03-18 01:00 | 8.1 | 10.3 |
|   |   |   | 2026-03-18 02:00 | 7.5 | 9.3 |
|   |   |   | 2026-03-18 03:00 | 7.2 | 8.7 |
|   |   |   | 2026-03-18 04:00 | 7.1 | 8.4 |
|   |   |   | 2026-03-18 05:00 | 7.2 | 8.3 |
|   |   |   | 2026-03-18 06:00 | 7.5 | 8.5 |
|   |   |   | 2026-03-18 07:00 | 8.2 | 8.9 |
|   |   |   | 2026-03-18 08:00 | 9.1 | 9.6 |
|   |   |   | 2026-03-18 09:00 | 10.4 | 10.7 |
|   |   |   | 2026-03-18 10:00 | 11.9 | 11.9 |
|   |   |   | 2026-03-18 11:00 | 13.4 | 13.4 |
|   |   |   | 2026-03-18 12:00 | 14.6 | 14.7 |
|   |   |   | 2026-03-18 13:00 | 16.2 | 16.1 |
|   |   |   | 2026-03-18 14:00 | 17.1 | 17.3 |

… (1,300 more rows in the original file)

**Sheet: Belt life**

| Drive belt FA-41207: life and B10 from T-07 (11.3.4) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Weibull, maximum likelihood, belts still running counted as suspended. B10 = cycles by which 10 % of belts have failed. |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Bisection for beta |   |   |   |
| Belt | Cycles | Failed (1) or still running (0) |   | t^beta | t^beta x ln t | ln t if failed | Low | High | Mid | Equation at mid |
| G3 first belt | 811634 | 1 |   | 0.0844 | -0.0176 | -0.2087 | 1 | 50 | 25.5 | 0.0634 |
| G4 first belt (750,007 + 121,234) | 871241 | 1 |   | 0.1954 | -0.0269 | -0.1378 | 1 | 25.5 | 13.25 | 0.012 |
| G1 first belt | 918026 | 1 |   | 0.3631 | -0.0311 | -0.0855 | 1 | 13.25 | 7.125 | -0.0696 |
| G6 first belt | 963895 | 1 |   | 0.6469 | -0.0238 | -0.0368 | 7.125 | 13.25 | 10.1875 | -0.0179 |
| G2 first belt, no cracks at tear-down | 999154 | 0 |   | 0.99 | -0.0008 | 0 | 10.1875 | 13.25 | 11.7188 | -0.0012 |
| G5 first belt, two teeth cracked at tear-down | 994456 | 0 |   | 0.9363 | -0.0052 | 0 | 11.7188 | 13.25 | 12.4844 | 0.0058 |
| G3 second belt | 205050 | 0 |   | 0 | -0 | 0 | 11.7188 | 12.4844 | 12.1016 | 0.0024 |
| G4 second belt | 128045 | 0 |   | 0 | -0 | 0 | 11.7188 | 12.1016 | 11.9102 | 0.0006 |
| G1 second belt | 90753 | 0 |   | 0 | -0 | 0 | 11.7188 | 11.9102 | 11.8145 | -0.0003 |
| G6 second belt | 47110 | 0 |   | 0 | -0 | 0 | 11.8145 | 11.9102 | 11.8623 | 0.0002 |
| Sum |   | 4 |   | 3.2161 | -0.1054 | -0.4688 | 11.8145 | 11.8623 | 11.8384 | -0.0001 |
|   |   |   |   |   |   |   | 11.8384 | 11.8623 | 11.8503 | 0.0001 |
| Shape, beta (solved in columns I to L) | 11.8446 |   |   |   |   |   | 11.8384 | 11.8503 | 11.8444 | -0 |
| Scale, eta, cycles | 981754 |   |   |   |   |   | 11.8444 | 11.8503 | 11.8474 | 0 |
| B10 life, cycles | 811878 |   |   |   |   |   | 11.8444 | 11.8474 | 11.8459 | 0 |
| Check: likelihood equation, should be zero | 0 |   |   |   |   |   | 11.8444 | 11.8459 | 11.8451 | 0 |
| Lower 80 % one-sided bound on B10, cycles | 739116 | Profile likelihood, computed outside this workbook. Typed in, for information. |   |   |   |   | 11.8444 | 11.8451 | 11.8447 | 0 |
| Earliest belt failure, cycles | 811634 |   |   |   |   |   | 11.8444 | 11.8447 | 11.8445 | -0 |
|   |   |   |   |   |   |   | 11.8445 | 11.8447 | 11.8446 | 0 |
| Intervals compared |   |   |   |   |   |   | 11.8445 | 11.8446 | 11.8446 | -0 |
| Interval | Cycles | Share of belts failed by then | At or below B10? |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| Offered in this report | 750000 | 0.0404 | Yes |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| B10 | 811878 | 0.1 | Yes |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| Busiest aisle L07, one year | 1036330 | 0.8501 | No |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| MS-FG Rev B, published | 1500000 | 1 | No |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| Months to reach the offered interval at L07 | 8.6845 |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
| Months to reach B10 at L07 | 9.401 |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
| Proving an improved belt: six belts, none failing, 80 % confidence |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
| Assumed shape, beta | Cycles on each belt | B10 shown | B10 needed (L07, one year) |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
| 5 | 1250000 | 1,036,909.84 | 1036330 |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
| 8 | 1250000 | 1,112,191.00 | 1036330 |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| 11.8446 | 1250000 | 1,155,170.22 | 1036330 |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
| 1,250,000 cycles on each of six belts without a failure just shows the life needed at beta = 5, with margin above that. The yard belts gave beta near 12. |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | -0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |
|   |   |   |   |   |   |   | 11.8446 | 11.8446 | 11.8446 | 0 |

… (6 more sheets in the original file: Aisles and parts, Cal LC-118, T-03 raw, T-03 filtered, T-04 trials, Chamber log)

## QTR-2207\_Qualification\_Test\_Report.docx

[Open the file](output/QTR-2207_Qualification_Test_Report.docx) · Word document, 567 KB

Fare gates FG-1000 (standard aisle) and FG-1000-W (wide aisle) \| QTR-2207, submittal 11-09  
East Shore Transit District, Contract FG-1140, Fare Gate Renewal \| June 19, 2026

[TABLE]

Table 1. Compliance with Sections 11.2 and 11.3

**Why not**

- **Closing force.** On April 10 we raised the motor current limit to cure stoppages in the cold, and did not test the force again. We estimate that a closing leaf now presses on a person with about 179 N. The limit is 150 N. At the earlier setting we measured 146 N.

- **Small children.** In 482 trials with a child-size dummy, the leaves touched it 3 times, each time in dark clothing. That proves detection of at least 98.4 percent. The contract asks for 99.0.

- **Cold.** The test at 20 °F was run before the gate had cooled down, so it does not count. This also leaves emergency opening in the cold unproven.

- **Reliability.** 14 failures in 6.03 million cycles supports 333,000 cycles between failures, against 400,000 required. Drive belts wear out in about half the life we published.

Of the 13 requirements tested under Sections 11.2 and 11.3, **5 are met, 4 are not met and 4 are shown only in part** (Section 1).

**What has to happen by July 15**

|     | **Action**                                                                                                                                                      | **We will know it is done when**                                                                                                                                         |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Put the current limit back to its earlier setting. Test closing force again, on standard gates as well as wide.                                                 | Every test is within 150 N (300 N peak), and each installed gate passes its own force check before it opens.                                                             |
| 2   | Fix detection of dark clothing on children, or protect them another way in the meantime.                                                                        | The child test is repeated with no more than 1 touch in 480, or the Safety Manager has agreed in writing to interim protection, such as an attendant at every gate line. |
| 3   | Prove normal and emergency operation at 50 °F, the lowest temperature for this opening. Check emergency opening with a failed latch coil or controller as well. | All tests at 50 °F pass. The Safety Manager has seen the fault results and agrees in writing to the 50 °F limit.                                                         |
| 4   | Release the gates with conditions (11.4.4).                                                                                                                     | The District has signed a release that lists what is still open.                                                                                                         |

Table 2. Conditions for opening on July 20

**After opening.** Cold-weather operation must be fixed and proven before November 1. Full qualification needs a new endurance run over the winter, with results by the end of February 2027. **Belts:** plan on a new drive belt every 750,000 cycles. That is every 9 months at the busiest aisle, every 16 months at a typical one, and about 37 belts a year over all 48 gates.

**About this document**

| **Report**       | QTR-2207, first issue. Contract submittal 11-09 under Technical Provisions 11.4.3.                                               |
|------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Date**         | June 19, 2026. Covers tests from March 2 to May 11, 2026, and records received to June 2, 2026.                                  |
| **Product**      | Two-leaf swing-barrier fare gates FG-1000 and FG-1000-W, drawings Rev D.                                                         |
| **Judged as**    | The configuration planned for the first lot: Rev D, firmware 3.3.1, 48 gates (44 standard, 4 wide), serial numbers from 26-0031. |
| **Calculations** | Workbook QTR-2207_Calculations.xlsx. Every calculated figure here can be followed there to the raw data.                         |

Table 3. Proposed calendar to July 20

**Sign-off**

| **Role**           | **Name**                            | **Signature** | **Date** |
|--------------------|-------------------------------------|---------------|----------|
| Prepared by        | Kayla Pierce, Mechatronics Engineer |               |          |
| Approved for issue | Eric Schultz                        |               |          |

Table 4. Life-limited parts

**Contents**

[1. Result for each requirement 3](#result-for-each-requirement)

[2. What has to happen, and how we will know 4](#what-has-to-happen-and-how-we-will-know)

[3. How often parts will be changed 6](#how-often-parts-will-be-changed)

[4. What was tested 6](#what-was-tested)

[5. Test results, T-01 to T-10 8](#test-results-t-01-to-t-10)

[6. Endurance, failures and belt life (T-07) 12](#endurance-failures-and-belt-life-t-07)

[7. Departures from the procedure and gaps in the records 14](#departures-from-the-procedure-and-gaps-in-the-records)

[8. Assumptions and limits 15](#assumptions-and-limits)

[Appendix A. Belt changes by aisle 16](#appendix-a.-belt-changes-by-aisle)

[Appendix B. Terms, people and records 16](#appendix-b.-terms-people-and-records)

#### 1. Result for each requirement

Each clause is judged for the gates planned for shipment, with firmware 3.3.1. “Shown in part” means the results were inside the limit at 23 °C and 49 °C, but there is no valid test at −7 °C. The clause covers the whole range, so it cannot be called met until that test is done.

| **Clause** | **Requirement**                                                             | **Result**        | **What we found**                                                                                                    | **See**  |
|------------|-----------------------------------------------------------------------------|-------------------|----------------------------------------------------------------------------------------------------------------------|----------|
| 11.2.1     | Clear opening: 915 mm wide aisle, 560 mm standard                           | **Met**           | Smallest readings 920 mm and 565 mm.                                                                                 | 5.1      |
| 11.2.2     | Opens in 0.60 s or less, 95 % of the time, −7 to 49 °C                      | **Shown in part** | 95 % of openings within 0.545 s at 23 and 49 °C. Not shown at −7 °C.                                                 | 5.2, 5.5 |
| 11.2.3     | Closes in 0.90 s or less, 95 % of the time, −7 to 49 °C                     | **Shown in part** | 95 % of closings within 0.794 s at 23 and 49 °C. Not shown at −7 °C.                                                 | 5.2, 5.5 |
| 11.2.4     | Closing force: peak 300 N, effective 150 N, at any height                   | **Not met**       | Effective force about 179 N, estimated. The shipping setting was never measured. Peak about 256 N, inside its limit. | 5.3      |
| 11.2.5     | Detects adult, child and wheeled case: 99.0 % at 95 % confidence, each      | **Not met**       | Adult 99.02 % and wheeled case 99.38 % pass. Child 98.40 % does not.                                                 | 5.4      |
| 11.2.6     | Sound: 65 dBA at 1.0 m                                                      | **Met**           | 64.6 dBA at the loudest side, after taking out the noise of the hall.                                                | 5.6      |
| 11.2.7     | Opens, closes and latches from −7 to 49 °C                                  | **Shown in part** | 100 of 100 cycles at 23 and at 49 °C. The −7 °C test was not valid.                                                  | 5.5      |
| 11.2.8     | Loss of power: opens within 2.0 s and stays open, −7 to 49 °C               | **Shown in part** | Slowest 1.28 s at 23 and 49 °C. Not shown at −7 °C.                                                                  | 5.7      |
| 11.2.9     | Cabinet IP54                                                                | **Met**           | Complies, outside laboratory.                                                                                        | 5.8      |
| 11.2.10    | Electrostatic discharge, criterion B                                        | **Met**           | Criterion B, outside laboratory.                                                                                     | 5.8      |
| 11.2.11    | Works from 108 to 132 V                                                     | **Met**           | 150 of 150 cycles.                                                                                                   | 5.1      |
| 11.3.1     | At least 400,000 cycles between failures, at 80 % confidence                | **Not met**       | 332,653 cycles. 14 chargeable failures in 6,029,364 cycles.                                                          | 6.2      |
| 11.3.4     | Parts last 12 months at the busiest aisle, and intervals are backed by test | **Not met**       | Drive belt B10 life is 811,878 cycles, or 9.4 months at aisle L07. The published interval of 1,500,000 is withdrawn. | 6.3      |
| 11.3.5     | Frames and cabinets designed for 20 years                                   | Separate          | Shown by calculation in submittal 11-06, not here.                                                                   | \-       |

Table 5. Workload to plan for, at the year 1 traffic forecast

Clauses 11.3.2 and 11.3.3 define a failure and which failures count. They are applied in Section 6. Under 11.4.2, each result is compared directly with its limit, and measurement uncertainty is reported beside it (Table 8) but not added.

**Qualified configuration.** Clause 11.1.4 grants qualification to one drawing revision and one firmware version. This report does not support qualifying Rev D with firmware 3.3.1. Nor does it support full qualification with the earlier firmware 3.2.4, which stopped in the cold.

#### 2. What has to happen, and how we will know

We recommend three stages. The District may release gates in stages or with conditions (11.4.4). Any condition on closing force, obstruction detection or loss of power needs the written agreement of the District Safety Manager.

##### 2.1 Stage 1: limited opening on July 20

[TABLE]

Table 6. Test gates

**Why these four are enough for a summer opening.** At 2.60 A the wide gate met the force limit, closed within time, and ran 2.69 million cycles in the yard with no cold stoppage whenever the gearbox was above 2.3 °C. The bench table in the change notice shows that 2.30 A is enough at 10 °C, so 2.60 A leaves something in hand.

**Order matters.** Detection keeps the leaves off people. The force limit protects anyone the sensors miss. We do not recommend opening on interim child protection unless item 1 has passed.

**Three things could still stop July 20.** The first is force on the standard gate, which has never been measured (Section 5.3) and covers 44 of the 48 aisles. The second is emergency opening with a failed part, if a gate with a dead latch coil turns out to stay shut. The third is child detection: the sensor fix has no design yet, so the date may rest on the interim protection. Repeating the child test with the sensors unchanged would pass only about one time in five, and would not make children any safer.

| **Date, 2026**                 | **Step**                                                                                                                                                                                                    |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Mon, June 22**               | Farallon gives the District notice of the retests (10 days, clause 11.4.1) and issues the change notice for the new firmware. Same week: an informal force check on a standard gate, to give early warning. |
| **Thu, July 2 to Thu, July 9** | Formal retests for items 1 to 3, with supply voltage (T-01) and times (T-02) repeated on a standard gate. The District is welcome to attend.                                                                |
| **Fri, July 10**               | Farallon issues an addendum to this report with the results.                                                                                                                                                |
| **Wed, July 15**               | Go or no-go meeting. Release signed, or the date moves.                                                                                                                                                     |
| **By Sun, July 19**            | Setting and force checked on each installed gate.                                                                                                                                                           |

Table 7. Which firmware each test was run on

##### 2.2 Stage 2: cold weather, before November 1

No single current setting meets both the force limit and the cold requirement. The highest setting that stays within 150 N is about 2.68 A. The lowest that closed the gate at −7 °C was 3.12 A (Figure 3). So this needs a design change and not another adjustment. The options are a low-temperature grease, a gearbox heater, or a current limit that rises only when the gearbox is cold.

**Done when**, on one firmware release and with the gearbox within 2 °C of −7 °C and changing by no more than 2 °C an hour:

- T-05 and T-08 pass at −7 °C: 100 of 100 cycles within the time limits, and ten power-loss openings within 2.0 s.

- T-03 passes on both gate types at room temperature, and again cold, at whatever current the gate then uses.

- If sensor or firmware code has changed, T-04 passes again for all three classes.

Until then the 10 °C limit stays. If colder weather is forecast, the aisles should be set to stay open and be staffed. A change that cures the cold by going back above 2.68 A on a warm gate must not be accepted.

##### 2.3 Stage 3: full qualification, by the end of February 2027

One new endurance run can close both reliability items. Six gates in the final configuration, each with a new improved belt, run 1,250,000 cycles each (7.5 million in total). At the yard rate of 18,100 cycles a day this takes about 69 days. It should start by December 1 so that it runs through real cold.

**Done when:**

- No more than 14 chargeable failures in 7.5 million cycles. This gives at least 400,000 at 80 percent confidence (11.3.1).

- No belt fails. This shows, at 80 percent confidence and on a cautious view of belt wear (Weibull shape 5), a B10 life of one year at aisle L07 (11.3.4).

- The gearboxes spend at least 50 hours at or below 2 °C with no cold stoppage. In spring, 15 such hours brought four.

The target also matters for maintenance: the first belt change at aisle L07 falls due about April 10, 2027. The yard rig was due to be taken down by June 12, so it will have to be set up again.

#### 3. How often parts will be changed

These intervals replace those in maintenance schedule MS-FG Rev B, which should be reissued before July 20. Where an interval is in both cycles and time, use whichever comes first.

[TABLE]

Table 8. Instruments

**Belts.** At 750,000 cycles about 4 in 100 belts would already have failed. Waiting until 1,500,000 would mean nearly all of them fail in service. Eight aisles need a belt more often than once a year: L07, H12, L19, L11, L13, L02, L05 and H19. The contract allows no aisle to need that, so we owe the District a better belt (Stage 3). Appendix A gives the figure for each aisle.

| **For all 48 gates**                                                   | **First 12 months** | **Each year after**    |
|------------------------------------------------------------------------|---------------------|------------------------|
| Planned belt changes                                                   | 8                   | About 37               |
| Labor for belts (two people, 2.5 h each)                               | 40 person-hours     | About 190 person-hours |
| Routine service from MS-FG (cleaning, tension, bolts, power-loss test) | About 170 h         | About 170 h            |
| Unplanned failures that need a person                                  | About 27            | About 27               |

Table 9. Highest run at each height, uncertainty ±1.5 percent of the measured values

- **Belt tension** must be checked every 250,000 cycles or 6 months. At L07 that is every 3 months.

- **Belt stock.** The maker needs 5 weeks. We suggest holding six at opening.

- **Unplanned failures.** The figure of 27 assumes that belts are changed on time and the cold problem is kept away. If neither is managed, the yard rate points to about 63 a year. The yard saw one failure each of a solenoid, sensor bar, encoder harness and control board. That suggests 4 or 5 of each a year, from very little data. We suggest holding three of each.

#### 4. What was tested

##### 4.1 Gates

| **Gate** | **Serial no.**     | **Type and drawing**    | **Used for**                         |
|----------|--------------------|-------------------------|--------------------------------------|
| FG-Q1    | 26-0017            | Wide, FG-1000-W Rev D   | T-01 to T-06, T-08                   |
| FG-Q2    | 26-0018            | Wide, FG-1000-W Rev D   | T-09, T-10 at the outside laboratory |
| G1 to G4 | 26-0021 to 26-0024 | Standard, FG-1000 Rev D | T-07. G1 also for clear opening      |
| G5, G6   | 26-0025, 26-0026   | Wide, FG-1000-W Rev D   | T-07                                 |

Table 10. Detection trials, April 21 to 24

Both types use the same drive unit (DU-40), controller (CB-26), drive belt (FA-41207) and firmware. The leaves have the same inertia. The procedure was QTP-2207 Rev C, accepted by the District on February 27, 2026 (letter ESTD-FG-0093).

##### 4.2 The change made on April 10

Between March 19 and April 4 four of the six yard gates stopped in the early morning, with fault code E-27: the leaf ran out of force just short of the latch. Change notice ECN-0231 put this down to cold grease in the gearbox. It raised the close current limit, parameter P-117, from 2.60 A to 3.30 A, and the firmware went from 3.2.4 to 3.3.1. No other parameter, part or drawing changed.

That limit also sets how hard a closing leaf can press on a person. The change notice recorded no effect on the test procedure, so T-03, done a month earlier, was not repeated. It should have been.

| **Test**                           | **Date, 2026**      | **Firmware** | **P-117** | **Still valid for firmware 3.3.1?**                                                              |
|------------------------------------|---------------------|--------------|-----------|--------------------------------------------------------------------------------------------------|
| T-01 Opening, supply               | March 2 to 3        | 3.2.4        | 2.60 A    | Yes. Dimensions are unaffected. A higher limit does not stop the gate running from 108 to 132 V. |
| T-02 Times                         | March 5             | 3.2.4        | 2.60 A    | Replaced by the T-05 times, taken on 3.3.1.                                                      |
| T-03 Force                         | March 10            | 3.2.4        | 2.60 A    | **No.** The change acts directly on force.                                                       |
| T-05, T-08 Temperature, power loss | April 14 to 15      | 3.3.1        | 3.30 A    | Yes at 23 and 49 °C                                                                              |
| T-04 Detection                     | April 21 to 24      | 3.3.1        | 3.30 A    | Yes                                                                                              |
| T-06 Sound                         | April 28            | 3.3.1        | 3.30 A    | Yes                                                                                              |
| T-07 Endurance                     | March 16 to May 11  | Both         | Both      | Yes. 2.69 million cycles before, 3.34 million after.                                             |
| T-09, T-10 Enclosure, discharge    | March 25 to April 2 | 3.2.4        | 2.60 A    | Yes. Cabinet and sensor code are unchanged.                                                      |

Table 11. The four touches

##### 4.3 Instruments and uncertainty

| **Asset**   | **Instrument**                     | **Used in**      | **Uncertainty (95 %)** | **Calibration due**     |
|-------------|------------------------------------|------------------|------------------------|-------------------------|
| LC-118      | Load cell, 500 N, on fixture CF-03 | T-03             | 1.5 % of reading       | June 12, 2026 (see 5.3) |
| DAQ-06      | Data recorder, 1 kHz               | T-03             | 0.1 %                  | January 9, 2027         |
| HT-02       | High-speed timer                   | T-02, T-05, T-08 | 0.005 s                | November 3, 2026        |
| TM-07       | Tape, class I                      | T-01             | 0.5 mm                 | August 18, 2026         |
| PS-11       | Variable AC supply                 | T-01             | 0.5 V                  | December 2, 2026        |
| SLM-04      | Sound level meter, class 1         | T-06             | 1.0 dB                 | October 27, 2026        |
| EC-2        | Walk-in chamber, air probe         | T-05, T-08       | 0.8 °C                 | January 15, 2027        |
| TC-31 to 33 | Thermocouples, type T              | T-05, T-08       | 0.6 °C                 | January 15, 2027        |

Table 12. T-05, FG-Q1 on firmware 3.3.1

All were in date when used. The outside laboratory lists its own instruments in report RC-26-1183, also in date.

#### 5. Test results, T-01 to T-10

##### 5.1 T-01 Clear opening and supply voltage (11.2.1, 11.2.11): met

The opening between open leaves was taped at 300, 700 and 1,100 mm above the floor. The wide gate FG-Q1 gave 921, 920 and 922 mm (915 needed). The standard gate G1 gave 566, 565 and 567 mm (560 needed). FG-Q1 then ran 50 cycles each at 108, 120 and 132 V, and completed all 150. A scratch on the left shroud was touched up.

##### 5.2 T-02 Opening and closing time (11.2.2, 11.2.3): shown in part

FG-Q1 ran 300 cycles at 22.6 °C on firmware 3.2.4. Of the openings, 298 (99.3 percent) took 0.60 s or less, and the 95th percentile was 0.573 s. All 300 closings took 0.90 s or less, with a 95th percentile of 0.817 s. The limits also apply at −7 °C and 49 °C. Those times are in Section 5.5.

##### 5.3 T-03 Closing force (11.2.4): not met for the planned shipment

**Method.** A load cell behind a 10 N/mm spring was held in the path of the left leaf of FG-Q1, with the sensors masked so that the leaf made contact. There were three runs at each height, recorded at 1 kHz. Each trace was zeroed on its first 100 ms, corrected for the load cell error below, and filtered at 100 Hz. Peak and effective force were then read as clause 11.2.4 defines them.

(picture: Drawing of an aisle with three measuring points at 1100, 700 and 300 mm, and of the spring and load cell fixture)

Figure 1. Measuring points and fixture for T-03 (from QTP-2207 Rev C)

(picture: Force against time for one run, showing the 250 N peak and 146 N effective force)

Figure 2. Run R02 at 1,100 mm and 2.60 A, which gave the highest effective force

**Load cell correction.** When LC-118 went for calibration on May 20, 2026 it was reading 4.0 percent low. Nothing shows when that began. We assume the full error was there on March 10, so all forces are raised by 4.0 percent. The conclusions are the same without it (assumption 1, Section 8).

| **Height**       | **Peak, N**   | **Effective, N** | **Firmware and setting**     |
|------------------|---------------|------------------|------------------------------|
| 1,100 mm (worst) | 254           | 146.4            | 3.2.4, 2.60 A, measured      |
| 700 mm           | 246           | 142.5            | 3.2.4, 2.60 A, measured      |
| 300 mm           | 237           | 138.8            | 3.2.4, 2.60 A, measured      |
| **1,100 mm**     | **about 256** | **about 179**    | **3.3.1, 3.30 A, estimated** |
| Limit            | 300           | 150              |                              |

Table 13. Sound, highest run on each side, uncertainty ±1.0 dB

**What the April change did.** Runs at 2.00, 2.30 and 2.60 A show the effective force rising by 45.9 N for each ampere, in a straight line. During contact the motor sits at the current limit, so the force follows the limit. At 3.30 A that gives 179 N. This is an estimate, taken beyond the range measured, but it is 29 N over the limit and we treat the requirement as not met.

(picture: Effective force against current limit, with the 150 N limit at 2.68 A and the cold requirement at 3.12 A)

Figure 3. Force needs a low current limit; cold needs a high one. The cold figures come from one bench drive unit (ECN-0231)

**What 2.60 A does not yet prove.** The result passes by only 3.6 N, on one leaf of one wide gate. The standard gate was not measured. It has a shorter leaf for its narrower aisle, so the same motor effort may press harder at its edge. Equal leaf inertia covers the first impact, but not this steady push. Until a standard gate is measured, 44 of the 48 aisles have no force result. That is why Stage 1 covers both types, both leaves and every installed gate.

##### 5.4 T-04 Obstruction detection (11.2.5): not met

Dummies and a wheeled case were moved through FG-Q1 in light, mid and dark finishes, at two speeds and three lateral positions, in indoor light and low sun. A detection means the leaves stopped or reopened without touching. The last column is what the trials prove at 95 percent confidence (exact binomial, one-sided).

| **Class**     | **Valid trials** | **Void** | **Touched** | **Observed** | **Proven at 95 % confidence** | **99.0 % needed** |
|---------------|------------------|----------|-------------|--------------|-------------------------------|-------------------|
| Adult         | 480              | 1        | 1           | 99.79 %      | 99.02 %                       | **Met**           |
| Child, 900 mm | 482              | 1        | 3           | 99.38 %      | 98.40 %                       | **Not met**       |
| Wheeled case  | 480              | 1        | 0           | 100 %        | 99.38 %                       | **Met**           |

Table 14. The 14 chargeable failures

**Two trials recorded as void are counted here as misses.** In trial 545 the leaf touched the child dummy at head height (black hood). In trial 614 it hit the dummy, and the log says the sensors did not pick up the navy jacket. QTP-2207 allows a void only when the set-up fails. In both cases the dummy was presented as planned and the gate touched it. Their repeats (546 and 615) stay in the count. Leaving them out changes nothing: 98.39 percent. Three trials with real set-up faults (80, 575 and 1048) remain void.

| **Trial** | **Class** | **Finish** | **Speed** | **Position** | **Light** | **Log entry**                             |
|-----------|-----------|------------|-----------|--------------|-----------|-------------------------------------------|
| 151       | Adult     | Dark       | 1.2 m/s   | Right        | Low sun   | Leaf touched dummy at hip                 |
| 545       | Child     | Dark       | 0.5 m/s   | Right        | Indoor    | Contact at head height, black hood        |
| 614       | Child     | Dark       | 1.2 m/s   | Left         | Low sun   | Leaf hit dummy, navy jacket not picked up |
| 630       | Child     | Dark       | 1.2 m/s   | Right        | Low sun   | Leaf closed on shoulder                   |

Table 15. How the result depends on what is counted

All four were in dark clothing, and three of the four in low sun. This is a pattern in the sensors, not chance. The adult class passes with nothing to spare: one more touch would have failed it.

##### 5.5 T-05 Temperature (11.2.7, and times in 11.2.2 and 11.2.3): shown in part

| **Condition** | **Gearbox at start** | **Gearbox change in the hour before** | **Closed and latched** | **Opening, 95th pct** | **Closing, 95th pct** | **Valid?** |
|---------------|----------------------|---------------------------------------|------------------------|-----------------------|-----------------------|------------|
| 23 °C         | 23.0 °C              | 0.1 °C                                | 100 of 100             | 0.543 s               | 0.794 s               | Yes        |
| 49 °C         | 49.0 °C              | 0.0 °C                                | 100 of 100             | 0.545 s               | 0.771 s               | Yes        |
| −7 °C         | **7.6 °C**           | **−9.2 °C**                           | 100 of 100             | 0.557 s               | 0.808 s               | **No**     |

Table 16. The other 19 log entries, not counted

The procedure asks for a soak of at least 2 hours **and** until the gate has stabilized as MIL-STD-810H defines it: the slowest part changes by no more than 2.0 °C an hour. The 2 hours were kept. The second condition was not. The chamber had come straight down from 49 °C, and the gearbox was still at 8 °C when the cycles began. Cold gearbox grease is what stopped the yard gates, so this test says nothing about −7 °C. When the log ended, at 14:30, the gearbox had reached only −2.3 °C.

(picture: Chamber air and gearbox temperature on April 15; the gearbox was near 8 °C when the minus 7 test began)

Figure 4. The −7 °C test began before the gearbox was cold

##### 5.6 T-06 Sound (11.2.6): met

Sound was averaged over ten cycles, 1.0 m from the cabinet on four sides, with three runs on each side. The hall ventilation could not be turned off, and alone gave 58.2 to 58.7 dBA. The clause limits the sound “produced by gate operation”, so the background is taken out by energy subtraction.

| **Side**           | **Highest reading, dBA** | **Background, dBA** | **Gate alone, dBA** |
|--------------------|--------------------------|---------------------|---------------------|
| Motor cabinet (P2) | 65.6                     | 58.7                | **64.6**            |
| Exit (P3)          | 63.8                     | 58.4                | 62.3                |
| Entry (P1)         | 63.5                     | 58.3                | 61.9                |
| Far cabinet (P4)   | 62.7                     | 58.2                | 60.8                |
| Limit              |                          |                     | 65                  |

Table 17. Departures and gaps

At the motor side the gate stands 6.9 dB above the background, so the correction of 1.0 dB is dependable. The margin of 0.4 dB is smaller than the uncertainty. Clause 11.4.2 judges the result as measured, and it is met.

##### 5.7 T-08 Loss of power (11.2.8): shown in part

Mains were cut with the leaves closed, ten times at each temperature. The slowest full opening was 1.28 s at 23 °C and 1.19 s at 49 °C, against a limit of 2.0 s. The leaves stayed open for 10 minutes without supply. In the trials meant for −7 °C the slowest was 1.42 s, but the gearbox was between 5.5 and 4.0 °C. They are useful for the 10 °C limit in Stage 1, not as proof at −7 °C. On May 2 the utility supply to the yard failed, and all six gates opened and stayed open.

**A point for the Safety Manager.** T-08 tested a healthy gate. In the yard there were faults that might defeat emergency opening, and the records do not say whether they would:

- April 7, G6: the latch did not release on an open command, because its coil had failed. If the latch needs current to release, a gate with this fault could stay shut when power is lost.

- April 1, G2, and April 29, G5: the controller stopped answering with the leaves half open. April 27, G4: the controller board died.

This opening is part of the station exit capacity. Section 11 does not ask for tests with failed parts, but we propose them in Stage 1: loss of power with the coil disconnected, and with the controller not answering. The result should be in front of the Safety Manager before he agrees to any condition on 11.2.8.

##### 5.8 T-09 and T-10 Enclosure and electrostatic discharge (11.2.9, 11.2.10): met

Redwood Coast Compliance Laboratories tested FG-Q2 from March 25 to April 2, 2026 (report RC-26-1183). In the dust test about 0.3 g entered, none of it on the controller, drive or sensors (IP5X). In the water test 4 mL collected in the base tray and drained, with none on live parts (IPX4). Discharges up to ±8 kV contact and ±15 kV air caused two short effects. The pictogram blinked and came back within 1 s. A sensor warning at −15 kV cleared by itself in 5 s, while the leaves went to open and back to normal. Both are criterion B.

#### 6. Endurance, failures and belt life (T-07)

##### 6.1 The run

Six gates ran in the open at our Livermore yard from March 16 to May 11, 2026, worked day and night by passenger simulators. Together they made **6,029,364 cycles**, against the 6,000,000 required. The controller board of G4 was replaced on April 27 and its counter restarted from zero, so the 750,007 cycles on the old board are added back.

##### 6.2 Failures and cycles between failures (11.3.1): not met

| **Log no.** | **Date** | **Gate** | **Cycles on gate** | **Gearbox, °C** | **Code** | **What happened**                                           |
|-------------|----------|----------|--------------------|-----------------|----------|-------------------------------------------------------------|
| 2           | March 19 | G1       | 54,174             | 1.5             | E-27     | Closing stopped 40 mm short of the latch, in the cold       |
| 5           | March 24 | G3       | 145,440            | 0.9             | E-27     | Same, 35 mm short                                           |
| 8           | March 29 | G6       | 232,902            | 2.3             | E-27     | Same, 25 to 30 mm short                                     |
| 10          | April 1  | G2       | 289,020            | 19.4            | E-40     | Controller not answering, leaves half open. No fault found  |
| 11          | April 4  | G2       | 336,737            | 2.3             | E-27     | Closing stopped 30 mm short, in the cold                    |
| 12          | April 7  | G6       | 401,402            | 15.4            | E-31     | Latch did not release, solenoid coil failed                 |
| 15          | April 16 | G5       | 549,469            | 17.5            | E-18     | Encoder signal lost, loose connector pin                    |
| 19          | April 22 | G2       | 662,863            | 23.7            | E-12     | Sensor bar dead, gate out of service                        |
| 22          | April 27 | G4       | 750,007            | 13.1            | E-02     | Control board dead                                          |
| 23          | April 29 | G5       | 772,345            | 9.4             | E-40     | Controller not answering, leaves mid travel. No fault found |
| 24          | April 30 | G3       | 811,634            | 10.8            | E-22     | Drive belt teeth sheared                                    |
| 27          | May 4    | G4       | 871,241            | 15.8            | E-22     | Drive belt teeth stripped                                   |
| 29          | May 6    | G1       | 918,026            | 23.7            | E-22     | Drive belt parted                                           |
| 32          | May 9    | G6       | 963,895            | 15.1            | E-22     | Drive belt teeth worn and sheared                           |

Table 18. Forecast cycles in year 1 and months between belts (L = Lakemont, H = Harbor Street)

The test was of fixed length, so the 80 percent one-sided lower bound is 2T / χ²(0.80; 2r + 2), with T total cycles and r failures. With 14 failures it is **332,653 cycles**. The simple average, 430,669, is above 400,000, but the clause asks for demonstrated confidence. Eleven failures or fewer would have passed.

**This count differs from the first-pass column in the yard log**, which had 8. Six more events count under the contract:

- **Two controller stops (E-40), nos. 10 and 23.** No fault was found, but a person had to restore the gate. Clause 11.3.2 counts such an event “whether or not a cause is later found”.

- **Four cold stops (E-27), nos. 2, 5, 8 and 11.** Clause 11.3.3(d) would excuse them if the April 10 change had been **shown effective** over 2,000,000 further cycles. The gates ran 3.34 million, but the weather had warmed. These stops came with the gearbox between 0.9 and 2.3 °C. After the change it was never below 8.0 °C, where the old setting would have closed the gate too. The fix also has to be withdrawn because of the closing force.

(picture: Yard gearbox temperature from March to May, with four E-27 stops before April 10 and none below 8 degrees after)

Figure 5. Gearbox temperature in the yard. After April 10 it was never cold enough to test the fix

| **Count**                               | **Failures** | **Lower bound, cycles** | **400,000?** |
|-----------------------------------------|--------------|-------------------------|--------------|
| This report                             | 14           | 332,653                 | **Not met**  |
| If the four cold stops could be excused | 10           | 441,688                 | **Met**      |
| First pass in the yard log              | 8            | 529,832                 | **Met**      |

Table 19. Terms

| **Reason**                                                                 | **Log nos.**                                               |
|----------------------------------------------------------------------------|------------------------------------------------------------|
| Caused by the test rig, the yard supply or outside interference, 11.3.3(a) | 1, 6, 13, 25, 33 (rig), 21 (forklift), 26 (utility outage) |
| Direct result of another counted failure, 11.3.3(b)                        | 30 (fuse, from the belt in no. 29)                         |
| Repeat of one fault before its first repair, 11.3.3(c)                     | 16, 17 (encoder, repeats of no. 15)                        |
| Cleared by itself within 30 s, not a failure under 11.3.2                  | 3, 9, 18, 28 (sensor warnings, 4 to 9 s)                   |
| Loss of indication only, not a failure under 11.3.2                        | 4 (pictogram segment)                                      |
| Planned stops                                                              | 7, 14, 20, 31                                              |

Table 20. People

##### 6.3 Drive belt life (11.3.4): not met


… (the rest is in the original file)
