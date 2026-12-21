# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AM-2502\_data\_and\_calculations.xlsx

[Open the file](output/AM-2502_data_and_calculations.xlsx) · Excel workbook, 220 KB

**Sheet: Summary**

| AM-2502 almond meal check sample: results |   |   |   |
|---|---|---|---|
| Corvane Testing &amp; Inspection, Fresno. Job FR-25-01877, study plan SP-FR-25-009. Customer: Tierra Parda Almond Growers. Every number below is a live link. |   |   |   |
|   | B1 | Total (B1+B2+G1+G2) | Notes |
| Assigned value, µg/kg as received | 8.6253 | 14.6473 | Mean of eight laboratories. Jars 4 to 983. |
| Uncertainty (k=2), µg/kg | 0.7579 | 1.4371 | Covers every jar up to the good-through date, stored and shipped as below. |
| Uncertainty (k=2), % | 8.7866 | 9.8117 | Limit is 10 %. |
| Good through | 2027-04-30 | 2027-04-30 | For jars kept in our -20 °C freezer until they ship. Once at a plant: one month in the refrigerator. Conditional on the 18-month jars being run in September 2026. |
| Pass range, low, µg/kg | 7 | 11.5 | HPLC and LC-MS/MS plants only (5 of 20). Provisional. |
| Pass range, high, µg/kg | 10.3 | 17.8 | Results must be recovery corrected and as received. |
| Jars available | 879 |   | Jars 4 to 983, not already used or reserved. |
| Jars needed to the good-through date | 480 |   | 12 rounds x 20 plants x 2 jars. Take from jars 4 to 950. |
| Jars held back | 203 |   | Jars 985 to 1200. About 12 % high. Do not ship. |
| Loss in a refrigerator, % per month | 0.7677 | 0.9349 | Fine for one month. Not for stocking up. |
| Loss in five days at 40 °C, % | 1.0694 | 1.4277 | No loss at 25 °C in four weeks. Insulated box and cold packs May to September. |
| Checks |   |   |   |
| Check | Result |   |   |
| Spike recoveries outside 70 to 110 % | 0 |   |   |
| Check standards outside ±10 % | 0 |   |   |
| Portions with a result / portions weighed | 142 / 142 |   |   |
| Reinjections used | 2 |   |   |
| Portions below the quantification limit | 0 |   |   |
| Jar count adds up | yes |   |   |
| How to trace a number |   |   |   |
| RAW tabs | The lab records as received. Row numbers match the source files for injections, weighings, moisture and register. |   |   |
| Calibration, Results | Areas to µg/kg for every portion. |   |   |
| Homogeneity, Cold storage, Transport, Lab comparison | The four studies. |   |   |
| Uncertainty, Pass range, Jars | The final numbers. |   |   |
| What-if, Decisions | What we chose, why, and how much it matters. |   |   |
| Reviewed by / date |   |   |   |

**Sheet: Decisions**

| Decisions and things to know |   |   |   |   |
|---|---|---|---|---|
| What we did where the records needed a judgment, and why. |   |   |   |   |
| No. | Topic | What was found | What was done | See tab |
| 1 | Jars filled after 984 | At jar 984 the hopper ran low. The walls and cone were scraped into the outlet with the vibrator on, and filling restarted at 985. Jars tested after that read about 12 % high in all four toxins and carry more fines. | Jars 985 to 1200 are treated as a different material: not shipped, and left out of every calculation. The held-back jars could become a second check sample if someone pays to assign their own value. | Homogeneity |
| 2 | Same jars inside other studies | Jars 1088, 1027 and 1149 (cold storage), 1126 (transport), 1041, 1187 and 1094 (lab comparison) come from after the stop. | Left out. Kept in, they would hide the loss at 4 °C and at 40 °C, and raise the assigned value. | Cold storage, Transport, Lab comparison |
| 3 | Jars 951 to 983 | Filled before the stop, but the nearest jar tested is 948. | Counted as available, shipped last, and to be spot-tested first. Not needed in the first year. | Jars |
| 4 | Homogeneity run on two days | Portions A and B were run on different days, and the days differ by about 9 %. | Day shift removed by two-way analysis of variance. The larger of s\_bb and u\*\_bb is used. | Homogeneity |
| 5 | Batch shifts in the storage study | The -80 °C jars move by several percent from batch to batch. | Every result is compared with the -80 °C jars of its own batch. This assumes nothing changes at -80 °C. | Cold storage |
| 6 | Freezer trend | No significant change at -20 °C in 12 months. | No correction. The standard error of the slope x months is carried as uncertainty, as ISO 33405 describes. | Uncertainty |
| 7 | Clock starts 10 March 2025 | The stability study and the lab comparison date from March 2025, not from the first round. | Freezer months are counted from 10 March 2025. 30 April 2028 is over three years from there; we have 12 months of data. | Uncertainty |
| 8 | Month in a plant refrigerator | 4 °C costs roughly 1 % of total per month. | The full loss for 31 days is counted as a standard uncertainty. Adding it straight on top instead would put U total just above 10 % at the end of the period (What-if row 15). Running jars in the first two weeks avoids most of it. | Uncertainty, What-if |
| 9 | L03 not recovery corrected | Returned "as measured", with recoveries of 71 to 82 %. | Divided by their own recoveries. | Inputs, Lab comparison |
| 10 | L04 on dry matter | Moisture 5.2 %. | Multiplied by 0.948. | Inputs, Lab comparison |
| 11 | L09 in ng/kg | 1000 times larger numbers. | Divided by 1000. | Inputs, Lab comparison |
| 12 | L02 label recovery 66 to 73 % | Internal standard already corrects for it. | No change. | Inputs |
| 13 | L10 recovery "mean 79 %" | They give one mean figure, so we cannot tell whether each toxin was corrected separately. Their G1 and G2 are on the low side. | Used as returned. Worth asking them. | Lab comparison |
| 14 | L07 test kit | Reports one number, calibrated on B1, and responds only partly to B2, G1 and G2. | Not used for the assigned value. Used to show what kit plants should expect. | Pass range |
| 15 | Corvane against outside laboratories | The five Corvane laboratories used average about 17 % above the three outside ones for total (14 % for B1). No error was found in the records. | Plain mean of all eight used. Counted as one laboratory, Corvane would no longer support ±10 % beyond the first round. Reported in the letter. | Lab comparison, What-if |
| 16 | Two short injections | FR250303-021B and FR250915-034B: air in the vial insert, per the extraction log. | The reinjection (RI) is used for both. | Results |
| 17 | Moisture | Jar moisture stays near 5.0 % at every temperature and time point. | Results left as received, no moisture correction. | RAW moisture |
| 18 | Pass range | No plant data exist yet. | Built from the spread of the eight laboratories plus the uncertainty of the assigned value. Applies to the five HPLC and LC-MS/MS plants only. To be reset after three rounds. | Pass range |
| 19 | Status of the material |   | This is a check sample with assigned values worked out along the lines of ISO 33405. It is not a certified reference material. |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are typed in, from the source named beside them. Everything else in the workbook is calculated or copied from a RAW tab. |   |   |   |   |   |   |   |
| Program and limits |   |   |   |   |   |   |   |
| Largest expanded uncertainty allowed, % of value | 10 | Tierra Parda needs page: fixed |   |   |   |   |   |
| Coverage factor k | 2 | Tierra Parda needs page: k=2 |   |   |   |   |   |
| First round | 2026-05-01 | Tierra Parda needs page |   |   |   |   |   |
| Good-through date chosen | 2027-04-30 | Our decision, see Uncertainty tab |   |   |   |   |   |
| Plants | 20 | Tierra Parda needs page |   |   |   |   |   |
| Jars per plant per round | 2 | Tierra Parda needs page |   |   |   |   |   |
| Rounds wanted | 24 | Tierra Parda needs page |   |   |   |   |   |
| Longest time in a plant refrigerator, days | 31 | Tierra Parda needs page: used up within the month |   |   |   |   |   |
| Longest time in transit, days | 5 | Tierra Parda needs page: 2 to 5 days |   |   |   |   |   |
| Time zero of the stability study | 2025-03-10 | Study plan / jar register |   |   |   |   |   |
| Days per month | 30.4375 | 365.25 / 12 |   |   |   |   |   |
| Last jar before the hopper was scraped down | 983 | Filling record: 984 pulled, restarted from 985 |   |   |   |   |   |
| Last jar tested below that point | 948 | Jar register: homogeneity jar 948 |   |   |   |   |   |
| Ship-first limit (last complete filling block before the stop) | 950 | Filling record |   |   |   |   |   |
| Method WI-FR-118 rev 7 |   |   |   |   |   |   |   |
| Volume factor: 100 mL x 5 x 2.0 mL / 10 mL | 100 | Bench summary, Calculation |   |   |   |   |   |
| Level | B1 | B2 | G1 | G2 |   |   |   |
| CAL-1, ng/mL | 0.25 | 0.075 | 0.25 | 0.075 |   |   |   |
| CAL-2, ng/mL | 0.5 | 0.15 | 0.5 | 0.15 |   |   |   |
| CAL-3, ng/mL | 1 | 0.3 | 1 | 0.3 |   |   |   |
| CAL-4, ng/mL | 2 | 0.6 | 2 | 0.6 |   |   |   |
| CAL-5, ng/mL | 5 | 1.5 | 5 | 1.5 |   |   |   |
| CAL-6, ng/mL | 10 | 3 | 10 | 3 |   |   |   |
| Spike level in blank meal, µg/kg | 10 | 3 | 10 | 3 |   |   |   |
| Quantification limit, µg/kg | 0.3 | 0.1 | 0.3 | 0.1 |   |   |   |
| Putting the laboratory returns on one basis (µg/kg, as received, recovery corrected) |   |   |   |   |   |   |   |
| Laboratory | Unit factor | Dry to as-received | Divide by recovery B1 | B2 | G1 | G2 |   |
| L01 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Already as received and recovery corrected. |
| L02 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Label recovery 66 to 73 % is already cancelled by the internal standard. |
| L03 | 1 | 1 | 0.81 | 0.82 | 0.77 | 0.71 | Returned "as measured"; divided by their own batch spike recovery. ng/g = µg/kg. |
| L04 | 1 | 0.948 | 1 | 1 | 1 | 1 | Returned on dry matter; their moisture 5.2 %. |
| L05 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Already as received and recovery corrected. |
| L06 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Already as received and recovery corrected. |
| L08 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Already as received and recovery corrected. |
| L09 | 0.001 | 1 | 1 | 1 | 1 | 1 | Returned in ng/kg. |
| L10 | 1 | 1 | 1 | 1 | 1 | 1 | No change. Already as received and recovery corrected. |
| Kit used by L07 (from their return): how strongly it responds to each toxin, B1 = 1 |   |   |   |   |   |   |   |
| Cross-reactivity | 1 | 0.72 | 0.46 | 0.18 |   |   |   |

