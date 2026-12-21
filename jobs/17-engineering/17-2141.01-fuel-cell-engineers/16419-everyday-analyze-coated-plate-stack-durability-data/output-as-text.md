# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TP-0187\_difference\_vs\_limit.png

[Open the file](output/TP-0187_difference_vs_limit.png) · picture, 136 KB

Picture, 1920 x 960 pixels (136 KB).

## TP-0187\_reference\_voltage.png

[Open the file](output/TP-0187_reference_voltage.png) · picture, 354 KB

Picture, 1920 x 1080 pixels (354 KB).

## TP-0187\_results.xlsx

[Open the file](output/TP-0187_results.xlsx) · Excel workbook, 33 KB

**Sheet: Summary**

| TP-0187 Rev B: can GS-220 or GS-225 replace GS-110? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Stacks SS-41, SS-42, SS-43. 36 test cells, 12 per coating. |   |   |   |   |   |   |   |   |   |
| Candidate | Verdict | Why |   |   |   |   |   |   |   |
| GS-220 | PASS | Meets both limits. |   |   |   |   |   |   |   |
| GS-225 | FAIL | Irreversible decay rate: upper bound 5.86 against a limit of 5.0 µV/h. |   |   |   |   |   |   |   |
| Acceptance test (section 7) |   |   |   |   |   |   |   |   |   |
| Candidate | Response | Units | Candidate mean | GS-110 mean | Difference | Upper 95% bound (one-sided) | Limit | Margin | Result |
| GS-220 | Irreversible decay rate | µV/h | 14.3736 | 13.4884 | 0.8853 | 2.0771 | 5 | 2.9229 | PASS |
| GS-220 | HFR growth rate | mΩ·cm² per 1,000 h | 4.6625 | 4.0538 | 0.6087 | 1.1472 | 4 | 2.8528 | PASS |
| GS-225 | Irreversible decay rate | µV/h | 18.1573 | 13.4884 | 4.6689 | 5.8607 | 5 | -0.8607 | FAIL |
| GS-225 | HFR growth rate | mΩ·cm² per 1,000 h | 7.0702 | 4.0538 | 3.0164 | 3.5549 | 4 | 0.4451 | PASS |
| Pass means the one-sided upper 95% confidence bound on candidate minus GS-110 does not exceed the limit. Positive margin is room left under the limit. |   |   |   |   |   |   |   |   |   |
| What the verdicts rest on |   |   |   |   |   |   |   |   |   |
| • GS-220: the pass depends on the section 5 membrane rule for SS-42 cell 9. With that cell's data kept to the end, GS-220 would fail (Checks sheet). |   |   |   |   |   |   |   |   |   |
| • GS-225: the measured difference in irreversible decay (4.67 µV/h) is under the limit, but the bound (5.86) is not, and section 7 judges the bound. GS-225 does decay faster than GS-110: the two-sided interval is 3.24 to 6.10, all above zero. |   |   |   |   |   |   |   |   |   |
| • Leaving out any one test cell gives the same verdicts. |   |   |   |   |   |   |   |   |   |
| • Each coating is represented by one coating lot, so the intervals cover cell and stack variation but not lot-to-lot variation. |   |   |   |   |   |   |   |   |   |
| Sheets: Coating comparison, Hours and loss split, Cell rates, Exclusions, Exclusion detail, Checks. |   |   |   |   |   |   |   |   |   |

**Sheet: Coating comparison**

| Coating comparison, all three responses |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cell rates, linear model with coating and stack as fixed effects. Cell is the unit. 31 residual degrees of freedom. Positive decay means voltage falling. |   |   |   |   |   |   |   |   |
| Mean rate by coating |   |   |   |   |   |   |   |   |
| Response | Units | Coating | Test cells | Mean | 95% CI low | 95% CI high | Standard error |   |
| Irreversible decay rate | µV/h | GS-110 | 12 | 13.4884 | 12.4747 | 14.5021 | 0.497 |   |
| Irreversible decay rate | µV/h | GS-220 | 12 | 14.3736 | 13.3599 | 15.3873 | 0.497 |   |
| Irreversible decay rate | µV/h | GS-225 | 12 | 18.1573 | 17.1436 | 19.171 | 0.497 |   |
| In-run decay rate | µV/h | GS-110 | 12 | 66.8009 | 65.1482 | 68.4536 | 0.8103 |   |
| In-run decay rate | µV/h | GS-220 | 12 | 70.4222 | 68.7695 | 72.0749 | 0.8103 |   |
| In-run decay rate | µV/h | GS-225 | 12 | 73.4325 | 71.7798 | 75.0852 | 0.8103 |   |
| HFR growth rate | mΩ·cm² per 1,000 h | GS-110 | 12 | 4.0538 | 3.5958 | 4.5119 | 0.2246 |   |
| HFR growth rate | mΩ·cm² per 1,000 h | GS-220 | 12 | 4.6625 | 4.2045 | 5.1206 | 0.2246 |   |
| HFR growth rate | mΩ·cm² per 1,000 h | GS-225 | 12 | 7.0702 | 6.6122 | 7.5283 | 0.2246 |   |
| Candidate minus GS-110 |   |   |   |   |   |   |   |   |
| Response | Units | Candidate | Test cells | Difference | 95% CI low | 95% CI high | Upper 95% bound (one-sided) | Limit |
| Irreversible decay rate | µV/h | GS-220 | 12 | 0.8853 | -0.5483 | 2.3189 | 2.0771 | 5 |
| Irreversible decay rate | µV/h | GS-225 | 12 | 4.6689 | 3.2353 | 6.1025 | 5.8607 | 5 |
| In-run decay rate | µV/h | GS-220 | 12 | 3.6212 | 1.2839 | 5.9585 | 5.5643 | none |
| In-run decay rate | µV/h | GS-225 | 12 | 6.6316 | 4.2943 | 8.9689 | 8.5747 | none |
| HFR growth rate | mΩ·cm² per 1,000 h | GS-220 | 12 | 0.6087 | -0.0391 | 1.2565 | 1.1472 | 4 |
| HFR growth rate | mΩ·cm² per 1,000 h | GS-225 | 12 | 3.0164 | 2.3686 | 3.6642 | 3.5549 | 4 |
| CI columns are two-sided 95%. The acceptance test uses the one-sided bound. In-run decay has no limit and is mostly recovered by the voltage recovery procedure. |   |   |   |   |   |   |   |   |
| Cell-to-cell scatter after coating and stack |   |   |   |   |   |   |   |   |
| Response | Units | Residual SD |   |   |   |   |   |   |
| Irreversible decay rate | µV/h | 1.7218 |   |   |   |   |   |   |
| In-run decay rate | µV/h | 2.8071 |   |   |   |   |   |   |
| HFR growth rate | mΩ·cm² per 1,000 h | 0.778 |   |   |   |   |   |   |

**Sheet: Hours and loss split**

| Hours to 10% voltage loss, and where the loss comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hours to 10% voltage loss |   |   |   |   |   |   |   |
| Coating | Mean BOT voltage (mV) | 10% of BOT (mV) | Irreversible decay (µV/h) | Load hours to 10% loss | 95% low | 95% high | Loss by end of test (% of BOT) |
| GS-110 | 661.658 | 66.1658 | 13.4884 | 4905.4 | 4562.51 | 5304.02 | 0.0204 |
| GS-220 | 663.092 | 66.3092 | 14.3736 | 4613.25 | 4309.34 | 4963.29 | 0.0217 |
| GS-225 | 662.858 | 66.2858 | 18.1573 | 3650.65 | 3457.61 | 3866.51 | 0.0274 |
| • Straight-line extrapolation in load hours on this cycle (section 6), to 3.7 to 4.9 times the 1,000 h tested. The 95% range covers uncertainty in the decay rate only, not whether the line stays straight. |   |   |   |   |   |   |   |
| • These use voltage after recovery, with the recovery procedure run about every 100 h. Just before a recovery the cells read 5.1 to 5.2 mV lower, which brings the 10% point forward by about 290 to 380 h. Without recoveries it would come much sooner: in-run decay is 4 to 5 times the irreversible … |   |   |   |   |   |   |   |
| Is the line straight? |   |   |   |   |   |   |   |
| Coating | Decay, first half (µV/h) | Decay, second half (µV/h) | Load hours to 10% if the curve continues |   |   |   |   |
| GS-110 | 11.9427 | 14.9524 | 3296.1 |   |   |   |   |
| GS-220 | 12.8969 | 15.8012 | 3306.8 |   |   |   |   |
| GS-225 | 17.0166 | 19.6643 | 2915.83 |   |   |   |   |
| • Decay was faster in the second half in every stack, by about the same amount for each coating. That does not affect the comparison, but the straight-line hours are more likely too long than too short. The last column extends a quadratic fit and is a rough sensitivity, not the protocol figure … |   |   |   |   |   |   |   |
| Split of the irreversible decay |   |   |   |   |   |   |   |
| Coating | Total (µV/h) | Ohmic: from HFR growth (µV/h) | 95% CI | Everything else (µV/h) | 95% CI | Ohmic share | 95% CI on share |
| GS-110 | 13.4884 | 4.0538 | 3.60 to 4.51 | 9.4345 | 8.38 to 10.49 | 0.3005 | 26% to 34% |
| GS-220 | 14.3736 | 4.6625 | 4.20 to 5.12 | 9.7111 | 8.66 to 10.77 | 0.3244 | 29% to 36% |
| GS-225 | 18.1573 | 7.0702 | 6.61 to 7.53 | 11.087 | 10.03 to 12.14 | 0.3894 | 36% to 42% |
| Split of the extra decay against GS-110 |   |   |   |   |   |   |   |
| Candidate | Total (µV/h) | Ohmic (µV/h) | 95% CI | Everything else (µV/h) | 95% CI |   |   |
| GS-220 | 0.8853 | 0.6087 | -0.04 to 1.26 | 0.2766 | -1.21 to 1.77 |   |   |
| GS-225 | 4.6689 | 3.0164 | 2.37 to 3.66 | 1.6525 | 0.16 to 3.14 |   |   |
| • Ohmic part = HFR growth rate x 1.0 A/cm² (section 6). 1 mΩ·cm² per 1,000 h at 1.0 A/cm² is 1 µV/h. |   |   |   |   |   |   |   |
| • HFR is the whole cell: membrane, gas diffusion layers, plates and contacts. The ohmic part is not all coating. "Everything else" is the remainder, mostly catalyst and transport losses, and was not measured separately. |   |   |   |   |   |   |   |

