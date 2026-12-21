# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## lims\_layout\_codes.xlsx

[Open the file](inputs/lims_layout_codes.xlsx) · Excel workbook, 14 KB

**Sheet: Files**

| Owyhee Bench Seed Co. - Seed Lab LIMS extract for biometrics |   |   |   |   |
|---|---|---|---|---|
| Samples received 3 July 2023 through 6 November 2026. Extract run 6 November 2026. Contact: Keith Ivanova, seed lab, kivanova@owyheebenchseed.com |   |   |   |   |
| Comma separated, header row, UTF-8. Dates are MM/DD/YYYY. Each month's extract is cumulative from July 2023, so later files repeat these rows and carry any status changes. |   |   |   |   |
| file | one row per | key | links to | notes |
| lims\_samples\_20261106.csv | Sample logged in at the lab | sample\_no |   | QC samples are the lab's own check seed. They have no lot or variety. |
| lims\_tests\_20261106.csv | Test ordered on a sample | test\_no | samples on sample\_no | A retest gets its own test\_no and points back through retest\_of. |
| lims\_reps\_20261106.csv | Replicate read in a count test (SG, CT, AA, TZ) | test\_no + rep | tests on test\_no | Number of reps and seeds per rep depend on the test, the crop and the year. Standard germ on sweet corn was 8 x 50 until August 2024 and 4 x 100 after. |
| lims\_purity\_20261106.csv | Purity test (PU) | test\_no | tests on test\_no | Weights in grams. |

**Sheet: Fields**

| file | field | type | description |
|---|---|---|---|
| lims\_samples\_20261106.csv | sample\_no | text 8 | Lab sample number, yy-nnnnn. Restarts each January. |
| lims\_samples\_20261106.csv | recv\_date | date | Date the sample reached the lab. |
| lims\_samples\_20261106.csv | samp\_type | text 3 | See Sample types. |
| lims\_samples\_20261106.csv | crop | text 2 | SC, ON, CR, BN. Same crop codes as the warehouse. |
| lims\_samples\_20261106.csv | variety\_code | text 10 | Variety code in use on the day the sample was logged. Not updated if the variety is later released under a new code. Blank for QC. |
| lims\_samples\_20261106.csv | lot\_no | text 8 | Lot number with a hyphen after the year (N24-0105). ERP and the warehouse carry it without the hyphen (N240105). Blank for QC. |
| lims\_samples\_20261106.csv | site | text 3 | Site that submitted the sample. See Sites. |
| lims\_samples\_20261106.csv | trt\_code | text 3 | Seed treatment on the sample. See Treatments. The old system did not capture it, so it is blank before 16 January 2024. |
| lims\_samples\_20261106.csv | seed\_size | text 2 | Sweet corn only, after sizing: MF medium flat, MR medium round, LF large flat, LR large round. |
| lims\_samples\_20261106.csv | sample\_g | integer | Submitted sample size, grams. |
| lims\_tests\_20261106.csv | test\_no | text 7 | Lab test number. |
| lims\_tests\_20261106.csv | sample\_no | text 8 | Sample tested. |
| lims\_tests\_20261106.csv | test\_code | text 2 | See Test codes. Includes retired codes from before the January 2024 upgrade. |
| lims\_tests\_20261106.csv | login\_date | date | Date the test was ordered. |
| lims\_tests\_20261106.csv | plant\_date | date | Date planted, or date the bench work started for TZ and PU. Blank if not started. |
| lims\_tests\_20261106.csv | read\_date | date | Date of final count or weighing. This is the date of the result. Blank while pending. |
| lims\_tests\_20261106.csv | analyst | text 2 | Initials. See Analysts. |
| lims\_tests\_20261106.csv | status | text 1 | F final, V void, P pending. Void tests were read and then thrown out; the counts are kept for the record. |
| lims\_tests\_20261106.csv | reportable | text 1 | Y = result the lab stands behind. N = void, pending, or replaced by a retest because reps were out of tolerance. |
| lims\_tests\_20261106.csv | retest\_of | text 7 | test\_no of the test this one repeats. |
| lims\_tests\_20261106.csv | comment | text 60 | Free text. |
| lims\_reps\_20261106.csv | test\_no | text 7 | Count test. |
| lims\_reps\_20261106.csv | rep | integer | Replicate number within the test. |
| lims\_reps\_20261106.csv | seeds | integer | Seeds actually planted. Can be a seed or two off the plan. |
| lims\_reps\_20261106.csv | normal | integer | Normal seedlings. For TZ this field holds viable seeds. |
| lims\_reps\_20261106.csv | abnormal | integer | Abnormal seedlings. 0 for TZ. |
| lims\_reps\_20261106.csv | hard | integer | Hard seeds. Beans only, 0 for other crops. |
| lims\_reps\_20261106.csv | fresh | integer | Fresh ungerminated seeds. |
| lims\_reps\_20261106.csv | dead | integer | Dead seeds. For TZ this field holds nonviable seeds. normal + abnormal + hard + fresh + dead = seeds. |
| lims\_purity\_20261106.csv | test\_no | text 7 | Purity test. |
| lims\_purity\_20261106.csv | init\_wt\_g | decimal | Working sample weight before separation. |
| lims\_purity\_20261106.csv | pure\_g | decimal | Pure seed. |
| lims\_purity\_20261106.csv | othercrop\_g | decimal | Other crop seed. |
| lims\_purity\_20261106.csv | inert\_g | decimal | Inert matter. |
| lims\_purity\_20261106.csv | weed\_g | decimal | Weed seed. Component percentages are figured on the sum of the four components, not on init\_wt\_g (AOSA). |

**Sheet: Test codes**

| test\_code | name | class | in use | replaced by | method |
|---|---|---|---|---|---|
| SG | Standard germination | Germination | Since 16 Jan 2024 |   | AOSA Rules. Sweet corn 7 days, bean 8, onion 10, carrot 14. |
| CT | Cold test | Vigor | Since 16 Jan 2024 |   | 7 days at 10 C in soil, then 4 days at 25 C. |
| AA | Accelerated aging | Vigor | All years |   | 72 hours at 41 C, then a standard germination. |
| TZ | Tetrazolium | Viability | All years |   | Stain test, 2 x 100. Scored viable or nonviable. |
| PU | Physical purity | Purity | All years |   | AOSA Rules. Separation by weight. |
| WG | Warm germination | Germination | Before 16 Jan 2024 | SG | Same test as SG under its old code. |
| CD | Cold test (old code) | Vigor | Before 16 Jan 2024 | CT | Same test as CT under its old code. |

**Sheet: Treatments**

| trt\_code | name | active ingredients | fungicide | insecticide |
|---|---|---|---|---|
| UNT | Untreated |   | N | N |
| T10 | Thiram | thiram | Y | N |
| T22 | Standard fungicide | fludioxonil + mefenoxam | Y | N |
| T31 | Fungicide plus insecticide | fludioxonil + mefenoxam + thiamethoxam | Y | Y |
| T40 | Film coat only | polymer and colorant | N | N |

**Sheet: Sites**

| site | warehouse facility\_code | site name | in use |
|---|---|---|---|
| NAM | 10 | Nampa | Since 16 Jan 2024 |
| PAR | 20 | Parma | Since 16 Jan 2024 |
| CAL | 30 | Caldwell | Since 16 Jan 2024 |
| BOI | 40 | Boise lab | Since 16 Jan 2024 |
| NPA | 10 | Nampa | Before 16 Jan 2024 |
| PRM | 20 | Parma | Before 16 Jan 2024 |
| CLD | 30 | Caldwell | Before 16 Jan 2024 |
| LAB | 40 | Boise lab | Before 16 Jan 2024 |

**Sheet: Sample types**

| samp\_type | name | description |
|---|---|---|
| INT | Intake | Drawn when the lot comes in |
| CND | Conditioned | Drawn after cleaning and sizing |
| TRT | Treated | Drawn after seed treatment |
| CAR | Carryover | Lot held in storage, sampled again |
| QC | Lab check | Lab check seed run to monitor the chambers and readers |

**Sheet: Analysts**

| initials | name | reading tests |
|---|---|---|
| CK | Charlotte Kaplan | All of this extract |
| RW | Regina Wood | All of this extract |
| DJ | Dmitri Jimenez | Through May 2025 |
| MM | Maria McCoy | Since March 2025 |

**Sheet: Control totals**