**Sheet: Calibration**

| Calibration, check standards and spike recovery |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One straight line per toxin per run (ordinary least squares, intercept not forced), six standards, area against ng/mL. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Slope B1 | Slope B2 | Slope G1 | Slope G2 | Intercept B1 | Intercept B2 | Intercept G1 | Intercept G2 | r² B1 | r² B2 | r² G1 | r² G2 | Mean recovery B1 | Mean recovery B2 | Mean recovery G1 |
| HOM-1 | 52938.4 | 120515 | 30943.2 | 79804.4 | 62.6013 | 569.917 | 71.8715 | -54.1612 | 1 | 1 | 1 | 1 | 0.8565 | 0.8763 | 0.82 |
| HOM-2 | 48873.2 | 126459 | 32331.2 | 76576.4 | -7.1438 | 113.05 | 57.8802 | 37.329 | 1 | 1 | 1 | 1 | 0.8582 | 0.8754 | 0.8353 |
| LTS-00 | 50702.7 | 125508 | 30304.5 | 80383.9 | 178.826 | 82.1264 | 32.817 | 82.2484 | 1 | 1 | 1 | 1 | 0.8747 | 0.8934 | 0.8548 |
| STS-1 | 50379.9 | 121871 | 28482.5 | 79004 | 532.379 | -101.076 | 144.662 | 28.7146 | 1 | 1 | 1 | 1 | 0.8734 | 0.8851 | 0.8572 |
| LTS-02 | 52047 | 125647 | 30235.2 | 77900.6 | -326.682 | 214.401 | 164.525 | 152.547 | 1 | 1 | 1 | 1 | 0.8707 | 0.8653 | 0.8408 |
| LTS-04 | 53356.2 | 120613 | 29909.2 | 79906.1 | 542.36 | 236.423 | 109.477 | 376.233 | 1 | 1 | 1 | 1 | 0.8834 | 0.8783 | 0.8493 |
| LTS-06 | 49932.6 | 117410 | 32096.1 | 78511.2 | 52.5468 | 97.9129 | -10.2723 | 174.569 | 1 | 1 | 1 | 1 | 0.8526 | 0.8615 | 0.8202 |
| LTS-09 | 51594.1 | 123408 | 30862 | 81732.4 | -366.514 | 51.0806 | 139.856 | 269.839 | 1 | 1 | 1 | 1 | 0.874 | 0.879 | 0.8485 |
| LTS-12 | 53384 | 122805 | 33306.5 | 79890.8 | -200.397 | -4.3878 | 130.49 | 235.224 | 1 | 1 | 1 | 1 | 0.8807 | 0.8802 | 0.8488 |
| Spikes of blank meal: recovery as a fraction (must be 0.70 to 1.10) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Sample | Mass, g | Recovery B1 | Recovery B2 | Recovery G1 | Recovery G2 | In limits? |   |   |   |   |   |   |   |   |
| HOM-1 | SPK-1 | 24.96 | 0.8542 | 0.8731 | 0.8206 | 0.791 | yes |   |   |   |   |   |   |   |   |
| HOM-1 | SPK-2 | 24.98 | 0.8587 | 0.8795 | 0.8193 | 0.7839 | yes |   |   |   |   |   |   |   |   |
| HOM-2 | SPK-1 | 24.96 | 0.8569 | 0.8745 | 0.8413 | 0.7935 | yes |   |   |   |   |   |   |   |   |
| HOM-2 | SPK-2 | 24.99 | 0.8595 | 0.8763 | 0.8293 | 0.7917 | yes |   |   |   |   |   |   |   |   |
| LTS-00 | SPK-1 | 24.97 | 0.8764 | 0.8931 | 0.8604 | 0.8002 | yes |   |   |   |   |   |   |   |   |
| LTS-00 | SPK-2 | 25.05 | 0.8729 | 0.8937 | 0.8491 | 0.806 | yes |   |   |   |   |   |   |   |   |
| STS-1 | SPK-1 | 24.99 | 0.8708 | 0.8743 | 0.8653 | 0.7935 | yes |   |   |   |   |   |   |   |   |
| STS-1 | SPK-2 | 25.01 | 0.876 | 0.8958 | 0.8492 | 0.7946 | yes |   |   |   |   |   |   |   |   |
| LTS-02 | SPK-1 | 25.03 | 0.8669 | 0.8649 | 0.84 | 0.7929 | yes |   |   |   |   |   |   |   |   |
| LTS-02 | SPK-2 | 25.02 | 0.8746 | 0.8657 | 0.8416 | 0.796 | yes |   |   |   |   |   |   |   |   |
| LTS-04 | SPK-1 | 25.04 | 0.8898 | 0.8768 | 0.8516 | 0.7996 | yes |   |   |   |   |   |   |   |   |
| LTS-04 | SPK-2 | 25.02 | 0.8771 | 0.8797 | 0.8471 | 0.7945 | yes |   |   |   |   |   |   |   |   |
| LTS-06 | SPK-1 | 24.98 | 0.8556 | 0.8607 | 0.8121 | 0.7789 | yes |   |   |   |   |   |   |   |   |
| LTS-06 | SPK-2 | 25.03 | 0.8495 | 0.8623 | 0.8283 | 0.763 | yes |   |   |   |   |   |   |   |   |
| LTS-09 | SPK-1 | 25.01 | 0.8809 | 0.8784 | 0.8493 | 0.7825 | yes |   |   |   |   |   |   |   |   |
| LTS-09 | SPK-2 | 25 | 0.867 | 0.8797 | 0.8477 | 0.791 | yes |   |   |   |   |   |   |   |   |
| LTS-12 | SPK-1 | 24.99 | 0.8828 | 0.8898 | 0.8438 | 0.7869 | yes |   |   |   |   |   |   |   |   |
| LTS-12 | SPK-2 | 25.01 | 0.8785 | 0.8706 | 0.8538 | 0.7952 | yes |   |   |   |   |   |   |   |   |
| Check standards (ICV, CCV): fraction of nominal CAL-4 level (must be 0.90 to 1.10) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Sample | Injection | B1 | B2 | G1 | G2 | In limits? |   |   |   |   |   |   |   |   |
| HOM-1 | ICV | 8 | 0.9975 | 0.9998 | 0.9882 | 0.9922 | yes |   |   |   |   |   |   |   |   |
| HOM-1 | CCV | 22 | 0.9981 | 1.0018 | 1.0018 | 1.0027 | yes |   |   |   |   |   |   |   |   |
| HOM-1 | CCV | 33 | 0.9956 | 0.9952 | 1.0009 | 0.9926 | yes |   |   |   |   |   |   |   |   |
| HOM-2 | ICV | 8 | 0.994 | 1.0016 | 1.0043 | 1.0024 | yes |   |   |   |   |   |   |   |   |
| HOM-2 | CCV | 22 | 0.9967 | 0.9955 | 1.0066 | 0.9993 | yes |   |   |   |   |   |   |   |   |
| HOM-2 | CCV | 34 | 1.0065 | 0.9995 | 1.0116 | 0.9944 | yes |   |   |   |   |   |   |   |   |
| LTS-00 | ICV | 8 | 0.9893 | 1.0039 | 0.9845 | 0.9939 | yes |   |   |   |   |   |   |   |   |
| LTS-00 | CCV | 22 | 0.9937 | 1.012 | 0.9966 | 0.9973 | yes |   |   |   |   |   |   |   |   |
| LTS-00 | CCV | 25 | 1.0093 | 0.9979 | 0.9919 | 1.0022 | yes |   |   |   |   |   |   |   |   |
| STS-1 | ICV | 8 | 0.9987 | 1.0057 | 1.003 | 0.9996 | yes |   |   |   |   |   |   |   |   |
| STS-1 | CCV | 22 | 0.9973 | 0.9987 | 1.0026 | 0.9974 | yes |   |   |   |   |   |   |   |   |
| STS-1 | CCV | 33 | 0.9924 | 0.9941 | 1.0069 | 1.0061 | yes |   |   |   |   |   |   |   |   |
| STS-1 | CCV | 44 | 0.9993 | 0.9972 | 1.0047 | 0.9982 | yes |   |   |   |   |   |   |   |   |
| LTS-02 | ICV | 8 | 0.996 | 0.9977 | 0.9993 | 1.0033 | yes |   |   |   |   |   |   |   |   |
| LTS-02 | CCV | 22 | 0.9909 | 0.9987 | 0.9996 | 1.0038 | yes |   |   |   |   |   |   |   |   |
| LTS-02 | CCV | 25 | 0.9999 | 1.0035 | 1.0077 | 0.9979 | yes |   |   |   |   |   |   |   |   |
| LTS-04 | ICV | 8 | 1.0066 | 1.0022 | 1.0018 | 1.0103 | yes |   |   |   |   |   |   |   |   |
| LTS-04 | CCV | 22 | 1 | 1.0091 | 1.0044 | 0.9982 | yes |   |   |   |   |   |   |   |   |
| LTS-04 | CCV | 25 | 1.0027 | 0.9996 | 0.9912 | 1.0025 | yes |   |   |   |   |   |   |   |   |
| LTS-06 | ICV | 8 | 0.9963 | 0.9968 | 1.01 | 1.0075 | yes |   |   |   |   |   |   |   |   |
| LTS-06 | CCV | 23 | 1.0028 | 0.9986 | 1.0056 | 0.9962 | yes |   |   |   |   |   |   |   |   |
| LTS-06 | CCV | 26 | 0.9996 | 0.9945 | 1.0077 | 0.9995 | yes |   |   |   |   |   |   |   |   |
| LTS-09 | ICV | 8 | 1.0041 | 0.9976 | 0.9979 | 0.9884 | yes |   |   |   |   |   |   |   |   |
| LTS-09 | CCV | 22 | 0.9943 | 1.001 | 1.0017 | 0.9964 | yes |   |   |   |   |   |   |   |   |
| LTS-09 | CCV | 25 | 1.0018 | 1.0028 | 1.0018 | 0.9998 | yes |   |   |   |   |   |   |   |   |
| LTS-12 | ICV | 8 | 0.9964 | 0.9954 | 1.0015 | 1.0028 | yes |   |   |   |   |   |   |   |   |