**Sheet: Cell rates**

| Rates for every cell |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SE is the standard error of that cell's own line fit. Non-ohmic = irreversible decay minus HFR growth x 1.0 A/cm². Positive decay means voltage falling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test cells (used in the comparison) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack | Cell | Coating | BOT voltage (mV) | Irreversible decay (µV/h) | SE | REF\_POST readings used | In-run decay (µV/h) | SE | REF readings used | HFR growth (mΩ·cm² per 1,000 h) | SE | HFR readings used | Non-ohmic decay (µV/h) | Note |
| SS-41 | 2 | GS-110 | 666.6 | 12.7909 | 0.7705 | 11 | 74.5431 | 1.4202 | 469 | 4.6909 | 0.3612 | 11 | 8.1 |   |
| SS-41 | 3 | GS-220 | 658.8 | 11.7182 | 0.7548 | 11 | 69.506 | 1.4767 | 469 | 4.2727 | 0.2673 | 11 | 7.4455 |   |
| SS-41 | 4 | GS-225 | 664.7 | 19.3909 | 0.7755 | 11 | 76.4326 | 1.3985 | 469 | 7.2273 | 0.4148 | 11 | 12.1636 |   |
| SS-41 | 5 | GS-220 | 660.5 | 15.3182 | 0.5976 | 11 | 68.3863 | 1.3869 | 469 | 4.8545 | 0.5565 | 11 | 10.4636 |   |
| SS-41 | 6 | GS-225 | 664.5 | 14.8182 | 0.6999 | 11 | 75.5994 | 1.5216 | 451 | 7.3091 | 0.4234 | 11 | 7.5091 | Instrument fault: 208 to 242 h excluded |
| SS-41 | 7 | GS-110 | 661.9 | 14.7273 | 0.7403 | 11 | 68.5464 | 1.5394 | 469 | 4.5091 | 0.3511 | 11 | 10.2182 |   |
| SS-41 | 8 | GS-225 | 660.4 | 12.6818 | 0.4101 | 11 | 72.5452 | 1.4451 | 469 | 7.0636 | 0.5615 | 11 | 5.6182 |   |
| SS-41 | 9 | GS-110 | 662.3 | 10.3909 | 0.5823 | 11 | 62.3612 | 1.4603 | 469 | 3.6545 | 0.4698 | 11 | 6.7364 |   |
| SS-41 | 10 | GS-220 | 663.2 | 11.8818 | 0.8472 | 11 | 70.6843 | 1.4232 | 469 | 2.5 | 0.396 | 11 | 9.3818 |   |
| SS-41 | 11 | GS-220 | 669 | 12.6 | 0.6973 | 11 | 67.3489 | 1.4154 | 469 | 4.5091 | 0.4628 | 11 | 8.0909 |   |
| SS-41 | 12 | GS-225 | 663.3 | 16.1818 | 0.6231 | 11 | 71.8547 | 1.4597 | 469 | 6.5091 | 0.4169 | 11 | 9.6727 |   |
| SS-41 | 13 | GS-110 | 663.5 | 11.1364 | 1.1194 | 11 | 64.3141 | 1.495 | 469 | 5.0182 | 0.4437 | 11 | 6.1182 |   |
| SS-42 | 2 | GS-220 | 659.3 | 13.7818 | 0.8642 | 11 | 66.9923 | 1.356 | 466 | 5.7545 | 0.36 | 11 | 8.0273 |   |
| SS-42 | 3 | GS-225 | 658.4 | 20.6273 | 0.8285 | 11 | 73.3889 | 1.3848 | 466 | 7.7818 | 0.6171 | 11 | 12.8455 |   |
| SS-42 | 4 | GS-110 | 659.5 | 15.6273 | 0.7056 | 11 | 67.5899 | 1.3536 | 466 | 5.0727 | 0.3336 | 11 | 10.5545 |   |
| SS-42 | 5 | GS-225 | 657.8 | 18.1455 | 0.823 | 11 | 69.044 | 1.3198 | 466 | 7.5545 | 0.5789 | 11 | 10.5909 |   |
| SS-42 | 6 | GS-110 | 656.2 | 14.4182 | 0.7597 | 11 | 66.6215 | 1.4285 | 466 | 3.9364 | 0.4498 | 11 | 10.4818 |   |
| SS-42 | 7 | GS-220 | 662.4 | 18.0455 | 0.7775 | 11 | 73.2137 | 1.4162 | 466 | 3.7091 | 0.3887 | 11 | 14.3364 |   |
| SS-42 | 8 | GS-110 | 659.2 | 13.2273 | 0.8613 | 11 | 64.5941 | 1.3792 | 466 | 4.1091 | 0.3255 | 11 | 9.1182 |   |
| SS-42 | 9 | GS-220 | 665.3 | 19.0238 | 1.3908 | 8 | 75.7073 | 1.7323 | 322 | 6.631 | 0.5351 | 8 | 12.3929 | Membrane failure: 702 to 1000 h excluded |
| SS-42 | 10 | GS-225 | 662.2 | 20.5727 | 0.5556 | 11 | 73.4177 | 1.4076 | 466 | 7.1364 | 0.3688 | 11 | 13.4364 |   |
| SS-42 | 11 | GS-225 | 663.3 | 22.1273 | 1.1918 | 11 | 72.014 | 1.4213 | 466 | 7.2091 | 0.5447 | 11 | 14.9182 |   |
| SS-42 | 12 | GS-110 | 662.6 | 14.1727 | 0.485 | 11 | 68.7866 | 1.46 | 466 | 4.5455 | 0.2894 | 11 | 9.6273 |   |
| SS-42 | 13 | GS-220 | 661 | 16.4545 | 0.9969 | 11 | 71.6997 | 1.4109 | 466 | 5.2273 | 0.4882 | 11 | 11.2273 |   |
| SS-43 | 2 | GS-225 | 663.5 | 18.2377 | 1.0186 | 11 | 73.1634 | 1.4855 | 474 | 7.9015 | 0.3705 | 10 | 10.3362 |   |
| SS-43 | 3 | GS-110 | 662.5 | 13.7435 | 1.0388 | 11 | 70.1464 | 1.5318 | 474 | 3.2917 | 0.339 | 10 | 10.4518 |   |
| SS-43 | 4 | GS-220 | 663 | 12.4388 | 0.6537 | 11 | 69.1707 | 1.3323 | 474 | 4.5703 | 0.3697 | 10 | 7.8686 |   |
| SS-43 | 5 | GS-110 | 662.4 | 14.3432 | 0.658 | 11 | 66.6609 | 1.4869 | 474 | 3.0181 | 0.3775 | 10 | 11.3251 |   |
| SS-43 | 6 | GS-220 | 663.9 | 14.9415 | 0.5551 | 11 | 72.5164 | 1.4867 | 474 | 5.5516 | 0.6567 | 10 | 9.3898 |   |
| SS-43 | 7 | GS-225 | 666.6 | 17.9783 | 0.5217 | 11 | 73.2883 | 1.4381 | 474 | 6.0176 | 0.2951 | 10 | 11.9608 |   |
| SS-43 | 8 | GS-220 | 662.4 | 13.4736 | 0.5822 | 11 | 70.0131 | 1.4073 | 474 | 5.0635 | 0.5096 | 10 | 8.41 |   |
| SS-43 | 9 | GS-225 | 666 | 19.7738 | 0.6514 | 11 | 74.7391 | 1.3981 | 474 | 6.6122 | 0.3357 | 10 | 13.1616 |   |
| SS-43 | 10 | GS-110 | 667.7 | 12.6673 | 0.67 | 11 | 63.2148 | 1.4132 | 474 | 3.636 | 0.4978 | 10 | 9.0313 |   |
| SS-43 | 11 | GS-110 | 655.5 | 14.6155 | 0.8209 | 11 | 64.2321 | 1.4335 | 474 | 3.1639 | 0.4406 | 10 | 11.4516 |   |
| SS-43 | 12 | GS-220 | 668.3 | 12.8057 | 0.633 | 11 | 69.8273 | 1.4252 | 474 | 3.3067 | 0.3463 | 10 | 9.499 |   |
| SS-43 | 13 | GS-225 | 663.6 | 17.3521 | 0.7394 | 11 | 75.703 | 1.4535 | 474 | 6.5209 | 0.3917 | 10 | 10.8312 |   |
| End cells (for information, not in the comparison) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stack | Cell | Coating | BOT voltage (mV) | Irreversible decay (µV/h) | SE | REF\_POST readings used | In-run decay (µV/h) | SE | REF readings used | HFR growth (mΩ·cm² per 1,000 h) | SE | HFR readings used | Non-ohmic decay (µV/h) | Note |
| SS-41 | 1 | GS-110 | 651.6 | 16.8 | 0.7851 | 11 | 74.0517 | 1.5448 | 469 | 3.8909 | 0.5028 | 11 | 12.9091 |   |
| SS-41 | 14 | GS-110 | 660.1 | 18.1636 | 0.7822 | 11 | 72.2602 | 1.5113 | 469 | 3.7182 | 0.3444 | 11 | 14.4455 |   |
| SS-42 | 1 | GS-110 | 655.8 | 17.7727 | 0.9925 | 11 | 71.4449 | 1.3933 | 466 | 3.7818 | 0.5508 | 11 | 13.9909 |   |
| SS-42 | 14 | GS-110 | 663.2 | 21.2364 | 0.3589 | 11 | 71.0754 | 1.3433 | 466 | 3.8364 | 0.4008 | 11 | 17.4 |   |
| SS-43 | 1 | GS-110 | 654.1 | 19.5918 | 0.8617 | 11 | 72.2212 | 1.4916 | 474 | 3.8002 | 0.3652 | 10 | 15.7916 |   |
| SS-43 | 14 | GS-110 | 658.2 | 14.6146 | 0.8809 | 11 | 73.0012 | 1.4415 | 474 | 3.4344 | 0.3587 | 10 | 11.1801 |   |

