# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPB640\_DVT1\_characterization\_summary.xlsx

[Open the file](inputs/CPB640_DVT1_characterization_summary.xlsx) · Excel workbook, 63 KB

**Sheet: Summary**

| CPB-640 CPU board - DVT1 characterization summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Build |   | DVT1, board rev B, 6 units (2535-0001 to 2535-0006) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement |   | HRS-6400 Rev D, Section 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test plan |   | TP-6402 Rev A, runs R6402-01 to R6402-18, 15 Sep to 26 Sep 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by |   | E. Murphy, Hardware Validation, 3 Oct 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result |   | 33 requirement lines: 29 Pass, 1 Marginal, 3 Fail. DVT1 does not meet Section 5. Four open items carried to DVT2 (see Open items). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Req ID | Description | Units | Lower limit | Upper limit | Readings | Min | Max | Least margin to limit | Worst-case temp (C) | Worst-case Vin (V) | Worst-case load (%) | Mean at worst case | Std dev at worst case | Cpk at worst case | Readings out of limits |
| HRS-PWR-101 | DC voltage, 5V0\_SYS | V | 4.85 | 5.15 | 162 | 4.9605 | 5.0448 | 0.1052 | 70 | 16.8 | 100 | 4.9763 | 0.018 | 2.3339 | 0 |
| HRS-PWR-102 | DC voltage, 3V3\_IO | V | 3.201 | 3.399 | 162 | 3.265 | 3.3235 | 0.064 | -40 | 16.8 | 100 | 3.2867 | 0.0125 | 2.285 | 0 |
| HRS-PWR-103 | DC voltage, 2V5\_VPP | V | 2.375 | 2.75 | 162 | 2.4952 | 2.5419 | 0.1202 | 70 | 24 | 100 | 2.5095 | 0.012 | 3.7297 | 0 |
| HRS-PWR-104 | DC voltage, 1V8\_AUX | V | 1.746 | 1.854 | 162 | 1.7844 | 1.8128 | 0.0384 | -40 | 24 | 100 | 1.7933 | 0.0062 | 2.545 | 0 |
| HRS-PWR-105 | DC voltage, 1V2\_DDR | V | 1.14 | 1.26 | 162 | 1.1854 | 1.2132 | 0.0454 | 70 | 24 | 100 | 1.1925 | 0.0052 | 3.3463 | 0 |
| HRS-PWR-106 | DC voltage, 0V85\_CORE | V | 0.825 | 0.875 | 162 | 0.8335 | 0.8574 | 0.0085 | 70 | 16.8 | 100 | 0.8384 | 0.0036 | 1.2363 | 0 |
| HRS-PWR-111 | Ripple and noise, 5V0\_SYS | mVpp |   | 50 | 54 | 20.9208 | 35.7787 | 14.2213 | -40 | 30 | 100 | 34.354 | 1.2076 | 4.3187 | 0 |
| HRS-PWR-112 | Ripple and noise, 3V3\_IO | mVpp |   | 33 | 54 | 22.664 | 45.4857 | -12.4857 | -40 | 30 | 100 | 43.0079 | 1.6541 | -2.0167 | 18 |
| HRS-PWR-113 | Ripple and noise, 2V5\_VPP | mVpp |   | 25 | 54 | 8.4391 | 13.1003 | 11.8997 | -40 | 30 | 100 | 12.4839 | 0.4755 | 8.7742 | 0 |
| HRS-PWR-114 | Ripple and noise, 1V8\_AUX | mVpp |   | 18 | 54 | 6.8327 | 10.5068 | 7.4932 | -40 | 30 | 100 | 10.2238 | 0.4004 | 6.4736 | 0 |
| HRS-PWR-115 | Ripple and noise, 1V2\_DDR | mVpp |   | 24 | 54 | 9.52 | 15.0117 | 8.9883 | -40 | 30 | 100 | 14.3256 | 0.404 | 7.9823 | 0 |
| HRS-PWR-116 | Ripple and noise, 0V85\_CORE | mVpp |   | 15 | 54 | 7.236 | 11.5343 | 3.4657 | -40 | 30 | 100 | 10.9725 | 0.4316 | 3.1106 | 0 |
| HRS-PWR-121a | Load-step undershoot, 3V3\_IO | mV |   | 99 | 18 | 46.7518 | 59.9085 | 39.0915 | 25 | 24 | 25-75 | 51.9059 | 3.082 | 5.0935 | 0 |
| HRS-PWR-121b | Load-step overshoot, 3V3\_IO | mV |   | 99 | 18 | 41.406 | 51.816 | 47.184 | 70 | 24 | 25-75 | 46.3485 | 2.3239 | 7.5523 | 0 |
| HRS-PWR-122a | Load-step undershoot, 1V2\_DDR | mV |   | 36 | 18 | 20.2487 | 24.7268 | 11.2732 | -40 | 24 | 25-75 | 23.5444 | 1.1631 | 3.5697 | 0 |
| HRS-PWR-122b | Load-step overshoot, 1V2\_DDR | mV |   | 36 | 18 | 17.4896 | 21.567 | 14.433 | -40 | 24 | 25-75 | 20.4401 | 1.0883 | 4.7658 | 0 |
| HRS-PWR-123a | Load-step undershoot, 0V85\_CORE | mV |   | 25 | 18 | 20.8213 | 27.9606 | -2.9606 | -40 | 24 | 25-75 | 26.2848 | 1.3198 | -0.3245 | 6 |
| HRS-PWR-123b | Load-step overshoot, 0V85\_CORE | mV |   | 25 | 18 | 15.4547 | 20.4616 | 4.5384 | -40 | 24 | 25-75 | 19.3885 | 0.7953 | 2.3518 | 0 |
| HRS-PWR-131 | Ramp time 10-90 %, 5V0\_SYS | ms | 0.5 | 10 | 54 | 2.0676 | 2.4784 | 1.5676 | 70 | 24 | 50 | 2.1301 | 0.0414 | 13.1249 | 0 |
| HRS-PWR-132 | Ramp time 10-90 %, 0V85\_CORE | ms | 0.5 | 10 | 54 | 1.8352 | 2.1932 | 1.3352 | 25 | 16.8 | 50 | 1.9576 | 0.0398 | 12.1953 | 0 |
| HRS-PWR-133 | Ramp time 10-90 %, 1V8\_AUX | ms | 0.5 | 10 | 54 | 1.4101 | 1.6899 | 0.9101 | -40 | 30 | 50 | 1.6219 | 0.0336 | 11.128 | 0 |
| HRS-PWR-134 | Ramp time 10-90 %, 2V5\_VPP | ms | 0.5 | 10 | 54 | 1.1229 | 1.3473 | 0.6229 | 25 | 24 | 50 | 1.2011 | 0.0246 | 9.4844 | 0 |
| HRS-PWR-135 | Ramp time 10-90 %, 1V2\_DDR | ms | 0.5 | 10 | 54 | 1.3949 | 1.6854 | 0.8949 | 70 | 16.8 | 50 | 1.4626 | 0.0288 | 11.1522 | 0 |
| HRS-PWR-136 | Ramp time 10-90 %, 3V3\_IO | ms | 0.5 | 10 | 54 | 1.938 | 2.3251 | 1.438 | 70 | 16.8 | 50 | 2.0033 | 0.0415 | 12.0701 | 0 |
| HRS-PWR-141 | Gap 5V0\_SYS to 0V85\_CORE | ms | 0.5 |   | 54 | 1.4189 | 2.0014 | 0.9189 | -40 | 16.8 | 50 | 1.5082 | 0.0729 | 4.6101 | 0 |
| HRS-PWR-142 | Gap 0V85\_CORE to 1V8\_AUX | ms | 0.5 |   | 54 | 1.7862 | 2.209 | 1.2862 | -40 | 16.8 | 50 | 1.8742 | 0.0659 | 6.9519 | 0 |
| HRS-PWR-143 | Gap 1V8\_AUX to 2V5\_VPP | ms | 0.5 |   | 54 | 1.3495 | 1.7432 | 0.8495 | -40 | 16.8 | 50 | 1.4325 | 0.0635 | 4.8927 | 0 |
| HRS-PWR-144 | Gap 2V5\_VPP to 1V2\_DDR | ms | 0.5 |   | 54 | 0.4681 | 0.9271 | -0.0319 | -40 | 16.8 | 50 | 0.5837 | 0.1095 | 0.2546 | 1 |
| HRS-PWR-145 | Gap 1V2\_DDR to 3V3\_IO | ms | 0.5 |   | 54 | 2.4953 | 2.9626 | 1.9953 | -40 | 16.8 | 50 | 2.6465 | 0.0959 | 7.4604 | 0 |
| HRS-PWR-151 | Time to last rail in regulation | ms |   | 40 | 54 | 24.2052 | 24.681 | 15.319 | -40 | 16.8 | 50 | 24.5556 | 0.0757 | 68.0172 | 0 |
| HRS-PWR-152 | Reset hold after last rail | ms | 10 |   | 54 | 15.7762 | 17.0263 | 5.7762 | -40 | 30 | 50 | 16.1489 | 0.2947 | 6.9554 | 0 |
| HRS-PWR-161 | Board input power | W |   | 38 | 162 | 3.6403 | 33.8049 | 4.1951 | 70 | 30 | 100 | 33.5798 | 0.1967 | 7.4906 | 0 |
| HRS-PWR-162 | Conversion efficiency, 24 V, rated load | % | 80 |   | 18 | 82.3492 | 86.0759 | 2.3492 | 70 | 24 | 100 | 83.0006 | 0.4941 | 2.0244 | 0 |
| Worst case is the condition with the lowest Cpk. Min and Max are over all valid readings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Status: Fail = any reading outside limits. Marginal = all readings inside limits, Cpk below 1.33 at one or more conditions. Pass = all readings inside limits and Cpk 1.33 or better at every condition. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: By condition**