… (2 more rows and more columns in the original file)

**Sheet: Results**

| Results for every portion, µg/kg as received, recovery corrected |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Content = (area - intercept) / slope x 100 / mass / mean spike recovery of the run. Total = B1+B2+G1+G2. Where a reinjection (RI) exists it is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Sample | LIMS no. | Portion | Injection used | RAW row | Jar no. | Use | Condition | Time point | Jar 4-983? | Mass, g | Eluate B1, ng/mL | Eluate B2, ng/mL | Eluate G1, ng/mL | Eluate G2, ng/mL |
| HOM-1 | FR250303-030A | FR250303-030 | A | FR250303-030A | 13 | 389 | Homogeneity | -20 °C |   | 1 | 25.06 | 2.024 | 0.3045 | 0.9347 | 0.1125 |
| HOM-1 | FR250303-029A | FR250303-029 | A | FR250303-029A | 14 | 94 | Homogeneity | -20 °C |   | 1 | 24.98 | 1.894 | 0.2855 | 0.8849 | 0.1061 |
| HOM-1 | FR250303-013A | FR250303-013 | A | FR250303-013A | 15 | 333 | Homogeneity | -20 °C |   | 1 | 24.92 | 1.9282 | 0.2942 | 0.8892 | 0.107 |
| HOM-1 | FR250303-012A | FR250303-012 | A | FR250303-012A | 16 | 268 | Homogeneity | -20 °C |   | 1 | 24.96 | 1.9129 | 0.2909 | 0.8909 | 0.1062 |
| HOM-1 | FR250303-023A | FR250303-023 | A | FR250303-023A | 17 | 1004 | Homogeneity | -20 °C |   | 0 | 25.03 | 2.1997 | 0.3311 | 1.0189 | 0.1216 |
| HOM-1 | FR250303-017A | FR250303-017 | A | FR250303-017A | 18 | 31 | Homogeneity | -20 °C |   | 1 | 25.02 | 2.0064 | 0.3072 | 0.9344 | 0.1113 |
| HOM-1 | FR250303-019A | FR250303-019 | A | FR250303-019A | 19 | 507 | Homogeneity | -20 °C |   | 1 | 24.99 | 1.9718 | 0.2991 | 0.9281 | 0.1096 |
| HOM-1 | FR250303-018A | FR250303-018 | A | FR250303-018A | 20 | 628 | Homogeneity | -20 °C |   | 1 | 25.05 | 1.9322 | 0.2927 | 0.8981 | 0.1062 |
| HOM-1 | FR250303-024A | FR250303-024 | A | FR250303-024A | 21 | 874 | Homogeneity | -20 °C |   | 1 | 25 | 2.0072 | 0.2985 | 0.9189 | 0.1094 |
| HOM-1 | FR250303-025A | FR250303-025 | A | FR250303-025A | 22 | 741 | Homogeneity | -20 °C |   | 1 | 25.04 | 1.8776 | 0.2905 | 0.8795 | 0.1038 |
| HOM-1 | FR250303-015A | FR250303-015 | A | FR250303-015A | 24 | 948 | Homogeneity | -20 °C |   | 1 | 24.99 | 2.0032 | 0.3042 | 0.9328 | 0.1119 |
| HOM-1 | FR250303-027A | FR250303-027 | A | FR250303-027A | 25 | 686 | Homogeneity | -20 °C |   | 1 | 25.02 | 1.9933 | 0.3032 | 0.9391 | 0.1118 |
| HOM-1 | FR250303-020A | FR250303-020 | A | FR250303-020A | 26 | 1113 | Homogeneity | -20 °C |   | 0 | 25.03 | 2.2665 | 0.3467 | 1.0556 | 0.125 |
| HOM-1 | FR250303-016A | FR250303-016 | A | FR250303-016A | 27 | 1059 | Homogeneity | -20 °C |   | 0 | 25.02 | 2.1057 | 0.3211 | 0.9846 | 0.1177 |
| HOM-1 | FR250303-028A | FR250303-028 | A | FR250303-028A | 28 | 212 | Homogeneity | -20 °C |   | 1 | 24.94 | 1.9184 | 0.289 | 0.8829 | 0.1047 |
| HOM-1 | FR250303-021A | FR250303-021 | A | FR250303-021A | 29 | 147 | Homogeneity | -20 °C |   | 1 | 25.04 | 1.979 | 0.2996 | 0.9024 | 0.108 |
| HOM-1 | FR250303-026A | FR250303-026 | A | FR250303-026A | 30 | 441 | Homogeneity | -20 °C |   | 1 | 24.95 | 1.9773 | 0.2934 | 0.9184 | 0.1085 |
| HOM-1 | FR250303-014A | FR250303-014 | A | FR250303-014A | 31 | 1172 | Homogeneity | -20 °C |   | 0 | 25 | 2.1806 | 0.3297 | 0.9954 | 0.1193 |
| HOM-1 | FR250303-022A | FR250303-022 | A | FR250303-022A | 32 | 562 | Homogeneity | -20 °C |   | 1 | 25.02 | 1.8976 | 0.2894 | 0.8762 | 0.1054 |
| HOM-1 | FR250303-011A | FR250303-011 | A | FR250303-011A | 33 | 803 | Homogeneity | -20 °C |   | 1 | 24.95 | 1.8901 | 0.2906 | 0.8897 | 0.1058 |
| HOM-2 | FR250303-012B | FR250303-012 | B | FR250303-012B | 46 | 268 | Homogeneity | -20 °C |   | 1 | 25.06 | 1.7071 | 0.2621 | 0.7968 | 0.0941 |
| HOM-2 | FR250303-027B | FR250303-027 | B | FR250303-027B | 47 | 686 | Homogeneity | -20 °C |   | 1 | 24.99 | 1.7076 | 0.2646 | 0.8149 | 0.0958 |
| HOM-2 | FR250303-024B | FR250303-024 | B | FR250303-024B | 48 | 874 | Homogeneity | -20 °C |   | 1 | 25.02 | 1.8824 | 0.2866 | 0.8754 | 0.1028 |
| HOM-2 | FR250303-026B | FR250303-026 | B | FR250303-026B | 49 | 441 | Homogeneity | -20 °C |   | 1 | 25.01 | 1.8244 | 0.2815 | 0.8656 | 0.101 |
| HOM-2 | FR250303-025B | FR250303-025 | B | FR250303-025B | 50 | 741 | Homogeneity | -20 °C |   | 1 | 25 | 1.7907 | 0.2723 | 0.8324 | 0.0985 |
| HOM-2 | FR250303-015B | FR250303-015 | B | FR250303-015B | 51 | 948 | Homogeneity | -20 °C |   | 1 | 25 | 1.8168 | 0.2791 | 0.8559 | 0.101 |
| HOM-2 | FR250303-011B | FR250303-011 | B | FR250303-011B | 52 | 803 | Homogeneity | -20 °C |   | 1 | 24.98 | 1.8027 | 0.2731 | 0.8335 | 0.0986 |
| HOM-2 | FR250303-020B | FR250303-020 | B | FR250303-020B | 53 | 1113 | Homogeneity | -20 °C |   | 0 | 25.05 | 2.0438 | 0.3106 | 0.9613 | 0.1121 |
| HOM-2 | FR250303-019B | FR250303-019 | B | FR250303-019B | 54 | 507 | Homogeneity | -20 °C |   | 1 | 25.02 | 1.7292 | 0.268 | 0.8054 | 0.0961 |
| HOM-2 | FR250303-013B | FR250303-013 | B | FR250303-013B | 55 | 333 | Homogeneity | -20 °C |   | 1 | 25.04 | 1.8506 | 0.2837 | 0.8692 | 0.1016 |
| HOM-2 | FR250303-022B | FR250303-022 | B | FR250303-022B | 57 | 562 | Homogeneity | -20 °C |   | 1 | 25.01 | 1.7411 | 0.268 | 0.8275 | 0.0963 |
| HOM-2 | FR250303-030B | FR250303-030 | B | FR250303-030B | 58 | 389 | Homogeneity | -20 °C |   | 1 | 25.04 | 1.8519 | 0.2846 | 0.8811 | 0.1022 |
| HOM-2 | FR250303-021B | FR250303-021 | B | FR250303-021B RI | 60 | 147 | Homogeneity | -20 °C |   | 1 | 25 | 1.7163 | 0.2616 | 0.7948 | 0.0945 |
| HOM-2 | FR250303-029B | FR250303-029 | B | FR250303-029B | 61 | 94 | Homogeneity | -20 °C |   | 1 | 24.99 | 1.6995 | 0.2634 | 0.8024 | 0.0949 |
| HOM-2 | FR250303-018B | FR250303-018 | B | FR250303-018B | 62 | 628 | Homogeneity | -20 °C |   | 1 | 25 | 1.7447 | 0.2683 | 0.8168 | 0.0956 |
| HOM-2 | FR250303-017B | FR250303-017 | B | FR250303-017B | 63 | 31 | Homogeneity | -20 °C |   | 1 | 25 | 1.8252 | 0.2829 | 0.8521 | 0.1003 |
| HOM-2 | FR250303-023B | FR250303-023 | B | FR250303-023B | 64 | 1004 | Homogeneity | -20 °C |   | 0 | 24.99 | 1.9761 | 0.2977 | 0.9141 | 0.108 |
| HOM-2 | FR250303-028B | FR250303-028 | B | FR250303-028B | 65 | 212 | Homogeneity | -20 °C |   | 1 | 24.94 | 1.7953 | 0.2754 | 0.8249 | 0.0986 |
| HOM-2 | FR250303-016B | FR250303-016 | B | FR250303-016B | 66 | 1059 | Homogeneity | -20 °C |   | 0 | 25.01 | 1.9317 | 0.2994 | 0.9153 | 0.1067 |
| HOM-2 | FR250303-014B | FR250303-014 | B | FR250303-014B | 67 | 1172 | Homogeneity | -20 °C |   | 0 | 24.98 | 2.0527 | 0.3136 | 0.9514 | 0.1111 |
| LTS-00 | FR250310-023B | FR250310-023 | B | FR250310-023B | 80 | 17 | Long-term | -80 °C | 0 mo | 1 | 24.92 | 1.9595 | 0.3031 | 0.9101 | 0.1075 |
| LTS-00 | FR250310-022A | FR250310-022 | A | FR250310-022A | 81 | 511 | Long-term | -20 °C | 0 mo | 1 | 25 | 1.8765 | 0.2888 | 0.8749 | 0.1038 |
| LTS-00 | FR250310-026B | FR250310-026 | B | FR250310-026B | 82 | 685 | Long-term | 4 °C | 0 mo | 1 | 24.99 | 1.8311 | 0.2803 | 0.8493 | 0.1012 |
| LTS-00 | FR250310-021A | FR250310-021 | A | FR250310-021A | 83 | 68 | Long-term | -80 °C | 0 mo | 1 | 25.01 | 1.8771 | 0.2917 | 0.8842 | 0.1046 |
| LTS-00 | FR250310-022B | FR250310-022 | B | FR250310-022B | 84 | 511 | Long-term | -20 °C | 0 mo | 1 | 24.97 | 1.8834 | 0.2937 | 0.8983 | 0.1056 |
| LTS-00 | FR250310-021B | FR250310-021 | B | FR250310-021B | 85 | 68 | Long-term | -80 °C | 0 mo | 1 | 25.01 | 1.8839 | 0.2903 | 0.892 | 0.1043 |
| LTS-00 | FR250310-024A | FR250310-024 | A | FR250310-024A | 86 | 461 | Long-term | -20 °C | 0 mo | 1 | 25.02 | 2.0023 | 0.3121 | 0.9422 | 0.1109 |
| LTS-00 | FR250310-025B | FR250310-025 | B | FR250310-025B | 87 | 878 | Long-term | 4 °C | 0 mo | 1 | 24.94 | 1.96 | 0.3013 | 0.9185 | 0.1087 |
| LTS-00 | FR250310-024B | FR250310-024 | B | FR250310-024B | 88 | 461 | Long-term | -20 °C | 0 mo | 1 | 24.95 | 1.9044 | 0.2975 | 0.9013 | 0.1062 |
| LTS-00 | FR250310-023A | FR250310-023 | A | FR250310-023A | 89 | 17 | Long-term | -80 °C | 0 mo | 1 | 24.97 | 1.8905 | 0.2907 | 0.8893 | 0.1041 |
| LTS-00 | FR250310-026A | FR250310-026 | A | FR250310-026A | 91 | 685 | Long-term | 4 °C | 0 mo | 1 | 25.02 | 1.9479 | 0.2986 | 0.9084 | 0.1063 |
| LTS-00 | FR250310-025A | FR250310-025 | A | FR250310-025A | 92 | 878 | Long-term | 4 °C | 0 mo | 1 | 25 | 1.8493 | 0.2892 | 0.8749 | 0.1038 |
| STS-1 | FR250414-043B | FR250414-043 | B | FR250414-043B | 105 | 116 | Transport | -80 °C | 0 wk | 1 | 24.94 | 1.8725 | 0.2904 | 0.8786 | 0.1052 |
| STS-1 | FR250414-043A | FR250414-043 | A | FR250414-043A | 106 | 116 | Transport | -80 °C | 0 wk | 1 | 24.98 | 1.8614 | 0.2895 | 0.88 | 0.1044 |
| STS-1 | FR250414-049B | FR250414-049 | B | FR250414-049B | 107 | 703 | Transport | 25 °C | 2 wk | 1 | 25.02 | 1.8267 | 0.279 | 0.8597 | 0.1006 |
| STS-1 | FR250414-046A | FR250414-046 | A | FR250414-046A | 108 | 95 | Transport | 25 °C | 4 wk | 1 | 25.01 | 1.8917 | 0.2883 | 0.8758 | 0.1032 |
| STS-1 | FR250414-048B | FR250414-048 | B | FR250414-048B | 109 | 239 | Transport | 40 °C | 1 wk | 1 | 25.06 | 1.867 | 0.2856 | 0.8646 | 0.1021 |