| file | measure | value |
|---|---|---|
| lims\_samples\_20261106.csv | rows | 1893 |
| lims\_tests\_20261106.csv | rows | 3159 |
| lims\_tests\_20261106.csv | status F | 3050 |
| lims\_tests\_20261106.csv | status V | 59 |
| lims\_tests\_20261106.csv | status P | 50 |
| lims\_reps\_20261106.csv | rows | 10518 |
| lims\_reps\_20261106.csv | sum of seeds | 909297 |
| lims\_reps\_20261106.csv | sum of normal | 810206 |
| lims\_purity\_20261106.csv | rows | 549 |
| lims\_purity\_20261106.csv | sum of init\_wt\_g | 169283 |
| lims\_purity\_20261106.csv | sum of pure\_g | 168814 |

## lims\_purity\_20261106.csv

[Open the file](inputs/lims_purity_20261106.csv) · CSV table, 19 KB

| test\_no | init\_wt\_g | pure\_g | othercrop\_g | inert\_g | weed\_g |
|---|---|---|---|---|---|
| T041832 | 7.146 | 7.120 | 0.000 | 0.013 | 0.003 |
| T041836 | 7.058 | 7.048 | 0.000 | 0.004 | 0.000 |
| T041851 | 7.015 | 6.966 | 0.000 | 0.033 | 0.001 |
| T041854 | 7.163 | 7.137 | 0.000 | 0.015 | 0.000 |
| T041859 | 7.028 | 7.011 | 0.000 | 0.008 | 0.004 |
| T041863 | 7.081 | 7.047 | 0.000 | 0.029 | 0.001 |
| T041865 | 7.198 | 7.187 | 0.004 | 0.003 | 0.000 |
| T041875 | 7.160 | 7.119 | 0.000 | 0.029 | 0.000 |
| T041877 | 7.184 | 7.143 | 0.000 | 0.033 | 0.000 |
| T041886 | 7.001 | 6.975 | 0.000 | 0.012 | 0.000 |
| T041890 | 7.011 | 6.990 | 0.001 | 0.015 | 0.000 |
| T041896 | 7.094 | 7.088 | 0.001 | 0.002 | 0.003 |
| T041901 | 7.259 | 7.235 | 0.001 | 0.008 | 0.004 |
| T041909 | 505.3 | 503.9 | 0.1 | 0.3 | 0.0 |
| T041912 | 7.027 | 7.003 | 0.000 | 0.011 | 0.002 |
| T041914 | 7.022 | 6.983 | 0.000 | 0.024 | 0.000 |
| T041918 | 7.115 | 7.056 | 0.000 | 0.042 | 0.002 |
| T041922 | 7.153 | 7.094 | 0.000 | 0.055 | 0.004 |
| T041924 | 7.232 | 7.220 | 0.000 | 0.011 | 0.000 |
| T041926 | 513.3 | 512.7 | 0.0 | 0.5 | 0.0 |
| T041936 | 506.4 | 505.6 | 0.1 | 0.2 | 0.0 |
| T041938 | 511.9 | 509.8 | 0.3 | 1.0 | 0.0 |
| T041942 | 7.109 | 7.031 | 0.000 | 0.074 | 0.001 |
| T041945 | 519.7 | 518.9 | 0.2 | 0.2 | 0.3 |
| T041948 | 508.7 | 507.6 | 0.0 | 0.2 | 0.2 |
| T041954 | 514.2 | 513.4 | 0.0 | 0.3 | 0.0 |
| T041967 | 506.0 | 504.5 | 0.1 | 0.8 | 0.1 |
| T041971 | 7.069 | 7.055 | 0.000 | 0.008 | 0.001 |
| T041978 | 515.6 | 513.8 | 0.1 | 1.0 | 0.0 |
| T041986 | 7.163 | 7.136 | 0.000 | 0.016 | 0.006 |
| T041988 | 516.3 | 515.7 | 0.0 | 0.3 | 0.0 |
| T041998 | 507.7 | 506.0 | 0.1 | 1.1 | 0.0 |
| T042002 | 509.5 | 508.0 | 0.0 | 0.8 | 0.0 |
| T042005 | 3.102 | 3.061 | 0.000 | 0.039 | 0.002 |
| T042007 | 3.043 | 3.022 | 0.000 | 0.019 | 0.000 |
| T042021 | 516.9 | 514.7 | 0.0 | 1.0 | 0.0 |
| T042027 | 509.3 | 508.6 | 0.1 | 0.6 | 0.0 |
| T042030 | 7.073 | 7.017 | 0.000 | 0.047 | 0.005 |
| T042032 | 7.110 | 7.103 | 0.000 | 0.000 | 0.002 |
| T042045 | 3.025 | 2.981 | 0.000 | 0.043 | 0.000 |
| T042054 | 517.6 | 516.6 | 0.2 | 0.6 | 0.0 |
| T042057 | 514.0 | 512.5 | 0.1 | 0.5 | 0.1 |
| T042063 | 516.4 | 514.9 | 0.0 | 0.5 | 0.3 |
| T042067 | 505.0 | 502.7 | 0.0 | 1.3 | 0.0 |
| T042076 | 501.0 | 499.1 | 0.0 | 0.7 | 0.0 |
| T042085 | 500.6 | 498.5 | 0.0 | 0.9 | 0.1 |
| T042088 | 513.2 | 512.0 | 0.2 | 0.3 | 0.0 |
| T042091 | 506.2 | 505.3 | 0.0 | 0.4 | 0.0 |
| T042093 | 512.5 | 510.7 | 0.1 | 0.7 | 0.0 |
| T042097 | 7.063 | 7.003 | 0.000 | 0.047 | 0.003 |
| T042100 | 503.3 | 500.8 | 0.0 | 1.5 | 0.2 |
| T042104 | 7.198 | 7.158 | 0.000 | 0.029 | 0.000 |
| T042106 | 514.5 | 513.4 | 0.0 | 0.3 | 0.0 |
| T042109 | 502.2 | 500.2 | 0.1 | 1.0 | 0.0 |
| T042113 | 508.2 | 507.6 | 0.1 | 0.4 | 0.0 |
| T042117 | 7.067 | 7.029 | 0.005 | 0.013 | 0.003 |
| T042119 | 7.040 | 7.017 | 0.002 | 0.008 | 0.000 |
| T042121 | 519.1 | 517.9 | 0.0 | 0.6 | 0.0 |
| T042123 | 504.4 | 502.7 | 0.1 | 1.4 | 0.0 |

… (490 more rows in the original file)

## lims\_reps\_20261106.csv

[Open the file](inputs/lims_reps_20261106.csv) · CSV table, 266 KB