**Sheet: Exclusions**

| What was excluded and why |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Readings are stand readings (one time stamp each). The Exclusion detail sheet lists them one by one. |   |   |   |   |   |   |   |
| Stack | Cells | Data | Load hours | Readings | Left out of | Rule | Reason |
| SS-41 | All | Voltage | 494 to 498 | 3 | Irreversible and in-run | Out of tolerance (sections 3 and 5) | Coolant inlet 77.3 to 78.6 °C (limits 79 to 81). |
| SS-42 | All | Voltage | 432 to 446 | 8 | Irreversible and in-run | Out of tolerance (sections 3 and 5) | Cathode dewpoint 51.6 to 56.8 °C (limits 62 to 66). |
| SS-41 | 6 | Voltage | 208 to 242 | 18 | Irreversible and in-run | Instrument fault, this channel only (section 5) | Run log 11/16/2025: cell 6 sense lead loose at the CVM connector, first bad reading 208 h, last 242 h. Recorded 119 to 551 mV. |
| SS-42 | 9 | Voltage | 702 to 1000 | 153 | Irreversible and in-run | Membrane failure (section 5) | Crossover 3.7 mA/cm² at 700 h, then 12.1, 14.8, 17.7 from 800 h (limit 10). Data used up to and including the 700 h diagnostic. |
| SS-42 | 9 | HFR | 800, 900, 1000 | 3 | HFR growth | Membrane failure (section 5) | Same cell and same cut-off. |
| SS-41 | All | Voltage | 448 to 452 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 447.9 h, 115 h off. Run log: "Planned stop for Thanksgiving. Purged and capped." |
| SS-41 | All | Voltage | 604 to 608 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 603.5 h, 5 h off. Run log: "Building power dropped. Stand tripped, N2 purge OK." |
| SS-41 | All | Voltage | 876 to 880 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 874.1 h, 309 h off. Run log: "Planned stop for holiday shutdown. Purged and capped." |
| SS-42 | All | Voltage | 396 to 400 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 394.6 h, 114 h off. Run log: "Planned stop for Thanksgiving. Purged and capped." |
| SS-42 | All | Voltage | 550 to 554 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 548.9 h, 5 h off. Run log: "Building power dropped. Stand tripped, N2 purge OK." |
| SS-43 | All | Voltage | 292 to 296 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 291 h, 114 h off. Run log: "Planned stop for Thanksgiving. Purged and capped." |
| SS-43 | All | Voltage | 430 to 434 | 3 | In-run only | Less than 6 load hours after a restart (section 6) | Stop at 428.9 h, 5 h off. Run log: "Building power dropped. Stand tripped, N2 purge OK." |
| SS-41 | All | Voltage | 2 and 4 h after each return | 19 | In-run only | Less than 6 load hours after a restart (section 6) | Return to load cycling after the diagnostics at 0, 100, 200, 300, 400, 500, 600, 700, 800, 900 h. See Checks for the result without this. |
| SS-42 | All | Voltage | 2 and 4 h after each return | 20 | In-run only | Less than 6 load hours after a restart (section 6) | Return to load cycling after the diagnostics at 0, 100, 200, 300, 400, 500, 600, 700, 800, 900 h. See Checks for the result without this. |
| SS-43 | All | Voltage | 2 and 4 h after each return | 20 | In-run only | Less than 6 load hours after a restart (section 6) | Return to load cycling after the diagnostics at 0, 100, 200, 312, 400, 500, 600, 700, 800, 900 h. See Checks for the result without this. |
| Not used for other reasons |   |   |   |   |   |   |   |
| Stack | Cells | Data | Load hours | Reason |   |   |   |
| SS-43 | All | HFR | 600 | Not taken. Left missing (section 5). See the run log. |   |   |   |
| All | 1 and 14 | All | All | End cells, not part of the comparison (section 2). Rates are on the Cell rates sheet for information. |   |   |   |

**Sheet: Exclusion detail**

| Every excluded reading |   |   |   |   |   |
|---|---|---|---|---|---|
| Stack | Cells | Time | Load h | Step | Rule |
| SS-41 | All | 2025-11-04 12:15 | 2 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-04 14:20 | 4 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-09 12:23 | 102 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-09 14:28 | 104 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-14 13:49 | 202 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-14 15:54 | 204 | REF | Less than 6 h after return to cycle |
| SS-41 | 6 | 2025-11-14 20:04 | 208 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-14 22:09 | 210 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 00:14 | 212 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 02:19 | 214 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 04:24 | 216 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 06:29 | 218 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 08:34 | 220 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 10:39 | 222 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 12:44 | 224 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 14:49 | 226 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 16:54 | 228 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 18:59 | 230 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 21:04 | 232 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-15 23:09 | 234 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-16 01:14 | 236 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-16 03:19 | 238 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-16 05:24 | 240 | REF | Instrument fault |
| SS-41 | 6 | 2025-11-16 07:29 | 242 | REF | Instrument fault |
| SS-41 | All | 2025-11-19 15:08 | 302 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-19 17:13 | 304 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-24 14:42 | 402 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-11-24 16:47 | 404 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-01 09:17 | 448 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-01 11:22 | 450 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-01 13:27 | 452 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-03 09:12 | 494 | REF | Out of tolerance |
| SS-41 | All | 2025-12-03 11:17 | 496 | REF | Out of tolerance |
| SS-41 | All | 2025-12-03 13:22 | 498 | REF | Out of tolerance |
| SS-41 | All | 2025-12-04 10:25 | 502 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-04 12:30 | 504 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-09 12:35 | 602 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-09 19:48 | 604 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-09 21:53 | 606 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-09 23:58 | 608 | REF | Less than 6 h after a restart |
| SS-41 | All | 2025-12-14 20:22 | 702 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-14 22:27 | 704 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-20 09:51 | 802 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2025-12-20 11:56 | 804 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2026-01-05 11:37 | 876 | REF | Less than 6 h after a restart |
| SS-41 | All | 2026-01-05 13:42 | 878 | REF | Less than 6 h after a restart |
| SS-41 | All | 2026-01-05 15:47 | 880 | REF | Less than 6 h after a restart |
| SS-41 | All | 2026-01-07 11:36 | 902 | REF | Less than 6 h after return to cycle |
| SS-41 | All | 2026-01-07 13:41 | 904 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-06 15:50 | 2 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-06 17:55 | 4 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-12 09:55 | 102 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-12 12:00 | 104 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-17 13:31 | 202 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-17 15:36 | 204 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-22 13:57 | 302 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-11-22 16:02 | 304 | REF | Less than 6 h after return to cycle |
| SS-42 | All | 2025-12-01 10:19 | 396 | REF | Less than 6 h after a restart |

… (207 more rows in the original file)

**Sheet: Checks**

| Does the answer hold up? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Upper bounds against limits of 5.0 µV/h (irreversible) and 4.0 mΩ·cm² per 1,000 h (HFR). Only the first row is the protocol result. |   |   |   |   |   |   |
| Analysis | GS-220 irreversible bound | GS-220 HFR bound | GS-220 verdict | GS-225 irreversible bound | GS-225 HFR bound | GS-225 verdict |
| As reported (protocol rules) | 2.0771 | 1.1472 | PASS | 5.8607 | 3.5549 | FAIL |
| Failed-membrane cell left out completely (SS-42 cell 9) | 1.7923 | 0.9828 | PASS | 5.8198 | 3.5243 | FAIL |
| Failed-membrane cell kept for all hours (SS-42 cell 9), against section 5 | 5.8639 | 1.0606 | FAIL | 7.8056 | 3.5293 | FAIL |
| SS-41 left out | 2.3013 | 1.7629 | PASS | 6.5325 | 3.8779 | FAIL |
| SS-42 left out | 1.5437 | 1.1461 | PASS | 5.4483 | 3.7127 | FAIL |
| SS-43 left out | 3.2308 | 0.9126 | PASS | 6.446 | 3.4542 | FAIL |
| Coating x stack interaction added to the model | 2.0753 | 1.1305 | PASS | 5.859 | 3.5382 | FAIL |
| In-run decay: where the 6-hour rule applies |   |   |   |   |   |   |
| Section 6 drops readings less than 6 load hours after "a restart" and does not say if a return to cycle after a recovery counts. Reported: every return to load cycling. In-run decay is for information, so this does not touch pass or fail. |   |   |   |   |   |   |
| Rule applied (µV/h) | GS-110 mean | GS-220 mean | GS-225 mean | GS-220 minus GS-110 | GS-225 minus GS-110 |   |
| After every return to load cycling, recoveries included | 66.8009 | 70.4222 | 73.4325 | 3.6212 | 6.6316 |   |
| Only after stops the log calls a restart | 68.25 | 71.3865 | 74.9573 | 3.1365 | 6.7073 |   |
| Reason: readings run high for the first few hours after both kinds of return. Mean departure from the fitted line: |   |   |   |   |   |   |
| Returned to cycle after (mV) | 0 to 2 h | 2 to 4 h | 4 to 6 h | 6 to 8 h |   |   |
| A recovery | 0.9013 | 0.2465 |   | 0 |   |   |
| A logged stop | 1.6224 | 0.7851 | 0.3699 | 0.1228 |   |   |
| Other checks |   |   |   |   |   |   |
| • Straight line for irreversible decay: see "Is the line straight?" on the Hours and loss split sheet. |   |   |   |   |   |   |
| • Unlogged oddball readings: 0 of the readings used sit more than 6 SD (SD 0.80 mV) from their fitted line. |   |   |   |   |   |   |
| • Every gap over 1 h in the exports outside the recoveries matches a restart in the run log. |   |   |   |   |   |   |