… (85 more rows and more columns in the original file)

**Sheet: Homogeneity**

| Homogeneity: are all the jars the same? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 20 jars, two 25 g portions each. Portion A was run on 3 March and portion B on 5 March, so the day-to-day shift is taken out (two-way analysis) before the jars are compared. |   |   |   |   |   |   |
| Jar no. | B1 portion A | B1 portion B | B1 jar mean | Total portion A | Total portion B | Total jar mean |
| 31 | 9.3633 | 8.5073 | 8.9353 | 15.8833 | 14.3864 | 15.1349 |
| 94 | 8.853 | 7.9248 | 8.3889 | 15.0165 | 13.4513 | 14.2339 |
| 147 | 9.2281 | 7.9999 | 8.614 | 15.536 | 13.4778 | 14.5069 |
| 212 | 8.9812 | 8.3879 | 8.6845 | 15.154 | 14.1076 | 14.6308 |
| 268 | 8.9482 | 7.9376 | 8.4429 | 15.1709 | 13.4125 | 14.2917 |
| 333 | 9.0346 | 8.6119 | 8.8233 | 15.2786 | 14.5733 | 14.926 |
| 389 | 9.4303 | 8.6177 | 9.024 | 15.9355 | 14.6433 | 15.2894 |
| 441 | 9.2533 | 8.5003 | 8.8768 | 15.6366 | 14.4386 | 15.0376 |
| 507 | 9.2127 | 8.0535 | 8.6331 | 15.664 | 13.6153 | 14.6397 |
| 562 | 8.8555 | 8.112 | 8.4838 | 14.9809 | 13.7828 | 14.3819 |
| 628 | 9.006 | 8.1323 | 8.5691 | 15.2498 | 13.7521 | 14.5009 |
| 686 | 9.3023 | 7.9624 | 8.6324 | 15.8305 | 13.5595 | 14.695 |
| 741 | 8.7552 | 8.3464 | 8.5508 | 14.889 | 14.0737 | 14.4814 |
| 803 | 8.8452 | 8.4092 | 8.6272 | 15.0616 | 14.1505 | 14.6061 |
| 874 | 9.3745 | 8.7669 | 9.0707 | 15.7753 | 14.7821 | 15.2787 |
| 948 | 9.3596 | 8.468 | 8.9138 | 15.8694 | 14.3514 | 15.1104 |
| Mean | 9.1127 | 8.2961 | 8.7044 | 15.4333 | 14.0349 | 14.7341 |
| Jars filled after the hopper was scraped down at jar 984 (not used above) |   |   |   |   |   |   |
| Jar no. | B1 portion A | B1 portion B | B1 jar mean | Total portion A | Total portion B | Total jar mean |
| 1004 | 10.2611 | 9.2141 | 9.7376 | 17.3522 | 15.499 | 16.4256 |
| 1059 | 9.8265 | 9.0001 | 9.4133 | 16.6875 | 15.2871 | 15.9873 |
| 1113 | 10.5729 | 9.5071 | 10.04 | 17.9306 | 16.0823 | 17.0065 |
| 1172 | 10.1844 | 9.5755 | 9.88 | 17.1509 | 16.1301 | 16.6405 |
| Mean | 10.2112 | 9.3242 | 9.7677 | 17.2803 | 15.7496 | 16.515 |
| Higher by |   |   | 0.1222 |   |   | 0.1209 |
| p (t-test) |   |   | 0 |   |   | 0 |
| These jars read about 12 % high for all four toxins, and the sieve check moves the same way (about 62 % fines before the stop, 69 to 72 % after). The fine material that clung to the hopper went into them. They are a different material and are held back. |   |   |   |   |   |   |
| Between-jar variation, jars 4 to 983 |   |   |   |   |   |   |
| Item |   |   |   | B1 | Total |   |
| Jars |   |   |   | 16 | 16 |   |
| Mean, µg/kg |   |   |   | 8.7044 | 14.7341 |   |
| Mean square between jars |   |   |   | 0.0881 | 0.2418 |   |
| Sum of squares between the two run days |   |   |   | 5.3341 | 15.6432 |   |
| Mean square residual (same jar, day shift removed) |   |   |   | 0.0397 | 0.1083 |   |
| F ratio |   |   |   | 2.2198 | 2.2329 |   |
| p value |   |   |   | 0.0669 | 0.0655 |   |
| Repeatability between portions, % |   |   |   | 2.2884 | 2.2334 |   |
| Between-jar SD s\_bb, % |   |   |   | 1.7872 | 1.7536 |   |
| Smallest variation the test could have missed u\*\_bb, % |   |   |   | 0.9778 | 0.9543 |   |
| Homogeneity uncertainty used u\_bb (larger of the two), % |   |   |   | 1.7872 | 1.7536 |   |
| Trend along the fill, % per 100 jars |   |   |   | 0.1666 | 0.1819 |   |
| p value of the trend |   |   |   | 0.4628 | 0.4118 |   |
| The two run days differ by about 9 % although the spike recoveries agree. If that shift is left in (one-way analysis), it hides the jar-to-jar differences and s\_bb comes out as zero. That is why the two-way analysis is used. |   |   |   |   |   |   |
| One-way s\_bb, for comparison, % |   |   |   | 0 | 0 |   |

(1 chart on this sheet)

**Sheet: Cold storage**