| test\_no | rep | seeds | normal | abnormal | hard | fresh | dead |
|---|---|---|---|---|---|---|---|
| T041807 | 1 | 50 | 45 | 3 | 0 | 0 | 2 |
| T041807 | 2 | 50 | 47 | 1 | 0 | 0 | 2 |
| T041807 | 3 | 50 | 46 | 1 | 0 | 0 | 3 |
| T041807 | 4 | 50 | 48 | 1 | 0 | 0 | 1 |
| T041807 | 5 | 50 | 47 | 1 | 0 | 0 | 2 |
| T041807 | 6 | 50 | 48 | 1 | 0 | 0 | 1 |
| T041807 | 7 | 50 | 46 | 3 | 0 | 0 | 1 |
| T041807 | 8 | 50 | 45 | 2 | 0 | 0 | 3 |
| T041808 | 1 | 50 | 36 | 5 | 0 | 0 | 9 |
| T041808 | 2 | 50 | 42 | 3 | 0 | 0 | 5 |
| T041808 | 3 | 50 | 39 | 5 | 0 | 0 | 6 |
| T041808 | 4 | 50 | 39 | 7 | 0 | 0 | 4 |
| T041809 | 1 | 100 | 86 | 5 | 0 | 0 | 9 |
| T041809 | 2 | 100 | 89 | 4 | 0 | 1 | 6 |
| T041809 | 3 | 100 | 89 | 6 | 0 | 0 | 5 |
| T041809 | 4 | 100 | 86 | 9 | 0 | 0 | 5 |
| T041810 | 1 | 100 | 90 | 3 | 3 | 0 | 4 |
| T041810 | 2 | 100 | 93 | 2 | 2 | 0 | 3 |
| T041810 | 3 | 100 | 91 | 4 | 1 | 0 | 4 |
| T041810 | 4 | 100 | 91 | 2 | 1 | 0 | 6 |
| T041811 | 1 | 50 | 48 | 1 | 0 | 0 | 1 |
| T041811 | 2 | 50 | 43 | 4 | 0 | 0 | 3 |
| T041811 | 3 | 50 | 46 | 1 | 0 | 0 | 3 |
| T041811 | 4 | 50 | 45 | 2 | 0 | 0 | 3 |
| T041811 | 5 | 50 | 46 | 1 | 0 | 0 | 3 |
| T041811 | 6 | 50 | 47 | 2 | 0 | 0 | 1 |
| T041811 | 7 | 50 | 46 | 1 | 0 | 0 | 3 |
| T041811 | 8 | 50 | 44 | 5 | 0 | 0 | 1 |
| T041812 | 1 | 100 | 91 | 5 | 0 | 0 | 4 |
| T041812 | 2 | 100 | 92 | 4 | 0 | 0 | 4 |
| T041812 | 3 | 100 | 86 | 8 | 0 | 0 | 6 |
| T041812 | 4 | 100 | 92 | 2 | 0 | 0 | 6 |
| T041813 | 1 | 51 | 50 | 0 | 0 | 0 | 1 |
| T041813 | 2 | 50 | 47 | 1 | 0 | 0 | 2 |
| T041813 | 3 | 50 | 47 | 1 | 0 | 0 | 2 |
| T041813 | 4 | 50 | 45 | 3 | 0 | 0 | 2 |
| T041813 | 5 | 50 | 47 | 0 | 0 | 0 | 3 |
| T041813 | 6 | 50 | 47 | 0 | 0 | 0 | 3 |
| T041813 | 7 | 50 | 44 | 2 | 0 | 0 | 4 |
| T041813 | 8 | 50 | 48 | 0 | 0 | 0 | 2 |
| T041814 | 1 | 100 | 91 | 8 | 0 | 0 | 1 |
| T041814 | 2 | 100 | 85 | 8 | 0 | 0 | 7 |
| T041814 | 3 | 100 | 85 | 10 | 0 | 1 | 4 |
| T041814 | 4 | 100 | 85 | 6 | 0 | 0 | 9 |
| T041815 | 1 | 100 | 91 | 1 | 2 | 0 | 6 |
| T041815 | 2 | 100 | 91 | 1 | 2 | 0 | 6 |
| T041815 | 3 | 100 | 93 | 4 | 1 | 0 | 2 |
| T041815 | 4 | 99 | 91 | 3 | 3 | 0 | 2 |
| T041816 | 1 | 100 | 82 | 8 | 0 | 1 | 9 |
| T041816 | 2 | 100 | 83 | 6 | 0 | 0 | 11 |
| T041816 | 3 | 100 | 82 | 8 | 0 | 0 | 10 |
| T041816 | 4 | 100 | 79 | 12 | 0 | 0 | 9 |
| T041817 | 1 | 100 | 74 | 8 | 0 | 0 | 18 |
| T041817 | 2 | 100 | 74 | 15 | 0 | 0 | 11 |
| T041817 | 3 | 100 | 75 | 11 | 0 | 0 | 14 |
| T041817 | 4 | 100 | 76 | 9 | 0 | 0 | 15 |
| T041818 | 1 | 100 | 79 | 9 | 0 | 1 | 11 |
| T041818 | 2 | 100 | 82 | 7 | 0 | 0 | 11 |
| T041818 | 3 | 100 | 78 | 11 | 0 | 0 | 11 |

… (10,459 more rows in the original file)

## lims\_samples\_20261106.csv

[Open the file](inputs/lims_samples_20261106.csv) · CSV table, 107 KB

| sample\_no | recv\_date | samp\_type | crop | variety\_code | lot\_no | site | trt\_code | seed\_size | sample\_g |
|---|---|---|---|---|---|---|---|---|---|
| 23-00387 | 07/03/2023 | CAR | SC | XSC-18351 | P21-0044 | PRM |   | LR | 2000 |
| 23-00388 | 07/03/2023 | CAR | ON | XON-21398 | P22-0018 | CLD |   |   | 500 |
| 23-00389 | 07/06/2023 | CAR | BN | XBN-20470 | P22-0057 | PRM |   |   | 1500 |
| 23-00390 | 07/10/2023 | QC | SC |   |   | LAB |   |   | 1500 |
| 23-00391 | 07/10/2023 | QC | ON |   |   | LAB |   |   | 1000 |
| 23-00392 | 07/12/2023 | CAR | SC | SC4331 | N22-0179 | NPA |   | LF | 2000 |
| 23-00393 | 07/13/2023 | CAR | CR | XCR-21434 | N21-0026 | CLD |   |   | 1000 |
| 23-00394 | 07/14/2023 | CAR | BN | BN4472 | P22-0053 | PRM |   |   | 1500 |
| 23-00395 | 07/17/2023 | CAR | ON | ON4412 | P22-0048 | CLD |   |   | 1000 |
| 23-00396 | 07/17/2023 | CAR | CR | CR4430 | N22-0096 | CLD |   |   | 1000 |
| 23-00397 | 07/18/2023 | CAR | ON | ON4387 | S22-0016 | CLD |   |   | 500 |
| 23-00398 | 07/19/2023 | CAR | SC | SC4330 | N21-0064 | NPA |   | MR | 1500 |
| 23-00399 | 07/19/2023 | CAR | ON | XON-22403 | N22-0065 | CLD |   |   | 500 |
| 23-00400 | 07/20/2023 | CAR | ON | ON4387 | N21-0015 | CLD |   |   | 500 |
| 23-00401 | 07/24/2023 | CAR | ON | XON-23402 | N22-0064 | CLD |   |   | 500 |
| 23-00402 | 07/25/2023 | CAR | BN | BN4487 | N21-0032 | NPA |   |   | 2000 |
| 23-00403 | 07/25/2023 | CAR | SC | SC4330 | S22-0033 | PRM |   | LF | 1500 |
| 23-00404 | 07/26/2023 | CAR | ON | ON4379 | P22-0054 | CLD |   |   | 500 |
| 23-00405 | 07/28/2023 | CAR | ON | XON-21398 | N22-0068 | CLD |   |   | 500 |
| 23-00406 | 07/28/2023 | CAR | CR | CR4446 | P22-0079 | CLD |   |   | 500 |
| 23-00407 | 07/31/2023 | CAR | CR | XCR-21434 | P21-0025 | CLD |   |   | 500 |
| 23-00408 | 07/31/2023 | CAR | SC | SC4319 | P21-0043 | PRM |   | MF | 2000 |
| 23-00409 | 08/01/2023 | INT | ON | XON-23407 | N23-0035 | NPA |   |   | 500 |
| 23-00410 | 08/02/2023 | CAR | BN | XBN-23461 | P22-0090 | PRM |   |   | 1500 |
| 23-00411 | 08/02/2023 | INT | ON | ON4391 | N23-0041 | NPA |   |   | 1000 |
| 23-00412 | 08/02/2023 | INT | ON | XON-19394 | P23-0022 | PRM |   |   | 1000 |
| 23-00413 | 08/03/2023 | CAR | ON | ON4375 | N22-0081 | CLD |   |   | 500 |
| 23-00414 | 08/04/2023 | CAR | SC | SC4314 | N22-0194 | NPA |   | MR | 1500 |
| 23-00415 | 08/04/2023 | INT | ON | ON4375 | N23-0046 | NPA |   |   | 500 |
| 23-00416 | 08/04/2023 | INT | ON | XON-19415 | N23-0050 | NPA |   |   | 1000 |
| 23-00417 | 08/07/2023 | CAR | ON | XON-19384 | P22-0026 | CLD |   |   | 500 |
| 23-00418 | 08/07/2023 | CAR | CR | CR4446 | N22-0126 | CLD |   |   | 1000 |
| 23-00419 | 08/07/2023 | INT | ON | ON4387 | P23-0016 | PRM |   |   | 1000 |
| 23-00420 | 08/08/2023 | INT | ON | XON-19415 | N23-0062 | NPA |   |   | 1000 |
| 23-00421 | 08/08/2023 | QC | BN |   |   | LAB |   |   | 2000 |
| 23-00422 | 08/08/2023 | QC | CR |   |   | LAB |   |   | 500 |
| 23-00423 | 08/09/2023 | CAR | SC | XSC-21323 | N22-0157 | NPA |   | MR | 2000 |
| 23-00424 | 08/09/2023 | INT | ON | XON-19415 | P23-0025 | PRM |   |   | 1000 |
| 23-00425 | 08/09/2023 | INT | ON | ON4375 | N23-0054 | NPA |   |   | 500 |
| 23-00426 | 08/10/2023 | CAR | ON | XON-21398 | N22-0058 | CLD |   |   | 500 |
| 23-00427 | 08/10/2023 | INT | ON | ON4379 | N23-0060 | NPA |   |   | 1000 |
| 23-00428 | 08/10/2023 | INT | ON | XON-23402 | P23-0036 | PRM |   |   | 1000 |
| 23-00429 | 08/11/2023 | CAR | ON | ON4375 | P22-0028 | CLD |   |   | 1000 |
| 23-00430 | 08/11/2023 | CAR | ON | ON4379 | P22-0041 | CLD |   |   | 1000 |
| 23-00431 | 08/11/2023 | INT | ON | XON-22403 | P23-0030 | PRM |   |   | 500 |
| 23-00432 | 08/14/2023 | CAR | SC | XSC-19345 | N22-0142 | NPA |   | LF | 2000 |
| 23-00433 | 08/14/2023 | INT | ON | ON4379 | P23-0042 | PRM |   |   | 1000 |
| 23-00434 | 08/14/2023 | INT | ON | XON-23407 | P23-0043 | PRM |   |   | 500 |
| 23-00435 | 08/14/2023 | INT | ON | XON-19394 | N23-0072 | NPA |   |   | 500 |
| 23-00436 | 08/15/2023 | CAR | ON | XON-22417 | P22-0035 | CLD |   |   | 1000 |
| 23-00437 | 08/16/2023 | CAR | ON | XON-20408 | N22-0063 | CLD |   |   | 500 |
| 23-00438 | 08/16/2023 | CAR | CR | CR4438 | N22-0100 | CLD |   |   | 1000 |
| 23-00439 | 08/16/2023 | CAR | BN | BN4472 | S22-0022 | NPA |   |   | 2000 |
| 23-00440 | 08/16/2023 | CAR | BN | BN4466 | S22-0027 | NPA |   |   | 1500 |
| 23-00441 | 08/16/2023 | INT | ON | XON-19384 | P23-0038 | PRM |   |   | 500 |
| 23-00442 | 08/16/2023 | INT | ON | XON-20408 | N23-0067 | NPA |   |   | 1000 |
| 23-00443 | 08/17/2023 | CAR | SC | XSC-21349 | N22-0135 | NPA |   | MF | 1500 |
| 23-00444 | 08/17/2023 | INT | ON | ON4375 | P23-0044 | PRM |   |   | 500 |
| 23-00445 | 08/17/2023 | INT | ON | XON-23407 | P23-0048 | PRM |   |   | 500 |