## tp0187\_analysis.py

[Open the file](output/tp0187_analysis.py) · Python code, 47 KB

```
#!/usr/bin/env python3
"""
TP-0187 Rev B, sections 5 to 7: coated bipolar plate durability in rainbow short stacks.

Run:   python tp0187_analysis.py --inputs inputs --output output
Needs: Python 3.9+, numpy, pandas, scipy, openpyxl, matplotlib

Reads every file in --inputs that matches:
    *_ref_export.csv        stand exports (V or mV, read from the column suffix)
    *build_record*.xlsx     cell assignments (sheet "Build")
    *diagnostics*.xlsx      sheets "HFR" and "H2 crossover"
    *run_log*.xlsx          sheet "Log"

Writes: TP-0187_results.xlsx
        TP-0187_reference_voltage.png
        TP-0187_difference_vs_limit.png

To add stacks: drop their files in the input folder, and add any instrument fault the run log
names to CHANNEL_FAULTS below. Everything else is found from the files:
  - readings out of tolerance: from the recorded conditions
  - stops: from run log entries containing "restarted", checked against the export timestamps
  - membrane failures: from the crossover table
The script stops with a message if a gap in the export has no restart in the log.
"""
import argparse
import re
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, PatternFill, Side
from openpyxl.styles import Font as _Font
from openpyxl.utils import get_column_letter
from scipy import stats

# ------------------------------------------------------------------ settings
# Instrument faults named in the run log. Load hours are first and last bad reading, inclusive.
CHANNEL_FAULTS = [
    dict(stack="SS-41", cell=6, first_h=208, last_h=242,
         why="Run log 11/16/2025: cell 6 sense lead loose at the CVM connector, first bad reading 208 h, last 242 h."),
]

BASELINE = "GS-110"
CANDIDATES = ["GS-220", "GS-225"]

TOLERANCE = {  # section 3: column, set point, tolerance, name, unit
    "I_A": (100.0, 0.5, "stack current", "A"),
    "T_COOL_IN_C": (80.0, 1.0, "coolant inlet", "°C"),
    "DP_AN_C": (64.0, 2.0, "anode dewpoint", "°C"),
    "DP_CA_C": (64.0, 2.0, "cathode dewpoint", "°C"),
    "P_CA_KPAA": (150.0, 5.0, "cathode inlet pressure", "kPa"),
}
XOVER_LIMIT = 10.0        # mA/cm2, section 5
STOP_MIN_H = 1.0          # a stop longer than this starts a new interval, section 6
SETTLE_H = 6.0            # load hours after a restart that are not used, section 6
# Section 6 says "after a restart". True applies the 6 h rule after every return to load cycling
# (recoveries included, the stand is off cycle 15 h or more for each). False applies it only after
# stops the log calls a restart. The Checks sheet reports both. In-run decay only, no effect on pass or fail.
SETTLE_AFTER_RECOVERY = True
J_REF = 1.0               # A/cm2
LOSS_FRACTION = 0.10

RESP = {  # key: name, unit, acceptance limit on the one-sided upper 95% bound
    "irr": ("Irreversible decay rate", "µV/h", 5.0),
    "inrun": ("In-run decay rate", "µV/h", None),
    "hfr": ("HFR growth rate", "mΩ·cm² per 1,000 h", 4.0),
}
COLOR = {"GS-110": "#4D4D4D", "GS-220": "#0072B2", "GS-225": "#D55E00"}


# ------------------------------------------------------------------ read
def files(folder, pattern):
    f = sorted(p for p in folder.glob(pattern) if not p.name.startswith("~$"))
    if not f:
        raise SystemExit(f"No file matching {pattern} in {folder}")
    return f


def read_table(path, sheet, first_col):
    """Read a sheet whose header row starts with first_col."""
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    top = raw.index[raw[0].astype(str).str.strip() == first_col][0]
    t = raw.iloc[top + 1:].copy()
    t.columns = [str(c).strip() for c in raw.iloc[top]]
    return t[t[first_col].notna()]


def read_exports(folder):
    """Long table: one row per stack, reading and cell, voltage in mV."""
    out = []
    for p in files(folder, "*_ref_export.csv"):
        head = "".join(l for l in p.read_text(encoding="utf-8-sig").splitlines(True) if l.startswith("#"))
        stk = re.search(r"Stack:\s*(\S+)", head).group(1)
        d = pd.read_csv(p, comment="#", encoding="utf-8-sig")
        d["time"] = pd.to_datetime(d["TIMESTAMP"])
        d = d.sort_values("time", kind="stable").reset_index(drop=True)
        d["seq"] = d.index
        vcols = [c for c in d if re.fullmatch(r"CV\d+_m?V", c)]
        m = d.melt(id_vars=["seq", "time", "LOAD_H", "STEP", *TOLERANCE], value_vars=vcols,
                   var_name="ch", value_name="raw")
        m["cell"] = m["ch"].str.extract(r"CV(\d+)_", expand=False).astype(int)
        m["mv"] = m["raw"] * np.where(m["ch"].str.endswith("_mV"), 1.0, 1000.0)
        med = m["mv"].median()
        if not 400 < med < 950:
            raise SystemExit(f"{p.name}: median cell voltage {med:.1f} mV. Check the units.")
        m["stk"] = stk
        out.append(m)
    r = pd.concat(out, ignore_index=True).rename(columns={"LOAD_H": "h", "STEP": "step"})
    if r.duplicated(["stk", "cell", "h", "step"]).any():
        raise SystemExit("Duplicate readings (same stack, cell, load hour, step) in the exports.")
    return r.drop(columns=["ch", "raw"])


def read_build(folder):
    b = pd.concat([read_table(p, "Build", "Stack") for p in files(folder, "*build_record*.xlsx")])
    b = b.rename(columns={"Stack": "stk", "Cell": "cell", "Position": "pos", "Coating": "coat"})
    b["cell"] = b["cell"].astype(int)
    return b[["stk", "cell", "pos", "coat"]].reset_index(drop=True)


def read_diag(folder, sheet):
    t = pd.concat([read_table(p, sheet, "Stack") for p in files(folder, "*diagnostics*.xlsx")])
    m = t.melt(id_vars=["Stack", "Load h"], value_vars=[c for c in t if re.fullmatch(r"Cell \d+", c)])
    m["cell"] = m["variable"].str[5:].astype(int)
    m = m.rename(columns={"Stack": "stk", "Load h": "h"})
    m["h"], m["value"] = m["h"].astype(float), pd.to_numeric(m["value"])
    return m[["stk", "cell", "h", "value"]]


def read_restarts(folder, r):
    """Stops longer than STOP_MIN_H, from the run log, checked against gaps in the exports."""
    log = pd.concat([read_table(p, "Log", "Date") for p in files(folder, "*run_log*.xlsx")])
    log["time"] = pd.to_datetime(log["Date"].astype(str).str[:10] + " " + log["Time"].astype(str))
    log["Load h"] = log["Load h"].astype(float)
    ev = []
    for stk, g in log.groupby("Stack"):
        g = g.sort_values("time", kind="stable")
        for _, x in g[g["Entry"].str.contains(r"\brestarted\b", case=False)].iterrows():
            before = g[(g["time"] < x["time"]) & (g["Load h"] == x["Load h"])]
            if before.empty:
                raise SystemExit(f"{stk}: restart at {x['Load h']} h has no stop entry in the log.")
            s = before.iloc[-1]
            ev.append(dict(stk=stk, h=x["Load h"], time=x["time"], why=s["Entry"],
                           off_h=(x["time"] - s["time"]).total_seconds() / 3600))
    ev = pd.DataFrame(ev, columns=["stk", "h", "time", "why", "off_h"])
    ev = ev[ev["off_h"] > STOP_MIN_H]
    for stk, g in r.drop_duplicates(["stk", "seq"]).groupby("stk"):
        g = g.sort_values("seq")
        idle = g["time"].diff().dt.total_seconds() / 3600 - g["h"].diff()
        for i in g.index[(idle > STOP_MIN_H) & (g["step"] != "REF_POST")]:
            t1, t0 = g.loc[i, "time"], g["time"].shift().loc[i]
            if not ((ev["stk"] == stk) & (ev["time"] > t0) & (ev["time"] <= t1)).any():
                raise SystemExit(f"{stk}: {idle[i]:.1f} h gap before {g.loc[i, 'h']} h has no restart in the run log.")
    return ev.reset_index(drop=True)


# ------------------------------------------------------------------ section 5 and the 6 h rule
def apply_rules(r, hfr, xo, restarts):
    """Flag readings. Returns r, hfr and the list of membrane failures."""
    r["x_tol"] = False
    for c, (sp, tol, *_rest) in TOLERANCE.items():
        r["x_tol"] |= ((r[c] - sp).abs() > tol + 1e-9) | r[c].isna()
    r["x_fault"] = False
    for f in CHANNEL_FAULTS:
        r.loc[(r["stk"] == f["stack"]) & (r["cell"] == f["cell"])
              & r["h"].between(f["first_h"], f["last_h"]), "x_fault"] = True
    r["x_mem"], hfr["x_mem"] = False, False
    failures = []
    for (stk, cell), g in xo.sort_values("h").groupby(["stk", "cell"]):
        over = g[g["value"] > XOVER_LIMIT]
        if over.empty:
            continue
        ok = g[g["h"] < over["h"].iloc[0]]
        last = ok["h"].iloc[-1] if len(ok) else -1.0
        me = (r["stk"] == stk) & (r["cell"] == cell)
        post = r[me & (r["step"] == "REF_POST") & (r["h"] == last)]
        seq = post["seq"].iloc[0] if len(post) else -1
        r.loc[me & (r["seq"] > seq), "x_mem"] = True
        hfr.loc[(hfr["stk"] == stk) & (hfr["cell"] == cell) & (hfr["h"] > last), "x_mem"] = True
        failures.append(dict(stk=stk, cell=cell, last_ok=last, last_val=ok["value"].iloc[-1] if len(ok) else np.nan,
                             first_bad=over["h"].iloc[0], vals=", ".join(f"{v:g}" for v in over["value"])))

    # Intervals for in-run decay: a new one after each recovery and each stop.
    r["interval"], r["since"], r["ev_h"], r["ev_kind"] = -1, np.nan, np.nan, ""
    for stk, g in r.drop_duplicates(["stk", "seq"]).groupby("stk"):
        rec = g.loc[g["step"] == "REF_POST", ["h", "time"]].assign(kind="recovery")
        sto = restarts.loc[restarts["stk"] == stk, ["h", "time"]].assign(kind="stop")
        ev = pd.concat([rec, sto]).sort_values("time").reset_index(drop=True)
        k = {s: int((ev["time"] < t).sum()) - 1 for s, t in zip(g["seq"], g["time"])}
        me = r["stk"] == stk
        kk = r.loc[me, "seq"].map(k)
        r.loc[me, "interval"] = kk
        r.loc[me, "ev_h"] = kk.map(ev["h"])
        r.loc[me, "ev_kind"] = kk.map(ev["kind"]).fillna("")
    r["since"] = (r["h"] - r["ev_h"]).round(3)
    r["ref"] = r["step"].isin(["REF", "REF_PRE"])
    r["early"] = r["ref"] & (r["since"] < SETTLE_H)
    r["x_settle"] = r["early"] & (SETTLE_AFTER_RECOVERY | (r["ev_kind"] == "stop"))
    r["valid"] = ~(r["x_tol"] | r["x_fault"] | r["x_mem"]) & r["mv"].notna()
    hfr["valid"] = ~hfr["x_mem"] & hfr["value"].notna()
    return failures


# ------------------------------------------------------------------ section 6
def slope(x, y, group=None):
    """Least-squares slope and its standard error, with an intercept per group."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    g = pd.Series(np.zeros(len(x)) if group is None else np.asarray(group))
    xc = x - pd.Series(x).groupby(g).transform("mean").to_numpy()
    yc = y - pd.Series(y).groupby(g).transform("mean").to_numpy()
    b = (xc @ yc) / (xc @ xc)
    dof = len(x) - g.nunique() - 1
    se = np.sqrt(((yc - b * xc) ** 2).sum() / dof / (xc @ xc)) if dof > 0 else np.nan
    return b, se


def cell_rates(r, hfr, build, keep_membrane=False, settle=None):
    rv = (r["valid"] | (r["x_mem"] & ~r["x_tol"] & ~r["x_fault"])) if keep_membrane else r["valid"]
    hv = hfr["value"].notna() if keep_membrane else hfr["valid"]
    skip = r["x_settle"] if settle is None else settle
    post = r[rv & (r["step"] == "REF_POST")]
    inr = r[rv & r["ref"] & ~skip]
    gp, gi, gh = (dict(list(t.groupby(["stk", "cell"]))) for t in (post, inr, hfr[hv]))
    rows = []
    for _, b in build.iterrows():
        k = (b["stk"], b["cell"])
        p, i, f = gp[k], gi[k], gh[k]
        s1, e1 = slope(p["h"], p["mv"])
        s2, e2 = slope(i["h"], i["mv"], i["interval"])
        s3, e3 = slope(f["h"], f["value"])
        bot = p.loc[p["h"] == 0, "mv"]
        rows.append(dict(**b, bot=bot.iloc[0] if len(bot) else np.nan,
                         irr=-1000 * s1, irr_se=1000 * e1, n_post=len(p),
                         inrun=-1000 * s2, inrun_se=1000 * e2, n_inrun=len(i),
                         hfr=1000 * s3, hfr_se=1000 * e3, n_hfr=len(f)))
    t = pd.DataFrame(rows)
    t["nonohmic"] = t["irr"] - t["hfr"] * J_REF      # 1 mΩ·cm²/1,000 h x 1 A/cm² = 1 µV/h
    return t


def fit(t, y, interaction=False):
    """y ~ coating + stack, cell as the unit. Means are averaged equally over stacks."""
    coats = [BASELINE, *CANDIDATES]
    stks = sorted(t["stk"].unique())
    S = np.column_stack([(t["stk"] == s).astype(float) for s in stks])
    S = S[:, :-1] - S[:, [-1]]                        # sum-to-zero, so coating terms are the adjusted means
    C = np.column_stack([(t["coat"] == c).astype(float) for c in coats])
    X = np.hstack([C, S])
    if interaction:
        X = np.hstack([X] + [C[:, [j]] * S for j in range(1, len(coats))])
    Y = t[y].to_numpy(float)
    beta, _, rank, _ = np.linalg.lstsq(X, Y, rcond=None)
    if rank < X.shape[1]:
        raise SystemExit("The coating + stack model cannot be fitted: check the cell assignments.")
    res = Y - X @ beta
    dof = len(Y) - rank
    s2 = res @ res / dof
    V = s2 * np.linalg.inv(X.T @ X)
    t2, t1 = stats.t.ppf(0.975, dof), stats.t.ppf(0.95, dof)
    out = dict(dof=dof, sd=np.sqrt(s2), mean={}, diff={}, sse=res @ res)
    for j, c in enumerate(coats):
        se = np.sqrt(V[j, j])
        out["mean"][c] = dict(est=beta[j], se=se, lo=beta[j] - t2 * se, hi=beta[j] + t2 * se,
                              n=int((t["coat"] == c).sum()))
        if j:
            d, se = beta[j] - beta[0], np.sqrt(V[j, j] + V[0, 0] - 2 * V[0, j])
            out["diff"][c] = dict(est=d, se=se, lo=d - t2 * se, hi=d + t2 * se, ub=d + t1 * se)
    return out


def verdict(fits):
    v = {}
    for c in CANDIDATES:
        v[c] = {k: bool(fits[k]["diff"][c]["ub"] <= RESP[k][2]) for k in RESP if RESP[k][2] is not None}
        v[c]["all"] = all(v[c].values())
    return v


def hours_and_split(t, fits):
    rows = []
    bot, non = fit(t, "bot"), fit(t, "nonohmic")
    for c in [BASELINE, *CANDIDATES]:
        b, i, h, n = bot["mean"][c]["est"], fits["irr"]["mean"][c], fits["hfr"]["mean"][c], non["mean"][c]
        share = h["est"] * J_REF / i["est"]
        z = fit(t.assign(z=t["hfr"] * J_REF - share * t["irr"]), "z")["mean"][c]   # delta method
        half = stats.t.ppf(0.975, fits["irr"]["dof"]) * z["se"] / i["est"]
        num = 1000 * LOSS_FRACTION * b
        rows.append(dict(coat=c, bot=b, loss=num / 1000, irr=i["est"], hours=num / i["est"],
                         h_lo=num / i["hi"], h_hi=num / i["lo"] if i["lo"] > 0 else np.nan,
                         i=i, ohm=h, non=n, share=share, s_lo=share - half, s_hi=share + half))
    return rows, non


# ------------------------------------------------------------------ checks
def run_checks(r, hfr, build, test):
    rows = []

    def add(name, t, inter=False):
        f = {k: fit(t, k, inter) for k in ("irr", "hfr")}
        v = verdict(f)
        rows.append((name, [(f["irr"]["diff"][c]["ub"], f["hfr"]["diff"][c]["ub"], v[c]["all"]) for c in CANDIDATES]))
        return v

    base = add("As reported (protocol rules)", test)
    mem = r.loc[r["x_mem"], ["stk", "cell"]].drop_duplicates()
    keep_v = None
    if len(mem):
        names = ", ".join(f"{a} cell {b}" for a, b in mem.itertuples(index=False))
        bad = pd.MultiIndex.from_frame(test[["stk", "cell"]]).isin(pd.MultiIndex.from_frame(mem))
        add(f"Failed-membrane cell left out completely ({names})", test[~bad])
        full = cell_rates(r, hfr, build, keep_membrane=True)
        keep_v = add(f"Failed-membrane cell kept for all hours ({names}), against section 5", full[full["pos"] == "Test"])
    if test["stk"].nunique() > 2:
        for s in sorted(test["stk"].unique()):
            add(f"{s} left out", test[test["stk"] != s])
    add("Coating x stack interaction added to the model", test, True)

    loo = {c: [0, 0] for c in CANDIDATES}
    for i in test.index:
        t = test.drop(index=i)
        v = verdict({k: fit(t, k) for k in ("irr", "hfr")})
        for c in CANDIDATES:
            loo[c][0] += v[c]["all"] != base[c]["all"]
            loo[c][1] += 1

    inrun = []
    for name, m in (("After every return to load cycling, recoveries included", r["early"]),
                    ("Only after stops the log calls a restart", r["early"] & (r["ev_kind"] == "stop"))):
        t = cell_rates(r, hfr, build, settle=m)
        inrun.append((name, fit(t[t["pos"] == "Test"], "inrun")))

    # Start-up transient: mean departure from the in-run fit at 2, 4, 6 h after a return to cycle
    u = r[r["valid"] & r["ref"]].merge(test[["stk", "cell", "inrun"]], on=["stk", "cell"])
    u["a"] = u["mv"] + u["inrun"] * u["h"] / 1000
    base_a = u[~u["early"]].groupby(["stk", "cell", "interval"])["a"].mean().rename("a0").reset_index()
    u = u.merge(base_a)
    u["res"] = u["a"] - u["a0"]
    trans = {k: [g.loc[(g["since"] > a) & (g["since"] <= b), "res"].mean() for a, b in ((0, 2), (2, 4), (4, 5.999), (5.999, 8))]
             for k, g in u.groupby("ev_kind")}
    used = u[~u["early"]]
    sd = used["res"].std()
    odd = used[used["res"].abs() > 6 * sd]

    # Straightness of REF_POST. Cells in a stack share each diagnostic, so the stack is the unit for the p value.
    q = []
    for (stk, c, _), x in r[r["valid"] & (r["step"] == "REF_POST") & (r["pos"] == "Test")].groupby(["stk", "coat", "cell"]):
        mid = r.loc[r["stk"] == stk, "h"].max() / 2
        half = [-1000 * slope(y["h"], y["mv"])[0] if len(y) > 2 else np.nan for y in (x[x["h"] <= mid], x[x["h"] >= mid])]
        q.append((stk, c, *np.polyfit(x["h"], x["mv"], 2), *half))
    q = pd.DataFrame(q, columns=["stk", "coat", "a", "b", "c", "first", "second"])
    by = q.groupby("stk")["a"].mean()
    curv = dict(n=len(by), same=bool((by < 0).all()), p=stats.ttest_1samp(by, 0).pvalue if len(by) > 1 else np.nan, coat={})
    for c, g in q.groupby("coat"):
        a2, b2 = g["a"].mean(), g["b"].mean()
        loss = 1000 * LOSS_FRACTION * test.loc[test["coat"] == c, "bot"].mean() / 1000
        root = [z.real for z in np.roots([a2, b2, loss]) if abs(z.imag) < 1e-9 and z.real > 0]
        curv["coat"][c] = dict(first=g["first"].mean(), second=g["second"].mean(), hours=min(root) if root else np.nan)
    return dict(rows=rows, keep_v=keep_v, base=base, loo=loo, inrun=inrun, trans=trans, sd=sd, odd=odd, curv=curv)


# ------------------------------------------------------------------ exclusion lists
def rng(h):
    h = sorted(set(h))
    return f"{h[0]:g}" if len(h) == 1 else f"{h[0]:g} to {h[-1]:g}"


def exclusion_tables(r, hfr, restarts, failures):
    S, D = [], []
    once = lambda m: r[m].drop_duplicates(["stk", "seq"])

    def detail(g, cells, rule):
        for _, x in g.iterrows():
            D.append((x["stk"], cells, x["time"].to_pydatetime(), x["h"], x["step"], rule))

    for stk, g in once(r["x_tol"]).groupby("stk"):
        why = []
        for c, (sp, tol, name, unit) in TOLERANCE.items():
            b = g[(g[c] - sp).abs() > tol + 1e-9]
            if len(b):
                span = f"{b[c].min():g}" if b[c].min() == b[c].max() else f"{b[c].min():g} to {b[c].max():g}"
                why.append(f"{name} {span} {unit} (limits {sp - tol:g} to {sp + tol:g})")
        S.append((stk, "All", "Voltage", rng(g["h"]), len(g), "Irreversible and in-run",
                  "Out of tolerance (sections 3 and 5)", "; ".join(why)[0].upper() + "; ".join(why)[1:] + "."))
        detail(g, "All", "Out of tolerance")
    for f in CHANNEL_FAULTS:
        g = r[r["x_fault"] & (r["stk"] == f["stack"]) & (r["cell"] == f["cell"])]
        if len(g):
            S.append((f["stack"], f["cell"], "Voltage", rng(g["h"]), len(g), "Irreversible and in-run",
                      "Instrument fault, this channel only (section 5)",
                      f"{f['why']} Recorded {g['mv'].min():.0f} to {g['mv'].max():.0f} mV."))
            detail(g, f["cell"], "Instrument fault")
    for f in failures:
        me = (r["stk"] == f["stk"]) & (r["cell"] == f["cell"])
        g = r[r["x_mem"] & me].sort_values("seq")
        hh = hfr[hfr["x_mem"] & (hfr["stk"] == f["stk"]) & (hfr["cell"] == f["cell"]) & hfr["value"].notna()]
        why = (f"Crossover {f['last_val']:g} mA/cm² at {f['last_ok']:g} h, then {f['vals']} from {f['first_bad']:g} h "
               f"(limit {XOVER_LIMIT:g}). Data used up to and including the {f['last_ok']:g} h diagnostic.")
        S.append((f["stk"], f["cell"], "Voltage", rng(g["h"]), len(g), "Irreversible and in-run", "Membrane failure (section 5)", why))
        S.append((f["stk"], f["cell"], "HFR", ", ".join(f"{h:g}" for h in hh["h"]), len(hh), "HFR growth", "Membrane failure (section 5)",
                  "Same cell and same cut-off."))
        detail(g, f["cell"], "Membrane failure")
        for h in hh["h"]:
            D.append((f["stk"], f["cell"], None, h, "HFR", "Membrane failure"))
    early = once(r["x_settle"])
    for _, e in restarts.iterrows():
        g = early[(early["stk"] == e["stk"]) & (early["ev_kind"] == "stop") & (early["ev_h"] == e["h"])]
        S.append((e["stk"], "All", "Voltage", rng(g["h"]), len(g), "In-run only", "Less than 6 load hours after a restart (section 6)",
                  f"Stop at {e['h']:g} h, {e['off_h']:.0f} h off. Run log: \"{e['why']}\""))
        detail(g, "All", "Less than 6 h after a restart")
    for stk, g in early[early["ev_kind"] == "recovery"].groupby("stk"):
        at = ", ".join(f"{h:g}" for h in sorted(g["ev_h"].unique()))
        S.append((stk, "All", "Voltage", "2 and 4 h after each return", len(g), "In-run only",
                  "Less than 6 load hours after a restart (section 6)",
                  f"Return to load cycling after the diagnostics at {at} h. See Checks for the result without this."))
        detail(g.sort_values("seq"), "All", "Less than 6 h after return to cycle")
    N = []
    miss = hfr[hfr["value"].isna()].groupby(["stk", "h"])["cell"].nunique()
    for (stk, h), n in miss.items():
        N.append((stk, "All" if n == hfr[hfr["stk"] == stk]["cell"].nunique() else f"{n} cells", "HFR", f"{h:g}",
                  "Not taken. Left missing (section 5). See the run log."))
    mv = r[r["mv"].isna()].groupby(["stk", "cell"])["h"].agg(list)
    for (stk, c), h in mv.items():
        N.append((stk, c, "Voltage", rng(h), "Missing in the export. Left missing (section 5)."))
    ends = r.loc[r["pos"] != "Test", "cell"].drop_duplicates().sort_values()
    N.append(("All", " and ".join(map(str, ends)), "All", "All", "End cells, not part of the comparison (section 2). Rates are on the Cell rates sheet for information."))
    D.sort(key=lambda x: (x[0], x[3], str(x[1]), x[4]))
    return S, N, D


# ------------------------------------------------------------------ workbook
NAVY, GREEN, RED, GREY = "1F3864", "C6E0B4", "F4B6B6", "F2F2F2"


def Font(**k):
    return _Font(name="Calibri", **{"size": 11, **k})


thin = Side(style="thin", color="BFBFBF")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)


class Sheet:
    def __init__(self, wb, name, widths, title, sub=None, one_page=True):
        self.ws = wb.create_sheet(name)
        self.n = len(widths)
        for i, w in enumerate(widths, 1):
            self.ws.column_dimensions[get_column_letter(i)].width = w
        self.widths = widths
        self.ws.sheet_view.showGridLines = False
        self.ws["A1"] = title
        self.ws["A1"].font = Font(size=14, bold=True, color=NAVY)
        self.row = 2
        if sub:
            self.text(sub)
        self.row += 1
        p = self.ws.page_setup
        p.orientation, p.fitToWidth, p.fitToHeight = "landscape", 1, int(one_page)
        self.ws.sheet_properties.pageSetUpPr.fitToPage = True

    def text(self, s, bold=False):
        self.ws.merge_cells(start_row=self.row, start_column=1, end_row=self.row, end_column=self.n)
        c = self.ws.cell(self.row, 1, s)
        c.font, c.alignment = Font(bold=bold), Alignment(wrap_text=True, vertical="top")
        self.ws.row_dimensions[self.row].height = 15.5 * max(1, int(np.ceil(len(s) * 0.97 / sum(self.widths))))
        self.row += 1

    def head(self, s):
        c = self.ws.cell(self.row, 1, s)
        c.font = Font(size=12, bold=True, color=NAVY)
        self.row += 1

    def table(self, cols, rows, fmt=None, fills=None):
        fmt = fmt or {}
        lines = max(len(textwrap.wrap(c, max(4, int(w / 1.12)))) for c, w in zip(cols, self.widths))
        self.ws.row_dimensions[self.row].height = 15.5 * max(1, lines)
        for j, c in enumerate(cols, 1):
            x = self.ws.cell(self.row, j, c)
            x.font, x.fill, x.border = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=NAVY), BOX
            x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        top = self.row
        self.row += 1
        for row in rows:
            h = 1
            for j, v in enumerate(row, 1):
                if isinstance(v, (np.floating, np.integer)):
                    v = v.item()
                if isinstance(v, float):
                    v = None if np.isnan(v) else 0.0 if abs(v) < 5e-3 else v
                x = self.ws.cell(self.row, j, v)
                x.border, x.font = BOX, Font()
                num = isinstance(v, (int, float)) and not isinstance(v, bool)
                side = "right" if num or re.match(r"-?[\d.]+%? to -?[\d.]+%?$", str(v)) and "CI" in cols[j - 1] else "left"
                side = "center" if cols[j - 1] in ("Stack", "Cell", "Cells", "Coating", "Candidate", "Step") else side
                x.alignment = Alignment(wrap_text=not num, vertical="top", horizontal=side)
                if num and j in fmt:
                    x.number_format = fmt[j]
                elif hasattr(v, "year"):
                    x.number_format = "mm/dd/yyyy hh:mm"
                if v in ("PASS", "FAIL"):
                    x.fill = PatternFill("solid", fgColor=GREEN if v == "PASS" else RED)
                    x.font, x.alignment = Font(bold=True), Alignment(horizontal="center", vertical="top")
                if isinstance(v, str):
                    h = max(h, int(np.ceil(len(v) * 1.0 / self.widths[j - 1])))
            self.ws.row_dimensions[self.row].height = 15.5 * h
            self.row += 1
        self.row += 1
        return top


def write_workbook(path, t, fits, V, hrs, non, chk, S, N, D, offset):
    wb = Workbook()
    wb.remove(wb.active)
    P = lambda b: "PASS" if b else "FAIL"
    stacks = sorted(t["stk"].unique())
    test, coats = t[t["pos"] == "Test"], [BASELINE, *CANDIDATES]

    # 1 Summary
    s = Sheet(wb, "Summary", [13, 27, 21, 12, 12, 13, 17, 10, 10, 11],
              f"TP-0187 Rev B: can {' or '.join(CANDIDATES)} replace {BASELINE}?",
              f"Stacks {', '.join(stacks)}. {len(test)} test cells, {fits['irr']['mean'][BASELINE]['n']} per coating.")
    s.table(["Candidate", "Verdict", "Why"], [], {})
    s.row -= 1
    for c in CANDIDATES:
        bad = [k for k in V[c] if k != "all" and not V[c][k]]
        why = ("Meets both limits." if not bad else "; ".join(
            f"{RESP[k][0]}: upper bound {fits[k]['diff'][c]['ub']:.2f} against a limit of {RESP[k][2]:.1f} {RESP[k][1]}" for k in bad) + ".")
        for j, v in enumerate([c, P(V[c]["all"]), why], 1):
            x = s.ws.cell(s.row, j, v)
            x.border, x.font = BOX, Font(bold=j < 3, size=12 if j < 3 else 11)
            if j == 2:
                x.fill, x.alignment = PatternFill("solid", fgColor=GREEN if V[c]["all"] else RED), Alignment(horizontal="center")
        s.ws.merge_cells(start_row=s.row, start_column=3, end_row=s.row, end_column=10)
        s.row += 1
    s.ws.merge_cells("C4:J4")
    s.row += 1
    s.head("Acceptance test (section 7)")
    rows = []
    for c in CANDIDATES:
        for k in ("irr", "hfr"):
            d, m, lim = fits[k]["diff"][c], fits[k]["mean"], RESP[k][2]
            rows.append((c, RESP[k][0], RESP[k][1], m[c]["est"], m[BASELINE]["est"], d["est"], d["ub"], lim, lim - d["ub"], P(V[c][k])))
    s.table(["Candidate", "Response", "Units", "Candidate mean", f"{BASELINE} mean", "Difference", "Upper 95% bound (one-sided)", "Limit", "Margin", "Result"],
            rows, {4: "0.00", 5: "0.00", 6: "0.00", 7: "0.00", 8: "0.0", 9: "0.00;-0.00"})
    s.text("Pass means the one-sided upper 95% confidence bound on candidate minus GS-110 does not exceed the limit. Positive margin is room left under the limit.".replace("GS-110", BASELINE))
    s.row += 1
    s.head("What the verdicts rest on")
    for c in CANDIDATES:
        d = fits["irr"]["diff"][c]
        if not V[c]["irr"] and d["est"] <= RESP["irr"][2]:
            worse = f" {c} does decay faster than {BASELINE}: the two-sided interval is {d['lo']:.2f} to {d['hi']:.2f}, all above zero." if d["lo"] > 0 else ""
            s.text(f"• {c}: the measured difference in irreversible decay ({d['est']:.2f} µV/h) is under the limit, but the bound ({d['ub']:.2f}) is not, and section 7 judges the bound.{worse}")
        if chk["keep_v"] and chk["keep_v"][c]["all"] != V[c]["all"]:
            m = r_mem_label(S)
            s.text(f"• {c}: the {P(V[c]['all']).lower()} depends on the section 5 membrane rule for {m}. With that cell's data kept to the end, {c} would {P(chk['keep_v'][c]['all']).lower()} (Checks sheet).")
        if chk["loo"][c][0]:
            s.text(f"• {c}: leaving out a single test cell changes the verdict in {chk['loo'][c][0]} of {chk['loo'][c][1]} cases.")
    if not any(chk["loo"][c][0] for c in CANDIDATES):
        s.text("• Leaving out any one test cell gives the same verdicts.")
    s.text("• Each coating is represented by one coating lot, so the intervals cover cell and stack variation but not lot-to-lot variation.")
    s.row += 1
    s.text("Sheets: Coating comparison, Hours and loss split, Cell rates, Exclusions, Exclusion detail, Checks.")

    # 2 Comparison
    s = Sheet(wb, "Coating comparison", [26, 21, 12, 10, 11, 12, 12, 17, 12], "Coating comparison, all three responses",
              f"Cell rates, linear model with coating and stack as fixed effects. Cell is the unit. {fits['irr']['dof']} residual degrees of freedom. Positive decay means voltage falling.")
    s.head("Mean rate by coating")
    s.table(["Response", "Units", "Coating", "Test cells", "Mean", "95% CI low", "95% CI high", "Standard error"],
            [(RESP[k][0], RESP[k][1], c, m["n"], m["est"], m["lo"], m["hi"], m["se"]) for k in RESP for c, m in fits[k]["mean"].items()],
            {5: "0.00", 6: "0.00", 7: "0.00", 8: "0.00"})
    s.head(f"Candidate minus {BASELINE}")
    s.table(["Response", "Units", "Candidate", "Test cells", "Difference", "95% CI low", "95% CI high", "Upper 95% bound (one-sided)", "Limit"],
            [(RESP[k][0], RESP[k][1], c, fits[k]["mean"][c]["n"], d["est"], d["lo"], d["hi"], d["ub"], RESP[k][2] or "none") for k in RESP for c, d in fits[k]["diff"].items()],
            {5: "0.00", 6: "0.00;-0.00", 7: "0.00", 8: "0.00", 9: "0.0"})
    s.text("CI columns are two-sided 95%. The acceptance test uses the one-sided bound. In-run decay has no limit and is mostly recovered by the voltage recovery procedure.")
    s.row += 1
    s.head("Cell-to-cell scatter after coating and stack")
    s.table(["Response", "Units", "Residual SD"], [(RESP[k][0], RESP[k][1], fits[k]["sd"]) for k in RESP], {3: "0.00"})

    # 3 Dennis
    s = Sheet(wb, "Hours and loss split", [14, 15, 15, 15, 15, 15, 15, 15], "Hours to 10% voltage loss, and where the loss comes from")
    tmax = max(h for h in t["h_end"])
    s.head("Hours to 10% voltage loss")
    s.table(["Coating", "Mean BOT voltage (mV)", "10% of BOT (mV)", "Irreversible decay (µV/h)", "Load hours to 10% loss", "95% low", "95% high", "Loss by end of test (% of BOT)"],
            [(h["coat"], h["bot"], h["loss"], h["irr"], h["hours"], h["h_lo"], h["h_hi"], h["irr"] * tmax / 1000 / h["bot"]) for h in hrs],
            {2: "0.0", 3: "0.0", 4: "0.00", 5: "#,##0", 6: "#,##0", 7: "#,##0", 8: "0.0%"})
    lo, hi = min(h["hours"] for h in hrs) / tmax, max(h["hours"] for h in hrs) / tmax
    s.text(f"• Straight-line extrapolation in load hours on this cycle (section 6), to {lo:.1f} to {hi:.1f} times the {tmax:,.0f} h tested. The 95% range covers uncertainty in the decay rate only, not whether the line stays straight.")
    ratio = [fits["inrun"]["mean"][h["coat"]]["est"] / h["irr"] for h in hrs]
    short = [offset[h["coat"]] * 1000 / h["irr"] for h in hrs]
    s.text(f"• These use voltage after recovery, with the recovery procedure run about every 100 h. Just before a recovery the cells read {min(offset.values()):.1f} to {max(offset.values()):.1f} mV lower, "
           f"which brings the 10% point forward by about {round(min(short), -1):.0f} to {round(max(short), -1):.0f} h. Without recoveries it would come much sooner: in-run decay is {min(ratio):.0f} to {max(ratio):.0f} times the irreversible rate.")
    s.row += 1
    cu = chk["curv"]
    s.head("Is the line straight?")
    s.table(["Coating", "Decay, first half (µV/h)", "Decay, second half (µV/h)", "Load hours to 10% if the curve continues"],
            [(c, cu["coat"][c]["first"], cu["coat"][c]["second"], cu["coat"][c]["hours"]) for c in [BASELINE, *CANDIDATES]], {2: "0.00", 3: "0.00", 4: "#,##0"})
    s.text("• " + ("Decay was faster in the second half in every stack, by about the same amount for each coating. That does not affect the comparison, but the straight-line hours are more likely too long than too short. "
                   if cu["same"] else "") + f"The last column extends a quadratic fit and is a rough sensitivity, not the protocol figure (curvature p = {cu['p']:.2f} with {cu['n']} stacks).")
    s.row += 1
    s.head("Split of the irreversible decay")
    s.table(["Coating", "Total (µV/h)", "Ohmic: from HFR growth (µV/h)", "95% CI", "Everything else (µV/h)", "95% CI", "Ohmic share", "95% CI on share"],
            [(h["coat"], h["irr"], h["ohm"]["est"] * J_REF, f"{h['ohm']['lo']:.2f} to {h['ohm']['hi']:.2f}", h["non"]["est"], f"{h['non']['lo']:.2f} to {h['non']['hi']:.2f}",
              h["share"], f"{h['s_lo']:.0%} to {h['s_hi']:.0%}") for h in hrs], {2: "0.00", 3: "0.00", 5: "0.00", 7: "0%"})
    s.head(f"Split of the extra decay against {BASELINE}")
    s.table(["Candidate", "Total (µV/h)", "Ohmic (µV/h)", "95% CI", "Everything else (µV/h)", "95% CI"],
            [(c, fits["irr"]["diff"][c]["est"], fits["hfr"]["diff"][c]["est"], "{lo:.2f} to {hi:.2f}".format(**fits["hfr"]["diff"][c]),
              non["diff"][c]["est"], "{lo:.2f} to {hi:.2f}".format(**non["diff"][c])) for c in CANDIDATES], {2: "0.00", 3: "0.00", 5: "0.00"})
    s.text("• Ohmic part = HFR growth rate x 1.0 A/cm² (section 6). 1 mΩ·cm² per 1,000 h at 1.0 A/cm² is 1 µV/h.")
    s.text("• HFR is the whole cell: membrane, gas diffusion layers, plates and contacts. The ohmic part is not all coating. \"Everything else\" is the remainder, mostly catalyst and transport losses, and was not measured separately.")

    # 4 Cell rates
    s = Sheet(wb, "Cell rates", [9, 7, 10, 11, 13, 10, 11, 13, 10, 11, 13, 10, 11, 13, 36], "Rates for every cell",
              "SE is the standard error of that cell's own line fit. Non-ohmic = irreversible decay minus HFR growth x 1.0 A/cm². Positive decay means voltage falling.")
    note = {}
    for x in S:
        if x[1] != "All" and x[2] == "Voltage":
            note[(x[0], x[1])] = f"{x[6].split(' (')[0].split(',')[0]}: {x[3]} h excluded"
    cols = ["Stack", "Cell", "Coating", "BOT voltage (mV)", "Irreversible decay (µV/h)", "SE", "REF_POST readings used", "In-run decay (µV/h)", "SE",
            "REF readings used", "HFR growth (mΩ·cm² per 1,000 h)", "SE", "HFR readings used", "Non-ohmic decay (µV/h)", "Note"]
    rowf = lambda x: (x["stk"], x["cell"], x["coat"], x["bot"], x["irr"], x["irr_se"], x["n_post"], x["inrun"], x["inrun_se"], x["n_inrun"],
                      x["hfr"], x["hfr_se"], x["n_hfr"], x["nonohmic"], note.get((x["stk"], x["cell"]), ""))
    f = {4: "0.0", 5: "0.00", 6: "0.00", 8: "0.00", 9: "0.00", 11: "0.00", 12: "0.00", 14: "0.00"}
    s.head("Test cells (used in the comparison)")
    s.table(cols, [rowf(x) for _, x in test.sort_values(["stk", "cell"]).iterrows()], f)
    s.head("End cells (for information, not in the comparison)")
    s.table(cols, [rowf(x) for _, x in t[t["pos"] != "Test"].sort_values(["stk", "cell"]).iterrows()], f)

    # 5 Exclusions
    s = Sheet(wb, "Exclusions", [9, 8, 10, 17, 10, 17, 30, 70], "What was excluded and why",
              "Readings are stand readings (one time stamp each). The Exclusion detail sheet lists them one by one.")
    s.table(["Stack", "Cells", "Data", "Load hours", "Readings", "Left out of", "Rule", "Reason"], S)
    s.head("Not used for other reasons")
    top = s.row
    s.table(["Stack", "Cells", "Data", "Load hours", "Reason"], [], {})
    s.row -= 1
    s.ws.merge_cells(start_row=top, start_column=5, end_row=top, end_column=8)
    for x in N:
        for j, v in enumerate(x, 1):
            c = s.ws.cell(s.row, j, v)
            c.border, c.alignment = BOX, Alignment(wrap_text=True, vertical="top", horizontal="left")
        s.ws.merge_cells(start_row=s.row, start_column=5, end_row=s.row, end_column=8)
        s.row += 1
    s = Sheet(wb, "Exclusion detail", [10, 8, 19, 11, 12, 40], "Every excluded reading", None, one_page=False)
    top = s.table(["Stack", "Cells", "Time", "Load h", "Step", "Rule"], D, {4: "0.0"})
    s.ws.freeze_panes = s.ws.cell(top + 1, 1)
    s.ws.auto_filter.ref = f"A{top}:F{top + len(D)}"
    s.ws.print_title_rows = f"{top}:{top}"

    # 6 Checks
    s = Sheet(wb, "Checks", [74] + [15, 15, 11] * len(CANDIDATES), "Does the answer hold up?",
              f"Upper bounds against limits of {RESP['irr'][2]:.1f} µV/h (irreversible) and {RESP['hfr'][2]:.1f} mΩ·cm² per 1,000 h (HFR). Only the first row is the protocol result.")
    s.table(["Analysis"] + [x for c in CANDIDATES for x in (f"{c} irreversible bound", f"{c} HFR bound", f"{c} verdict")],
            [(n, *[y for a, b, v in res for y in (a, b, P(v))]) for n, res in chk["rows"]], {2: "0.00", 3: "0.00", 5: "0.00", 6: "0.00"})
    s.head("In-run decay: where the 6-hour rule applies")
    s.text("Section 6 drops readings less than 6 load hours after \"a restart\" and does not say if a return to cycle after a recovery counts. "
           f"Reported: {'every return to load cycling' if SETTLE_AFTER_RECOVERY else 'logged stops only'}. In-run decay is for information, so this does not touch pass or fail.")
    s.table(["Rule applied (µV/h)"] + [f"{c} mean" for c in coats] + [f"{c} minus {BASELINE}" for c in CANDIDATES],
            [(n, *[f["mean"][c]["est"] for c in coats], *[f["diff"][c]["est"] for c in CANDIDATES]) for n, f in chk["inrun"]],
            {j: "0.00" for j in range(2, 8)})
    s.text("Reason: readings run high for the first few hours after both kinds of return. Mean departure from the fitted line:")
    s.table(["Returned to cycle after (mV)", "0 to 2 h", "2 to 4 h", "4 to 6 h", "6 to 8 h"],
            [(dict(recovery="A recovery", stop="A logged stop")[k], *v) for k, v in chk["trans"].items() if k], {j: "0.00;-0.00" for j in range(2, 6)})
    s.head("Other checks")
    s.text("• Straight line for irreversible decay: see \"Is the line straight?\" on the Hours and loss split sheet.")
    s.text(f"• Unlogged oddball readings: {len(chk['odd'])} of the readings used sit more than 6 SD (SD {chk['sd']:.2f} mV) from their fitted line."
           + ("" if chk["odd"].empty else " " + "; ".join(f"{x['stk']} cell {x['cell']} at {x['h']:g} h" for _, x in chk["odd"].head(10).iterrows())))
    s.text("• Every gap over 1 h in the exports outside the recoveries matches a restart in the run log.")
    wb.save(path)


def r_mem_label(S):
    return " and ".join(dict.fromkeys(f"{x[0]} cell {x[1]}" for x in S if x[6].startswith("Membrane")))


# ------------------------------------------------------------------ plots
def style():
    have = {f.name for f in font_manager.fontManager.ttflist}

… (the rest is in the original file)
```