| Long-term stability: freezer (-20 °C) and refrigerator (4 °C) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each result is divided by the -80 °C jars run in the same batch, which cancels the batch-to-batch shift. Jars above 983 (1088, 1027, 1149) are left out; they read about 12 % high. |   |   |   |   |   |   |   |   |   |
| Run | Extracted | Days | Months |   |   |   |   |   |   |
| LTS-00 | 2025-03-10 | 0 | 0 |   |   |   |   |   |   |
| LTS-02 | 2025-05-12 | 63 | 2.0698 |   |   |   |   |   |   |
| LTS-04 | 2025-07-21 | 133 | 4.3696 |   |   |   |   |   |   |
| LTS-06 | 2025-09-15 | 189 | 6.2094 |   |   |   |   |   |   |
| LTS-09 | 2025-12-08 | 273 | 8.9692 |   |   |   |   |   |   |
| LTS-12 | 2026-03-16 | 371 | 12.1889 |   |   |   |   |   |   |
| Aflatoxin B1 |   |   |   |   |   |   |   |   |   |
| Run | Months | -80 °C, µg/kg | -20 °C, µg/kg | 4 °C, µg/kg | -20 °C, % of -80 °C | 4 °C, % of -80 °C | Line fitted to the percentages | -20 °C | 4 °C |
| LTS-00 | 0 | 8.7098 | 8.7703 | 8.6802 | 100.696 | 99.661 | Start, % | 100.178 | 100.064 |
| LTS-02 | 2.0698 | 8.1671 | 8.1243 | 8.1521 | 99.4759 | 99.8162 | Change per month, % | -0.1172 | -0.7677 |
| LTS-04 | 4.3696 | 8.94 | 8.9891 | 8.6474 | 100.55 | 96.727 | Standard error of that, % | 0.1069 | 0.1313 |
| LTS-06 | 6.2094 | 8.427 | 8.3174 | 7.8622 | 98.699 | 93.2979 | p value | 0.3341 | 0.0043 |
| LTS-09 | 8.9692 | 9.1558 | 8.9598 | 8.6212 | 97.8594 | 94.161 | Real change (p &lt; 0.05)? | no | yes |
| LTS-12 | 12.1889 | 8.9828 | 8.9671 | 8.1536 | 99.8252 | 90.7688 |   |   |   |
| Total |   |   |   |   |   |   |   |   |   |
| Run | Months | -80 °C, µg/kg | -20 °C, µg/kg | 4 °C, µg/kg | -20 °C, % of -80 °C | 4 °C, % of -80 °C | Line fitted to the percentages | -20 °C | 4 °C |
| LTS-00 | 0 | 14.7381 | 14.8705 | 14.6698 | 100.898 | 99.5365 | Start, % | 100.22 | 100.08 |
| LTS-02 | 2.0698 | 13.9019 | 13.7781 | 13.8323 | 99.1093 | 99.4993 | Change per month, % | -0.1099 | -0.9349 |
| LTS-04 | 4.3696 | 15.1742 | 15.297 | 14.5564 | 100.81 | 95.9289 | Standard error of that, % | 0.1216 | 0.1285 |
| LTS-06 | 6.2094 | 14.2245 | 14.0867 | 13.1624 | 99.0308 | 92.5331 | p value | 0.4169 | 0.0019 |
| LTS-09 | 8.9692 | 15.4789 | 15.1359 | 14.3784 | 97.7835 | 92.8899 | Real change (p &lt; 0.05)? | no | yes |
| LTS-12 | 12.1889 | 15.2156 | 15.2113 | 13.4637 | 99.9717 | 88.4866 |   |   |   |
| Aflatoxin B2 |   |   |   |   |   |   |   |   |   |
| Run | Months | -80 °C, µg/kg | -20 °C, µg/kg | 4 °C, µg/kg | -20 °C, % of -80 °C | 4 °C, % of -80 °C | Line fitted to the percentages | -20 °C | 4 °C |
| LTS-00 | 0 | 1.3173 | 1.335 | 1.3097 | 101.346 | 99.4187 | Start, % | 100.023 | 99.6299 |
| LTS-02 | 2.0698 | 1.2615 | 1.2411 | 1.2524 | 98.381 | 99.2839 | Change per month, % | -0.0229 | -0.682 |
| LTS-04 | 4.3696 | 1.3829 | 1.3896 | 1.33 | 100.485 | 96.1793 | Standard error of that, % | 0.1253 | 0.1265 |
| LTS-06 | 6.2094 | 1.2578 | 1.2534 | 1.1798 | 99.6543 | 93.8054 | p value | 0.8641 | 0.0057 |
| LTS-09 | 8.9692 | 1.3861 | 1.3705 | 1.3176 | 98.8778 | 95.0581 | Real change (p &lt; 0.05)? | no | yes |
| LTS-12 | 12.1889 | 1.376 | 1.3845 | 1.2518 | 100.621 | 90.9772 |   |   |   |
| Aflatoxin G1 |   |   |   |   |   |   |   |   |   |
| Run | Months | -80 °C, µg/kg | -20 °C, µg/kg | 4 °C, µg/kg | -20 °C, % of -80 °C | 4 °C, % of -80 °C | Line fitted to the percentages | -20 °C | 4 °C |
| LTS-00 | 0 | 4.1869 | 4.2336 | 4.1566 | 101.117 | 99.277 | Start, % | 100.409 | 100.285 |
| LTS-02 | 2.0698 | 3.9795 | 3.9289 | 3.9432 | 98.7273 | 99.0874 | Change per month, % | -0.121 | -1.322 |
| LTS-04 | 4.3696 | 4.3205 | 4.3852 | 4.0791 | 101.497 | 94.4131 | Standard error of that, % | 0.1609 | 0.1413 |
| LTS-06 | 6.2094 | 4.0305 | 4.014 | 3.6599 | 99.5899 | 90.8049 | p value | 0.494 | 0.0007 |
| LTS-09 | 8.9692 | 4.3939 | 4.2773 | 3.9545 | 97.3476 | 90.0012 | Real change (p &lt; 0.05)? | no | yes |
| LTS-12 | 12.1889 | 4.3217 | 4.3255 | 3.6057 | 100.088 | 83.4341 |   |   |   |
| Aflatoxin G2 |   |   |   |   |   |   |   |   |   |
| Run | Months | -80 °C, µg/kg | -20 °C, µg/kg | 4 °C, µg/kg | -20 °C, % of -80 °C | 4 °C, % of -80 °C | Line fitted to the percentages | -20 °C | 4 °C |
| LTS-00 | 0 | 0.5241 | 0.5315 | 0.5233 | 101.398 | 99.8386 | Start, % | 99.9404 | 99.8791 |
| LTS-02 | 2.0698 | 0.4938 | 0.4839 | 0.4846 | 97.9861 | 98.1272 | Change per month, % | -0.1241 | -1.2674 |
| LTS-04 | 4.3696 | 0.5308 | 0.5332 | 0.4999 | 100.445 | 94.1734 | Standard error of that, % | 0.1651 | 0.0995 |
| LTS-06 | 6.2094 | 0.5093 | 0.5019 | 0.4604 | 98.5563 | 90.4133 | p value | 0.4939 | 0.0002 |
| LTS-09 | 8.9692 | 0.5432 | 0.5282 | 0.4851 | 97.2384 | 89.2982 | Real change (p &lt; 0.05)? | no | yes |
| LTS-12 | 12.1889 | 0.5351 | 0.5341 | 0.4525 | 99.8219 | 84.5774 |   |   |   |

(1 chart on this sheet)

**Sheet: Transport**

| Transport stability: 1, 2 and 4 weeks at 25 °C and 40 °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 15 jars were run in one batch. Results are % of the mean of the three jars that never left -80 °C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| -80 °C reference (week 0) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition | Weeks | Jar no. | LIMS | B1 | B2 | G1 | G2 | Total | B1, % | B2, % | G1, % | G2, % | Total, % |   |
| -80 °C | 0 | 116 | FR250414-043 | 8.5641 | 1.3124 | 4.1093 | 0.5288 | 14.5147 | 100.457 | 101.221 | 100.399 | 100.928 | 100.526 |   |
| -80 °C | 0 | 241 | FR250414-050 | 8.5588 | 1.2901 | 4.0659 | 0.5216 | 14.4363 | 100.395 | 99.4992 | 99.337 | 99.5528 | 99.9839 |   |
| -80 °C | 0 | 859 | FR250414-040 | 8.4525 | 1.2872 | 4.1038 | 0.5214 | 14.365 | 99.1482 | 99.2798 | 100.264 | 99.5187 | 99.4898 |   |
| 25 °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition | Weeks | Jar no. | LIMS | B1 | B2 | G1 | G2 | Total | B1, % | B2, % | G1, % | G2, % | Total, % |   |
| -80 °C | 0 | 116 | FR250414-043 | 8.5641 | 1.3124 | 4.1093 | 0.5288 | 14.5147 | 100.457 | 101.221 | 100.399 | 100.928 | 100.526 |   |
| -80 °C | 0 | 241 | FR250414-050 | 8.5588 | 1.2901 | 4.0659 | 0.5216 | 14.4363 | 100.395 | 99.4992 | 99.337 | 99.5528 | 99.9839 |   |
| -80 °C | 0 | 859 | FR250414-040 | 8.4525 | 1.2872 | 4.1038 | 0.5214 | 14.365 | 99.1482 | 99.2798 | 100.264 | 99.5187 | 99.4898 |   |
| 25 °C | 1 | 647 | FR250414-042 | 8.6465 | 1.3111 | 4.1474 | 0.5309 | 14.6358 | 101.423 | 101.122 | 101.328 | 101.324 | 101.365 |   |
| 25 °C | 1 | 739 | FR250414-053 | 8.4542 | 1.2872 | 4.0745 | 0.5187 | 14.3345 | 99.1673 | 99.2773 | 99.5474 | 98.992 | 99.2786 |   |
| 25 °C | 2 | 312 | FR250414-044 | 8.6523 | 1.3035 | 4.1186 | 0.5249 | 14.5993 | 101.492 | 100.535 | 100.626 | 100.178 | 101.113 |   |
| 25 °C | 2 | 703 | FR250414-049 | 8.3345 | 1.2693 | 4.0257 | 0.5113 | 14.1407 | 97.7639 | 97.896 | 98.3548 | 97.5778 | 97.9365 |   |
| 25 °C | 4 | 95 | FR250414-046 | 8.6062 | 1.3065 | 4.1011 | 0.5236 | 14.5374 | 100.951 | 100.769 | 100.198 | 99.9239 | 100.684 |   |
| 25 °C | 4 | 198 | FR250414-054 | 8.534 | 1.2924 | 4.0821 | 0.515 | 14.4235 | 100.104 | 99.68 | 99.7339 | 98.2929 | 99.8951 |   |
| 40 °C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition | Weeks | Jar no. | LIMS | B1 | B2 | G1 | G2 | Total | B1, % | B2, % | G1, % | G2, % | Total, % |   |
| -80 °C | 0 | 116 | FR250414-043 | 8.5641 | 1.3124 | 4.1093 | 0.5288 | 14.5147 | 100.457 | 101.221 | 100.399 | 100.928 | 100.526 |   |
| -80 °C | 0 | 241 | FR250414-050 | 8.5588 | 1.2901 | 4.0659 | 0.5216 | 14.4363 | 100.395 | 99.4992 | 99.337 | 99.5528 | 99.9839 |   |
| -80 °C | 0 | 859 | FR250414-040 | 8.4525 | 1.2872 | 4.1038 | 0.5214 | 14.365 | 99.1482 | 99.2798 | 100.264 | 99.5187 | 99.4898 |   |
| 40 °C | 1 | 239 | FR250414-048 | 8.4853 | 1.2898 | 4.0017 | 0.5127 | 14.2895 | 99.5326 | 99.4772 | 97.7683 | 97.8605 | 98.9668 |   |
| 40 °C | 1 | 297 | FR250414-045 | 8.3528 | 1.2668 | 3.9549 | 0.506 | 14.0804 | 97.9781 | 97.7047 | 96.625 | 96.5694 | 97.5189 |   |
| 40 °C | 2 | 246 | FR250414-051 | 8.355 | 1.2646 | 3.8547 | 0.4925 | 13.9668 | 98.0043 | 97.5393 | 94.1768 | 93.9895 | 96.7318 |   |
| 40 °C | 2 | 468 | FR250414-041 | 8.1729 | 1.2462 | 3.8099 | 0.4833 | 13.7123 | 95.8675 | 96.1177 | 93.0838 | 92.2421 | 94.9693 |   |
| 40 °C | 4 | 503 | FR250414-047 | 8.0218 | 1.2121 | 3.6106 | 0.4581 | 13.3025 | 94.0951 | 93.488 | 88.2137 | 87.428 | 92.1314 |   |
| 40 °C | 4 | 1126 | FR250414-052 | 9.1854 | 1.4096 | 4.1947 | 0.5291 | 15.3188 | 107.745 | 108.72 | 102.484 | 100.979 | 106.096 | Not used: jar 1126 is from after the hopper stop and reads about 12 % high |
| Line fitted to the percentages |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition | Item |   |   |   |   |   |   |   | B1 | B2 | G1 | G2 | Total |   |
| 25 °C | Change per week, % |   |   |   |   |   |   |   | 0.0949 | 0.0088 | -0.0547 | -0.2735 | 0.0314 |   |
| 25 °C | Standard error, % |   |   |   |   |   |   |   | 0.2872 | 0.2575 | 0.2021 | 0.2636 | 0.2503 |   |
| 25 °C | p value |   |   |   |   |   |   |   | 0.7507 | 0.9736 | 0.7945 | 0.3339 | 0.9037 |   |
| 40 °C | Change per week, % |   |   |   |   |   |   |   | -1.4972 | -1.6267 | -3.0048 | -3.2227 | -1.9988 |   |
| 40 °C | Standard error, % |   |   |   |   |   |   |   | 0.2409 | 0.2461 | 0.169 | 0.236 | 0.202 |   |
| 40 °C | p value |   |   |   |   |   |   |   | 0.0008 | 0.0006 | 0 | 0 | 0.0001 |   |
| 40 °C | Change over the longest transit (5 days), % |   |   |   |   |   |   |   | -1.0694 | -1.1619 | -2.1463 | -2.3019 | -1.4277 |   |
| 25 °C: no change in four weeks. 40 °C: a steady loss, worst for G1 and G2. 40 °C is the hottest we tested; a parked truck can be hotter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Lab comparison**