… (1,834 more rows in the original file)

## lims\_tests\_20261106.csv

[Open the file](inputs/lims_tests_20261106.csv) · CSV table, 202 KB

| test\_no | sample\_no | test\_code | login\_date | plant\_date | read\_date | analyst | status | reportable | retest\_of | comment |
|---|---|---|---|---|---|---|---|---|---|---|
| T041807 | 23-00387 | WG | 07/03/2023 | 07/05/2023 | 07/12/2023 | RW | F | Y |   |   |
| T041808 | 23-00387 | CD | 07/03/2023 | 07/07/2023 | 07/18/2023 | CK | F | Y |   |   |
| T041809 | 23-00388 | WG | 07/03/2023 | 07/07/2023 | 07/17/2023 | CK | F | Y |   |   |
| T041810 | 23-00389 | WG | 07/06/2023 | 07/10/2023 | 07/18/2023 | DJ | F | Y |   |   |
| T041811 | 23-00390 | WG | 07/10/2023 | 07/12/2023 | 07/19/2023 | CK | F | Y |   |   |
| T041812 | 23-00391 | WG | 07/10/2023 | 07/14/2023 | 07/24/2023 | CK | F | Y |   |   |
| T041813 | 23-00392 | WG | 07/12/2023 | 07/14/2023 | 07/21/2023 | CK | F | Y |   |   |
| T041814 | 23-00393 | WG | 07/13/2023 | 07/17/2023 | 07/31/2023 | CK | F | Y |   |   |
| T041815 | 23-00394 | WG | 07/14/2023 | 07/17/2023 | 07/25/2023 | CK | F | Y |   |   |
| T041816 | 23-00395 | WG | 07/17/2023 | 07/21/2023 | 07/31/2023 | DJ | F | Y |   |   |
| T041817 | 23-00396 | WG | 07/17/2023 | 07/18/2023 | 08/01/2023 | DJ | F | Y |   |   |
| T041818 | 23-00397 | WG | 07/18/2023 | 07/24/2023 | 08/03/2023 | DJ | F | Y |   |   |
| T041819 | 23-00398 | WG | 07/19/2023 | 07/24/2023 | 07/31/2023 | CK | F | Y |   |   |
| T041820 | 23-00398 | CD | 07/19/2023 | 07/24/2023 | 08/04/2023 | CK | F | Y |   |   |
| T041821 | 23-00399 | WG | 07/19/2023 | 07/24/2023 | 08/03/2023 | RW | F | Y |   |   |
| T041822 | 23-00400 | WG | 07/20/2023 | 07/24/2023 | 08/03/2023 | RW | F | Y |   |   |
| T041823 | 23-00401 | WG | 07/24/2023 | 07/28/2023 | 08/07/2023 | RW | F | Y |   |   |
| T041824 | 23-00402 | WG | 07/25/2023 | 07/26/2023 | 08/03/2023 | RW | F | Y |   |   |
| T041825 | 23-00403 | WG | 07/25/2023 | 07/28/2023 | 08/04/2023 | CK | F | Y |   |   |
| T041826 | 23-00404 | WG | 07/26/2023 | 07/31/2023 | 08/10/2023 | DJ | F | Y |   |   |
| T041827 | 23-00405 | WG | 07/28/2023 | 07/31/2023 | 08/10/2023 | RW | F | Y |   |   |
| T041828 | 23-00406 | WG | 07/28/2023 | 07/31/2023 | 08/14/2023 | CK | F | Y |   |   |
| T041829 | 23-00407 | WG | 07/31/2023 | 08/04/2023 | 08/18/2023 | DJ | F | Y |   |   |
| T041830 | 23-00408 | WG | 07/31/2023 | 08/01/2023 | 08/08/2023 | RW | F | Y |   |   |
| T041831 | 23-00409 | WG | 08/01/2023 | 08/04/2023 | 08/14/2023 | DJ | F | Y |   |   |
| T041832 | 23-00409 | PU | 08/01/2023 | 08/04/2023 | 08/04/2023 | RW | F | Y |   |   |
| T041833 | 23-00410 | WG | 08/02/2023 | 08/07/2023 | 08/15/2023 | RW | F | Y |   |   |
| T041834 | 23-00411 | WG | 08/02/2023 | 08/07/2023 | 08/17/2023 | DJ | F | Y |   |   |
| T041835 | 23-00412 | WG | 08/02/2023 | 08/07/2023 | 08/17/2023 | DJ | F | Y |   |   |
| T041836 | 23-00412 | PU | 08/02/2023 | 08/04/2023 | 08/04/2023 | CK | F | Y |   |   |
| T041837 | 23-00413 | WG | 08/03/2023 | 08/04/2023 | 08/14/2023 | DJ | F | Y |   |   |
| T041838 | 23-00414 | WG | 08/04/2023 | 08/08/2023 | 08/15/2023 | CK | F | Y |   |   |
| T041839 | 23-00415 | WG | 08/04/2023 | 08/08/2023 | 08/18/2023 | CK | F | Y |   |   |
| T041840 | 23-00416 | WG | 08/04/2023 | 08/08/2023 | 08/18/2023 | DJ | F | Y |   |   |
| T041841 | 23-00417 | WG | 08/07/2023 | 08/08/2023 | 08/18/2023 | DJ | F | Y |   |   |
| T041842 | 23-00418 | WG | 08/07/2023 | 08/10/2023 | 08/24/2023 | CK | F | Y |   |   |
| T041843 | 23-00419 | WG | 08/07/2023 | 08/11/2023 | 08/21/2023 | RW | F | Y |   |   |
| T041844 | 23-00420 | WG | 08/08/2023 | 08/11/2023 | 08/21/2023 | RW | F | Y |   |   |
| T041845 | 23-00421 | WG | 08/08/2023 | 08/14/2023 | 08/22/2023 | DJ | F | Y |   |   |
| T041846 | 23-00422 | WG | 08/08/2023 | 08/09/2023 | 08/23/2023 | CK | F | Y |   |   |
| T041847 | 23-00423 | WG | 08/09/2023 | 08/14/2023 | 08/21/2023 | DJ | F | Y |   |   |
| T041848 | 23-00423 | CD | 08/09/2023 | 08/14/2023 | 08/25/2023 | DJ | F | Y |   |   |
| T041849 | 23-00424 | WG | 08/09/2023 | 08/14/2023 | 08/24/2023 | RW | F | Y |   |   |
| T041850 | 23-00425 | WG | 08/09/2023 | 08/14/2023 | 08/24/2023 | CK | F | Y |   |   |
| T041851 | 23-00425 | PU | 08/09/2023 | 08/09/2023 | 08/09/2023 | DJ | F | Y |   |   |
| T041852 | 23-00426 | WG | 08/10/2023 | 08/14/2023 | 08/24/2023 | RW | F | Y |   | Trays rewatered day 3 |
| T041853 | 23-00427 | WG | 08/10/2023 | 08/14/2023 | 08/24/2023 | DJ | F | Y |   |   |
| T041854 | 23-00427 | PU | 08/10/2023 | 08/14/2023 | 08/14/2023 | RW | F | Y |   |   |
| T041855 | 23-00428 | WG | 08/10/2023 | 08/14/2023 | 08/24/2023 | RW | F | Y |   |   |
| T041856 | 23-00429 | WG | 08/11/2023 | 08/14/2023 | 08/24/2023 | DJ | F | Y |   |   |
| T041857 | 23-00430 | WG | 08/11/2023 | 08/14/2023 | 08/24/2023 | CK | F | Y |   |   |
| T041858 | 23-00431 | WG | 08/11/2023 | 08/14/2023 | 08/24/2023 | RW | F | N |   | Reps out of tolerance, retest ordered |
| T041859 | 23-00431 | PU | 08/11/2023 | 08/14/2023 | 08/14/2023 | DJ | F | Y |   |   |
| T041860 | 23-00432 | WG | 08/14/2023 | 08/15/2023 | 08/22/2023 | RW | F | Y |   |   |
| T041861 | 23-00433 | WG | 08/14/2023 | 08/15/2023 | 08/25/2023 | DJ | F | Y |   |   |
| T041862 | 23-00434 | WG | 08/14/2023 | 08/18/2023 | 08/28/2023 | DJ | F | Y |   |   |
| T041863 | 23-00434 | PU | 08/14/2023 | 08/17/2023 | 08/17/2023 | CK | F | Y |   |   |
| T041864 | 23-00435 | WG | 08/14/2023 | 08/18/2023 | 08/28/2023 | DJ | F | Y |   |   |
| T041865 | 23-00435 | PU | 08/14/2023 | 08/15/2023 | 08/15/2023 | DJ | F | Y |   |   |