| Req ID | Parameter | Units | Temp (C) | Vin (V) | Load (%) | Units tested | Min | Max | Mean | Std dev | Lower limit | Upper limit | Cpk | Out of limits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 16.8 | 10 | 6 | 5.0038 | 5.0432 | 5.0192 | 0.018 | 4.85 | 5.15 | 2.422 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 16.8 | 50 | 6 | 4.9964 | 5.0359 | 5.0121 | 0.0179 | 4.85 | 5.15 | 2.5617 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 16.8 | 100 | 6 | 4.9878 | 5.0269 | 5.0031 | 0.0179 | 4.85 | 5.15 | 2.7329 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 24 | 10 | 6 | 5.0045 | 5.0439 | 5.02 | 0.018 | 4.85 | 5.15 | 2.4028 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 24 | 50 | 6 | 4.9975 | 5.0371 | 5.013 | 0.018 | 4.85 | 5.15 | 2.5374 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 24 | 100 | 6 | 4.9883 | 5.0276 | 5.0038 | 0.0179 | 4.85 | 5.15 | 2.7211 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 30 | 10 | 6 | 5.0049 | 5.0448 | 5.0206 | 0.0182 | 4.85 | 5.15 | 2.3742 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 30 | 50 | 6 | 4.9979 | 5.0372 | 5.0133 | 0.0179 | 4.85 | 5.15 | 2.5431 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | -40 | 30 | 100 | 6 | 4.989 | 5.0286 | 5.0045 | 0.018 | 4.85 | 5.15 | 2.6929 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 16.8 | 10 | 6 | 4.9935 | 5.0328 | 5.0088 | 0.018 | 4.85 | 5.15 | 2.6119 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 16.8 | 50 | 6 | 4.9836 | 5.0233 | 4.9993 | 0.018 | 4.85 | 5.15 | 2.76 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 16.8 | 100 | 6 | 4.972 | 5.0113 | 4.9874 | 0.0179 | 4.85 | 5.15 | 2.5561 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 24 | 10 | 6 | 4.9941 | 5.0337 | 5.0096 | 0.018 | 4.85 | 5.15 | 2.5937 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 24 | 50 | 6 | 4.9844 | 5.0243 | 4.9999 | 0.0182 | 4.85 | 5.15 | 2.7481 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 24 | 100 | 6 | 4.9726 | 5.0118 | 4.9879 | 0.0179 | 4.85 | 5.15 | 2.5698 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 30 | 10 | 6 | 4.9949 | 5.0342 | 5.0103 | 0.018 | 4.85 | 5.15 | 2.5837 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 30 | 50 | 6 | 4.985 | 5.0244 | 5.0006 | 0.018 | 4.85 | 5.15 | 2.7669 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 25 | 30 | 100 | 6 | 4.973 | 5.013 | 4.9886 | 0.0181 | 4.85 | 5.15 | 2.5526 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 16.8 | 10 | 6 | 4.9862 | 5.0257 | 5.0018 | 0.018 | 4.85 | 5.15 | 2.7418 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 16.8 | 50 | 6 | 4.9749 | 5.0144 | 4.9905 | 0.018 | 4.85 | 5.15 | 2.5997 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 16.8 | 100 | 6 | 4.9605 | 5.0003 | 4.9763 | 0.018 | 4.85 | 5.15 | 2.3339 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 24 | 10 | 6 | 4.9872 | 5.0262 | 5.0025 | 0.0179 | 4.85 | 5.15 | 2.7494 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 24 | 50 | 6 | 4.9758 | 5.015 | 4.9912 | 0.0179 | 4.85 | 5.15 | 2.6219 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 24 | 100 | 6 | 4.9616 | 5.0011 | 4.9771 | 0.018 | 4.85 | 5.15 | 2.3521 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 30 | 10 | 6 | 4.9873 | 5.0272 | 5.003 | 0.0181 | 4.85 | 5.15 | 2.7115 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 30 | 50 | 6 | 4.9762 | 5.0158 | 4.9917 | 0.018 | 4.85 | 5.15 | 2.6216 | 0 |
| HRS-PWR-101 | VDC\_5V0\_SYS | V | 70 | 30 | 100 | 6 | 4.9622 | 5.0017 | 4.9777 | 0.0181 | 4.85 | 5.15 | 2.3489 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 16.8 | 10 | 6 | 3.2773 | 3.3141 | 3.2988 | 0.0125 | 3.201 | 3.399 | 2.6185 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 16.8 | 50 | 6 | 3.2719 | 3.3088 | 3.2935 | 0.0125 | 3.201 | 3.399 | 2.4762 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 16.8 | 100 | 6 | 3.265 | 3.3021 | 3.2867 | 0.0125 | 3.201 | 3.399 | 2.285 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 24 | 10 | 6 | 3.2774 | 3.3148 | 3.2992 | 0.0126 | 3.201 | 3.399 | 2.5999 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 24 | 50 | 6 | 3.2721 | 3.3094 | 3.2939 | 0.0126 | 3.201 | 3.399 | 2.4581 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 24 | 100 | 6 | 3.2656 | 3.3026 | 3.2872 | 0.0125 | 3.201 | 3.399 | 2.3005 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 30 | 10 | 6 | 3.2778 | 3.3151 | 3.2996 | 0.0126 | 3.201 | 3.399 | 2.614 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 30 | 50 | 6 | 3.2725 | 3.3098 | 3.2943 | 0.0125 | 3.201 | 3.399 | 2.4813 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | -40 | 30 | 100 | 6 | 3.266 | 3.303 | 3.2877 | 0.0125 | 3.201 | 3.399 | 2.3143 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 16.8 | 10 | 6 | 3.2821 | 3.3191 | 3.3038 | 0.0125 | 3.201 | 3.399 | 2.5388 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 16.8 | 50 | 6 | 3.2749 | 3.3119 | 3.2965 | 0.0125 | 3.201 | 3.399 | 2.5502 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 16.8 | 100 | 6 | 3.2659 | 3.3029 | 3.2876 | 0.0125 | 3.201 | 3.399 | 2.3129 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 24 | 10 | 6 | 3.2825 | 3.3196 | 3.3042 | 0.0125 | 3.201 | 3.399 | 2.5185 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 24 | 50 | 6 | 3.2753 | 3.3124 | 3.297 | 0.0125 | 3.201 | 3.399 | 2.5508 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 24 | 100 | 6 | 3.2664 | 3.3035 | 3.288 | 0.0125 | 3.201 | 3.399 | 2.3211 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 30 | 10 | 6 | 3.2829 | 3.3199 | 3.3046 | 0.0125 | 3.201 | 3.399 | 2.5228 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 30 | 50 | 6 | 3.2758 | 3.3127 | 3.2974 | 0.0125 | 3.201 | 3.399 | 2.5777 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 25 | 30 | 100 | 6 | 3.2669 | 3.3039 | 3.2884 | 0.0125 | 3.201 | 3.399 | 2.3377 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 16.8 | 10 | 6 | 3.2856 | 3.3225 | 3.3071 | 0.0125 | 3.201 | 3.399 | 2.4587 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 16.8 | 50 | 6 | 3.2771 | 3.3139 | 3.2987 | 0.0124 | 3.201 | 3.399 | 2.6203 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 16.8 | 100 | 6 | 3.2665 | 3.3034 | 3.2881 | 0.0124 | 3.201 | 3.399 | 2.3344 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 24 | 10 | 6 | 3.286 | 3.3231 | 3.3076 | 0.0125 | 3.201 | 3.399 | 2.4428 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 24 | 50 | 6 | 3.2777 | 3.3146 | 3.2992 | 0.0125 | 3.201 | 3.399 | 2.6283 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 24 | 100 | 6 | 3.267 | 3.3039 | 3.2886 | 0.0125 | 3.201 | 3.399 | 2.3438 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 30 | 10 | 6 | 3.2863 | 3.3235 | 3.308 | 0.0125 | 3.201 | 3.399 | 2.419 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 30 | 50 | 6 | 3.278 | 3.3147 | 3.2995 | 0.0124 | 3.201 | 3.399 | 2.6438 | 0 |
| HRS-PWR-102 | VDC\_3V3\_IO | V | 70 | 30 | 100 | 6 | 3.2674 | 3.3044 | 3.289 | 0.0125 | 3.201 | 3.399 | 2.3491 | 0 |
| HRS-PWR-103 | VDC\_2V5\_VPP | V | -40 | 16.8 | 10 | 6 | 2.5128 | 2.5412 | 2.5267 | 0.012 | 2.375 | 2.75 | 4.2051 | 0 |
| HRS-PWR-103 | VDC\_2V5\_VPP | V | -40 | 16.8 | 50 | 6 | 2.5111 | 2.5396 | 2.5249 | 0.012 | 2.375 | 2.75 | 4.1586 | 0 |
| HRS-PWR-103 | VDC\_2V5\_VPP | V | -40 | 16.8 | 100 | 6 | 2.5089 | 2.537 | 2.5226 | 0.012 | 2.375 | 2.75 | 4.1171 | 0 |
| HRS-PWR-103 | VDC\_2V5\_VPP | V | -40 | 24 | 10 | 6 | 2.5132 | 2.5416 | 2.527 | 0.012 | 2.375 | 2.75 | 4.2082 | 0 |
| HRS-PWR-103 | VDC\_2V5\_VPP | V | -40 | 24 | 50 | 6 | 2.5112 | 2.5399 | 2.5252 | 0.0121 | 2.375 | 2.75 | 4.143 | 0 |

… (322 more rows in the original file)

**Sheet: Open items**

| Item | Requirement | Finding | Likely cause | Action | Owner | Status |
|---|---|---|---|---|---|---|
| OI-1 | HRS-PWR-112 | 3V3\_IO ripple over limit at -40 C on 6 of 6 units. Max 45.5 mVpp against 33 mVpp. Passes at +25 C and +70 C. | Output capacitor C318 (220 uF aluminium electrolytic) too small; capacitance falls and ESR rises at cold. | Increase C318. ECO-20419. | B. Zhou | Open, verify at DVT2 |
| OI-2 | HRS-PWR-123a | 0V85\_CORE load-step undershoot over limit at -40 C on 6 of 6 units. Max 28.0 mV against 25 mV. | Not enough bulk capacitance at the SoC for the 25-75 % step. | Add bulk capacitance on 0V85\_CORE. ECO-20418. | B. Zhou | Open, verify at DVT2 |
| OI-3 | HRS-PWR-144 | 2V5\_VPP to 1V2\_DDR gap under limit on 1 of 6 units, worst case at -40 C. Min 0.47 ms against 0.50 ms. | 1V2\_DDR enable delay set too short. | Lengthen 1V2\_DDR enable delay. ECO-20420. | B. Zhou | Open, verify at DVT2 |
| OI-4 | HRS-PWR-106 | 0V85\_CORE DC voltage inside limits but Cpk 1.24 at +70 C, rated load. Distribution sits near the lower limit. | Set-point spread plus distribution drop from regulator to SoC at 8 A. | No change for DVT2. Re-assess on the 10-unit DVT2 sample. | R. Hall | Open, re-assess at DVT2 |

**Sheet: Plots**

| Requirement lines not at Pass: every unit, every condition |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
|   | HRS-PWR-106 DC voltage, 0V85\_CORE (V) |   |   |   |   |   |   |   |   |
|   | Temp / Vin / load | 2535-0001 | 2535-0002 | 2535-0003 | 2535-0004 | 2535-0005 | 2535-0006 | Lower limit | Upper limit |
|   | -40 / 16.8 / 10 | 0.8571 | 0.8508 | 0.8479 | 0.8542 | 0.8561 | 0.8505 | 0.825 | 0.875 |
|   | -40 / 16.8 / 50 | 0.8546 | 0.8483 | 0.8455 | 0.8518 | 0.8536 | 0.8479 | 0.825 | 0.875 |
|   | -40 / 16.8 / 100 | 0.8515 | 0.8452 | 0.8423 | 0.8487 | 0.8505 | 0.8448 | 0.825 | 0.875 |
|   | -40 / 24 / 10 | 0.8573 | 0.8509 | 0.8481 | 0.8544 | 0.8563 | 0.8505 | 0.825 | 0.875 |
|   | -40 / 24 / 50 | 0.8547 | 0.8484 | 0.8456 | 0.8519 | 0.8537 | 0.8481 | 0.825 | 0.875 |
|   | -40 / 24 / 100 | 0.8516 | 0.8453 | 0.8424 | 0.8487 | 0.8506 | 0.8449 | 0.825 | 0.875 |
|   | -40 / 30 / 10 | 0.8574 | 0.851 | 0.8482 | 0.8545 | 0.8563 | 0.8506 | 0.825 | 0.875 |
|   | -40 / 30 / 50 | 0.8548 | 0.8486 | 0.8457 | 0.8519 | 0.8539 | 0.8482 | 0.825 | 0.875 |
|   | -40 / 30 / 100 | 0.8518 | 0.8454 | 0.8426 | 0.8488 | 0.8507 | 0.845 | 0.825 | 0.875 |
|   | +25 / 16.8 / 10 | 0.8539 | 0.8476 | 0.8447 | 0.851 | 0.8529 | 0.8472 | 0.825 | 0.875 |
|   | +25 / 16.8 / 50 | 0.8505 | 0.8442 | 0.8414 | 0.8477 | 0.8495 | 0.8439 | 0.825 | 0.875 |
|   | +25 / 16.8 / 100 | 0.8462 | 0.84 | 0.8371 | 0.8434 | 0.8453 | 0.8397 | 0.825 | 0.875 |
|   | +25 / 24 / 10 | 0.854 | 0.8477 | 0.8448 | 0.8511 | 0.853 | 0.8473 | 0.825 | 0.875 |
|   | +25 / 24 / 50 | 0.8506 | 0.8444 | 0.8415 | 0.8478 | 0.8497 | 0.8439 | 0.825 | 0.875 |
|   | +25 / 24 / 100 | 0.8465 | 0.8402 | 0.8373 | 0.8436 | 0.8454 | 0.8398 | 0.825 | 0.875 |
|   | +25 / 30 / 10 | 0.8541 | 0.8478 | 0.8449 | 0.8513 | 0.8531 | 0.8474 | 0.825 | 0.875 |
|   | +25 / 30 / 50 | 0.8508 | 0.8444 | 0.8416 | 0.8479 | 0.8497 | 0.8441 | 0.825 | 0.875 |
|   | +25 / 30 / 100 | 0.8466 | 0.8402 | 0.8374 | 0.8437 | 0.8456 | 0.8399 | 0.825 | 0.875 |
|   | +70 / 16.8 / 10 | 0.8516 | 0.8454 | 0.8424 | 0.8488 | 0.8506 | 0.8449 | 0.825 | 0.875 |
|   | +70 / 16.8 / 50 | 0.8477 | 0.8414 | 0.8385 | 0.8448 | 0.8467 | 0.841 | 0.825 | 0.875 |
|   | +70 / 16.8 / 100 | 0.8427 | 0.8364 | 0.8335 | 0.8399 | 0.8417 | 0.836 | 0.825 | 0.875 |
|   | +70 / 24 / 10 | 0.8517 | 0.8455 | 0.8426 | 0.8489 | 0.8508 | 0.8451 | 0.825 | 0.875 |
|   | +70 / 24 / 50 | 0.8478 | 0.8415 | 0.8387 | 0.8449 | 0.8468 | 0.8411 | 0.825 | 0.875 |
|   | +70 / 24 / 100 | 0.8428 | 0.8365 | 0.8337 | 0.84 | 0.8419 | 0.8362 | 0.825 | 0.875 |
|   | +70 / 30 / 10 | 0.8519 | 0.8455 | 0.8427 | 0.849 | 0.8508 | 0.8451 | 0.825 | 0.875 |
|   | +70 / 30 / 50 | 0.8478 | 0.8416 | 0.8387 | 0.845 | 0.8469 | 0.8412 | 0.825 | 0.875 |
|   | +70 / 30 / 100 | 0.843 | 0.8366 | 0.8338 | 0.8401 | 0.8419 | 0.8363 | 0.825 | 0.875 |
|   | HRS-PWR-112 Ripple and noise, 3V3\_IO (mVpp) |   |   |   |   |   |   |   |   |
|   | Temp / Vin / load | 2535-0001 | 2535-0002 | 2535-0003 | 2535-0004 | 2535-0005 | 2535-0006 | Upper limit |   |
|   | -40 / 16.8 / 100 | 37.7032 | 35.4412 | 35.8149 | 36.0548 | 34.3927 | 37.1288 | 33 |   |
|   | -40 / 24 / 100 | 41.7606 | 38.6029 | 39.5895 | 38.6553 | 38.3321 | 40.4401 | 33 |   |
|   | -40 / 30 / 100 | 45.4857 | 41.7093 | 42.8445 | 42.6543 | 41.021 | 44.3329 | 33 |   |
|   | +25 / 16.8 / 100 | 26.5826 | 24.3417 | 24.7147 | 24.6371 | 23.6931 | 25.6201 | 33 |   |
|   | +25 / 24 / 100 | 29.0054 | 27.0405 | 27.3474 | 27.5234 | 26.3295 | 28.0556 | 33 |   |
|   | +25 / 30 / 100 | 31.6378 | 29.0678 | 29.7725 | 29.3237 | 28.6271 | 30.7052 | 33 |   |
|   | +70 / 16.8 / 100 | 24.7561 | 23.2773 | 23.4786 | 23.4102 | 22.664 | 24.4402 | 33 |   |
|   | +70 / 24 / 100 | 27.6391 | 25.1108 | 26.0615 | 25.6655 | 25.2515 | 26.6129 | 33 |   |
|   | +70 / 30 / 100 | 29.9318 | 27.4007 | 28.1629 | 27.7412 | 27.2767 | 28.8353 | 33 |   |
|   | HRS-PWR-123a Load-step undershoot, 0V85\_CORE (mV) |   |   |   |   |   |   |   |   |
|   | Temp / Vin / load | 2535-0001 | 2535-0002 | 2535-0003 | 2535-0004 | 2535-0005 | 2535-0006 | Upper limit |   |
|   | -40 / 24 / 25-75 | 27.8218 | 25.0136 | 25.5976 | 25.0815 | 26.2337 | 27.9606 | 25 |   |
|   | +25 / 24 / 25-75 | 23.2849 | 20.8213 | 22.3449 | 21.1438 | 22.5284 | 23.5552 | 25 |   |
|   | +70 / 24 / 25-75 | 24.1572 | 22.1462 | 23.1197 | 21.843 | 23.5179 | 24.6383 | 25 |   |
|   | HRS-PWR-144 Gap 2V5\_VPP to 1V2\_DDR (ms) |   |   |   |   |   |   |   |   |
|   | Temp / Vin / load | 2535-0001 | 2535-0002 | 2535-0003 | 2535-0004 | 2535-0005 | 2535-0006 | Lower limit |   |
|   | -40 / 16.8 / 50 | 0.4681 | 0.5229 | 0.5158 | 0.5934 | 0.7742 | 0.6276 | 0.5 |   |
|   | -40 / 24 / 50 | 0.5007 | 0.5304 | 0.5329 | 0.6087 | 0.7586 | 0.6474 | 0.5 |   |
|   | -40 / 30 / 50 | 0.5052 | 0.5369 | 0.5752 | 0.5944 | 0.7887 | 0.6241 | 0.5 |   |
|   | +25 / 16.8 / 50 | 0.586 | 0.6144 | 0.641 | 0.6918 | 0.8578 | 0.7216 | 0.5 |   |
|   | +25 / 24 / 50 | 0.5886 | 0.6399 | 0.6332 | 0.7002 | 0.8682 | 0.7325 | 0.5 |   |
|   | +25 / 30 / 50 | 0.6188 | 0.6543 | 0.6338 | 0.7077 | 0.8932 | 0.7607 | 0.5 |   |
|   | +70 / 16.8 / 50 | 0.637 | 0.6552 | 0.6753 | 0.7551 | 0.8923 | 0.765 | 0.5 |   |
|   | +70 / 24 / 50 | 0.6463 | 0.6707 | 0.6987 | 0.746 | 0.9129 | 0.7673 | 0.5 |   |
|   | +70 / 30 / 50 | 0.6355 | 0.6756 | 0.6817 | 0.7694 | 0.9271 | 0.7794 | 0.5 |   |