| Lab comparison: where the assigned values come from |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Returns put on one basis (µg/kg as received, recovery corrected), then one mean per laboratory from jars 4 to 983 only. The assigned value is the mean of the laboratory means. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab | Jar no. | Jar 4-983? | B1 | B2 | G1 | G2 | Total | Lab | Group | Results used | B1 | B2 | G1 | G2 | Total |
| L01 | 687 | 1 | 8.44 | 1.29 | 4.18 | 0.512 | 14.422 | L01 | Corvane | 6 | 8.3633 | 1.2733 | 4.12 | 0.5097 | 14.2663 |
| L01 | 687 | 1 | 8.41 | 1.28 | 4.14 | 0.509 | 14.339 | L02 | Corvane | 6 | 9.0083 | 1.3717 | 4.2967 | 0.5342 | 15.2108 |
| L01 | 687 | 1 | 8.5 | 1.3 | 4.24 | 0.523 | 14.563 | L03 | Outside | 6 | 7.8107 | 1.185 | 3.5758 | 0.4451 | 13.0165 |
| L01 | 732 | 1 | 8.42 | 1.28 | 4.14 | 0.513 | 14.353 | L04 | Corvane | 6 | 9.4247 | 1.4283 | 4.7669 | 0.5916 | 16.2114 |
| L01 | 732 | 1 | 8.2 | 1.23 | 4 | 0.497 | 13.927 | L05 | Corvane | 0 | not used | not used | not used | not used | not used |
| L01 | 732 | 1 | 8.21 | 1.26 | 4.02 | 0.504 | 13.994 | L06 | Outside | 3 | 7.7233 | 1.1667 | 3.6833 | 0.4593 | 13.0327 |
| L02 | 524 | 1 | 9.36 | 1.42 | 4.48 | 0.553 | 15.813 | L08 | Corvane | 6 | 8.8117 | 1.3383 | 4.45 | 0.554 | 15.154 |
| L02 | 524 | 1 | 8.96 | 1.37 | 4.27 | 0.534 | 15.134 | L09 | Corvane | 6 | 9.6283 | 1.4633 | 4.9083 | 0.6117 | 16.6117 |
| L02 | 524 | 1 | 9.05 | 1.39 | 4.38 | 0.541 | 15.361 | L10 | Outside | 6 | 8.2317 | 1.255 | 3.7233 | 0.4648 | 13.6748 |
| L02 | 801 | 1 | 9.05 | 1.37 | 4.31 | 0.541 | 15.271 |   |   |   |   |   |   |   |   |
| L02 | 801 | 1 | 8.6 | 1.31 | 4.06 | 0.508 | 14.478 | Assigned value (mean) |   |   | 8.6253 | 1.3102 | 4.1905 | 0.5213 | 14.6473 |
| L02 | 801 | 1 | 9.03 | 1.37 | 4.28 | 0.528 | 15.208 | Laboratories |   |   | 8 | 8 | 8 | 8 | 8 |
| L03 | 23 | 1 | 7.963 | 1.1951 | 3.6494 | 0.4549 | 13.2624 | SD between labs |   |   | 0.7099 | 0.1087 | 0.5049 | 0.0625 | 1.3751 |
| L03 | 23 | 1 | 7.7531 | 1.1829 | 3.5325 | 0.4408 | 12.9093 | SD, % |   |   | 8.23 | 8.2942 | 12.0484 | 11.9824 | 9.3883 |
| L03 | 23 | 1 | 8.0617 | 1.2439 | 3.7403 | 0.4634 | 13.5093 | Uncertainty u\_char, % |   |   | 2.9097 | 2.9324 | 4.2598 | 4.2364 | 3.3193 |
| L03 | 757 | 1 | 7.8148 | 1.1951 | 3.5844 | 0.4465 | 13.0408 | Largest deviation / SD (Grubbs) |   |   | 1.4131 | 1.4091 | 1.4217 | 1.447 | 1.4285 |
| L03 | 757 | 1 | 7.6543 | 1.1341 | 3.4416 | 0.4324 | 12.6624 | Grubbs 5 % limit |   |   | 2.1266 | 2.1266 | 2.1266 | 2.1266 | 2.1266 |
| L03 | 757 | 1 | 7.6173 | 1.1585 | 3.5065 | 0.4324 | 12.7147 | L05 is not used because both its jars (1041, 1187) came from after the hopper stop. L06 is used on jar 109 only (jar 1094 is from after the stop). L07 is not used: its kit measures only part of the G toxins and B2, so it is not measuring the same total. |   |   |   |   |   |   |   |
| L04 | 525 | 1 | 9.4516 | 1.4315 | 4.6926 | 0.5849 | 16.1606 |   |   |   |   |   |   |   |   |
| L04 | 525 | 1 | 9.8402 | 1.4978 | 4.958 | 0.6134 | 16.9095 |   |   |   |   |   |   |   |   |
| L04 | 525 | 1 | 9.2146 | 1.3841 | 4.6736 | 0.583 | 15.8553 | Corvane laboratories against outside laboratories |   |   |   |   |   |   |   |
| L04 | 834 | 1 | 9.4895 | 1.441 | 4.8158 | 0.601 | 16.3473 | Group |   | Labs | B1 |   |   |   | Total |
| L04 | 834 | 1 | 9.3094 | 1.4125 | 4.7779 | 0.5897 | 16.0895 | Corvane |   | 5 | 9.0473 |   |   |   | 15.4909 |
| L04 | 834 | 1 | 9.243 | 1.403 | 4.6831 | 0.5773 | 15.9065 | Outside |   | 3 | 7.9219 |   |   |   | 13.2413 |
| L05 | 1041 | 0 | 9.83 | 1.48 | 4.87 | 0.605 | 16.785 | Corvane higher by |   |   | 0.1421 |   |   |   | 0.1699 |
| L05 | 1041 | 0 | 10.37 | 1.57 | 5.12 | 0.639 | 17.699 | p value (t-test) |   |   | 0.0126 |   |   |   | 0.008 |
| L05 | 1041 | 0 | 9.8 | 1.49 | 4.85 | 0.602 | 16.742 | Nothing in the records explains this gap. The plain mean of all eight is used and the gap is reported to the customer; What-if shows the result if the five Corvane laboratories count as one. |   |   |   |   |   |   |   |
| L05 | 1187 | 0 | 10.02 | 1.51 | 4.9 | 0.612 | 17.042 |   |   |   |   |   |   |   |   |
| L05 | 1187 | 0 | 10.1 | 1.55 | 5.03 | 0.63 | 17.31 | Spread of a single result (used for the pass range) |   |   |   |   |   |   |   |
| L05 | 1187 | 0 | 9.87 | 1.48 | 4.84 | 0.605 | 16.795 | Item |   |   | B1 |   |   |   | Total |
| L06 | 109 | 1 | 7.84 | 1.19 | 3.75 | 0.468 | 13.248 | Scatter inside one lab, % |   |   | 2.177 |   |   |   | 2.2315 |
| L06 | 109 | 1 | 7.71 | 1.17 | 3.71 | 0.461 | 13.051 | Single-result SD between labs, % |   |   | 8.513 |   |   |   | 9.6499 |
| L06 | 109 | 1 | 7.62 | 1.14 | 3.59 | 0.449 | 12.799 |   |   |   |   |   |   |   |   |
| L06 | 1094 | 0 | 8.7 | 1.31 | 4.16 | 0.52 | 14.69 | L07, the test-kit laboratory (for comparison only) |   |   |   |   |   |   |   |
| L06 | 1094 | 0 | 8.69 | 1.32 | 4.15 | 0.526 | 14.686 | Mean kit reading, µg/kg |   |   | 11.2667 |   |   |   |   |
| L06 | 1094 | 0 | 8.74 | 1.33 | 4.17 | 0.521 | 14.761 | Expected from cross-reactivity |   |   | 11.5901 |   |   |   |   |
| L08 | 125 | 1 | 8.78 | 1.35 | 4.47 | 0.561 | 15.161 | Kit reading / assigned total |   |   | 0.7692 |   |   |   |   |
| L08 | 125 | 1 | 8.9 | 1.33 | 4.43 | 0.551 | 15.211 |   |   |   |   |   |   |   |   |
| L08 | 125 | 1 | 9.03 | 1.37 | 4.56 | 0.565 | 15.525 |   |   |   |   |   |   |   |   |
| L08 | 819 | 1 | 8.64 | 1.31 | 4.37 | 0.542 | 14.862 |   |   |   |   |   |   |   |   |
| L08 | 819 | 1 | 8.88 | 1.34 | 4.48 | 0.558 | 15.258 |   |   |   |   |   |   |   |   |
| L08 | 819 | 1 | 8.64 | 1.33 | 4.39 | 0.547 | 14.907 |   |   |   |   |   |   |   |   |
| L09 | 369 | 1 | 9.91 | 1.51 | 5.03 | 0.63 | 17.08 |   |   |   |   |   |   |   |   |
| L09 | 369 | 1 | 9.63 | 1.48 | 4.89 | 0.62 | 16.62 |   |   |   |   |   |   |   |   |
| L09 | 369 | 1 | 9.64 | 1.46 | 4.96 | 0.61 | 16.67 |   |   |   |   |   |   |   |   |
| L09 | 720 | 1 | 9.77 | 1.48 | 4.93 | 0.61 | 16.79 |   |   |   |   |   |   |   |   |
| L09 | 720 | 1 | 9.27 | 1.4 | 4.73 | 0.59 | 15.99 |   |   |   |   |   |   |   |   |
| L09 | 720 | 1 | 9.55 | 1.45 | 4.91 | 0.61 | 16.52 |   |   |   |   |   |   |   |   |
| L10 | 572 | 1 | 8.39 | 1.29 | 3.8 | 0.477 | 13.957 |   |   |   |   |   |   |   |   |
| L10 | 572 | 1 | 8.15 | 1.25 | 3.73 | 0.461 | 13.591 |   |   |   |   |   |   |   |   |
| L10 | 572 | 1 | 8.39 | 1.28 | 3.81 | 0.476 | 13.956 |   |   |   |   |   |   |   |   |
| L10 | 901 | 1 | 8.29 | 1.26 | 3.73 | 0.468 | 13.748 |   |   |   |   |   |   |   |   |
| L10 | 901 | 1 | 7.97 | 1.2 | 3.61 | 0.446 | 13.226 |   |   |   |   |   |   |   |   |
| L10 | 901 | 1 | 8.2 | 1.25 | 3.66 | 0.461 | 13.571 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Uncertainty**