… (3,100 more rows in the original file)

## obs\_wh.db

[Open the file](inputs/obs_wh.db) · SQLite database, 800 KB

**Table: dim\_date** (4,020 rows)

| date\_key | full\_date | calendar\_year | calendar\_qtr | month\_no | month\_name | iso\_week | is\_month\_end | fiscal\_year | day\_name |
|---|---|---|---|---|---|---|---|---|---|
| -2 |   |   |   |   | Not applicable |   |   |   | Not applicable |
| -1 |   |   |   |   | Unknown |   |   |   | Unknown |
| 20200101 | 2020-01-01 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Wed |
| 20200102 | 2020-01-02 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Thu |
| 20200103 | 2020-01-03 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Fri |
| 20200104 | 2020-01-04 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Sat |
| 20200105 | 2020-01-05 | 2020 | 1 | 1 | Jan | 1 | 0 | 2020 | Sun |
| 20200106 | 2020-01-06 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Mon |
| 20200107 | 2020-01-07 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Tue |
| 20200108 | 2020-01-08 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Wed |
| 20200109 | 2020-01-09 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Thu |
| 20200110 | 2020-01-10 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Fri |
| 20200111 | 2020-01-11 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Sat |
| 20200112 | 2020-01-12 | 2020 | 1 | 1 | Jan | 2 | 0 | 2020 | Sun |
| 20200113 | 2020-01-13 | 2020 | 1 | 1 | Jan | 3 | 0 | 2020 | Mon |

… (4,005 more rows in the original file)

**Table: dim\_facility** (6 rows)

| facility\_key | facility\_code | facility\_name | facility\_type | city | state | load\_id |
|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable | Not applicable | Not applicable |   | 2001 |
| -1 | -1 | Unknown | Unknown | Unknown |   | 2001 |
| 1 | 10 | Nampa Conditioning Plant | Conditioning | Nampa | ID | 2001 |
| 2 | 20 | Parma Receiving and Conditioning | Conditioning | Parma | ID | 2001 |
| 3 | 30 | Caldwell Cold Storage | Storage | Caldwell | ID | 2001 |
| 4 | 40 | Boise Research and Seed Lab | Laboratory | Boise | ID | 2001 |

**Table: dim\_grower** (38 rows)

| grower\_key | grower\_no | grower\_name | county | state | load\_id |
|---|---|---|---|---|---|
| -2 | -2 | Not applicable |   |   | 2001 |
| -1 | -1 | Unknown |   |   | 2001 |
| 1 | G1007 | Sand Hollow Farms | Ada | ID | 2001 |
| 2 | G1014 | Deer Flat Ag | Owyhee | ID | 2001 |
| 3 | G1021 | Roswell Bench Farms | Payette | ID | 2001 |
| 4 | G1028 | Apple Valley Farming | Canyon | ID | 2001 |
| 5 | G1035 | Big Bend Seed Growers | Malheur | OR | 2001 |
| 6 | G1042 | Nyssa Ridge Farms | Malheur | OR | 2001 |
| 7 | G1049 | Ten Davis Farms | Payette | ID | 2001 |
| 8 | G1056 | Lower Boise Ag Partners | Owyhee | ID | 2001 |
| 9 | G1063 | Arena Valley Farms | Payette | ID | 2001 |
| 10 | G1070 | Notus Bottoms LLC | Canyon | ID | 2001 |
| 11 | G1077 | Greenleaf Seed Farms | Payette | ID | 2001 |
| 12 | G1084 | Sunny Slope Produce | Payette | ID | 2001 |
| 13 | G1091 | Snake Bend Farms | Canyon | ID | 2001 |

… (23 more rows in the original file)

**Table: dim\_variety** (121 rows)

| variety\_key | variety\_id | variety\_code | variety\_name | crop\_code | crop\_name | species | stage | maturity\_type | eff\_from | eff\_to | is\_current | load\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -2 | -2 | Not applicable | Not applicable |   | Not applicable |   | Not applicable |   | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| -1 | -1 | Unknown | Unknown |   | Unknown |   | Unknown |   | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 1 | V0303 | SC4303 | Silver Butte | SC | Sweet corn | Zea mays | Commercial | Early | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 2 | V0306 | XSC-18306 | XSC-18306 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-03-12 | 0 | 2001 |
| 3 | V0310 | SC4310 | Honey Bench | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 4 | V0314 | SC4314 | Table Rock | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 5 | V0315 | XSC-19315 | XSC-19315 | SC | Sweet corn | Zea mays | Precommercial | Full | 1900-01-01 | 2025-11-02 | 0 | 2001 |
| 6 | V0318 | SC4318 | Kestrel | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 7 | V0319 | SC4319 | Sagebrush Sweet | SC | Sweet corn | Zea mays | Commercial | Mid | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 8 | V0323 | XSC-21323 | XSC-21323 | SC | Sweet corn | Zea mays | Precommercial | Full | 1900-01-01 | 2024-02-11 | 0 | 2001 |
| 9 | V0326 | XSC-19326 | XSC-19326 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-02-16 | 0 | 2001 |
| 10 | V0330 | SC4330 | Trestle | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 11 | V0331 | SC4331 | Bannock | SC | Sweet corn | Zea mays | Commercial | Full | 1900-01-01 | 9999-12-31 | 1 | 2001 |
| 12 | V0334 | XSC-21334 | XSC-21334 | SC | Sweet corn | Zea mays | Precommercial | Mid | 1900-01-01 | 2024-07-22 | 0 | 2001 |
| 13 | V0336 | XSC-18336 | XSC-18336 | SC | Sweet corn | Zea mays | Precommercial | Early | 1900-01-01 | 2024-09-05 | 0 | 2001 |

… (106 more rows in the original file)

**Table: dim\_seed\_lot** (598 rows)