(4 charts on this sheet)

## HRS-6400\_RevE\_Section5\_Power.docx

[Open the file](inputs/HRS-6400_RevE_Section5_Power.docx) · Word document, 39 KB

#### CPB-640 CPU Board: Hardware Requirements Specification

Document HRS-6400, Rev E, 12 January 2026. Excerpt: Section 5, Power.  
Owner: Brian Zhou, Onboard Computing Hardware. Approved: Thomas Hernandez, Chief Engineer, Onboard Computing.

| Rev | Date        | Change                                                                     |
|-----|-------------|----------------------------------------------------------------------------|
| C   | 14 Mar 2025 | First release for layout.                                                  |
| D   | 22 Aug 2025 | Section 5 limits set for DVT1.                                             |
| E   | 12 Jan 2026 | Section 7 connector pinout updated. Section 5 limits unchanged from Rev D. |

#### 5 Power

The CPB-640 is the processor board of the VCU-6 vehicle control unit. It takes one nominal 24 V DC input from the unit backplane and generates six rails on the board. Every requirement in this section applies across the conditions in 5.1 unless the requirement states a narrower condition.

##### 5.1 Operating conditions

| Condition                                  | Range                                                        |
|--------------------------------------------|--------------------------------------------------------------|
| Input voltage at the board connector (VIN) | 16.8 V to 30.0 V (0.7 to 1.25 of 24 V nominal, per EN 50155) |
| Air temperature inside the unit            | -40 °C to +70 °C (EN 50155 class OT4)                        |
| Load on each rail                          | 10 % to 100 % of rated current                               |

##### 5.2 Rail voltage

DC voltage at the rail sense point, including set-point tolerance, line, load and temperature.

| Req ID      | Rail      | Supplies                          | Rated current (A) | Min (V) | Max (V) |
|-------------|-----------|-----------------------------------|-------------------|---------|---------|
| HRS-PWR-101 | 5V0_SYS   | Backplane and carrier logic       | 1.5               | 4.850   | 5.150   |
| HRS-PWR-102 | 3V3_IO    | I/O, Ethernet PHYs, flash         | 2.0               | 3.201   | 3.399   |
| HRS-PWR-103 | 2V5_VPP   | DDR4 activation supply            | 0.3               | 2.375   | 2.750   |
| HRS-PWR-104 | 1V8_AUX   | SoC auxiliary, eMMC I/O           | 1.5               | 1.746   | 1.854   |
| HRS-PWR-105 | 1V2_DDR   | DDR4 supply, SoC memory interface | 3.0               | 1.140   | 1.260   |
| HRS-PWR-106 | 0V85_CORE | SoC core                          | 8.0               | 0.825   | 0.875   |

5V0_SYS rated current is the external load only. It does not include current drawn by the converters that run from 5V0_SYS.

##### 5.3 Ripple and noise

Peak to peak, 20 MHz bandwidth, at rated load.

| Req ID      | Rail      | Max (mVpp) |
|-------------|-----------|------------|
| HRS-PWR-111 | 5V0_SYS   | 50         |
| HRS-PWR-112 | 3V3_IO    | 33         |
| HRS-PWR-113 | 2V5_VPP   | 25         |
| HRS-PWR-114 | 1V8_AUX   | 18         |
| HRS-PWR-115 | 1V2_DDR   | 24         |
| HRS-PWR-116 | 0V85_CORE | 15         |

##### 5.4 Load-step response

Load step 25 % to 75 % to 25 % of rated current at 10 A/µs, VIN 24 V. Deviation is measured from the DC level before the step.

| Req ID       | Rail      | Deviation  | Max (mV) |
|--------------|-----------|------------|----------|
| HRS-PWR-121a | 3V3_IO    | Undershoot | 99       |
| HRS-PWR-121b | 3V3_IO    | Overshoot  | 99       |
| HRS-PWR-122a | 1V2_DDR   | Undershoot | 36       |
| HRS-PWR-122b | 1V2_DDR   | Overshoot  | 36       |
| HRS-PWR-123a | 0V85_CORE | Undershoot | 25       |
| HRS-PWR-123b | 0V85_CORE | Overshoot  | 25       |

##### 5.5 Power-up

Power-up order: 5V0_SYS, 0V85_CORE, 1V8_AUX, 2V5_VPP, 1V2_DDR, 3V3_IO. t10 and t90 are the times at which a rail crosses 10 % and 90 % of its nominal voltage, measured from VIN valid (VIN rising through 14.4 V).

| Req ID      | Parameter                             | Min (ms) | Max (ms) |
|-------------|---------------------------------------|----------|----------|
| HRS-PWR-131 | Ramp time t10 to t90, 5V0_SYS         | 0.50     | 10.0     |
| HRS-PWR-132 | Ramp time t10 to t90, 0V85_CORE       | 0.50     | 10.0     |
| HRS-PWR-133 | Ramp time t10 to t90, 1V8_AUX         | 0.50     | 10.0     |
| HRS-PWR-134 | Ramp time t10 to t90, 2V5_VPP         | 0.50     | 10.0     |
| HRS-PWR-135 | Ramp time t10 to t90, 1V2_DDR         | 0.50     | 10.0     |
| HRS-PWR-136 | Ramp time t10 to t90, 3V3_IO          | 0.50     | 10.0     |
| HRS-PWR-141 | Gap, 5V0_SYS t90 to 0V85_CORE t10     | 0.50     | \-       |
| HRS-PWR-142 | Gap, 0V85_CORE t90 to 1V8_AUX t10     | 0.50     | \-       |
| HRS-PWR-143 | Gap, 1V8_AUX t90 to 2V5_VPP t10       | 0.50     | \-       |
| HRS-PWR-144 | Gap, 2V5_VPP t90 to 1V2_DDR t10       | 0.50     | \-       |
| HRS-PWR-145 | Gap, 1V2_DDR t90 to 3V3_IO t10        | 0.50     | \-       |
| HRS-PWR-151 | VIN valid to t90 of the last rail     | \-       | 40.0     |
| HRS-PWR-152 | t90 of the last rail to RST_N release | 10.0     | \-       |

##### 5.6 Input power and efficiency

| Req ID      | Parameter                                                                                           | Limit      |
|-------------|-----------------------------------------------------------------------------------------------------|------------|
| HRS-PWR-161 | Board input power, all conditions in 5.1, all rails loaded together                                 | 38.0 W max |
| HRS-PWR-162 | Conversion efficiency at VIN 24 V, rated load: total rail output power divided by board input power | 80.0 % min |

Section 5 is verified by TP-6402 (DVT1) and TP-6418 (DVT2).

## TP-6418\_RevB\_DVT2\_test\_plan.pdf