| Uncertainty, and how long the jars stay within ±10 % |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All components in % of the assigned value. They are combined as the square root of the sum of squares, then multiplied by k = 2. |   |   |   |   |   |   |   |   |   |
| On the good-through date | B1 | Total | Comes from |   |   |   |   |   |   |
| Assigned value, µg/kg | 8.6253 | 14.6473 | Lab comparison |   |   |   |   |   |   |
| Last round sent out | 2027-04-01 | 2027-04-01 | First of the good-through month |   |   |   |   |   |   |
| Months in our freezer by then | 24.7064 | 24.7064 | Counted from 10 March 2025 |   |   |   |   |   |   |
| u\_char, lab comparison | 2.9097 | 3.3193 | Lab comparison |   |   |   |   |   |   |
| u\_bb, jar to jar | 1.7872 | 1.7536 | Homogeneity |   |   |   |   |   |   |
| u\_lts, freezer: slope standard error x months | 2.6399 | 3.0032 | Cold storage; the slope itself is not significant |   |   |   |   |   |   |
| u\_fridge, a month at 4 °C (full loss counted) | 0.7932 | 0.9611 | Cold storage |   |   |   |   |   |   |
| u\_ship, 5 days at up to 25 °C | 0.2051 | 0.1788 | Transport |   |   |   |   |   |   |
| Combined u | 4.3933 | 4.9059 |   |   |   |   |   |   |   |
| Expanded uncertainty U (k=2), % | 8.7866 | 9.8117 |   |   |   |   |   |   |   |
| Expanded uncertainty U (k=2), µg/kg | 0.7579 | 1.4371 |   |   |   |   |   |   |   |
| Within the 10 % limit? | yes | yes |   |   |   |   |   |   |   |
| Freezer months when U reaches 10 % | 33.31 | 25.9522 |   |   |   |   |   |   |   |
| Date when U reaches 10 % | 2027-12-18 20:56 | 2027-05-08 22:05 |   |   |   |   |   |   |   |
| Length of the study so far, months | 12.1889 | 12.1889 |   |   |   |   |   |   |   |
| Freezer time / study length | 2.027 | 2.027 | About twice. We do not go further until the 18-month jars are run |   |   |   |   |   |   |
| Why 30 April 2027: total is the tighter of the two. One more round (May 2027) would still scrape under 10 % on paper, but that projects further than twice the time we have tested. 30 April 2027 gives 12 full rounds with a little room. |   |   |   |   |   |   |   |   |   |
| Round by round |   |   |   |   |   |   |   |   |   |
| Round (first of the month) | Round no. | Months in our freezer | U B1, % | U total, % | U B1 if 5 days at 40 °C, % | U total if 5 days at 40 °C, % | U total 10 % or less? | Jars used so far | Inside good-through date? |
| 2026-05-01 | 1 | 13.7002 | 7.6091 | 8.4431 | 7.9009 | 8.9104 | yes | 40 | yes |
| 2026-06-01 | 2 | 14.7187 | 7.6955 | 8.5438 | 7.9841 | 9.0059 | yes | 80 | yes |
| 2026-07-01 | 3 | 15.7043 | 7.784 | 8.6469 | 8.0694 | 9.1038 | yes | 120 | yes |
| 2026-08-01 | 4 | 16.7228 | 7.8803 | 8.7591 | 8.1623 | 9.2103 | yes | 160 | yes |
| 2026-09-01 | 5 | 17.7413 | 7.9813 | 8.8767 | 8.2599 | 9.3223 | yes | 200 | yes |
| 2026-10-01 | 6 | 18.7269 | 8.0835 | 8.9956 | 8.3587 | 9.4355 | yes | 240 | yes |
| 2026-11-01 | 7 | 19.7454 | 8.1935 | 9.1234 | 8.4651 | 9.5575 | yes | 280 | yes |
| 2026-12-01 | 8 | 20.731 | 8.3039 | 9.2517 | 8.572 | 9.68 | yes | 320 | yes |
| 2027-01-01 | 9 | 21.7495 | 8.422 | 9.3889 | 8.6865 | 9.8112 | yes | 360 | yes |
| 2027-02-01 | 10 | 22.768 | 8.5441 | 9.5305 | 8.8049 | 9.9469 | yes | 400 | yes |
| 2027-03-01 | 11 | 23.6879 | 8.6575 | 9.6621 | 8.915 | 10.073 | yes | 440 | yes |
| 2027-04-01 | 12 | 24.7064 | 8.7866 | 9.8117 | 9.0404 | 10.2166 | yes | 480 | yes |
| 2027-05-01 | 13 | 25.692 | 8.9147 | 9.9602 | 9.165 | 10.3593 | yes | 520 | no |
| 2027-06-01 | 14 | 26.7105 | 9.0504 | 10.1173 | 9.297 | 10.5104 | NO | 560 | no |
| 2027-07-01 | 15 | 27.6961 | 9.1847 | 10.2728 | 9.4278 | 10.6601 | NO | 600 | no |
| 2027-08-01 | 16 | 28.7146 | 9.3265 | 10.4367 | 9.566 | 10.8182 | NO | 640 | no |
| 2027-09-01 | 17 | 29.7331 | 9.4711 | 10.6039 | 9.707 | 10.9796 | NO | 680 | no |
| 2027-10-01 | 18 | 30.7187 | 9.6137 | 10.7687 | 9.8462 | 11.1389 | NO | 720 | no |
| 2027-11-01 | 19 | 31.7372 | 9.7636 | 10.9419 | 9.9926 | 11.3064 | NO | 760 | no |
| 2027-12-01 | 20 | 32.7228 | 9.9111 | 11.1121 | 10.1368 | 11.4712 | NO | 800 | no |
| 2028-01-01 | 21 | 33.7413 | 10.0658 | 11.2907 | 10.2881 | 11.6443 | NO | 840 | no |
| 2028-02-01 | 22 | 34.7598 | 10.2229 | 11.4719 | 10.4418 | 11.82 | NO | 880 | no |
| 2028-03-01 | 23 | 35.7125 | 10.3718 | 11.6436 | 10.5876 | 11.9867 | NO | 920 | no |
| 2028-04-01 | 24 | 36.731 | 10.5329 | 11.8293 | 10.7456 | 12.1673 | NO | 960 | no |
| 40 °C columns: the loss from five days at a steady 40 °C is counted in full. It matters most for hot-month shipments. |   |   |   |   |   |   |   |   |   |

**Sheet: Pass range**

| Pass range for a single plant result |   |   |   |   |   |
|---|---|---|---|---|---|
| Range = assigned value ± 2 x square root of (single-result SD between labs² + uncertainty of the assigned value²). |   |   |   |   |   |
| HPLC and LC-MS/MS plants | B1 | Total |   |   |   |
| Assigned value, µg/kg | 8.6253 | 14.6473 |   |   |   |
| Single-result SD between labs, % | 8.513 | 9.6499 |   |   |   |
| Standard uncertainty of the assigned value, % | 4.3933 | 4.9059 |   |   |   |
| Half-width, % | 19.1596 | 21.6507 |   |   |   |
| Low limit, µg/kg | 7 | 11.5 |   |   |   |
| High limit, µg/kg | 10.3 | 17.8 |   |   |   |
| Laboratory means inside the range | 8 | 8 |   |   |   |
| General (Horwitz/Thompson, 22 %) range for comparison: low | 4.7552 | 8.0442 |   |   |   |
| General (Horwitz/Thompson, 22 %) range for comparison: high | 12.4953 | 21.2504 |   |   |   |
| The general range was not chosen: it would pass a plant reading barely half the assigned value. Even a sound plant will fall outside the 2 x range about 1 time in 20, so call a fail only when both jars are out, and look into it when one is. The range is provisional: it is built on eight specialist … |   |   |   |   |   |
| Test-kit plants: why that range cannot be used |   |   |   |   |   |
| Kit reading seen at L07, µg/kg (six results) |   | 11.2667 |   |   |   |
| Kit reading / assigned total |   | 0.7692 |   |   |   |
| Low limit of the HPLC range |   | 11.5 |   |   |   |
| Kit reading when the true total is 20 µg/kg |   | 15.384 |   |   |   |
| "Something is wrong" check, low (kit reading - 30 %) |   | 7.8867 |   |   |   |
| "Something is wrong" check, high (kit reading + 30 %) |   | 14.6467 |   |   |   |
| The ±30 % is our judgment, not a calculation: one kit laboratory is not enough to work out a range. Use it to spot blunders, not to pass or fail. We have no data at all on strip readers. |   |   |   |   |   |
| The 20 plants |   |   |   |   |   |
| Plant | Method | Portion, g | Reports | From 1 May | Portion note |
| Kerman | HPLC | 50 | B1 and total | Score against the pass range | Uses nearly the whole 60 g jar: one run per jar |
| Madera 1 | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Madera 2 | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Chowchilla | Strip reader | 10 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 3.5 % portion scatter |
| Firebaugh | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Mendota | Strip reader | 10 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 3.5 % portion scatter |
| Huron | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Wasco | HPLC | 25 | B1 and total | Score against the pass range | As tested |
| Shafter | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Delano | Strip reader | 10 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 3.5 % portion scatter |
| Tulare | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Selma | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Sanger | Strip reader | 10 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 3.5 % portion scatter |
| Hughson | HPLC | 25 | B1 and total | Score against the pass range | As tested |
| Ballico | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Ripon | LC-MS/MS | 25 | B1 and total | Score against the pass range | As tested |
| Escalon | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Salida | Strip reader | 10 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 3.5 % portion scatter |
| Arbuckle | ELISA kit | 20 | Total only | Collect results, do not score | Below the 25 g we tested: expect up to 2.5 % portion scatter |
| Orland | HPLC | 50 | B1 and total | Score against the pass range | Uses nearly the whole 60 g jar: one run per jar |
| Plants scored / collected | 5 | 15 |   |   |   |