| lot\_key | lot\_no | variety\_id | crop\_year | lot\_type | production\_system | first\_receipt\_date | is\_inferred | load\_id |
|---|---|---|---|---|---|---|---|---|
| -2 | -2 | -2 |   | Not applicable |   |   | 0 | 2001 |
| -1 | -1 | -1 |   | Unknown |   |   | 0 | 2001 |
| 1 | N210015 | V0387 | 2021 | Production | Conventional | 2021-07-30 | 0 | 2001 |
| 2 | N210016 | V0398 | 2021 | Production | Conventional | 2021-08-04 | 0 | 2001 |
| 3 | P210025 | V0434 | 2021 | Production | Conventional | 2021-08-18 | 0 | 2001 |
| 4 | N210020 | V0493 | 2021 | Production | Conventional | 2021-08-25 | 0 | 2001 |
| 5 | N210023 | V0470 | 2021 | Production | Organic | 2021-08-30 | 0 | 2001 |
| 6 | N210026 | V0434 | 2021 | Production | Conventional | 2021-08-30 | 0 | 2001 |
| 7 | N210032 | V0487 | 2021 | Production | Conventional | 2021-09-06 | 0 | 2001 |
| 8 | N210033 | V0491 | 2021 | Production | Conventional | 2021-09-13 | 0 | 2001 |
| 9 | P210031 | V0440 | 2021 | Production | Conventional | 2021-09-13 | 0 | 2001 |
| 10 | N210035 | V0446 | 2021 | Production | Conventional | 2021-09-15 | 0 | 2001 |
| 11 | N210039 | V0315 | 2021 | Production | Conventional | 2021-09-16 | 0 | 2001 |
| 12 | N210044 | V0457 | 2021 | Production | Conventional | 2021-09-16 | 0 | 2001 |
| 13 | P210036 | V0464 | 2021 | Production | Conventional | 2021-09-20 | 0 | 2001 |

… (583 more rows in the original file)

**Table: fact\_seed\_receipt** (860 rows)

| receipt\_no | receipt\_date\_key | lot\_key | variety\_key | grower\_key | facility\_key | gross\_lbs | tare\_lbs | field\_moisture\_pct | load\_id |
|---|---|---|---|---|---|---|---|---|---|
| R50219 | 20210730 | 1 | 33 | 9 | 1 | 16774 | 14125 | 8.5 | 2001 |
| R50222 | 20210804 | 2 | 36 | 5 | 1 | 16093 | 14384 | 10.5 | 2001 |
| R50224 | 20210818 | 3 | 49 | 17 | 2 | 15728 | 14656 | 10.3 | 2001 |
| R50227 | 20210825 | 4 | 74 | 14 | 1 | 27590 | 14733 | 13.2 | 2001 |
| R50229 | 20210825 | 4 | 74 | 14 | 1 | 26700 | 13748 | 12.2 | 2001 |
| R50231 | 20210830 | 5 | 66 | 24 | 1 | 33192 | 14544 | 15.7 | 2001 |
| R50233 | 20210830 | 5 | 66 | 24 | 1 | 33265 | 14320 | 13.5 | 2001 |
| R50234 | 20210830 | 6 | 49 | 6 | 1 | 15275 | 13480 | 8.7 | 2001 |
| R50236 | 20210906 | 7 | 72 | 22 | 1 | 31076 | 14640 | 12.3 | 2001 |
| R50239 | 20210906 | 7 | 72 | 22 | 1 | 31536 | 15023 | 15.1 | 2001 |
| R50242 | 20210906 | 7 | 72 | 22 | 1 | 30602 | 13855 | 15 | 2001 |
| R50244 | 20210913 | 8 | 73 | 22 | 1 | 27481 | 14439 | 11 | 2001 |
| R50247 | 20210913 | 8 | 73 | 22 | 1 | 27833 | 13059 | 13.4 | 2001 |
| R50249 | 20210913 | 9 | 51 | 2 | 2 | 17453 | 13423 | 8.2 | 2001 |
| R50251 | 20210915 | 10 | 53 | 16 | 1 | 15784 | 13154 | 9.1 | 2001 |

… (845 more rows in the original file)

**Table: fact\_inventory\_month** (11,991 rows)

| month\_end\_date\_key | lot\_key | facility\_key | variety\_key | on\_hand\_lbs | load\_id |
|---|---|---|---|---|---|
| 20230731 | 1 | 1 | 33 | 248 | 2004 |
| 20230731 | 1 | 3 | 33 | 462 | 2004 |
| 20230731 | 2 | 3 | 36 | 433 | 2004 |
| 20230731 | 3 | 3 | 49 | 41 | 2004 |
| 20230731 | 5 | 1 | 66 | 3891 | 2004 |
| 20230731 | 6 | 1 | 49 | 179 | 2004 |
| 20230731 | 6 | 3 | 49 | 333 | 2004 |
| 20230731 | 7 | 1 | 72 | 5145 | 2004 |
| 20230731 | 10 | 3 | 53 | 239 | 2004 |
| 20230731 | 16 | 3 | 49 | 164 | 2004 |
| 20230731 | 17 | 1 | 66 | 6018 | 2004 |
| 20230731 | 19 | 2 | 7 | 3652 | 2004 |
| 20230731 | 19 | 3 | 7 | 1965 | 2004 |
| 20230731 | 20 | 2 | 20 | 2025 | 2004 |
| 20230731 | 21 | 1 | 10 | 8800 | 2004 |

… (11,976 more rows in the original file)

**Table: etl\_load\_log** (57 rows)

| log\_id | load\_id | run\_at | subject\_area | source\_file | target\_table | rows\_read | rows\_inserted | rows\_updated | rows\_skipped | control\_name | control\_source | control\_loaded | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2001 | 2023-07-05 06:10:02 | Receiving | erp\_receipts\_init.csv | fact\_seed\_receipt | 172 | 172 | 0 | 0 | net\_lbs | 2191386 | 2191386 | Initial history load |
| 2 | 2004 | 2023-08-01 06:13:40 | Inventory | erp\_inventory\_202307.csv | fact\_inventory\_month | 127 | 127 | 0 | 0 | on\_hand\_lbs | 614330 | 614330 |   |
| 3 | 2004 | 2023-08-01 06:13:40 | Receiving | erp\_receipts\_202307.csv | fact\_seed\_receipt | 5 | 5 | 0 | 0 | net\_lbs | 29884 | 29884 |   |
| 4 | 2007 | 2023-09-01 06:13:41 | Inventory | erp\_inventory\_202308.csv | fact\_inventory\_month | 160 | 160 | 0 | 0 | on\_hand\_lbs | 711134 | 711134 |   |
| 5 | 2007 | 2023-09-01 06:13:41 | Receiving | erp\_receipts\_202308.csv | fact\_seed\_receipt | 36 | 36 | 0 | 0 | net\_lbs | 173786 | 173786 |   |
| 6 | 2010 | 2023-10-02 06:11:32 | Inventory | erp\_inventory\_202309.csv | fact\_inventory\_month | 209 | 209 | 0 | 0 | on\_hand\_lbs | 1849755 | 1849755 |   |
| 7 | 2010 | 2023-10-02 06:11:32 | Receiving | erp\_receipts\_202309.csv | fact\_seed\_receipt | 93 | 93 | 0 | 0 | net\_lbs | 1386059 | 1386059 |   |
| 8 | 2013 | 2023-11-01 06:12:41 | Inventory | erp\_inventory\_202310.csv | fact\_inventory\_month | 225 | 225 | 0 | 0 | on\_hand\_lbs | 2200962 | 2200962 |   |
| 9 | 2013 | 2023-11-01 06:12:41 | Receiving | erp\_receipts\_202310.csv | fact\_seed\_receipt | 29 | 29 | 0 | 0 | net\_lbs | 456417 | 456417 |   |
| 10 | 2016 | 2023-12-01 06:13:54 | Inventory | erp\_inventory\_202311.csv | fact\_inventory\_month | 232 | 232 | 0 | 0 | on\_hand\_lbs | 2226142 | 2226142 |   |
| 11 | 2019 | 2024-01-02 06:13:59 | Inventory | erp\_inventory\_202312.csv | fact\_inventory\_month | 242 | 242 | 0 | 0 | on\_hand\_lbs | 2120120 | 2120120 |   |
| 12 | 2022 | 2024-02-01 06:10:57 | Inventory | erp\_inventory\_202401.csv | fact\_inventory\_month | 244 | 244 | 0 | 0 | on\_hand\_lbs | 1963813 | 1963813 |   |
| 13 | 2025 | 2024-03-01 06:13:55 | Inventory | erp\_inventory\_202402.csv | fact\_inventory\_month | 241 | 241 | 0 | 0 | on\_hand\_lbs | 1715505 | 1715505 |   |
| 14 | 2028 | 2024-04-01 06:13:19 | Inventory | erp\_inventory\_202403.csv | fact\_inventory\_month | 235 | 235 | 0 | 0 | on\_hand\_lbs | 1521211 | 1521211 |   |
| 15 | 2031 | 2024-05-01 06:11:31 | Inventory | erp\_inventory\_202404.csv | fact\_inventory\_month | 233 | 233 | 0 | 0 | on\_hand\_lbs | 1371761 | 1371761 |   |