[Open the file](inputs/TP-6418_RevB_DVT2_test_plan.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Wachusett Transportation Systems, Inc.   TP-6418 Rev B
Page 1
TP-6418: CPB-640 DVT2 Power Characterization Test Plan
Rev B, 20 January 2026. Prepared by Emma Murphy, Hardware Validation. Approved by Diana Morgan,
Manager, Hardware Validation.
1 Scope
This plan measures the CPB-640 DVT2 build (board rev C) against HRS-6400 Rev E, Section 5. The DVT2
population is ten units, S/N 2602-0011 to 2602-0020. Each unit is run once at each chamber temperature, +25,
+70 and -40 °C, after a 90-minute soak. One run is one unit at one temperature and contains steps 1 to 13.
2 Steps
Step
VIN (V)
Load (% of rated, all rails)
Measurement
1
16.8
10
DC scans
2
16.8
50
DC scans
3
16.8
100
DC scans, ripple
4
24.0
10
DC scans
5
24.0
50
DC scans
6
24.0
100
DC scans, ripple
7
30.0
10
DC scans
8
30.0
50
DC scans
9
30.0
100
DC scans, ripple
10
24.0
25-75
Load step
11
16.8
50
Power-up capture
12
24.0
50
Power-up capture
13
30.0
50
Power-up capture
Electronic loads are set to the stated percentage of the rated current in HRS-6400, 5.2. Use the set currents for
output power. Load accuracy is 0.1 % and no correction is applied.
3 DAQ channels
Channel
Signal
Units in export
CH101
5V0_SYS at the sense point, 4-wire
V
CH102
3V3_IO at the sense point, 4-wire
V
CH103
2V5_VPP at the sense point, 4-wire
V
CH104
1V8_AUX at the sense point, 4-wire
V
CH105
1V2_DDR at the sense point, 4-wire
V
CH106
0V85_CORE at the sense point, 4-wire
V
CH107
VIN at the board connector
V
CH108
Input current shunt, voltage across shunt. Shunt value by bench is in the run log,
Equipment sheet.
mV
CH109
Air temperature at the unit, type T thermocouple
°C
Five scans are taken at each of steps 1 to 9, ten seconds apart, after two minutes of settling.
4 Scope measurements
•
Ripple: peak to peak at the output capacitor, 20 MHz bandwidth, steps 3, 6 and 9.

--- page 2 of 3 ---
Wachusett Transportation Systems, Inc.   TP-6418 Rev B
Page 2
•
Load step: 3V3_IO, 1V2_DDR and 0V85_CORE, step 10. Undershoot is Vpre minus Vmin. Overshoot is
Vmax minus Vpre.
•
Power-up: t10 and t90 of each rail, PGOOD and RST_N, steps 11 to 13. Time zero is VIN valid, 14.4 V
rising.
5 Data reduction
•
Use runs with disposition Valid in the run log. Void and Correlation runs stay in the raw files for traceability
and are not used in results.
•
An overload reading (+9.9E+37) is not a measurement. Drop that channel for that scan. A condition needs at
least three good scans.
•
The DC reading for a condition is the mean of its good scans. Input power is the mean VIN times the mean
input current.
•
Efficiency is reported at step 6 only.
•
Temperature, VIN and load are reported at their set values.
•
For each parameter and condition, take the mean and the sample standard deviation (n-1) across the ten
units. Cpk is the smaller of (upper limit - mean) / 3s and (mean - lower limit) / 3s. Where there is one limit,
use that side only.
Status
Rule
Pass
All readings inside limits and Cpk 1.33 or better at every condition.
Marginal
All readings inside limits, Cpk below 1.33 at one or more conditions.
Fail
Any reading outside limits.
DVT exit needs every Fail closed by a verified corrective action and every Marginal dispositioned by the Chief
Engineer.
6 CHARDB load file
Reduced readings are stored in the characterization database, CHARDB. The load file is CSV, UTF-8, comma
separated, one header row, one row per unit, condition and parameter. Values carry full computed precision.
Columns, in order:
Column
Content
build
DVT2
run
Run number, e.g. R6418-03
unit_sn
Unit serial number
step
1 to 13
temp_c
-40, 25 or 70
vin_v
16.8, 24.0 or 30.0
load_pct
As in section 2: 10, 50, 100 or 25-75
req_id
HRS requirement number, e.g. HRS-PWR-121a
parameter
Code from the table below
value
Reduced reading
units
V, mVpp, mV, ms, W or %
lower_limit, upper_limit
Two columns. From HRS-6400. Empty where there is no limit.
in_limits
Y or N

--- page 3 of 3 ---
Wachusett Transportation Systems, Inc.   TP-6418 Rev B
Page 3
Parameter code
Requirements
Units
Steps
VDC_<rail>
HRS-PWR-101 to 106
V
1-9
VRIP_<rail>
HRS-PWR-111 to 116
mVpp
3, 6, 9
VUND_<rail>
HRS-PWR-121a, 122a, 123a
mV
10
VOVR_<rail>
HRS-PWR-121b, 122b, 123b
mV
10
TRAMP_<rail>
HRS-PWR-131 to 136
ms
11-13
TGAP_1 to TGAP_5
HRS-PWR-141 to 145, in order
ms
11-13
TON_TOTAL
HRS-PWR-151
ms
11-13
TRST
HRS-PWR-152
ms
11-13
PIN
HRS-PWR-161
W
1-9
EFF
HRS-PWR-162
%
6
```

## TP6418\_daq\_scans.csv

[Open the file](inputs/TP6418_daq_scans.csv) · CSV table, 218 KB

| # DAQ export | LABSRV2 /char/cpb640/tp6418 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Benches | A (LAB-2231) and B (LAB-2240) | merged by start time |   |   |   |   |   |   |   |   |   |   |
| # Exported | 02/06/2026 16:41 | hortega |   |   |   |   |   |   |   |   |   |   |
| # Units | CH101-CH107 V; CH108 mV; CH109 C |   |   |   |   |   |   |   |   |   |   |   |
| # Overload reading | +9.90000000E+37 |   |   |   |   |   |   |   |   |   |   |   |
| Scan | Time | Run | Step | CH101 | CH102 | CH103 | CH104 | CH105 | CH106 | CH107 | CH108 | CH109 |
| 1 | 01/26/2026 09:26:54 | R6418-01 | 1 | +4.99375E+00 | +3.28181E+00 | +2.52604E+00 | +1.79307E+00 | +1.20154E+00 | +8.50924E-01 | +1.67986E+01 | +2.22148E+00 | +25.04 |
| 2 | 01/26/2026 09:27:04 | R6418-01 | 1 | +4.99384E+00 | +3.28231E+00 | +2.52612E+00 | +1.79330E+00 | +1.20147E+00 | +8.51024E-01 | +1.67984E+01 | +2.22088E+00 | +25.56 |
| 3 | 01/26/2026 09:27:14 | R6418-01 | 1 | +4.99340E+00 | +3.28226E+00 | +2.52595E+00 | +1.79313E+00 | +1.20142E+00 | +8.51116E-01 | +1.67993E+01 | +2.22054E+00 | +25.57 |
| 4 | 01/26/2026 09:27:24 | R6418-01 | 1 | +4.99358E+00 | +3.28205E+00 | +2.52605E+00 | +1.79297E+00 | +1.20140E+00 | +8.50954E-01 | +1.67968E+01 | +2.21968E+00 | +25.02 |
| 5 | 01/26/2026 09:27:34 | R6418-01 | 1 | +4.99340E+00 | +3.28227E+00 | +2.52633E+00 | +1.79326E+00 | +1.20148E+00 | +8.50999E-01 | +1.67950E+01 | +2.22113E+00 | +25.51 |
| 6 | 01/26/2026 09:29:54 | R6418-01 | 2 | +4.98424E+00 | +3.27501E+00 | +2.52348E+00 | +1.79008E+00 | +1.19801E+00 | +8.47642E-01 | +1.67869E+01 | +9.80033E+00 | +25.83 |
| 7 | 01/26/2026 09:30:04 | R6418-01 | 2 | +4.98399E+00 | +3.27504E+00 | +2.52380E+00 | +1.79035E+00 | +1.19812E+00 | +8.47632E-01 | +1.67885E+01 | +9.80439E+00 | +25.60 |
| 8 | 01/26/2026 09:30:14 | R6418-01 | 2 | +4.98392E+00 | +3.27502E+00 | +2.52386E+00 | +1.79031E+00 | +1.19798E+00 | +8.47746E-01 | +1.67856E+01 | +9.79843E+00 | +25.40 |
| 9 | 01/26/2026 09:30:24 | R6418-01 | 2 | +4.98372E+00 | +3.27516E+00 | +2.52370E+00 | +1.79012E+00 | +1.19808E+00 | +8.47629E-01 | +1.67846E+01 | +9.79376E+00 | +25.47 |
| 10 | 01/26/2026 09:30:34 | R6418-01 | 2 | +4.98436E+00 | +3.27491E+00 | +2.52364E+00 | +1.79032E+00 | +1.19801E+00 | +8.47725E-01 | +1.67877E+01 | +9.79761E+00 | +25.54 |
| 11 | 01/26/2026 09:32:54 | R6418-01 | 3 | +4.97189E+00 | +3.26623E+00 | +2.52070E+00 | +1.78648E+00 | +1.19386E+00 | +8.43426E-01 | +1.67841E+01 | +1.99281E+01 | +25.47 |
| 12 | 01/26/2026 09:33:04 | R6418-01 | 3 | +4.97158E+00 | +3.26618E+00 | +2.52055E+00 | +1.78632E+00 | +1.19381E+00 | +8.43433E-01 | +1.67839E+01 | +1.99243E+01 | +25.50 |
| 13 | 01/26/2026 09:33:14 | R6418-01 | 3 | +4.97340E+00 | +3.26558E+00 | +2.52070E+00 | +1.78648E+00 | +1.19384E+00 | +8.43348E-01 | +1.67819E+01 | +1.99371E+01 | +25.39 |
| 14 | 01/26/2026 09:33:24 | R6418-01 | 3 | +4.97270E+00 | +3.26571E+00 | +2.52067E+00 | +1.78688E+00 | +1.19376E+00 | +8.43401E-01 | +1.67836E+01 | +1.99331E+01 | +25.61 |
| 15 | 01/26/2026 09:33:34 | R6418-01 | 3 | +4.97218E+00 | +3.26570E+00 | +2.52067E+00 | +1.78685E+00 | +1.19394E+00 | +8.43291E-01 | +1.67834E+01 | +1.99265E+01 | +25.56 |
| 16 | 01/26/2026 09:35:54 | R6418-01 | 4 | +4.99491E+00 | +3.28267E+00 | +2.52633E+00 | +1.79368E+00 | +1.20158E+00 | +8.51133E-01 | +2.39909E+01 | +1.60179E+00 | +25.24 |
| 17 | 01/26/2026 09:36:04 | R6418-01 | 4 | +4.99348E+00 | +3.28278E+00 | +2.52650E+00 | +1.79350E+00 | +1.20165E+00 | +8.51163E-01 | +2.39926E+01 | +1.60056E+00 | +25.34 |
| 18 | 01/26/2026 09:36:14 | R6418-01 | 4 | +4.99464E+00 | +3.28292E+00 | +2.52672E+00 | +1.79370E+00 | +1.20146E+00 | +8.51006E-01 | +2.39929E+01 | +1.60217E+00 | +25.64 |
| 19 | 01/26/2026 09:36:24 | R6418-01 | 4 | +4.99441E+00 | +3.28260E+00 | +2.52613E+00 | +1.79358E+00 | +1.20152E+00 | +8.51158E-01 | +2.39927E+01 | +1.60207E+00 | +25.48 |
| 20 | 01/26/2026 09:36:34 | R6418-01 | 4 | +4.99445E+00 | +3.28273E+00 | +2.52648E+00 | +1.79346E+00 | +1.20151E+00 | +8.51241E-01 | +2.39919E+01 | +1.60279E+00 | +25.50 |
| 21 | 01/26/2026 09:38:54 | R6418-01 | 5 | +4.98459E+00 | +3.27538E+00 | +2.52404E+00 | +1.79060E+00 | +1.19810E+00 | +8.47742E-01 | +2.39865E+01 | +6.87001E+00 | +24.81 |
| 22 | 01/26/2026 09:39:04 | R6418-01 | 5 | +4.98501E+00 | +3.27523E+00 | +2.52407E+00 | +1.79046E+00 | +1.19823E+00 | +8.47870E-01 | +2.39871E+01 | +6.86680E+00 | +25.49 |
| 23 | 01/26/2026 09:39:14 | R6418-01 | 5 | +4.98459E+00 | +3.27548E+00 | +2.52396E+00 | +1.79042E+00 | +1.19820E+00 | +8.47764E-01 | +2.39877E+01 | +6.86549E+00 | +25.27 |
| 24 | 01/26/2026 09:39:24 | R6418-01 | 5 | +4.98536E+00 | +3.27558E+00 | +2.52422E+00 | +1.79060E+00 | +1.19819E+00 | +8.47752E-01 | +2.39862E+01 | +6.86821E+00 | +25.43 |
| 25 | 01/26/2026 09:39:34 | R6418-01 | 5 | +4.98434E+00 | +3.27534E+00 | +2.52375E+00 | +1.79055E+00 | +1.19810E+00 | +8.47702E-01 | +2.39868E+01 | +6.86540E+00 | +24.98 |
| 26 | 01/26/2026 09:41:54 | R6418-01 | 6 | +4.97361E+00 | +3.26601E+00 | +2.52132E+00 | +1.78669E+00 | +1.19396E+00 | +8.43567E-01 | +2.39923E+01 | +1.39125E+01 | +25.52 |
| 27 | 01/26/2026 09:42:04 | R6418-01 | 6 | +4.97259E+00 | +3.26629E+00 | +2.52073E+00 | +1.78673E+00 | +1.19408E+00 | +8.43476E-01 | +2.39938E+01 | +1.39061E+01 | +25.66 |
| 28 | 01/26/2026 09:42:14 | R6418-01 | 6 | +4.97332E+00 | +3.26625E+00 | +2.52087E+00 | +1.78683E+00 | +1.19397E+00 | +8.43559E-01 | +2.39961E+01 | +1.39147E+01 | +25.47 |
| 29 | 01/26/2026 09:42:24 | R6418-01 | 6 | +4.97279E+00 | +3.26648E+00 | +2.52066E+00 | +1.78677E+00 | +1.19391E+00 | +8.43718E-01 | +2.39956E+01 | +1.39060E+01 | +25.35 |
| 30 | 01/26/2026 09:42:34 | R6418-01 | 6 | +4.97198E+00 | +3.26651E+00 | +2.52128E+00 | +1.78668E+00 | +1.19406E+00 | +8.43620E-01 | +2.39922E+01 | +1.39105E+01 | +25.74 |
| 31 | 01/26/2026 09:44:54 | R6418-01 | 7 | +4.99540E+00 | +3.28285E+00 | +2.52633E+00 | +1.79373E+00 | +1.20162E+00 | +8.51258E-01 | +2.99808E+01 | +1.32043E+00 | +25.22 |
| 32 | 01/26/2026 09:45:04 | R6418-01 | 7 | +4.99518E+00 | +3.28281E+00 | +2.52664E+00 | +1.79389E+00 | +1.20172E+00 | +8.51216E-01 | +2.99807E+01 | +1.32049E+00 | +25.58 |
| 33 | 01/26/2026 09:45:14 | R6418-01 | 7 | +4.99494E+00 | +3.28300E+00 | +2.52651E+00 | +1.79361E+00 | +1.20164E+00 | +8.51260E-01 | +2.99830E+01 | +1.31948E+00 | +25.58 |
| 34 | 01/26/2026 09:45:24 | R6418-01 | 7 | +4.99533E+00 | +3.28299E+00 | +2.52688E+00 | +1.79370E+00 | +1.20170E+00 | +8.51267E-01 | +2.99825E+01 | +1.32029E+00 | +25.09 |
| 35 | 01/26/2026 09:45:34 | R6418-01 | 7 | +4.99555E+00 | +3.28277E+00 | +2.52667E+00 | +1.79357E+00 | +1.20176E+00 | +8.51315E-01 | +2.99842E+01 | +1.32032E+00 | +25.01 |
| 36 | 01/26/2026 09:47:54 | R6418-01 | 8 | +4.98529E+00 | +3.27553E+00 | +2.52449E+00 | +1.79076E+00 | +1.19834E+00 | +8.47908E-01 | +2.99839E+01 | +5.52839E+00 | +25.18 |
| 37 | 01/26/2026 09:48:04 | R6418-01 | 8 | +4.98563E+00 | +3.27583E+00 | +2.52440E+00 | +1.79088E+00 | +1.19823E+00 | +8.47846E-01 | +2.99855E+01 | +5.52741E+00 | +25.27 |
| 38 | 01/26/2026 09:48:14 | R6418-01 | 8 | +4.98581E+00 | +3.27600E+00 | +2.52449E+00 | +1.79075E+00 | +1.19833E+00 | +8.47943E-01 | +2.99847E+01 | +5.53114E+00 | +25.73 |
| 39 | 01/26/2026 09:48:24 | R6418-01 | 8 | +4.98533E+00 | +3.27561E+00 | +2.52429E+00 | +1.79082E+00 | +1.19839E+00 | +8.47889E-01 | +2.99861E+01 | +5.52686E+00 | +25.19 |
| 40 | 01/26/2026 09:48:34 | R6418-01 | 8 | +4.98551E+00 | +3.27553E+00 | +2.52406E+00 | +1.79059E+00 | +1.19827E+00 | +8.47869E-01 | +2.99838E+01 | +5.53091E+00 | +25.82 |
| 41 | 01/26/2026 09:50:54 | R6418-01 | 9 | +4.97390E+00 | +3.26681E+00 | +2.52110E+00 | +1.78696E+00 | +1.19406E+00 | +8.43725E-01 | +2.99874E+01 | +1.11704E+01 | +25.54 |
| 42 | 01/26/2026 09:51:04 | R6418-01 | 9 | +4.97275E+00 | +3.26693E+00 | +2.52157E+00 | +1.78689E+00 | +1.19423E+00 | +8.43573E-01 | +2.99895E+01 | +1.11571E+01 | +25.52 |
| 43 | 01/26/2026 09:51:14 | R6418-01 | 9 | +4.97283E+00 | +3.26615E+00 | +2.52137E+00 | +1.78728E+00 | +1.19410E+00 | +8.43728E-01 | +2.99893E+01 | +1.11631E+01 | +25.55 |
| 44 | 01/26/2026 09:51:24 | R6418-01 | 9 | +4.97403E+00 | +3.26646E+00 | +2.52140E+00 | +1.78703E+00 | +1.19403E+00 | +8.43775E-01 | +2.99920E+01 | +1.11603E+01 | +25.83 |
| 45 | 01/26/2026 09:51:34 | R6418-01 | 9 | +4.97347E+00 | +3.26671E+00 | +2.52156E+00 | +1.78702E+00 | +1.19417E+00 | +8.43769E-01 | +2.99910E+01 | +1.11685E+01 | +25.05 |
| 46 | 01/26/2026 10:16:51 | R6418-02 | 1 | +4.99430E+00 | +3.28184E+00 | +2.52601E+00 | +1.79324E+00 | +1.20149E+00 | +8.50930E-01 | +1.67823E+01 | +2.21177E+00 | +25.53 |
| 47 | 01/26/2026 10:17:01 | R6418-02 | 1 | +4.99390E+00 | +3.28197E+00 | +2.52608E+00 | +1.79322E+00 | +1.20143E+00 | +8.51009E-01 | +1.67813E+01 | +2.21193E+00 | +25.49 |
| 48 | 01/26/2026 10:17:11 | R6418-02 | 1 | +4.99453E+00 | +3.28196E+00 | +2.52609E+00 | +1.79345E+00 | +1.20121E+00 | +8.50911E-01 | +1.67805E+01 | +2.21186E+00 | +26.01 |
| 49 | 01/26/2026 10:17:21 | R6418-02 | 1 | +4.99387E+00 | +3.28235E+00 | +2.52600E+00 | +1.79296E+00 | +1.20119E+00 | +8.51076E-01 | +1.67826E+01 | +2.21081E+00 | +25.68 |
| 50 | 01/26/2026 10:17:31 | R6418-02 | 1 | +4.99320E+00 | +3.28234E+00 | +2.52629E+00 | +1.79317E+00 | +1.20130E+00 | +8.51065E-01 | +1.67807E+01 | +2.21272E+00 | +25.10 |
| 51 | 01/26/2026 10:19:51 | R6418-02 | 2 | +4.98417E+00 | +3.27478E+00 | +2.52348E+00 | +1.79029E+00 | +1.19787E+00 | +8.47638E-01 | +1.67943E+01 | +9.74591E+00 | +25.09 |
| 52 | 01/26/2026 10:20:01 | R6418-02 | 2 | +4.98473E+00 | +3.27480E+00 | +2.52344E+00 | +1.79044E+00 | +1.19817E+00 | +8.47644E-01 | +1.67935E+01 | +9.74333E+00 | +25.23 |
| 53 | 01/26/2026 10:20:11 | R6418-02 | 2 | +4.98402E+00 | +3.27523E+00 | +2.52371E+00 | +1.79028E+00 | +1.19806E+00 | +8.47651E-01 | +1.67961E+01 | +9.74670E+00 | +25.31 |
| 54 | 01/26/2026 10:20:21 | R6418-02 | 2 | +4.98417E+00 | +3.27543E+00 | +2.52371E+00 | +1.79024E+00 | +1.19820E+00 | +8.47655E-01 | +1.67932E+01 | +9.74590E+00 | +25.18 |

… (1,461 more rows in the original file)

## TP6418\_run\_log.xlsx

[Open the file](inputs/TP6418_run_log.xlsx) · Excel workbook, 10 KB

**Sheet: Runs**

| TP-6418 run log - CPB-640 DVT2 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run | Start | Bench | Unit S/N | Chamber set (C) | Operator | Disposition | Notes |
| R6418-01 | 2026-01-26 07:48 | A | 2535-0004 | 25 | H. Ortega | Correlation | DVT1 unit, bench check against DVT1 data. Steps 1-9 only. Agrees within bench uncertainty. Not part of the DVT2 population. |
| R6418-02 | 2026-01-26 08:38 | B | 2535-0004 | 25 | D. Castillo | Correlation | DVT1 unit, bench check against DVT1 data. Steps 1-9 only. Agrees within bench uncertainty. Not part of the DVT2 population. |
| R6418-03 | 2026-01-26 11:49 | A | 2602-0011 | 25 | H. Ortega | Valid |   |
| R6418-04 | 2026-01-26 12:39 | B | 2602-0016 | 25 | D. Castillo | Valid |   |
| R6418-05 | 2026-01-27 07:40 | A | 2602-0012 | 25 | H. Ortega | Valid |   |
| R6418-06 | 2026-01-27 08:49 | B | 2602-0017 | 25 | D. Castillo | Valid |   |
| R6418-07 | 2026-01-27 11:49 | A | 2602-0013 | 25 | H. Ortega | Valid | CH103 overload on one scan, step 4. Clip reseated. |
| R6418-08 | 2026-01-27 12:40 | B | 2602-0018 | 25 | D. Castillo | Valid |   |
| R6418-09 | 2026-01-28 07:45 | A | 2602-0014 | 25 | H. Ortega | Valid |   |
| R6418-10 | 2026-01-28 08:45 | B | 2602-0019 | 25 | D. Castillo | Valid |   |
| R6418-11 | 2026-01-28 11:46 | A | 2602-0015 | 25 | H. Ortega | Valid |   |
| R6418-12 | 2026-01-28 12:47 | B | 2602-0020 | 25 | D. Castillo | Valid |   |
| R6418-13 | 2026-01-29 07:47 | A | 2602-0011 | 70 | H. Ortega | Valid |   |
| R6418-14 | 2026-01-29 08:40 | B | 2602-0016 | 70 | D. Castillo | Valid | CH101 overload on last scan of step 2. |
| R6418-15 | 2026-01-29 11:43 | A | 2602-0012 | 70 | H. Ortega | Valid |   |
| R6418-16 | 2026-01-29 12:41 | B | 2602-0017 | 70 | D. Castillo | Valid |   |
| R6418-17 | 2026-01-30 07:51 | A | 2602-0013 | 70 | H. Ortega | Valid |   |
| R6418-18 | 2026-01-30 08:43 | B | 2602-0018 | 70 | D. Castillo | Void | Load bank channel for 0V85\_CORE tripped at step 6, run stopped. Repeated as R6418-34. |
| R6418-19 | 2026-01-30 11:40 | A | 2602-0014 | 70 | H. Ortega | Valid |   |
| R6418-20 | 2026-01-30 12:41 | B | 2602-0019 | 70 | D. Castillo | Valid |   |
| R6418-21 | 2026-02-02 07:43 | A | 2602-0015 | 70 | H. Ortega | Valid |   |
| R6418-22 | 2026-02-02 08:49 | B | 2602-0020 | 70 | D. Castillo | Valid |   |
| R6418-23 | 2026-02-02 11:44 | A | 2602-0011 | -40 | H. Ortega | Valid |   |
| R6418-24 | 2026-02-02 12:40 | B | 2602-0016 | -40 | D. Castillo | Valid | CH105 overload on first two scans of step 7. Clip reseated. |
| R6418-25 | 2026-02-03 07:46 | A | 2602-0012 | -40 | H. Ortega | Void | Chamber alarm, air held at -31 C. Found after the run finished. Repeated as R6418-33. |
| R6418-26 | 2026-02-03 08:48 | B | 2602-0017 | -40 | D. Castillo | Valid |   |
| R6418-27 | 2026-02-03 11:44 | A | 2602-0013 | -40 | H. Ortega | Valid |   |
| R6418-28 | 2026-02-03 12:47 | B | 2602-0018 | -40 | D. Castillo | Valid |   |
| R6418-29 | 2026-02-04 07:41 | A | 2602-0014 | -40 | H. Ortega | Valid |   |
| R6418-30 | 2026-02-04 08:48 | B | 2602-0019 | -40 | D. Castillo | Valid |   |
| R6418-31 | 2026-02-04 11:40 | A | 2602-0015 | -40 | H. Ortega | Valid |   |
| R6418-32 | 2026-02-04 12:39 | B | 2602-0020 | -40 | D. Castillo | Valid |   |
| R6418-33 | 2026-02-05 07:40 | A | 2602-0012 | -40 | H. Ortega | Valid | Repeat of R6418-25. |
| R6418-34 | 2026-02-05 08:42 | B | 2602-0018 | 70 | D. Castillo | Valid | Repeat of R6418-18. |

**Sheet: Units**

| Unit S/N | Build | Board rev | ECOs fitted | Notes |
|---|---|---|---|---|
| 2602-0011 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0012 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0013 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0014 | DVT2 | C | 20418, 20419, 20420 | J9 latch replaced at incoming. |
| 2602-0015 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0016 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0017 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0018 | DVT2 | C | 20418, 20419, 20420 | Conformal coat touch-up, bottom side. |
| 2602-0019 | DVT2 | C | 20418, 20419, 20420 |   |
| 2602-0020 | DVT2 | C | 20418, 20419, 20420 |   |
| 2535-0004 | DVT1 | B | None | Bench correlation unit. |

**Sheet: Equipment**

| Bench | Item | Asset | Cal due | Value / setting |
|---|---|---|---|---|
| A | DAQ mainframe, 20-channel mux | LAB-2231 | 2026-08-14 |   |
| A | Input current shunt (CH108) | LAB-1187 | 2026-06-30 | 10.02 mohm |
| A | Electronic load, 6 modules | LAB-2075 | 2026-05-22 |   |
| A | Thermal chamber | LAB-0932 | 2026-10-09 |   |
| B | DAQ mainframe, 20-channel mux | LAB-2240 | 2026-09-18 |   |
| B | Input current shunt (CH108) | LAB-1191 | 2026-06-30 | 9.97 mohm |
| B | Electronic load, 6 modules | LAB-2081 | 2026-05-22 |   |
| B | Thermal chamber | LAB-0940 | 2026-11-20 |   |
| A/B | Mixed-signal oscilloscope, 16 ch | LAB-2310 | 2026-07-24 | Shared, on cart |

**Sheet: ECOs**

| ECO | DVT1 item | Change, board rev B to C | Released |
|---|---|---|---|
| ECO-20418 | OI-2 | 0V85\_CORE: add C412, C413, 330 uF polymer each, in parallel with existing output bank. | 2025-11-06 |
| ECO-20419 | OI-1 | 3V3\_IO: C318 changed from 220 uF to 330 uF, aluminium electrolytic, same series and case. | 2025-11-06 |
| ECO-20420 | OI-3 | 1V2\_DDR: enable delay capacitor C507 changed from 22 nF to 33 nF. | 2025-11-13 |

## TP6418\_scope\_loadstep.csv

[Open the file](inputs/TP6418_scope_loadstep.csv) · CSV table, 6 KB

| # Scope measurement export | load step 25-75-25 % at 10 A/us |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Vpre = DC level before the step | Vmin and Vmax = extremes in the capture |   |   |   |   |   |
| # Units | V |   |   |   |   |   |
| Time | Run | Step | Source | Vpre | Vmin | Vmax |
| 01/26/2026 13:54:48 | R6418-03 | 10 | 3V3\_IO | 3.3044 | 3.2546 | 3.3478 |
| 01/26/2026 13:55:13 | R6418-03 | 10 | 1V2\_DDR | 1.1979 | 1.1770 | 1.2164 |
| 01/26/2026 13:55:38 | R6418-03 | 10 | 0V85\_CORE | 0.8511 | 0.8353 | 0.8625 |
| 01/26/2026 14:44:45 | R6418-04 | 10 | 3V3\_IO | 3.2954 | 3.2464 | 3.3382 |
| 01/26/2026 14:45:10 | R6418-04 | 10 | 1V2\_DDR | 1.2067 | 1.1855 | 1.2255 |
| 01/26/2026 14:45:35 | R6418-04 | 10 | 0V85\_CORE | 0.8477 | 0.8330 | 0.8594 |
| 01/27/2026 09:45:42 | R6418-05 | 10 | 3V3\_IO | 3.3116 | 3.2615 | 3.3606 |
| 01/27/2026 09:46:07 | R6418-05 | 10 | 1V2\_DDR | 1.1982 | 1.1773 | 1.2154 |
| 01/27/2026 09:46:32 | R6418-05 | 10 | 0V85\_CORE | 0.8502 | 0.8354 | 0.8616 |
| 01/27/2026 10:54:39 | R6418-06 | 10 | 3V3\_IO | 3.2912 | 3.2375 | 3.3370 |
| 01/27/2026 10:55:04 | R6418-06 | 10 | 1V2\_DDR | 1.2017 | 1.1800 | 1.2211 |
| 01/27/2026 10:55:29 | R6418-06 | 10 | 0V85\_CORE | 0.8500 | 0.8353 | 0.8622 |
| 01/27/2026 13:54:36 | R6418-07 | 10 | 3V3\_IO | 3.3208 | 3.2681 | 3.3629 |
| 01/27/2026 13:55:01 | R6418-07 | 10 | 1V2\_DDR | 1.1913 | 1.1708 | 1.2102 |
| 01/27/2026 13:55:26 | R6418-07 | 10 | 0V85\_CORE | 0.8501 | 0.8341 | 0.8615 |
| 01/27/2026 14:45:33 | R6418-08 | 10 | 3V3\_IO | 3.2830 | 3.2293 | 3.3294 |
| 01/27/2026 14:45:58 | R6418-08 | 10 | 1V2\_DDR | 1.2070 | 1.1845 | 1.2247 |
| 01/27/2026 14:46:23 | R6418-08 | 10 | 0V85\_CORE | 0.8426 | 0.8273 | 0.8535 |
| 01/28/2026 09:50:30 | R6418-09 | 10 | 3V3\_IO | 3.3085 | 3.2532 | 3.3532 |
| 01/28/2026 09:50:55 | R6418-09 | 10 | 1V2\_DDR | 1.2033 | 1.1809 | 1.2213 |
| 01/28/2026 09:51:20 | R6418-09 | 10 | 0V85\_CORE | 0.8510 | 0.8350 | 0.8621 |
| 01/28/2026 10:50:27 | R6418-10 | 10 | 3V3\_IO | 3.2885 | 3.2394 | 3.3323 |
| 01/28/2026 10:50:52 | R6418-10 | 10 | 1V2\_DDR | 1.2082 | 1.1850 | 1.2277 |
| 01/28/2026 10:51:17 | R6418-10 | 10 | 0V85\_CORE | 0.8445 | 0.8282 | 0.8554 |
| 01/28/2026 13:51:24 | R6418-11 | 10 | 3V3\_IO | 3.3153 | 3.2624 | 3.3594 |
| 01/28/2026 13:51:49 | R6418-11 | 10 | 1V2\_DDR | 1.2047 | 1.1837 | 1.2223 |
| 01/28/2026 13:52:14 | R6418-11 | 10 | 0V85\_CORE | 0.8437 | 0.8296 | 0.8544 |
| 01/28/2026 14:52:21 | R6418-12 | 10 | 3V3\_IO | 3.2962 | 3.2429 | 3.3406 |
| 01/28/2026 14:52:46 | R6418-12 | 10 | 1V2\_DDR | 1.1999 | 1.1796 | 1.2197 |
| 01/28/2026 14:53:11 | R6418-12 | 10 | 0V85\_CORE | 0.8531 | 0.8384 | 0.8639 |
| 01/29/2026 09:52:18 | R6418-13 | 10 | 3V3\_IO | 3.3073 | 3.2553 | 3.3526 |
| 01/29/2026 09:52:43 | R6418-13 | 10 | 1V2\_DDR | 1.1959 | 1.1744 | 1.2152 |
| 01/29/2026 09:53:08 | R6418-13 | 10 | 0V85\_CORE | 0.8486 | 0.8319 | 0.8606 |
| 01/29/2026 10:45:55 | R6418-14 | 10 | 3V3\_IO | 3.2983 | 3.2468 | 3.3415 |
| 01/29/2026 10:46:20 | R6418-14 | 10 | 1V2\_DDR | 1.2047 | 1.1823 | 1.2242 |
| 01/29/2026 10:46:45 | R6418-14 | 10 | 0V85\_CORE | 0.8452 | 0.8300 | 0.8576 |
| 01/29/2026 13:48:52 | R6418-15 | 10 | 3V3\_IO | 3.3146 | 3.2618 | 3.3651 |
| 01/29/2026 13:49:17 | R6418-15 | 10 | 1V2\_DDR | 1.1962 | 1.1745 | 1.2139 |
| 01/29/2026 13:49:42 | R6418-15 | 10 | 0V85\_CORE | 0.8478 | 0.8322 | 0.8594 |
| 01/29/2026 14:46:49 | R6418-16 | 10 | 3V3\_IO | 3.2942 | 3.2376 | 3.3422 |
| 01/29/2026 14:47:14 | R6418-16 | 10 | 1V2\_DDR | 1.1997 | 1.1771 | 1.2196 |
| 01/29/2026 14:47:39 | R6418-16 | 10 | 0V85\_CORE | 0.8475 | 0.8324 | 0.8601 |
| 01/30/2026 09:56:46 | R6418-17 | 10 | 3V3\_IO | 3.3237 | 3.2687 | 3.3680 |
| 01/30/2026 09:57:11 | R6418-17 | 10 | 1V2\_DDR | 1.1894 | 1.1676 | 1.2089 |
| 01/30/2026 09:57:36 | R6418-17 | 10 | 0V85\_CORE | 0.8477 | 0.8311 | 0.8597 |
| 01/30/2026 13:45:40 | R6418-19 | 10 | 3V3\_IO | 3.3114 | 3.2539 | 3.3578 |
| 01/30/2026 13:46:05 | R6418-19 | 10 | 1V2\_DDR | 1.2014 | 1.1776 | 1.2199 |
| 01/30/2026 13:46:30 | R6418-19 | 10 | 0V85\_CORE | 0.8486 | 0.8323 | 0.8600 |
| 01/30/2026 14:46:37 | R6418-20 | 10 | 3V3\_IO | 3.2914 | 3.2398 | 3.3376 |
| 01/30/2026 14:47:02 | R6418-20 | 10 | 1V2\_DDR | 1.2062 | 1.1824 | 1.2261 |
| 01/30/2026 14:47:27 | R6418-20 | 10 | 0V85\_CORE | 0.8420 | 0.8250 | 0.8533 |
| 02/02/2026 09:48:34 | R6418-21 | 10 | 3V3\_IO | 3.3183 | 3.2640 | 3.3644 |
| 02/02/2026 09:48:59 | R6418-21 | 10 | 1V2\_DDR | 1.2027 | 1.1807 | 1.2213 |
| 02/02/2026 09:49:24 | R6418-21 | 10 | 0V85\_CORE | 0.8412 | 0.8265 | 0.8523 |
| 02/02/2026 10:54:31 | R6418-22 | 10 | 3V3\_IO | 3.2992 | 3.2435 | 3.3451 |
| 02/02/2026 10:54:56 | R6418-22 | 10 | 1V2\_DDR | 1.1979 | 1.1767 | 1.2185 |

… (37 more rows in the original file)

## TP6418\_scope\_powerup.csv

[Open the file](inputs/TP6418_scope_powerup.csv) · CSV table, 19 KB

| # Scope measurement export | 16-channel capture | power-up |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # t = 0 at VIN crossing 14.4 V |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Units | s |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Run | Step | 5V0\_SYS\_t10 | 5V0\_SYS\_t90 | 0V85\_CORE\_t10 | 0V85\_CORE\_t90 | 1V8\_AUX\_t10 | 1V8\_AUX\_t90 | 2V5\_VPP\_t10 | 2V5\_VPP\_t90 | 1V2\_DDR\_t10 | 1V2\_DDR\_t90 | 3V3\_IO\_t10 | 3V3\_IO\_t90 | PGOOD |
| 01/26/2026 13:57:48 | R6418-03 | 11 | 5.06023E-03 | 7.25325E-03 | 9.00518E-03 | 1.19982E-02 | 1.30176E-02 | 1.45145E-02 | 1.60735E-02 | 1.72807E-02 | 1.89587E-02 | 2.04572E-02 | 2.22671E-02 | 2.43057E-02 | 2.51771E-02 |
| 01/26/2026 14:00:48 | R6418-03 | 12 | 5.00388E-03 | 7.18834E-03 | 8.99662E-03 | 1.19632E-02 | 1.29916E-02 | 1.44854E-02 | 1.60563E-02 | 1.72498E-02 | 1.89342E-02 | 2.04133E-02 | 2.22447E-02 | 2.42682E-02 | 2.51114E-02 |
| 01/26/2026 14:03:48 | R6418-03 | 13 | 4.91420E-03 | 7.08430E-03 | 8.98821E-03 | 1.19109E-02 | 1.29871E-02 | 1.44589E-02 | 1.60482E-02 | 1.72399E-02 | 1.89219E-02 | 2.03836E-02 | 2.22291E-02 | 2.42436E-02 | 2.50195E-02 |
| 01/26/2026 14:47:45 | R6418-04 | 11 | 5.07123E-03 | 7.30414E-03 | 9.08938E-03 | 1.21339E-02 | 1.29895E-02 | 1.44740E-02 | 1.62056E-02 | 1.74125E-02 | 1.89922E-02 | 2.05557E-02 | 2.22676E-02 | 2.43497E-02 | 2.51091E-02 |
| 01/26/2026 14:50:45 | R6418-04 | 12 | 4.97716E-03 | 7.18467E-03 | 9.09904E-03 | 1.21111E-02 | 1.29751E-02 | 1.44512E-02 | 1.61947E-02 | 1.73932E-02 | 1.89824E-02 | 2.05262E-02 | 2.22740E-02 | 2.43407E-02 | 2.51799E-02 |
| 01/26/2026 14:53:45 | R6418-04 | 13 | 4.89778E-03 | 7.09018E-03 | 9.07373E-03 | 1.20879E-02 | 1.29585E-02 | 1.44237E-02 | 1.61759E-02 | 1.73590E-02 | 1.89730E-02 | 2.05142E-02 | 2.22443E-02 | 2.42872E-02 | 2.51101E-02 |
| 01/27/2026 09:48:42 | R6418-05 | 11 | 5.11777E-03 | 7.31359E-03 | 8.95131E-03 | 1.20315E-02 | 1.29980E-02 | 1.45361E-02 | 1.61125E-02 | 1.73209E-02 | 1.89884E-02 | 2.04968E-02 | 2.23605E-02 | 2.44114E-02 | 2.52314E-02 |
| 01/27/2026 09:51:42 | R6418-05 | 12 | 5.03554E-03 | 7.20454E-03 | 8.94679E-03 | 1.19963E-02 | 1.29797E-02 | 1.45116E-02 | 1.60864E-02 | 1.72808E-02 | 1.89882E-02 | 2.04867E-02 | 2.23213E-02 | 2.43541E-02 | 2.52240E-02 |
| 01/27/2026 09:54:42 | R6418-05 | 13 | 4.95456E-03 | 7.11268E-03 | 8.92794E-03 | 1.19543E-02 | 1.29635E-02 | 1.44790E-02 | 1.60791E-02 | 1.72602E-02 | 1.89655E-02 | 2.04468E-02 | 2.23084E-02 | 2.43259E-02 | 2.51819E-02 |
| 01/27/2026 10:57:39 | R6418-06 | 11 | 5.16436E-03 | 7.45839E-03 | 9.04412E-03 | 1.19980E-02 | 1.30671E-02 | 1.45666E-02 | 1.61277E-02 | 1.73168E-02 | 1.89308E-02 | 2.04255E-02 | 2.23361E-02 | 2.43654E-02 | 2.51329E-02 |
| 01/27/2026 11:00:39 | R6418-06 | 12 | 5.08253E-03 | 7.36013E-03 | 9.02515E-03 | 1.19702E-02 | 1.30438E-02 | 1.45265E-02 | 1.61295E-02 | 1.73089E-02 | 1.89059E-02 | 2.03857E-02 | 2.23150E-02 | 2.43415E-02 | 2.51502E-02 |
| 01/27/2026 11:03:39 | R6418-06 | 13 | 5.00033E-03 | 7.25367E-03 | 9.00272E-03 | 1.19056E-02 | 1.30400E-02 | 1.45160E-02 | 1.60991E-02 | 1.72754E-02 | 1.89153E-02 | 2.03892E-02 | 2.23235E-02 | 2.43281E-02 | 2.51302E-02 |
| 01/27/2026 13:57:36 | R6418-07 | 11 | 5.12820E-03 | 7.31019E-03 | 8.96708E-03 | 1.19645E-02 | 1.29985E-02 | 1.45061E-02 | 1.60616E-02 | 1.72630E-02 | 1.89181E-02 | 2.04266E-02 | 2.23048E-02 | 2.43308E-02 | 2.51629E-02 |
| 01/27/2026 14:00:36 | R6418-07 | 12 | 5.02892E-03 | 7.18958E-03 | 8.96375E-03 | 1.19477E-02 | 1.29859E-02 | 1.44810E-02 | 1.60502E-02 | 1.72484E-02 | 1.89167E-02 | 2.04093E-02 | 2.22774E-02 | 2.42801E-02 | 2.51477E-02 |
| 01/27/2026 14:03:36 | R6418-07 | 13 | 4.95950E-03 | 7.07918E-03 | 8.94501E-03 | 1.19053E-02 | 1.29742E-02 | 1.44523E-02 | 1.60306E-02 | 1.72141E-02 | 1.88954E-02 | 2.03860E-02 | 2.22669E-02 | 2.42530E-02 | 2.50925E-02 |
| 01/27/2026 14:48:33 | R6418-08 | 11 | 5.02840E-03 | 7.21600E-03 | 9.03771E-03 | 1.21129E-02 | 1.30600E-02 | 1.45901E-02 | 1.61416E-02 | 1.73402E-02 | 1.89786E-02 | 2.05202E-02 | 2.23645E-02 | 2.44455E-02 | 2.52888E-02 |
| 01/27/2026 14:51:33 | R6418-08 | 12 | 4.94211E-03 | 7.13051E-03 | 9.02140E-03 | 1.20655E-02 | 1.30467E-02 | 1.45728E-02 | 1.61273E-02 | 1.73078E-02 | 1.89711E-02 | 2.05101E-02 | 2.23537E-02 | 2.43988E-02 | 2.52460E-02 |
| 01/27/2026 14:54:33 | R6418-08 | 13 | 4.86265E-03 | 7.03766E-03 | 9.00036E-03 | 1.20160E-02 | 1.30085E-02 | 1.45195E-02 | 1.61030E-02 | 1.72792E-02 | 1.89561E-02 | 2.04830E-02 | 2.23443E-02 | 2.43779E-02 | 2.51885E-02 |
| 01/28/2026 09:53:30 | R6418-09 | 11 | 5.04866E-03 | 7.31231E-03 | 9.00113E-03 | 1.19287E-02 | 1.31048E-02 | 1.45683E-02 | 1.61697E-02 | 1.73951E-02 | 1.88713E-02 | 2.03666E-02 | 2.23858E-02 | 2.44807E-02 | 2.53296E-02 |
| 01/28/2026 09:56:30 | R6418-09 | 12 | 4.94663E-03 | 7.18571E-03 | 8.99962E-03 | 1.18991E-02 | 1.31040E-02 | 1.45539E-02 | 1.61417E-02 | 1.73590E-02 | 1.88561E-02 | 2.03438E-02 | 2.23625E-02 | 2.44354E-02 | 2.52675E-02 |
| 01/28/2026 09:59:30 | R6418-09 | 13 | 4.88067E-03 | 7.10478E-03 | 8.97476E-03 | 1.18452E-02 | 1.31036E-02 | 1.45483E-02 | 1.61307E-02 | 1.73422E-02 | 1.88409E-02 | 2.03176E-02 | 2.23557E-02 | 2.44249E-02 | 2.51656E-02 |
| 01/28/2026 10:53:27 | R6418-10 | 11 | 5.08044E-03 | 7.32376E-03 | 8.98394E-03 | 1.20349E-02 | 1.30227E-02 | 1.45338E-02 | 1.60819E-02 | 1.72906E-02 | 1.89974E-02 | 2.05249E-02 | 2.22556E-02 | 2.43000E-02 | 2.51313E-02 |
| 01/28/2026 10:56:27 | R6418-10 | 12 | 4.99982E-03 | 7.23174E-03 | 8.97142E-03 | 1.19768E-02 | 1.30065E-02 | 1.45150E-02 | 1.60760E-02 | 1.72748E-02 | 1.89929E-02 | 2.04999E-02 | 2.22427E-02 | 2.42641E-02 | 2.51388E-02 |
| 01/28/2026 10:59:27 | R6418-10 | 13 | 4.91622E-03 | 7.12808E-03 | 8.94935E-03 | 1.19519E-02 | 1.29916E-02 | 1.44884E-02 | 1.60542E-02 | 1.72500E-02 | 1.89714E-02 | 2.04652E-02 | 2.22299E-02 | 2.42467E-02 | 2.50936E-02 |
| 01/28/2026 13:54:24 | R6418-11 | 11 | 5.04965E-03 | 7.25631E-03 | 8.97816E-03 | 1.19079E-02 | 1.30002E-02 | 1.45233E-02 | 1.61104E-02 | 1.72991E-02 | 1.89938E-02 | 2.05008E-02 | 2.23457E-02 | 2.44291E-02 | 2.52115E-02 |
| 01/28/2026 13:57:24 | R6418-11 | 12 | 4.97367E-03 | 7.16712E-03 | 8.96364E-03 | 1.18568E-02 | 1.29854E-02 | 1.44898E-02 | 1.60891E-02 | 1.72695E-02 | 1.89822E-02 | 2.04681E-02 | 2.23292E-02 | 2.43892E-02 | 2.51959E-02 |
| 01/28/2026 14:00:24 | R6418-11 | 13 | 4.88614E-03 | 7.06420E-03 | 8.95215E-03 | 1.18289E-02 | 1.29671E-02 | 1.44667E-02 | 1.60982E-02 | 1.72776E-02 | 1.89607E-02 | 2.04401E-02 | 2.23195E-02 | 2.43651E-02 | 2.51967E-02 |
| 01/28/2026 14:55:21 | R6418-12 | 11 | 5.10474E-03 | 7.28322E-03 | 9.07938E-03 | 1.20755E-02 | 1.30854E-02 | 1.46457E-02 | 1.60778E-02 | 1.73396E-02 | 1.90233E-02 | 2.05047E-02 | 2.22717E-02 | 2.44109E-02 | 2.51770E-02 |
| 01/28/2026 14:58:21 | R6418-12 | 12 | 5.04725E-03 | 7.19661E-03 | 9.06437E-03 | 1.20433E-02 | 1.30670E-02 | 1.46073E-02 | 1.60615E-02 | 1.73220E-02 | 1.89805E-02 | 2.04411E-02 | 2.22669E-02 | 2.43954E-02 | 2.52222E-02 |
| 01/28/2026 15:01:21 | R6418-12 | 13 | 4.95171E-03 | 7.09512E-03 | 9.02886E-03 | 1.19817E-02 | 1.30494E-02 | 1.45790E-02 | 1.60587E-02 | 1.73068E-02 | 1.89760E-02 | 2.04283E-02 | 2.22534E-02 | 2.43548E-02 | 2.51680E-02 |
| 01/29/2026 09:55:18 | R6418-13 | 11 | 5.07134E-03 | 7.20598E-03 | 9.02916E-03 | 1.19246E-02 | 1.30241E-02 | 1.44752E-02 | 1.60789E-02 | 1.72494E-02 | 1.89379E-02 | 2.03759E-02 | 2.22665E-02 | 2.42402E-02 | 2.50447E-02 |
| 01/29/2026 09:58:18 | R6418-13 | 12 | 5.00356E-03 | 7.11323E-03 | 9.00579E-03 | 1.18786E-02 | 1.30028E-02 | 1.44525E-02 | 1.60519E-02 | 1.72100E-02 | 1.89402E-02 | 2.03688E-02 | 2.22588E-02 | 2.42249E-02 | 2.50400E-02 |
| 01/29/2026 10:01:18 | R6418-13 | 13 | 4.92410E-03 | 7.01926E-03 | 8.97429E-03 | 1.17990E-02 | 1.29875E-02 | 1.44147E-02 | 1.60521E-02 | 1.72023E-02 | 1.89257E-02 | 2.03500E-02 | 2.22324E-02 | 2.41820E-02 | 2.49904E-02 |
| 01/29/2026 10:48:55 | R6418-14 | 11 | 5.05193E-03 | 7.20274E-03 | 9.10064E-03 | 1.20578E-02 | 1.29996E-02 | 1.44329E-02 | 1.62106E-02 | 1.73813E-02 | 1.90005E-02 | 2.05139E-02 | 2.22823E-02 | 2.43093E-02 | 2.51061E-02 |
| 01/29/2026 10:51:55 | R6418-14 | 12 | 4.97590E-03 | 7.12445E-03 | 9.09046E-03 | 1.20153E-02 | 1.29836E-02 | 1.44058E-02 | 1.61866E-02 | 1.73378E-02 | 1.90001E-02 | 2.04999E-02 | 2.22762E-02 | 2.42710E-02 | 2.51245E-02 |
| 01/29/2026 10:54:55 | R6418-14 | 13 | 4.89226E-03 | 7.01759E-03 | 9.07007E-03 | 1.19725E-02 | 1.29792E-02 | 1.43985E-02 | 1.61851E-02 | 1.73316E-02 | 1.89706E-02 | 2.04632E-02 | 2.22497E-02 | 2.42327E-02 | 2.49881E-02 |
| 01/29/2026 13:51:52 | R6418-15 | 11 | 5.11579E-03 | 7.24437E-03 | 8.95397E-03 | 1.19238E-02 | 1.29868E-02 | 1.44802E-02 | 1.61051E-02 | 1.72643E-02 | 1.90096E-02 | 2.04738E-02 | 2.23552E-02 | 2.43408E-02 | 2.51479E-02 |
| 01/29/2026 13:54:52 | R6418-15 | 12 | 5.03059E-03 | 7.12103E-03 | 8.93871E-03 | 1.18789E-02 | 1.29822E-02 | 1.44569E-02 | 1.60981E-02 | 1.72520E-02 | 1.89947E-02 | 2.04486E-02 | 2.23435E-02 | 2.43180E-02 | 2.51130E-02 |
| 01/29/2026 13:57:52 | R6418-15 | 13 | 4.95303E-03 | 7.04171E-03 | 8.93700E-03 | 1.18662E-02 | 1.29786E-02 | 1.44501E-02 | 1.60752E-02 | 1.72171E-02 | 1.89746E-02 | 2.04153E-02 | 2.23319E-02 | 2.42819E-02 | 2.51248E-02 |
| 01/29/2026 14:49:49 | R6418-16 | 11 | 5.16855E-03 | 7.38812E-03 | 9.04664E-03 | 1.19050E-02 | 1.30747E-02 | 1.45152E-02 | 1.61354E-02 | 1.72851E-02 | 1.89351E-02 | 2.03813E-02 | 2.23323E-02 | 2.43064E-02 | 2.51225E-02 |
| 01/29/2026 14:52:49 | R6418-16 | 12 | 5.07271E-03 | 7.28056E-03 | 9.02801E-03 | 1.18817E-02 | 1.30613E-02 | 1.44939E-02 | 1.61287E-02 | 1.72746E-02 | 1.89140E-02 | 2.03491E-02 | 2.23325E-02 | 2.42936E-02 | 2.51502E-02 |
| 01/29/2026 14:55:49 | R6418-16 | 13 | 5.01049E-03 | 7.19030E-03 | 9.01330E-03 | 1.18555E-02 | 1.30504E-02 | 1.44715E-02 | 1.61005E-02 | 1.72366E-02 | 1.89185E-02 | 2.03488E-02 | 2.23205E-02 | 2.42508E-02 | 2.49879E-02 |
| 01/30/2026 09:59:46 | R6418-17 | 11 | 5.12316E-03 | 7.22464E-03 | 8.96021E-03 | 1.18784E-02 | 1.30045E-02 | 1.44740E-02 | 1.60566E-02 | 1.72284E-02 | 1.89448E-02 | 2.04061E-02 | 2.22970E-02 | 2.42556E-02 | 2.50560E-02 |
| 01/30/2026 10:02:46 | R6418-17 | 12 | 5.03727E-03 | 7.12336E-03 | 8.95663E-03 | 1.18415E-02 | 1.29808E-02 | 1.44257E-02 | 1.60462E-02 | 1.72043E-02 | 1.89125E-02 | 2.03627E-02 | 2.22962E-02 | 2.42509E-02 | 2.50591E-02 |
| 01/30/2026 10:05:46 | R6418-17 | 13 | 4.96869E-03 | 7.04322E-03 | 8.95401E-03 | 1.18259E-02 | 1.29804E-02 | 1.44146E-02 | 1.60585E-02 | 1.72097E-02 | 1.89003E-02 | 2.03426E-02 | 2.22953E-02 | 2.42218E-02 | 2.50042E-02 |
| 01/30/2026 13:48:40 | R6418-19 | 11 | 5.04149E-03 | 7.22535E-03 | 9.00271E-03 | 1.18436E-02 | 1.31136E-02 | 1.45206E-02 | 1.61721E-02 | 1.73514E-02 | 1.88742E-02 | 2.03324E-02 | 2.23996E-02 | 2.44350E-02 | 2.52929E-02 |
| 01/30/2026 13:51:40 | R6418-19 | 12 | 4.95953E-03 | 7.14384E-03 | 9.01718E-03 | 1.18290E-02 | 1.31169E-02 | 1.45246E-02 | 1.61576E-02 | 1.73310E-02 | 1.88654E-02 | 2.03116E-02 | 2.23839E-02 | 2.44022E-02 | 2.51724E-02 |
| 01/30/2026 13:54:40 | R6418-19 | 13 | 4.90167E-03 | 7.05608E-03 | 8.99851E-03 | 1.18067E-02 | 1.30940E-02 | 1.44825E-02 | 1.61369E-02 | 1.73089E-02 | 1.88583E-02 | 2.02885E-02 | 2.23806E-02 | 2.43835E-02 | 2.51657E-02 |
| 01/30/2026 14:49:37 | R6418-20 | 11 | 5.08716E-03 | 7.27113E-03 | 8.98292E-03 | 1.19357E-02 | 1.30390E-02 | 1.45135E-02 | 1.60832E-02 | 1.72498E-02 | 1.90226E-02 | 2.04946E-02 | 2.22745E-02 | 2.42469E-02 | 2.50810E-02 |
| 01/30/2026 14:52:37 | R6418-20 | 12 | 5.00740E-03 | 7.17170E-03 | 8.96161E-03 | 1.18822E-02 | 1.30016E-02 | 1.44603E-02 | 1.60739E-02 | 1.72390E-02 | 1.89928E-02 | 2.04548E-02 | 2.22445E-02 | 2.42232E-02 | 2.49970E-02 |
| 01/30/2026 14:55:37 | R6418-20 | 13 | 4.92105E-03 | 7.06464E-03 | 8.95344E-03 | 1.18392E-02 | 1.29879E-02 | 1.44360E-02 | 1.60680E-02 | 1.72203E-02 | 1.89772E-02 | 2.04245E-02 | 2.22447E-02 | 2.41959E-02 | 2.50215E-02 |
| 02/02/2026 09:51:34 | R6418-21 | 11 | 5.06006E-03 | 7.22230E-03 | 8.98536E-03 | 1.18314E-02 | 1.30104E-02 | 1.44973E-02 | 1.61315E-02 | 1.72898E-02 | 1.90194E-02 | 2.04758E-02 | 2.23555E-02 | 2.43634E-02 | 2.51615E-02 |
| 02/02/2026 09:54:34 | R6418-21 | 12 | 4.96116E-03 | 7.09242E-03 | 8.97915E-03 | 1.17919E-02 | 1.29926E-02 | 1.44568E-02 | 1.61119E-02 | 1.72581E-02 | 1.89786E-02 | 2.04248E-02 | 2.23258E-02 | 2.43205E-02 | 2.51331E-02 |
| 02/02/2026 09:57:34 | R6418-21 | 13 | 4.89828E-03 | 7.00539E-03 | 8.94457E-03 | 1.17297E-02 | 1.29944E-02 | 1.44471E-02 | 1.61023E-02 | 1.72461E-02 | 1.89804E-02 | 2.04118E-02 | 2.23296E-02 | 2.43048E-02 | 2.51619E-02 |
| 02/02/2026 10:57:31 | R6418-22 | 11 | 5.12570E-03 | 7.23136E-03 | 9.08055E-03 | 1.19902E-02 | 1.30886E-02 | 1.45968E-02 | 1.60909E-02 | 1.73167E-02 | 1.90146E-02 | 2.04389E-02 | 2.22883E-02 | 2.43613E-02 | 2.51918E-02 |
| 02/02/2026 11:00:31 | R6418-22 | 12 | 5.03153E-03 | 7.12116E-03 | 9.05669E-03 | 1.19456E-02 | 1.30708E-02 | 1.45582E-02 | 1.60608E-02 | 1.72697E-02 | 1.89948E-02 | 2.04128E-02 | 2.22654E-02 | 2.43228E-02 | 2.51502E-02 |

… (37 more rows and more columns in the original file)

## TP6418\_scope\_ripple.csv

[Open the file](inputs/TP6418_scope_ripple.csv) · CSV table, 30 KB

| # Scope measurement export | ripple and noise |   |   |   |
|---|---|---|---|---|
| # BW limit 20 MHz | 1:1 coax at output capacitor |   |   |   |
| # Units | V |   |   |   |
| Time | Run | Step | Source | Pk-Pk |
| 01/26/2026 09:33:49 | R6418-01 | 3 | 5V0\_SYS | 2.218E-02 |
| 01/26/2026 09:33:55 | R6418-01 | 3 | 3V3\_IO | 2.498E-02 |
| 01/26/2026 09:34:01 | R6418-01 | 3 | 2V5\_VPP | 9.696E-03 |
| 01/26/2026 09:34:07 | R6418-01 | 3 | 1V8\_AUX | 7.794E-03 |
| 01/26/2026 09:34:13 | R6418-01 | 3 | 1V2\_DDR | 1.052E-02 |
| 01/26/2026 09:34:19 | R6418-01 | 3 | 0V85\_CORE | 7.607E-03 |
| 01/26/2026 09:42:49 | R6418-01 | 6 | 5V0\_SYS | 2.466E-02 |
| 01/26/2026 09:42:55 | R6418-01 | 6 | 3V3\_IO | 2.723E-02 |
| 01/26/2026 09:43:01 | R6418-01 | 6 | 2V5\_VPP | 1.073E-02 |
| 01/26/2026 09:43:07 | R6418-01 | 6 | 1V8\_AUX | 8.470E-03 |
| 01/26/2026 09:43:13 | R6418-01 | 6 | 1V2\_DDR | 1.165E-02 |
| 01/26/2026 09:43:19 | R6418-01 | 6 | 0V85\_CORE | 8.504E-03 |
| 01/26/2026 09:51:49 | R6418-01 | 9 | 5V0\_SYS | 2.625E-02 |
| 01/26/2026 09:51:55 | R6418-01 | 9 | 3V3\_IO | 2.972E-02 |
| 01/26/2026 09:52:01 | R6418-01 | 9 | 2V5\_VPP | 1.144E-02 |
| 01/26/2026 09:52:07 | R6418-01 | 9 | 1V8\_AUX | 9.279E-03 |
| 01/26/2026 09:52:13 | R6418-01 | 9 | 1V2\_DDR | 1.247E-02 |
| 01/26/2026 09:52:19 | R6418-01 | 9 | 0V85\_CORE | 9.098E-03 |
| 01/26/2026 10:23:46 | R6418-02 | 3 | 5V0\_SYS | 2.226E-02 |
| 01/26/2026 10:23:52 | R6418-02 | 3 | 3V3\_IO | 2.461E-02 |
| 01/26/2026 10:23:58 | R6418-02 | 3 | 2V5\_VPP | 9.581E-03 |
| 01/26/2026 10:24:04 | R6418-02 | 3 | 1V8\_AUX | 7.646E-03 |
| 01/26/2026 10:24:10 | R6418-02 | 3 | 1V2\_DDR | 1.052E-02 |
| 01/26/2026 10:24:16 | R6418-02 | 3 | 0V85\_CORE | 7.687E-03 |
| 01/26/2026 10:32:46 | R6418-02 | 6 | 5V0\_SYS | 2.433E-02 |
| 01/26/2026 10:32:52 | R6418-02 | 6 | 3V3\_IO | 2.735E-02 |
| 01/26/2026 10:32:58 | R6418-02 | 6 | 2V5\_VPP | 1.065E-02 |
| 01/26/2026 10:33:04 | R6418-02 | 6 | 1V8\_AUX | 8.597E-03 |
| 01/26/2026 10:33:10 | R6418-02 | 6 | 1V2\_DDR | 1.167E-02 |
| 01/26/2026 10:33:16 | R6418-02 | 6 | 0V85\_CORE | 8.355E-03 |
| 01/26/2026 10:41:46 | R6418-02 | 9 | 5V0\_SYS | 2.669E-02 |
| 01/26/2026 10:41:52 | R6418-02 | 9 | 3V3\_IO | 2.942E-02 |
| 01/26/2026 10:41:58 | R6418-02 | 9 | 2V5\_VPP | 1.133E-02 |
| 01/26/2026 10:42:04 | R6418-02 | 9 | 1V8\_AUX | 9.303E-03 |
| 01/26/2026 10:42:10 | R6418-02 | 9 | 1V2\_DDR | 1.256E-02 |
| 01/26/2026 10:42:16 | R6418-02 | 9 | 0V85\_CORE | 9.183E-03 |
| 01/26/2026 13:34:43 | R6418-03 | 3 | 5V0\_SYS | 2.248E-02 |
| 01/26/2026 13:34:49 | R6418-03 | 3 | 3V3\_IO | 1.873E-02 |
| 01/26/2026 13:34:55 | R6418-03 | 3 | 2V5\_VPP | 9.606E-03 |
| 01/26/2026 13:35:01 | R6418-03 | 3 | 1V8\_AUX | 7.392E-03 |
| 01/26/2026 13:35:07 | R6418-03 | 3 | 1V2\_DDR | 1.047E-02 |
| 01/26/2026 13:35:13 | R6418-03 | 3 | 0V85\_CORE | 7.004E-03 |
| 01/26/2026 13:43:43 | R6418-03 | 6 | 5V0\_SYS | 2.504E-02 |
| 01/26/2026 13:43:49 | R6418-03 | 6 | 3V3\_IO | 2.096E-02 |
| 01/26/2026 13:43:55 | R6418-03 | 6 | 2V5\_VPP | 1.076E-02 |
| 01/26/2026 13:44:01 | R6418-03 | 6 | 1V8\_AUX | 8.264E-03 |
| 01/26/2026 13:44:07 | R6418-03 | 6 | 1V2\_DDR | 1.126E-02 |
| 01/26/2026 13:44:13 | R6418-03 | 6 | 0V85\_CORE | 7.808E-03 |
| 01/26/2026 13:52:43 | R6418-03 | 9 | 5V0\_SYS | 2.728E-02 |
| 01/26/2026 13:52:49 | R6418-03 | 9 | 3V3\_IO | 2.249E-02 |
| 01/26/2026 13:52:55 | R6418-03 | 9 | 2V5\_VPP | 1.158E-02 |
| 01/26/2026 13:53:01 | R6418-03 | 9 | 1V8\_AUX | 8.857E-03 |
| 01/26/2026 13:53:07 | R6418-03 | 9 | 1V2\_DDR | 1.226E-02 |
| 01/26/2026 13:53:13 | R6418-03 | 9 | 0V85\_CORE | 8.486E-03 |
| 01/26/2026 14:24:40 | R6418-04 | 3 | 5V0\_SYS | 2.332E-02 |
| 01/26/2026 14:24:46 | R6418-04 | 3 | 3V3\_IO | 1.853E-02 |

… (544 more rows in the original file)