**Sheet: Jars**

| Every jar, 1 to 1200 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Status is worked out from the register and the filling record. |   |   |   |   |   |   |
| Jar no. | In register? | Use | Status | Order of use | Count | Jars |
| 1 | 1 | Discarded | Used or reserved |   | Jars filled | 1200 |
| 2 | 1 | Discarded | Used or reserved |   | Used, discarded, archived or reserved | 118 |
| 3 | 1 | Discarded | Used or reserved |   | Held back: filled after the stop at 984 | 203 |
| 4 | 0 |   | Available | Ship first | Available for the program | 879 |
| 5 | 0 |   | Available | Ship first | of which ship first (up to 950) | 846 |
| 6 | 0 |   | Available | Ship first | of which ship last (951 to 983) | 33 |
| 7 | 0 |   | Available | Ship first | Check: the three groups add up | yes |
| 8 | 0 |   | Available | Ship first | Wanted for 24 rounds | 960 |
| 9 | 0 |   | Available | Ship first | Needed to the good-through date | 480 |
| 10 | 0 |   | Available | Ship first | Left over then | 399 |
| 11 | 0 |   | Available | Ship first | Full rounds possible at 40 jars | 21 |
| 12 | 0 |   | Available | Ship first | Jars per round if kit plants get one jar | 25 |
| 13 | 0 |   | Available | Ship first | Jars for 24 rounds on that basis | 600 |
| 14 | 0 |   | Available | Ship first |   |   |
| 15 | 0 |   | Available | Ship first | Jars 951 to 983 were filled before the stop, but the last jar tested below it is 948. They are not needed in the first year. Test two or three before using them. |   |
| 16 | 1 | Archive | Used or reserved |   |   |   |
| 17 | 1 | Long-term | Used or reserved |   |   |   |
| 18 | 1 | Long-term | Used or reserved |   |   |   |
| 19 | 0 |   | Available | Ship first |   |   |
| 20 | 0 |   | Available | Ship first |   |   |
| 21 | 0 |   | Available | Ship first |   |   |
| 22 | 0 |   | Available | Ship first |   |   |
| 23 | 1 | Characterization | Used or reserved |   |   |   |
| 24 | 0 |   | Available | Ship first |   |   |
| 25 | 0 |   | Available | Ship first |   |   |
| 26 | 0 |   | Available | Ship first |   |   |
| 27 | 0 |   | Available | Ship first |   |   |
| 28 | 0 |   | Available | Ship first |   |   |
| 29 | 0 |   | Available | Ship first |   |   |
| 30 | 0 |   | Available | Ship first |   |   |
| 31 | 1 | Homogeneity | Used or reserved |   |   |   |
| 32 | 0 |   | Available | Ship first |   |   |
| 33 | 0 |   | Available | Ship first |   |   |
| 34 | 1 | Long-term | Used or reserved |   |   |   |
| 35 | 0 |   | Available | Ship first |   |   |
| 36 | 0 |   | Available | Ship first |   |   |
| 37 | 0 |   | Available | Ship first |   |   |
| 38 | 0 |   | Available | Ship first |   |   |
| 39 | 0 |   | Available | Ship first |   |   |
| 40 | 0 |   | Available | Ship first |   |   |
| 41 | 0 |   | Available | Ship first |   |   |
| 42 | 0 |   | Available | Ship first |   |   |
| 43 | 0 |   | Available | Ship first |   |   |
| 44 | 0 |   | Available | Ship first |   |   |
| 45 | 0 |   | Available | Ship first |   |   |
| 46 | 0 |   | Available | Ship first |   |   |
| 47 | 0 |   | Available | Ship first |   |   |
| 48 | 0 |   | Available | Ship first |   |   |
| 49 | 0 |   | Available | Ship first |   |   |
| 50 | 0 |   | Available | Ship first |   |   |
| 51 | 0 |   | Available | Ship first |   |   |
| 52 | 0 |   | Available | Ship first |   |   |
| 53 | 0 |   | Available | Ship first |   |   |
| 54 | 0 |   | Available | Ship first |   |   |
| 55 | 0 |   | Available | Ship first |   |   |
| 56 | 0 |   | Available | Ship first |   |   |
| 57 | 1 | Archive | Used or reserved |   |   |   |

… (1,143 more rows in the original file)

… (8 more sheets in the original file: What-if, RAW injections, RAW weighings, RAW moisture, RAW batch notes, RAW register, RAW lab returns, RAW filling)

## AM-2502\_letter\_to\_Tierra\_Parda.docx

[Open the file](output/AM-2502_letter_to_Tierra_Parda.docx) · Word document, 39 KB

**Corvane Testing & Inspection**, Fresno Laboratory

April 2026 \| Job FR-25-01877

Sergio Goldberg, Food Safety, Tierra Parda Almond Growers, Fresno, CA

**AM-2502 check sample: ready for May 1, good for one year**

Sergio,

You can start on May 1. I can stand behind the jars for 12 monthly rounds, inside your 10 % limit, not the 24 you wanted. The pass range works for your five HPLC and LC-MS/MS plants. It does not work for the 15 plants on test kits and strip readers; what to do with those is below.

[TABLE]

Values are as received, and total is B1+B2+G1+G2. The ± is the expanded uncertainty (k=2) and covers every round through April 2027. All of it was worked out the ISO 33405 way.

##### What had to give

**The date.** The clock started in March 2025, when we measured the jars, so April 2028 would be three years out, and we have 12 months of data. The freezer jars show no real change so far, but the further ahead we look, the less sure we are. For total, the uncertainty would be 11.8 % by April 2028. At April 2027 it is 9.8 %. Even that looks ahead twice as far as we have tested, so it depends on checking the 18-month jars this September. If they have slipped, I will tell you and shorten the date.

**The count.** At jar 984 the hopper ran low, and the fine meal stuck to its walls was scraped down into the jars that followed. Those jars read about 12 % high, so a good plant could look wrong. We are holding back the 203 that are left. We will ship jars 4 to 950 first, because none of jars 951 to 983 were tested.

##### Storing and shipping

Let us keep the stock at -20 °C and send each month’s jars. In a refrigerator, total drops about 1 % a month. That is fine for one month, but not for stocking up: a year would cost about 11 %. Running the jars in the first two weeks is better still.

Four weeks at 25 °C (77 °F) did no harm. Five days at 40 °C (104 °F) would take about 1.4 % off total. That alone would not break your limit this summer, but a parked truck can get hotter than anything we tested, so I would pay for the cold packs.

##### Using the pass range

- **Five plants can be scored from May 1:** Kerman, Wasco, Hughson, Ripon and Orland. Their results must be corrected for recovery and reported as received.

- **Call it a fail only when both jars are out.** A sound plant will miss on a single jar about 1 time in 20. If one jar is out, look into it.

- **Do not score the 15 kit and strip plants yet.** Kits respond only partly to B2, G1 and G2. The one kit lab we used averaged 11.3 on this meal, 77 % of the assigned value and just under the low limit, with nothing wrong. Collect their numbers for three rounds and we will set a range for each kit. Until then, query any ELISA result outside roughly 8 to 15; that is my judgment, not a calculated range. We have no strip-reader data.

- **Portion size is a small matter.** Weighing 10 or 20 g instead of our 25 g adds only a few percent of scatter. Kerman and Orland weigh 50 g, so they get one run per jar.

- **Check this on real lots too.** On a similar toxin mix, a kit like that would show about 15 when the true total is 20.

The range comes from how well eight specialist labs agreed, not from your plants, so plan to reset it after three rounds.

##### One thing your auditor may ask

Five of the eight labs behind the assigned values are Corvane labs. They read 17 % higher on total than the three outside labs. I found no error that explains it, so I counted all eight equally. If your auditor insists that our labs count as one, total becomes about 13.8 and B1 about 8.2, and the 10 % limit for total holds only for the May round. Please raise this before May 1.

##### What I need from you

1.  A yes to running the 18-month jars (September 2026) and the 24-month jars (March 2027).

2.  Your auditor’s view on the Corvane labs.

3.  The kit or strip name and the package insert from each of the 15 plants.

##### Getting closer to what you asked for

- **April 2028:** if the 18-month jars look like the first year, total comes to about 9.7 % at April 30, 2028, and I could extend the date. The 24-month jars would firm that up.

- **24 rounds:** send the kit and strip plants one jar instead of two. That takes 600 jars, and we have 879. At two jars each, they run out after 21 rounds.

- **A firmer assigned value:** add four or five outside labs. That would help answer the auditor question too.

##### For the label

“AM-2502 almond meal check sample. Contains aflatoxin, not for food or feed. Refrigerate at 2 to 6 °C. Use within the month received. Good through April 30, 2027.”

Keep the assigned values and pass range off the label, so the plants test without knowing the answer.

The workbook has every step behind these numbers.

Emma Perkins

Quality Control, Corvane Testing & Inspection, Fresno

cc: Hiroshi Sorensen