… (42 more rows in the original file)

## wh\_data\_dictionary.xlsx

[Open the file](inputs/wh_data_dictionary.xlsx) · Excel workbook, 15 KB

**Sheet: Tables**

| object\_name | object\_type | subject\_area | grain (one row per) | description | history | load\_method | source | row\_count | counted\_on |
|---|---|---|---|---|---|---|---|---|---|
| dim\_date | Dimension | Shared | Calendar day, 2020 through 2030 | Calendar and fiscal dates. Fiscal year runs July to June and is named for the year it ends. | None | Built once | Generated | 4020 | 2026-11-02 |
| dim\_facility | Dimension | Shared | Company facility | Plants, storage and the Boise lab. | Type 1 | Insert or update on facility\_code | ERP facility list | 6 | 2026-11-02 |
| dim\_grower | Dimension | Shared | Contract grower | Growers with a production contract since 2021. | Type 1 | Insert or update on grower\_no | ERP vendor master | 38 | 2026-11-02 |
| dim\_variety | Dimension | Shared | Version of a variety | Varieties and experimental lines. A new version is added when the code, name or stage changes. | Type 2 | New version on change, keyed on variety\_id | ERP item master | 121 | 2026-11-02 |
| dim\_seed\_lot | Dimension | Shared | Seed lot | Production, blend and stock seed lots. | Type 1 | Insert or update on lot\_no | ERP lot master | 598 | 2026-11-02 |
| fact\_seed\_receipt | Fact | Receiving | Scale ticket | Seed delivered to a plant from the field. |   | Insert or update on receipt\_no | erp\_receipts\_yyyymm.csv | 860 | 2026-11-02 |
| fact\_inventory\_month | Fact | Inventory | Month-end, lot and facility | Clean and field-run pounds on hand at month-end. Semi-additive: do not sum across months. |   | Insert or update on month-end, lot, facility | erp\_inventory\_yyyymm.csv | 11991 | 2026-11-02 |
| etl\_load\_log | Control | Control | Source file loaded into a target table in one load | Row counts and control totals for every load. |   | Insert only | Load scripts | 57 | 2026-11-02 |
| vw\_seed\_receipt | View | Receiving | Scale ticket | fact\_seed\_receipt with dimension attributes and net pounds. |   |   | fact\_seed\_receipt and dimensions | 860 | 2026-11-02 |
| vw\_inventory\_month | View | Inventory | Month-end, lot and facility | fact\_inventory\_month with dimension attributes. |   |   | fact\_inventory\_month and dimensions | 11991 | 2026-11-02 |

**Sheet: Columns**

| object\_name | position | column\_name | data\_type | nullable | key | references | description | allowed values / notes | source | source\_field | rule |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dim\_date | 1 | date\_key | INTEGER | N | PK |   | Date as yyyymmdd | -1, -2 reserved | Generated |   |   |
| dim\_date | 2 | full\_date | TEXT | Y |   |   | Calendar date, ISO |   | Generated |   |   |
| dim\_date | 3 | calendar\_year | INTEGER | Y |   |   | Calendar year |   | Generated |   |   |
| dim\_date | 4 | calendar\_qtr | INTEGER | Y |   |   | Calendar quarter | 1-4 | Generated |   |   |
| dim\_date | 5 | month\_no | INTEGER | Y |   |   | Month number | 1-12 | Generated |   |   |
| dim\_date | 6 | month\_name | TEXT | N |   |   | Month, three letters |   | Generated |   |   |
| dim\_date | 7 | iso\_week | INTEGER | Y |   |   | ISO week number | 1-53 | Generated |   |   |
| dim\_date | 8 | is\_month\_end | INTEGER | Y |   |   | Last day of month flag | 0, 1 | Generated |   |   |
| dim\_date | 9 | fiscal\_year | INTEGER | Y |   |   | Fiscal year, July to June, named for ending year |   | Generated |   |   |
| dim\_date | 10 | day\_name | TEXT | N |   |   | Day of week, three letters |   | Generated |   |   |
| dim\_facility | 1 | facility\_key | INTEGER | N | PK |   | Facility surrogate key |   | Assigned |   |   |
| dim\_facility | 2 | facility\_code | TEXT | N | AK |   | Facility code | 10, 20, 30, 40 | ERP facility list | FAC\_CD |   |
| dim\_facility | 3 | facility\_name | TEXT | N |   |   | Facility name |   | ERP facility list | FAC\_NM |   |
| dim\_facility | 4 | facility\_type | TEXT | N |   |   | Main use | Conditioning, Storage, Laboratory | ERP facility list | FAC\_TYPE |   |
| dim\_facility | 5 | city | TEXT | Y |   |   | City |   | ERP facility list | CITY |   |
| dim\_facility | 6 | state | TEXT | Y |   |   | State | ID, OR | ERP facility list | STATE |   |
| dim\_facility | 7 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_grower | 1 | grower\_key | INTEGER | N | PK |   | Grower surrogate key |   | Assigned |   |   |
| dim\_grower | 2 | grower\_no | TEXT | N | AK |   | Grower number |   | ERP vendor master | VEND\_NO |   |
| dim\_grower | 3 | grower\_name | TEXT | N |   |   | Grower business name |   | ERP vendor master | VEND\_NM |   |
| dim\_grower | 4 | county | TEXT | Y |   |   | County of main farm |   | ERP vendor master | COUNTY |   |
| dim\_grower | 5 | state | TEXT | Y |   |   | State | ID, OR | ERP vendor master | STATE |   |
| dim\_grower | 6 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_variety | 1 | variety\_key | INTEGER | N | PK |   | Variety version surrogate key |   | Assigned |   |   |
| dim\_variety | 2 | variety\_id | TEXT | N | AK |   | Permanent variety identifier, same on every version |   | ERP item master | ITEM\_BASE |   |
| dim\_variety | 3 | variety\_code | TEXT | N |   |   | Variety code. Experimental codes start with X; released varieties get a new code |   | ERP item master | ITEM\_CD |   |
| dim\_variety | 4 | variety\_name | TEXT | N |   |   | Commercial name, or the code if not named |   | ERP item master | ITEM\_NM |   |
| dim\_variety | 5 | crop\_code | TEXT | Y |   |   | Crop code | SC, ON, CR, BN | ERP item master | CROP |   |
| dim\_variety | 6 | crop\_name | TEXT | N |   |   | Crop name |   | ERP item master | CROP | Decode crop code |
| dim\_variety | 7 | species | TEXT | Y |   |   | Scientific name |   | ERP item master | CROP |   |
| dim\_variety | 8 | stage | TEXT | N |   |   | Development stage | Experimental, Precommercial, Commercial, Discontinued | ERP item master | STAGE |   |
| dim\_variety | 9 | maturity\_type | TEXT | Y |   |   | Maturity or type class within crop |   | ERP item master | MAT\_CLASS |   |
| dim\_variety | 10 | eff\_from | TEXT | N | AK |   | First day the version applies |   | Load script |   |   |
| dim\_variety | 11 | eff\_to | TEXT | N |   |   | Last day the version applies, inclusive | 9999-12-31 if current | Load script |   |   |
| dim\_variety | 12 | is\_current | INTEGER | N |   |   | Current version flag | 0, 1 | Load script |   |   |
| dim\_variety | 13 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| dim\_seed\_lot | 1 | lot\_key | INTEGER | N | PK |   | Seed lot surrogate key |   | Assigned |   |   |
| dim\_seed\_lot | 2 | lot\_no | TEXT | N | AK |   | Lot number, no hyphen | Prefix N Nampa, P Parma, B blend, S stock; then 2-digit crop year; then sequence | ERP lot master | LOT\_NO |   |
| dim\_seed\_lot | 3 | variety\_id | TEXT | N |   |   | Permanent variety identifier, same on every version |   | ERP lot master | ITEM\_BASE |   |
| dim\_seed\_lot | 4 | crop\_year | INTEGER | Y |   |   | Harvest year |   | ERP lot master | CROP\_YR |   |
| dim\_seed\_lot | 5 | lot\_type | TEXT | N |   |   | Lot type | Production, Blend, Stock | ERP lot master | LOT\_TYPE |   |
| dim\_seed\_lot | 6 | production\_system | TEXT | Y |   |   | Production system | Conventional, Organic | ERP lot master | ORG\_FLAG |   |
| dim\_seed\_lot | 7 | first\_receipt\_date | TEXT | Y |   |   | Date the lot was first received or blended |   | ERP lot master | RCV\_DT |   |
| dim\_seed\_lot | 8 | is\_inferred | INTEGER | N |   |   | Lot was first seen in a fact source and is waiting for the lot master | 0, 1 | Load script |   |   |
| dim\_seed\_lot | 9 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| fact\_seed\_receipt | 1 | receipt\_no | TEXT | N | PK |   | Scale ticket number |   | erp\_receipts\_yyyymm.csv | TICKET |   |
| fact\_seed\_receipt | 2 | receipt\_date\_key | INTEGER | N | FK | dim\_date.date\_key | Date weighed in |   | erp\_receipts\_yyyymm.csv | TICKET\_DT | Convert to yyyymmdd |
| fact\_seed\_receipt | 3 | lot\_key | INTEGER | N | FK | dim\_seed\_lot.lot\_key | Seed lot surrogate key |   | erp\_receipts\_yyyymm.csv | LOT\_NO | Look up on lot\_no |
| fact\_seed\_receipt | 4 | variety\_key | INTEGER | N | FK | dim\_variety.variety\_key | Variety version surrogate key |   | erp\_receipts\_yyyymm.csv | LOT\_NO | Version of the lot's variety in effect on the event date |
| fact\_seed\_receipt | 5 | grower\_key | INTEGER | N | FK | dim\_grower.grower\_key | Grower surrogate key |   | erp\_receipts\_yyyymm.csv | VEND\_NO | Look up on grower\_no |
| fact\_seed\_receipt | 6 | facility\_key | INTEGER | N | FK | dim\_facility.facility\_key | Facility surrogate key |   | erp\_receipts\_yyyymm.csv | FAC\_CD | Look up on facility\_code |
| fact\_seed\_receipt | 7 | gross\_lbs | INTEGER | N |   |   | Gross truck weight, lb |   | erp\_receipts\_yyyymm.csv | GROSS |   |
| fact\_seed\_receipt | 8 | tare\_lbs | INTEGER | N |   |   | Empty truck weight, lb |   | erp\_receipts\_yyyymm.csv | TARE |   |
| fact\_seed\_receipt | 9 | field\_moisture\_pct | REAL | Y |   |   | Moisture meter reading at the scale, percent |   | erp\_receipts\_yyyymm.csv | MOIST |   |
| fact\_seed\_receipt | 10 | load\_id | INTEGER | N |   |   | Load that inserted or last updated the row |   | Load script |   |   |
| fact\_inventory\_month | 1 | month\_end\_date\_key | INTEGER | N | PK FK | dim\_date.date\_key | Month-end date |   | erp\_inventory\_yyyymm.csv | PERIOD\_END | Convert to yyyymmdd |
| fact\_inventory\_month | 2 | lot\_key | INTEGER | N | PK FK | dim\_seed\_lot.lot\_key | Seed lot surrogate key |   | erp\_inventory\_yyyymm.csv | LOT\_NO | Look up on lot\_no |
| fact\_inventory\_month | 3 | facility\_key | INTEGER | N | PK FK | dim\_facility.facility\_key | Facility surrogate key |   | erp\_inventory\_yyyymm.csv | FAC\_CD | Look up on facility\_code |
| fact\_inventory\_month | 4 | variety\_key | INTEGER | N | FK | dim\_variety.variety\_key | Variety version surrogate key |   | erp\_inventory\_yyyymm.csv | LOT\_NO | Version of the lot's variety in effect on the event date |

… (47 more rows in the original file)

**Sheet: Change log**

| date | changed\_by | change |
|---|---|---|
| 2023-07-05 | Julia Nakamura | First version. Receiving and Inventory subject areas. |
| 2024-02-14 | Julia Nakamura | dim\_seed\_lot: added is\_inferred. |
| 2025-03-10 | Malia Alvarado | etl\_load\_log: added rows\_skipped and note. |
| 2026-02-02 | Julia Nakamura | Columns sheet: split source into source and source\_field, added rule. |
| 2026-11-02 | Malia Alvarado | Row counts updated after the October load. |

## wh\_standards.docx

[Open the file](inputs/wh_standards.docx) · Word document, 38 KB

**Warehouse standards for obs_wh**

Owyhee Bench Seed Co., Biometrics and Data, Boise  
Version 2.3, effective February 2, 2026. Owner: Julia Nakamura, jnakamura@owyheebenchseed.com

These rules apply to every table, view and load script in obs_wh. The warehouse is a single SQLite file (version 3.35 or later). Receiving and Inventory were built to these rules and can be used as patterns.

#### 1. Names

| **Object**    | **Pattern**                           | **Example**          |
|---------------|---------------------------------------|----------------------|
| Dimension     | dim\_ plus a singular noun            | dim_seed_lot         |
| Fact          | fact\_ plus subject and what a row is | fact_seed_receipt    |
| View          | vw\_ plus subject                     | vw_seed_receipt      |
| Index         | ix\_ plus table and column            | ix_seed_receipt_lot  |
| Surrogate key | noun_key                              | lot_key              |
| Date key      | event_date_key                        | receipt_date_key     |
| Flag          | is\_ or has\_, stored 0 or 1          | is_current           |
| Measure       | what it is plus the unit              | net_lbs, on_hand_lbs |

Lower case with underscores. Spell words out unless the short form is already used in the warehouse. Dates held as attributes are ISO text (yyyy-mm-dd).

#### 2. Keys and reserved members

- Each dimension has an integer surrogate key and a unique business key.

- Each dimension has two reserved rows. Key -1 is Unknown: the value should exist and the source did not give it. Key -2 is Not applicable: the value does not exist for this row.

- Foreign keys are declared on every fact, are never null, and must pass PRAGMA foreign_key_check.

- Source identifiers with no attributes of their own (ticket numbers, for example) stay on the fact as plain columns.

#### 3. Dimensions

- Use an existing dimension wherever one fits. Do not build a second lot, variety, facility or date table.

- Dimensions are type 1 (overwrite) unless the dictionary says otherwise. Only dim_variety is type 2.

- A fact row joins to the version of a type 2 row in effect on the fact's event date. eff_from and eff_to are both inclusive.

- Retired source codes are mapped to the current code in the load. Keep the code as received when it differs from the stored one.

- Inferred members: when a fact row arrives for a lot that is not in dim_seed_lot, add the lot with what the source gives (lot number, variety_id, crop year and type from the lot number), set is_inferred to 1, production_system to Unknown and first_receipt_date to null. The next lot master load fills in the rest.

#### 4. Facts

- State the grain in one sentence before anything else. A fact has one grain. If two sets of measurements come at different grains or in different units, they go in different facts.

- Load the lowest level the source records.

- Store what was measured: counts, weights, seeds planted. Percentages that can be worked out from stored columns are not stored. They are worked out in views, as sum over sum.

- Enforce the grain with a primary key or unique constraint on the business key.

- Add check constraints where the source guarantees a relationship between columns.

- Index the lot key and the event date key.

#### 5. Loads

- Scripts are kept in version control and run from a clean copy. A script creates what does not exist, then loads. File names are passed in or set in one place at the top.

- Loads insert new business keys and update rows that changed. Running the same file twice must leave every dimension and fact as it was after the first run.

- Run each load in one transaction. If a check fails, roll back.

- load_id is the next number above the highest in etl_load_log. Rows inserted or updated in a load carry that load_id. Rows that did not change keep the one they had.

- Each run writes one etl_load_log row per source file and target table, with rows read, inserted, updated and skipped, and a control total compared with the source. Say why rows were skipped in note.

- Existing tables are not altered, and existing rows are not changed, by a load for another subject area. Inferred lots are the one exception.

#### 6. Views

- Each fact has at least one reporting view that replaces keys with codes and names, so users do not join by hand.

- Voided or superseded records stay in the facts. Views either leave them out or carry the flag, and the dictionary says which.

#### 7. Data dictionary

wh_data_dictionary.xlsx is updated in the same release as the tables. Add one row per table or view on Tables and one row per column on Columns, with the source file, source field and rule, and a line on Change log. If a source field is not loaded, say so and why in the Change log entry.

#### Version history

| **Version** | **Date**          | **Change**                                                     |
|-------------|-------------------|----------------------------------------------------------------|
| 1.0         | July 5, 2023      | First issue                                                    |
| 2.0         | February 14, 2024 | Inferred members added to section 3                            |
| 2.2         | March 10, 2025    | Skipped rows and notes in the load log                         |
| 2.3         | February 2, 2026  | Retired source codes; dictionary source_field and rule columns |
