# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBM\_Process\_Review\_Calculations\_June2026.xlsx

[Open the file](output/DBM_Process_Review_Calculations_June2026.xlsx) · Excel workbook, 228 KB

**Sheet: Summary**

| Cortical DBM process review: calculations |   |   |   |   |
|---|---|---|---|---|
| Lots milled 12/01/2025 - 05/31/2026. Supports the Word review for the June 25, 2026 Process Review Committee. |   |   |   |   |
| Results |   |   |   |   |
| Measure | Standard | Jun - Nov 2025 | Dec 2025 - May 2026 | With all three changes |
| Milling yield | 0.8 | 0.786 | 0.7717 | 0.811 |
| First-pass calcium | 0.95 | 0.883 | 0.8557 | 1 |
| Demineralization recovery | 0.28 | 0.281 | 0.2804 | 0.2826 |
| Fill yield (cc/g) | 2.9 | 2.86 | 2.8484 | 2.9048 |
| Jar acceptance | 0.985 | 0.984 | 0.982 | 0.982 |
| cc accepted, six months |   | 37340 | 36760.5 | 40777 |
| Overall yield (cc/g) | 0.64 | 0.6079 | 0.5835 | 0.6473 |
| Recommendations |   |   |   |   |
| Change | Extra cc per year | Net \$ per year | MP-214 class |   |
| 1. Knife-hour limit of 10 h at set-up | 5001.35 | 155006 | A |   |
| 2. Acid by bone weight, 20 mL/g | 1463.87 | 67823.9 | B |   |
| 3. FS-2 set by the average of five jars | 1567.79 | 52524.8 | A |   |
| Total | 8033 | 275354 |   |   |
| Sheets |   |   |   |   |
| Inputs | Cost figures, limits, proposed settings, previous period |   |   |   |
| Performance | Each step against standard and previous period; shortfall by step; months |   |   |   |
| Knife | Yield against knife hours, M-1 against M-2, choice of limit |   |   |   |
| Milling\_factors | Donor age, passes, lot size, mill and technician, after knife hours |   |   |   |
| Calcium | Bone charge and titer against first calcium |   |   |   |
| Fill | FS-1 against FS-2, rejects by jar size, lot DBM-26-027 |   |   |   |
| Model | The 97 lots re-run under each change |   |   |   |
| Gains | Annual cc and dollars, overlap between changes, cross-check |   |   |   |
| Checks | Reconciliation of the source files |   |   |   |
| Lots | Joined lot table |   |   |   |
| Data\_... | Source files as received |   |   |   |
| Method in brief |   |   |   |   |
| 1. Knife hours are taken from the hourmeter and the maintenance log. Yield is flat to 10 h, then falls in a straight line. |   |   |   |   |
| 2. First calcium follows bone charge by a power law at 10.0 L. The model assumes it depends on acid to bone ratio, so the same law applies when volume changes. The PV addendum tests this. |   |   |   |   |
| 3. FS-2 lots are brought to the FS-1 fill yield, which FS-1 already reaches with the same set point. |   |   |   |   |
| 4. Non-transplant lots, if saved, are given period-average fill yield and jar acceptance. |   |   |   |   |
| 5. Not netted: engineering and Quality time for change requests and the PV addendum. No figure was supplied. |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Yellow cells drive the model. Change one and every sheet recalculates. |   |   |   |
| Cost figure (C. Phillips, 06/04/2026) | Value |   | Source / note |
| Net recovery per extra accepted cc | 34 |   | All jar sizes |
| Re-demineralization, each | 620 |   | Labor, acid, rinse, repeat test |
| Knife set | 410 |   | Per change |
| Mill downtime per change (h) | 1.5 |   | Includes re-clean |
| Mill downtime rate (\$/h) | 95 |   |   |
| 0.60 N HCl (\$/L) | 6.5 |   | Made up and disposed of |
| Technician time (\$/h) | 52 |   | Loaded |
| Cost of one knife change | 552.5 |   | Calculated |
| Process limits and settings | Value |   | Source / note |
| 5 cc set point (g) | 1.68 |   | MP-214 step 70 |
| 5 cc minimum (g) | 1.6 |   | MP-214 sec. 3 |
| Calcium, low limit (%) | 1 |   | MP-214 sec. 3 |
| Calcium, high limit (%) | 4 |   | MP-214 sec. 3 |
| Lot retain (g) | 5 |   | MP-214 step 30 |
| Knife-hour limit at set-up (h) | 10 |   | Proposed. Change knives before a lot if the count is at or above this |
| Knife changes made in the period | 8 |   | Data\_Maint: M-1 six, M-2 two |
| Acid to bone ratio (mL/g) | 20 |   | Proposed. Gives about 2.5% Ca (Calcium sheet); studied range 14.3 - 40 |
| Extra FS-2 set-up time (min per lot) | 10 |   | My assumption: five trial jars weighed and averaged |
| Standards and previous period | Standard | Jun - Nov 2025 | Source: MP-214 sec. 7; minutes of 12/11/2025 |
| Lots |   | 94 |   |
| Mill charge (g) |   | 61420 |   |
| Milling yield | 0.8 | 0.786 |   |
| First-pass calcium | 0.95 | 0.883 |   |
| lots high |   | 8 |   |
| lots low |   | 3 |   |
| Demineralization recovery | 0.28 | 0.281 |   |
| Fill yield (cc/g) | 2.9 | 2.86 |   |
| Jar acceptance | 0.985 | 0.984 |   |
| cc accepted |   | 37340 |   |
| Overall yield (cc/g) | 0.64 | 0.6079 |   |

**Sheet: Performance**

| Performance against MP-214 standards and the previous six months |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Period totals, not averages of lot percentages. Withdrawn lot out; non-transplant lots stay in the charge weights. |   |   |   |   |   |   |   |   |
| Measure | Standard | Jun - Nov 2025 | Dec 2025 - May 2026 | vs standard | vs previous | Formula / note |   |   |
| Lots (WD excluded) |   | 94 | 97 |   | 3 | 98 milled, 1 withdrawn |   |   |
| Mill charge (g) |   | 61420 | 62999.5 |   | 1579.5 |   |   |   |
| Milling yield | 0.8 | 0.786 | 0.7717 | -0.0283 | -0.0143 | In-range g / mill charge g |   |   |
| First-pass calcium | 0.95 | 0.883 | 0.8557 | -0.0943 | -0.0273 | Lots 1.0-4.0% on the first test / lots tested |   |   |
| lots above 4.0% |   | 8 | 10 |   | 2 | Each re-demineralized |   |   |
| lots below 1.0% |   | 3 | 4 |   | 1 | Each sent to research |   |   |
| Demineralization recovery | 0.28 | 0.281 | 0.2804 | 0.0004 | -0.0006 | Dry DBM g / bone charge g |   |   |
| Fill yield (cc/g) | 2.9 | 2.86 | 2.8484 | -0.0516 | -0.0116 | cc filled / DBM g to fill |   |   |
| Jar acceptance | 0.985 | 0.984 | 0.982 | -0.003 | -0.002 | cc accepted / cc filled |   |   |
| cc accepted |   | 37340 | 36760.5 |   | -579.5 |   |   |   |
| Overall yield (cc/g) | 0.64 | 0.6079 | 0.5835 | -0.0565 | -0.0244 | cc accepted / mill charge g |   |   |
| Where the shortfall against 0.64 cc/g comes from |   |   |   |   |   |   |   |   |
| Overall yield is the product of the factors below. The gap is shared by ln(actual/standard), so the parts add up exactly. |   |   |   |   |   |   |   |   |
| Factor | Standard | Actual | ln(actual/std) | cc, six months | Note |   |   |   |
| Milling yield | 0.8 | 0.7717 | -0.0361 | -1389.3 | Worn knives |   |   |   |
| 5.0 g retain (bone charge / in-range) | 1 | 0.99 | -0.01 | -386.111 | Not in the standard; required by step 30 |   |   |   |
| Demineralization recovery | 0.28 | 0.2804 | 0.0013 | 49.301 |   |   |   |   |
| Lots kept (DBM filled / DBM made) | 1 | 0.974 | -0.0263 | -1014.09 | Four non-transplant lots |   |   |   |
| Fill yield | 2.9 | 2.8484 | -0.0179 | -690.715 | FS-2 overfill |   |   |   |
| Jar acceptance | 0.985 | 0.982 | -0.0031 | -119.194 |   |   |   |   |
| Total | 0.6399 | 0.5835 | -0.0922 | -3550.11 | Standards multiply to 0.6399 |   |   |   |
| By month milled |   |   |   |   |   |   |   |   |
| Month | Lots | Mill charge (g) | Milling yield | Out-of-range Ca lots | DBM recovery | Fill yield | Jar acceptance | Overall yield |
| 2025-12-01 | 14 | 9585.3 | 0.7948 | 2 | 0.2809 | 2.8552 | 0.9807 | 0.6193 |
| 2026-01-01 | 13 | 8888.2 | 0.7489 | 3 | 0.2788 | 2.8709 | 0.9832 | 0.5837 |
| 2026-02-01 | 19 | 12812 | 0.8012 | 3 | 0.2784 | 2.8307 | 0.9852 | 0.6164 |
| 2026-03-01 | 17 | 10846.2 | 0.7248 | 3 | 0.2816 | 2.8508 | 0.9828 | 0.5216 |
| 2026-04-01 | 21 | 12698.2 | 0.802 | 1 | 0.2817 | 2.8432 | 0.9807 | 0.6234 |
| 2026-05-01 | 13 | 8169.6 | 0.738 | 2 | 0.2809 | 2.8517 | 0.9772 | 0.5099 |

**Sheet: Knife**

| Milling yield against knife hours, and the limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lots sorted by mill and hourmeter. Knife hours = hourmeter reading less the reading at the last knife change (Data\_Maint). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Curve: flat up to the knee, then a straight line (least squares) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lots in the fit | 96 | Leaves out DBM-26-044 (screen blinded) and the withdrawn lot. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knee (knife hours, mid-run) | 10 | Least-squares fit puts the knee at 9.9 h. Try other values here: the residual SD in B9 is lowest near 10. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yield on sharp knives | 0.8116 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yield change per hour past the knee | -0.01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Residual SD, one lot | 0.0174 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R-squared | 0.9172 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean residual, M-1 | -0.0003 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean residual, M-2 | 0.0003 | At equal knife hours the two mills differ by the gap between these two figures. This answers action 25-31. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The two mills at the same knife hours (period totals, WD out) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife hours, mid-run | From | To | M-1 lots | M-1 yield | M-1 fines | M-2 lots | M-2 yield | M-2 fines |   |   |   |   |   |   |   |
| 0 to 5 | 0 | 5 | 18 | 0.8071 | 0.1481 | 6 | 0.8078 | 0.1447 |   |   |   |   |   |   |   |
| 5 to 10 | 5 | 10 | 15 | 0.818 | 0.137 | 8 | 0.8164 | 0.1365 |   |   |   |   |   |   |   |
| 10 to 15 | 10 | 15 | 15 | 0.7874 | 0.1648 | 7 | 0.7879 | 0.1637 |   |   |   |   |   |   |   |
| 15 to 20 | 15 | 20 | 4 | 0.7559 | 0.1993 | 7 | 0.7385 | 0.217 |   |   |   |   |   |   |   |
| 20 to 25 | 20 | 25 | 0 | - | - | 9 | 0.6885 | 0.2657 |   |   |   |   |   |   |   |
| over 25 | 25 | 40 | 0 | - | - | 8 | 0.6247 | 0.3231 |   |   |   |   |   |   |   |
| All |   |   | 52 | 0.8007 | 0.1536 | 45 | 0.7388 | 0.2136 |   |   |   |   |   |   |   |
| Lots started at or above the proposed limit | 46 |   | 16 |   |   | 30 |   |   |   |   |   |   |   |   |   |
| Choosing the limit: change knives at set-up when knife hours are at or above the limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Milling effect only, at period-average downstream yields. Full effect, including calcium, is on Gains. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit at set-up (h) | 6 | 8 | 10 | 12 | 14 | 16 | 18 |   |   |   |   |   |   |   |   |
| Knife changes in six months | 25 | 19 | 16 | 13 | 11 | 10 | 9 |   |   |   |   |   |   |   |   |
| Extra in-range bone (g) | 2499.89 | 2499.89 | 2477.46 | 2299.82 | 2019.3 | 1613.27 | 1278.97 |   |   |   |   |   |   |   |   |
| Extra accepted cc per year | 3920.71 | 3920.71 | 3885.54 | 3606.93 | 3166.97 | 2530.18 | 2005.87 |   |   |   |   |   |   |   |   |
| Value per year | 133304 | 133304 | 132108 | 122636 | 107677 | 86026.2 | 68199.6 |   |   |   |   |   |   |   |   |
| Extra knife cost per year | 18785 | 12155 | 8840 | 5525 | 3315 | 2210 | 1105 |   |   |   |   |   |   |   |   |
| Net per year | 114519 | 121149 | 123268 | 117111 | 104362 | 83816.2 | 67094.6 |   |   |   |   |   |   |   |   |
| The optimum is broad: limits from 8 to 12 h are close. 10 h at set-up is recommended because a lot runs up to 2.1 h, so every lot then finishes near 12 h. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Mill | Mill charge (g) | Run hours | Gap from previous lot | Knife h at start | Knife h mid-run | Milling yield | In fit (1/0) | h over knee | x\*y | x\*x | Fitted yield | Residual | New knife h at start | New change (1/0) |
| DBM-25-213 | M-1 | 745.1 | 1.9 | 0 | 3.5 | 4.45 | 0.8228 | 1 | 0 | 0 | 0 | 0.8116 | 0.0112 | 3.5 | 0 |
| DBM-25-215 | M-1 | 613.2 | 1.6 | 0.1 | 5.5 | 6.3 | 0.7692 | 1 | 0 | 0 | 0 | 0.8116 | -0.0424 | 5.5 | 0 |
| DBM-25-217 | M-1 | 487.9 | 1.3 | 0.1 | 7.2 | 7.85 | 0.7959 | 1 | 0 | 0 | 0 | 0.8116 | -0.0158 | 7.2 | 0 |
| DBM-25-219 | M-1 | 781.2 | 1.9 | 0.1 | 8.6 | 9.55 | 0.7808 | 1 | 0 | 0 | 0 | 0.8116 | -0.0308 | 8.6 | 0 |
| DBM-25-220 | M-1 | 730.5 | 1.7 | 0.1 | 10.6 | 11.45 | 0.7943 | 1 | 1.45 | 1.1517 | 2.1025 | 0.7972 | -0.0029 | 0.1 | 1 |
| DBM-25-221 | M-1 | 705.7 | 1.5 | 0.1 | 12.4 | 13.15 | 0.7831 | 1 | 3.15 | 2.4666 | 9.9225 | 0.7802 | 0.0028 | 1.9 | 0 |
| DBM-25-223 | M-1 | 832 | 1.9 | 0.1 | 0.1 | 1.05 | 0.797 | 1 | 0 | 0 | 0 | 0.8116 | -0.0147 | 3.5 | 0 |
| DBM-25-225 | M-1 | 710.9 | 1.9 | 0.1 | 2.1 | 3.05 | 0.8012 | 1 | 0 | 0 | 0 | 0.8116 | -0.0104 | 5.5 | 0 |
| DBM-26-001 | M-1 | 476.2 | 1.5 | 0.1 | 4.1 | 4.85 | 0.8121 | 1 | 0 | 0 | 0 | 0.8116 | 0.0004 | 7.5 | 0 |
| DBM-26-005 | M-1 | 806.6 | 1.9 | 0.1 | 5.7 | 6.65 | 0.839 | 1 | 0 | 0 | 0 | 0.8116 | 0.0273 | 9.1 | 0 |
| DBM-26-007 | M-1 | 561.9 | 1.7 | 0.1 | 7.7 | 8.55 | 0.8429 | 1 | 0 | 0 | 0 | 0.8116 | 0.0312 | 0.1 | 1 |
| DBM-26-009 | M-1 | 777.4 | 1.7 | 0.1 | 9.5 | 10.35 | 0.8089 | 1 | 0.35 | 0.2831 | 0.1225 | 0.8082 | 0.0007 | 1.9 | 0 |
| DBM-26-011 | M-1 | 837.2 | 2 | 0.1 | 11.3 | 12.3 | 0.7961 | 1 | 2.3 | 1.831 | 5.29 | 0.7887 | 0.0074 | 3.7 | 0 |
| DBM-26-013 | M-1 | 589.1 | 1.8 | 0.1 | 13.4 | 14.3 | 0.7693 | 1 | 4.3 | 3.308 | 18.49 | 0.7688 | 0.0005 | 5.8 | 0 |
| DBM-26-015 | M-1 | 592.8 | 1.6 | 0.1 | 15.3 | 16.1 | 0.7709 | 1 | 6.1 | 4.7026 | 37.21 | 0.7508 | 0.0201 | 7.7 | 0 |
| DBM-26-017 | M-1 | 654.2 | 1.6 | 0.1 | 0.1 | 0.9 | 0.8212 | 1 | 0 | 0 | 0 | 0.8116 | 0.0095 | 9.4 | 0 |
| DBM-26-018 | M-1 | 705.8 | 1.7 | 0.1 | 1.8 | 2.65 | 0.8043 | 1 | 0 | 0 | 0 | 0.8116 | -0.0073 | 0.1 | 1 |
| DBM-26-019 | M-1 | 687.5 | 1.8 | 0.1 | 3.6 | 4.5 | 0.8207 | 1 | 0 | 0 | 0 | 0.8116 | 0.009 | 1.9 | 0 |
| DBM-26-021 | M-1 | 708.6 | 1.7 | 0.1 | 5.5 | 6.35 | 0.8171 | 1 | 0 | 0 | 0 | 0.8116 | 0.0055 | 3.8 | 0 |
| DBM-26-023 | M-1 | 712.8 | 1.9 | 0.1 | 7.3 | 8.25 | 0.8304 | 1 | 0 | 0 | 0 | 0.8116 | 0.0187 | 5.6 | 0 |
| DBM-26-025 | M-1 | 636.4 | 1.8 | 0.1 | 9.3 | 10.2 | 0.7932 | 1 | 0.2 | 0.1586 | 0.04 | 0.8097 | -0.0164 | 7.6 | 0 |
| DBM-26-027 | M-1 | 588.9 | 1.5 | 0.1 | 11.2 | 11.95 | 0.7925 | 1 | 1.95 | 1.5454 | 3.8025 | 0.7922 | 0.0003 | 9.5 | 0 |
| DBM-26-029 | M-1 | 580.8 | 1.6 | 0.1 | 0.1 | 0.9 | 0.7903 | 1 | 0 | 0 | 0 | 0.8116 | -0.0214 | 0.1 | 1 |
| DBM-26-031 | M-1 | 694.4 | 1.7 | 0.1 | 1.8 | 2.65 | 0.8049 | 1 | 0 | 0 | 0 | 0.8116 | -0.0068 | 1.8 | 0 |
| DBM-26-033 | M-1 | 772.7 | 2 | 0.1 | 3.6 | 4.6 | 0.8195 | 1 | 0 | 0 | 0 | 0.8116 | 0.0078 | 3.6 | 0 |
| DBM-26-035 | M-1 | 703 | 1.7 | 0.1 | 5.7 | 6.55 | 0.8215 | 1 | 0 | 0 | 0 | 0.8116 | 0.0098 | 5.7 | 0 |
| DBM-26-037 | M-1 | 436.5 | 1.5 | 0.1 | 7.5 | 8.25 | 0.8126 | 1 | 0 | 0 | 0 | 0.8116 | 0.001 | 7.5 | 0 |
| DBM-26-039 | M-1 | 553.6 | 1.6 | 0.1 | 9.1 | 9.9 | 0.8365 | 1 | 0 | 0 | 0 | 0.8116 | 0.0249 | 9.1 | 0 |

… (70 more rows and more columns in the original file)

**Sheet: Milling\_factors**

| Milling yield: other factors tested |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Multiple regression on 96 lots (DBM-26-044 and the withdrawn lot left out). Shows what is left once knife hours are allowed for. |   |   |   |   |   |   |   |   |
| Factor | Yield change per unit | Std. error | t | Reading |   |   |   |   |
| Hours past the knee | -0.0097 | 0.0003 | -29.0401 | The main cause |   |   |   |   |
| Donor age (years) | -0.0005 | 0.0001 | -4.1535 | About half a point per ten years; not controllable |   |   |   |   |
| Third pass (1/0) | -0.0053 | 0.0037 | -1.4391 | Under one point |   |   |   |   |
| Mill charge (100 g) | 0.0021 | 0.0016 | 1.3279 | No effect |   |   |   |   |
| Mill M-2 (1/0) | -0.0042 | 0.0039 | -1.0822 | No difference between mills |   |   |   |   |
| Tech MS (1/0) | 0.0048 | 0.0038 | 1.2576 | No real difference from AJ |   |   |   |   |
| Tech SC (1/0) | -0.0054 | 0.004 | -1.3499 | No real difference from AJ |   |   |   |   |
| R-squared | 0.9378 |   |   |   |   |   |   |   |
| A t value beyond about 2 (either sign) is unlikely to be chance. |   |   |   |   |   |   |   |   |
| Lot | Milling yield | Hours past the knee | Donor age (years) | Third pass (1/0) | Mill charge (100 g) | Mill M-2 (1/0) | Tech MS (1/0) | Tech SC (1/0) |
| DBM-25-213 | 0.8228 | 0 | 47 | 0 | 7.451 | 0 | 0 | 0 |
| DBM-25-214 | 0.8234 | 0 | 36 | 0 | 4.778 | 1 | 0 | 1 |
| DBM-25-215 | 0.7692 | 0 | 27 | 0 | 6.132 | 0 | 0 | 1 |
| DBM-25-216 | 0.8358 | 0 | 34 | 0 | 6.895 | 1 | 1 | 0 |
| DBM-25-217 | 0.7959 | 0 | 44 | 1 | 4.879 | 0 | 1 | 0 |
| DBM-25-218 | 0.8308 | 0.65 | 34 | 1 | 7.234 | 1 | 0 | 0 |
| DBM-25-219 | 0.7808 | 0 | 65 | 0 | 7.812 | 0 | 0 | 1 |
| DBM-25-220 | 0.7943 | 1.45 | 67 | 0 | 7.305 | 0 | 0 | 1 |
| DBM-25-221 | 0.7831 | 3.15 | 25 | 1 | 7.057 | 0 | 0 | 0 |
| DBM-25-222 | 0.8104 | 2.8 | 37 | 0 | 6.067 | 1 | 0 | 0 |
| DBM-25-223 | 0.797 | 0 | 70 | 0 | 8.32 | 0 | 1 | 0 |
| DBM-25-224 | 0.7617 | 4.85 | 69 | 1 | 7.498 | 1 | 1 | 0 |
| DBM-25-225 | 0.8012 | 0 | 67 | 0 | 7.109 | 0 | 0 | 1 |
| DBM-25-226 | 0.7332 | 6.9 | 46 | 0 | 7.316 | 1 | 0 | 0 |
| DBM-26-001 | 0.8121 | 0 | 40 | 0 | 4.762 | 0 | 0 | 1 |
| DBM-26-002 | 0.7511 | 8.95 | 45 | 1 | 8.325 | 1 | 0 | 0 |
| DBM-26-003 | 0.6631 | 10.75 | 73 | 1 | 5.574 | 1 | 0 | 1 |
| DBM-26-004 | 0.6931 | 12.45 | 32 | 0 | 6.542 | 1 | 0 | 0 |
| DBM-26-005 | 0.839 | 0 | 23 | 0 | 8.066 | 0 | 0 | 1 |
| DBM-26-006 | 0.6559 | 14.3 | 46 | 1 | 6.457 | 1 | 0 | 0 |
| DBM-26-007 | 0.8429 | 0 | 36 | 0 | 5.619 | 0 | 1 | 0 |
| DBM-26-008 | 0.675 | 16.2 | 53 | 0 | 6.895 | 1 | 0 | 0 |
| DBM-26-009 | 0.8089 | 0.35 | 57 | 0 | 7.774 | 0 | 1 | 0 |
| DBM-26-010 | 0.6156 | 18.15 | 73 | 1 | 7.742 | 1 | 0 | 1 |
| DBM-26-011 | 0.7961 | 2.3 | 59 | 0 | 8.372 | 0 | 0 | 0 |
| DBM-26-012 | 0.8115 | 0 | 21 | 0 | 6.863 | 1 | 0 | 0 |
| DBM-26-013 | 0.7693 | 4.3 | 59 | 0 | 5.891 | 0 | 1 | 0 |
| DBM-26-014 | 0.7948 | 0 | 44 | 0 | 6.992 | 1 | 0 | 1 |
| DBM-26-015 | 0.7709 | 6.1 | 69 | 0 | 5.928 | 0 | 1 | 0 |
| DBM-26-016 | 0.81 | 0 | 33 | 0 | 6.87 | 1 | 1 | 0 |
| DBM-26-017 | 0.8212 | 0 | 56 | 0 | 6.542 | 0 | 1 | 0 |
| DBM-26-018 | 0.8043 | 0 | 50 | 0 | 7.058 | 0 | 0 | 0 |
| DBM-26-019 | 0.8207 | 0 | 31 | 0 | 6.875 | 0 | 0 | 1 |
| DBM-26-020 | 0.8133 | 0 | 46 | 0 | 5.839 | 1 | 0 | 0 |
| DBM-26-021 | 0.8171 | 0 | 63 | 0 | 7.086 | 0 | 0 | 0 |
| DBM-26-022 | 0.8206 | 0 | 48 | 0 | 5.815 | 1 | 0 | 1 |
| DBM-26-023 | 0.8304 | 0 | 39 | 1 | 7.128 | 0 | 0 | 1 |
| DBM-26-024 | 0.8037 | 0 | 32 | 1 | 6.535 | 1 | 1 | 0 |
| DBM-26-025 | 0.7932 | 0.2 | 45 | 0 | 6.364 | 0 | 0 | 0 |
| DBM-26-026 | 0.7969 | 1.35 | 21 | 1 | 6.879 | 1 | 1 | 0 |
| DBM-26-027 | 0.7925 | 1.95 | 44 | 1 | 5.889 | 0 | 0 | 1 |
| DBM-26-029 | 0.7903 | 0 | 62 | 1 | 5.808 | 0 | 0 | 0 |
| DBM-26-030 | 0.7762 | 4.9 | 41 | 0 | 7.396 | 1 | 0 | 1 |
| DBM-26-031 | 0.8049 | 0 | 48 | 0 | 6.944 | 0 | 1 | 0 |
| DBM-26-032 | 0.7498 | 7 | 74 | 0 | 8.445 | 1 | 1 | 0 |
| DBM-26-033 | 0.8195 | 0 | 50 | 0 | 7.727 | 0 | 1 | 0 |
| DBM-26-034 | 0.731 | 9.05 | 31 | 0 | 8.471 | 1 | 0 | 1 |

… (49 more rows in the original file)

**Sheet: Calcium**

| First residual calcium: bone charge or titer? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Answers action 25-32. 97 lots tested; all received 10.0 L of acid. |   |   |   |   |   |   |   |
| Regression of first Ca (%) |   |   |   |   |   |   |   |
| Model | Slope | Std. error | t | R-squared | Reading |   |   |
| Bone charge alone (per 100 g) | 1.0814 | 0.0454 | 23.8214 | 0.8566 | Bone charge explains most of the variation |   |   |
| Titer alone (per 0.01 N) | 0.0003 | 0.1169 | 0.0022 | 0 | No relation |   |   |
| Both: bone charge (per 100 g) | 1.0958 | 0.0441 | 24.861 | 0.868 |   |   |   |
| Both: titer (per 0.01 N) | -0.1224 | 0.043 | -2.8486 |   | At a fixed bone charge, weaker acid does leave slightly more calcium |   |   |
| Effect of 1 SD of bone charge (% Ca) | 0.9679 |   |   |   |   |   |   |
| Effect of 1 SD of titer (% Ca) | -0.1109 |   |   |   |   |   |   |
| Power law used in the model: Ca = k x (bone charge)^b at 10.0 L |   |   |   |   |   |   |   |
| b | 2.3449 |   |   |   |   |   |   |
| ln k | -13.6417 |   |   |   |   |   |   |
| Residual SD (ln units) | 0.1532 |   |   |   |   |   |   |
| Bone charge that gives 2.5% with 10.0 L (g) | 496.897 |   |   |   |   |   |   |
| as acid to bone (mL/g) | 20.1249 | Rounded to 20 mL/g on Inputs. |   |   |   |   |   |
| Expected Ca at the chosen ratio (%) | 2.5368 |   |   |   |   |   |   |
| about 95% of lots between | 1.8673 | 3.4462 |   |   |   |   |   |
| By bone charge |   |   |   |   |   |   |   |
| Bone charge (g) | From | To | Lots | Mean first Ca | Above 4.0% | Below 1.0% | Acid to bone, mL/g (at the limits) |
| 250 to 375 | 250 | 375 | 9 | 0.8778 | 0 | 4 | 26.7 - 40.0 |
| 375 to 450 | 375 | 450 | 15 | 1.7667 | 0 | 0 | 22.2 - 26.7 |
| 450 to 550 | 450 | 550 | 40 | 2.465 | 0 | 0 | 18.2 - 22.2 |
| 550 to 600 | 550 | 600 | 20 | 3.505 | 4 | 0 | 16.7 - 18.2 |
| 600 to 700 | 600 | 700 | 13 | 3.9846 | 6 | 0 | 14.3 - 16.7 |
| By titer |   |   |   |   |   |   |   |
| Titer (N) | From | To | Lots | Mean first Ca | Above 4.0% | Below 1.0% | Mean bone charge (g) |
| 0.57 to 0.59 | 0.57 | 0.59 | 19 | 2.2789 | 1 | 1 | 455.405 |
| 0.59 to 0.60 | 0.59 | 0.6 | 33 | 2.9 | 7 | 2 | 511.539 |
| 0.60 to 0.61 | 0.6 | 0.61 | 34 | 2.5824 | 1 | 1 | 500.024 |
| 0.61 to 0.63 | 0.61 | 0.63 | 11 | 2.5545 | 1 | 0 | 508.582 |
| Titer range, out-of-range lots | 0.589 | 0.61 | Validated range 0.57 - 0.63 N |   |   |   |   |
| Lot | Bone charge (g) | HCl titer (N) | First Ca (%) | Acid temp (C) | Acid time (min) | Ln bone | Ln Ca |
| DBM-25-213 | 608.1 | 0.605 | 3.3 | 20.2 | 181 | 6.4103 | 1.1939 |
| DBM-25-214 | 388.4 | 0.584 | 1.7 | 20.2 | 180 | 5.962 | 0.5306 |
| DBM-25-215 | 466.7 | 0.579 | 2 | 21.7 | 179 | 6.1457 | 0.6931 |
| DBM-25-216 | 571.3 | 0.597 | 3 | 20.9 | 180 | 6.3479 | 1.0986 |
| DBM-25-217 | 383.3 | 0.601 | 1.1 | 21.8 | 178 | 5.9488 | 0.0953 |
| DBM-25-218 | 596 | 0.59 | 4 | 22.4 | 179 | 6.3902 | 1.3863 |
| DBM-25-219 | 605 | 0.589 | 4.5 | 22.6 | 185 | 6.4052 | 1.5041 |
| DBM-25-220 | 575.2 | 0.605 | 3.6 | 22.9 | 182 | 6.3547 | 1.2809 |
| DBM-25-221 | 547.6 | 0.592 | 2.7 | 21.3 | 185 | 6.3055 | 0.9933 |
| DBM-25-222 | 486.7 | 0.591 | 2.5 | 20.7 | 179 | 6.1876 | 0.9163 |
| DBM-25-223 | 658.1 | 0.599 | 4.9 | 21.7 | 181 | 6.4894 | 1.5892 |
| DBM-25-224 | 566.1 | 0.608 | 2.9 | 21.3 | 179 | 6.3388 | 1.0647 |
| DBM-25-225 | 564.6 | 0.595 | 3 | 20.2 | 181 | 6.3361 | 1.0986 |
| DBM-25-226 | 531.4 | 0.601 | 2.7 | 20.4 | 180 | 6.2755 | 0.9933 |
| DBM-26-001 | 381.7 | 0.597 | 1.1 | 21.4 | 179 | 5.9446 | 0.0953 |
| DBM-26-002 | 620.3 | 0.59 | 4.6 | 22 | 179 | 6.4302 | 1.5261 |
| DBM-26-003 | 364.6 | 0.6 | 1.1 | 22.1 | 175 | 5.8988 | 0.0953 |
| DBM-26-004 | 448.4 | 0.6 | 2.2 | 21.1 | 174 | 6.1057 | 0.7885 |
| DBM-26-005 | 671.7 | 0.598 | 5.6 | 21.2 | 174 | 6.5098 | 1.7228 |
| DBM-26-006 | 418.5 | 0.585 | 2.3 | 21.7 | 181 | 6.0367 | 0.8329 |
| DBM-26-007 | 468.6 | 0.596 | 2 | 20.5 | 180 | 6.1497 | 0.6931 |
| DBM-26-008 | 460.4 | 0.612 | 2.6 | 23.7 | 180 | 6.1321 | 0.9555 |
| DBM-26-009 | 623.8 | 0.602 | 3.8 | 21.1 | 182 | 6.4358 | 1.335 |
| DBM-26-010 | 471.6 | 0.598 | 2.7 | 21.1 | 183 | 6.1561 | 0.9933 |
| DBM-26-011 | 661.5 | 0.592 | 4.2 | 22.5 | 183 | 6.4945 | 1.4351 |
| DBM-26-012 | 551.9 | 0.603 | 2.6 | 23.2 | 179 | 6.3134 | 0.9555 |
| DBM-26-013 | 448.2 | 0.588 | 2.3 | 21.5 | 178 | 6.1052 | 0.8329 |

… (70 more rows in the original file)

**Sheet: Fill**

| Fill weights and fill yield by station |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Set point 1.680 g for 5 cc; range 1.600 - 1.900 g. Five 5 cc check jars per lot. |   |   |   |   |   |   |   |   |
| Measure | FS-1 | FS-2 | Difference | Note |   |   |   |   |
| Lots | 48 | 45 | -3 |   |   |   |   |   |
| Mean check weight (g) | 1.68 | 1.7543 | 0.0743 | FS-2 sits above the 1.680 g set point |   |   |   |   |
| SD of lot means (g) | 0.0112 | 0.0492 | 0.0379 | Lot-to-lot variation is in the set-up |   |   |   |   |
| Jar-to-jar SD within a lot (g) | 0.0193 | 0.022 | 0.0027 | The stations repeat equally well once set |   |   |   |   |
| DBM to fill (g) | 6771.8 | 6370.8 | -401 |   |   |   |   |   |
| cc filled | 19671 | 17765 | -1906 |   |   |   |   |   |
| Fill yield (cc/g) | 2.9048 | 2.7885 | -0.1163 | Standard 2.90 |   |   |   |   |
| Jar acceptance | 0.9827 | 0.9812 | -0.0015 |   |   |   |   |   |
| Lots with mean above set point | 24 | 43 | 19 |   |   |   |   |   |
| DBM not accounted for by check weight (g per lot) | 3.4115 | 3.2647 | -0.1467 | Hold-up and part-jars; the same at both stations, not weighed |   |   |   |   |
| FS-2 lots filled on a day FS-1 was not used |   | 32 |   | FS-1 filled two lots in a day on several days, so it may have room |   |   |   |   |
| FS-2 by technician |   |   |   |   |   |   |   |   |
| Tech | Lots | Mean check weight (g) |   |   |   |   |   |   |
| AJ | 22 | 1.7449 |   |   |   |   |   |   |
| MS | 8 | 1.7698 |   |   |   |   |   |   |
| SC | 15 | 1.7598 |   |   |   |   |   |   |
| All three technicians overfill: the cause is the set-up rule, not a person. |   |   |   |   |   |   |   |   |
| Lot DBM-26-027 (FS-2, 03/02/2026): low fill, for Quality to check |   |   |   |   |   |   |   |   |
| Lot mean (g) | 1.6238 |   |   |   |   |   |   |   |
| Lowest check jar (g) | 1.601 |   |   |   |   |   |   |   |
| Share of jars expected below 1.600 g | 0.1397 | Normal estimate, FS-2 jar-to-jar SD. All 113 jars in the lot were accepted; only five were weighed. |   |   |   |   |   |   |
| Rejects by jar size |   |   |   |   |   |   |   |   |
| Jar size (cc) | Jars filled | Jars rejected | Reject rate | cc lost | Share of cc lost |   |   |   |
| 1 | 3991 | 33 | 0.0083 | 33 | 0.0489 |   |   |   |
| 2.5 | 2668 | 37 | 0.0139 | 92.5 | 0.1369 |   |   |   |
| 5 | 3253 | 44 | 0.0135 | 220 | 0.3257 |   |   |   |
| 10 | 1051 | 33 | 0.0314 | 330 | 0.4885 |   |   |   |
| Total | 10963 | 147 | 0.0134 | 675.5 | 1 |   |   |   |
| Lot | Fill date | Station | Tech | Lot mean (g) | Within-lot SD (g) | Lowest jar (g) | Over set point (g) | Other station used that day? (1/0) |
| DBM-25-213 | 2025-12-12 | FS-1 | AJ | 1.6744 | 0.0206 | 1.649 | -0.0056 | 0 |
| DBM-25-214 | 2025-12-15 | FS-2 | AJ | 1.7602 | 0.0194 | 1.729 | 0.0802 | 0 |
| DBM-25-215 | 2025-12-17 | FS-2 | SC | 1.7518 | 0.0254 | 1.723 | 0.0718 | 0 |
| DBM-25-216 | 2025-12-18 | FS-2 | AJ | 1.7436 | 0.0185 | 1.728 | 0.0636 | 0 |
| DBM-25-217 | 2025-12-19 | FS-2 | SC | 1.8404 | 0.0226 | 1.805 | 0.1604 | 0 |
| DBM-25-218 | 2025-12-23 | FS-1 | AJ | 1.6588 | 0.0157 | 1.638 | -0.0212 | 0 |
| DBM-25-219 | 2025-12-23 | FS-1 | AJ | 1.6728 | 0.0204 | 1.645 | -0.0072 | 0 |
| DBM-25-220 | 2025-12-29 | FS-1 | MS | 1.6838 | 0.0253 | 1.664 | 0.0038 | 0 |
| DBM-25-221 | 2025-12-29 | FS-1 | SC | 1.6624 | 0.0151 | 1.642 | -0.0176 | 0 |
| DBM-25-222 | 2025-12-30 | FS-2 | SC | 1.7212 | 0.0208 | 1.704 | 0.0412 | 0 |
| DBM-25-223 | 2026-01-05 | FS-2 | AJ | 1.7062 | 0.0169 | 1.687 | 0.0262 | 0 |
| DBM-25-224 | 2026-01-07 | FS-1 | AJ | 1.6652 | 0.0193 | 1.645 | -0.0148 | 1 |
| DBM-25-225 | 2026-01-07 | FS-2 | SC | 1.7756 | 0.0293 | 1.741 | 0.0956 | 1 |
| DBM-25-226 | 2026-01-09 | FS-1 | SC | 1.6728 | 0.0154 | 1.65 | -0.0072 | 0 |
| DBM-26-001 | 2026-01-13 | FS-1 | AJ | 1.656 | 0.0171 | 1.631 | -0.024 | 0 |
| DBM-26-002 | 2026-01-14 | FS-1 | SC | 1.6936 | 0.0061 | 1.688 | 0.0136 | 1 |
| DBM-26-003 | 2026-01-14 | FS-2 | AJ | 1.7388 | 0.0258 | 1.706 | 0.0588 | 1 |
| DBM-26-004 | 2026-01-16 | FS-1 | MS | 1.6876 | 0.0123 | 1.671 | 0.0076 | 0 |
| DBM-26-005 | 2026-01-20 | FS-2 | MS | 1.6772 | 0.0277 | 1.635 | -0.0028 | 0 |
| DBM-26-006 | 2026-01-21 | FS-1 | AJ | 1.6862 | 0.0204 | 1.665 | 0.0062 | 0 |
| DBM-26-007 | 2026-01-28 | FS-2 | SC | 1.8242 | 0.0142 | 1.808 | 0.1442 | 1 |
| DBM-26-008 | 2026-01-28 | FS-1 | AJ | 1.6704 | 0.0263 | 1.638 | -0.0096 | 1 |
| DBM-26-009 | 2026-01-29 | FS-2 | AJ | 1.778 | 0.0272 | 1.746 | 0.098 | 0 |
| DBM-26-010 | 2026-02-02 | FS-1 | MS | 1.6708 | 0.0184 | 1.645 | -0.0092 | 0 |
| DBM-26-011 | 2026-02-02 | FS-1 | MS | 1.6644 | 0.0105 | 1.652 | -0.0156 | 0 |
| DBM-26-012 | 2026-02-03 | FS-1 | SC | 1.699 | 0.0214 | 1.676 | 0.019 | 0 |
| DBM-26-013 | 2026-02-04 | FS-1 | MS | 1.693 | 0.0211 | 1.673 | 0.013 | 0 |
| DBM-26-014 | 2026-02-10 | FS-2 | AJ | 1.7316 | 0.0236 | 1.706 | 0.0516 | 0 |

… (65 more rows in the original file)

**Sheet: Model**

| Lot-by-lot model of the six months under each change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each block re-runs the same 97 lots. A lot keeps its own quirks: only the factor being changed moves. Block 0 reproduces the actual result. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife limit on (1/0) |   | 0 |   |   |   |   |   | 1 |   |   |   |   |   | 1 |   |
| Acid by weight on (1/0) |   | 0 |   |   |   |   |   | 0 |   |   |   |   |   | 1 |   |
| FS-2 set-up on (1/0) |   | 0 |   |   |   |   |   | 0 |   |   |   |   |   | 0 |   |
|   |   | 0 Actual |   |   |   |   |   | 1 Knife limit |   |   |   |   |   | 1+2 Knife + acid |   |
| Lot | Yield change from knife limit | In-range (g) | First Ca (%) | Re-demin | Non-transplant | Dry DBM (g) | cc accepted | In-range (g) | First Ca (%) | Re-demin | Non-transplant | Dry DBM (g) | cc accepted | In-range (g) | First Ca (%) |
| DBM-25-213 | 0 | 613.1 | 3.3 | 0 | 0 | 176.2 | 507.5 | 613.1 | 3.3 | 0 | 0 | 176.2 | 507.5 | 613.1 | 2.1 |
| DBM-25-214 | 0 | 393.4 | 1.7 | 0 | 0 | 110.2 | 296 | 393.4 | 1.7 | 0 | 0 | 110.2 | 296 | 393.4 | 3.1 |
| DBM-25-215 | 0 | 471.7 | 2 | 0 | 0 | 127.6 | 354 | 471.7 | 2 | 0 | 0 | 127.6 | 354 | 471.7 | 2.4 |
| DBM-25-216 | 0 | 576.3 | 3 | 0 | 0 | 156.3 | 440 | 576.3 | 3 | 0 | 0 | 156.3 | 440 | 576.3 | 2.2 |
| DBM-25-217 | 0 | 388.3 | 1.1 | 0 | 0 | 106.7 | 272 | 388.3 | 1.1 | 0 | 0 | 106.7 | 272 | 388.3 | 2.1 |
| DBM-25-218 | 0 | 601 | 4 | 0 | 0 | 171.1 | 504 | 601 | 4 | 0 | 0 | 171.1 | 504 | 601 | 2.6 |
| DBM-25-219 | 0 | 610 | 4.5 | 1 | 0 | 159.7 | 463 | 610 | 4.5 | 1 | 0 | 159.7 | 463 | 610 | 2.9 |
| DBM-25-220 | 0.0145 | 580.2 | 3.6 | 0 | 0 | 161.6 | 449 | 590.764 | 3.8 | 0 | 0 | 164.568 | 457.246 | 590.764 | 2.6 |
| DBM-25-221 | 0.0314 | 552.6 | 2.7 | 0 | 0 | 155.8 | 432.5 | 574.769 | 3 | 0 | 0 | 162.107 | 450.01 | 574.769 | 2.2 |
| DBM-25-222 | 0.0279 | 491.7 | 2.5 | 0 | 0 | 142 | 390 | 508.642 | 2.7 | 0 | 0 | 146.943 | 403.576 | 508.642 | 2.7 |
| DBM-25-223 | 0 | 663.1 | 4.9 | 1 | 0 | 178.8 | 496.5 | 663.1 | 4.9 | 1 | 0 | 178.8 | 496.5 | 663.1 | 2.6 |
| DBM-25-224 | 0.0484 | 571.1 | 2.9 | 0 | 0 | 166.4 | 476 | 607.367 | 3.4 | 0 | 0 | 177.06 | 506.495 | 607.367 | 2.2 |
| DBM-25-225 | 0 | 569.6 | 3 | 0 | 0 | 157.9 | 420.5 | 569.6 | 3 | 0 | 0 | 157.9 | 420.5 | 569.6 | 2.3 |
| DBM-25-226 | 0.0688 | 536.4 | 2.7 | 0 | 0 | 149.7 | 435 | 586.744 | 3.3 | 0 | 0 | 163.882 | 476.211 | 586.744 | 2.3 |
| DBM-26-001 | 0 | 386.7 | 1.1 | 0 | 0 | 111.7 | 314 | 386.7 | 1.1 | 0 | 0 | 111.7 | 314 | 386.7 | 2.1 |
| DBM-26-002 | 0.0893 | 625.3 | 4.6 | 1 | 0 | 162.4 | 471 | 699.607 | 6 | 1 | 0 | 181.854 | 527.422 | 699.607 | 2.8 |
| DBM-26-003 | 0.1072 | 369.6 | 1.1 | 0 | 0 | 104.9 | 275.5 | 429.358 | 1.6 | 0 | 0 | 122.093 | 320.655 | 429.358 | 2.3 |
| DBM-26-004 | 0.1167 | 453.4 | 2.2 | 0 | 0 | 125.2 | 363.5 | 529.734 | 3.2 | 0 | 0 | 146.514 | 425.381 | 529.734 | 2.8 |
| DBM-26-005 | -0.0005 | 676.7 | 5.6 | 1 | 0 | 175.8 | 516 | 676.298 | 5.6 | 1 | 0 | 175.695 | 515.691 | 676.298 | 2.8 |
| DBM-26-006 | 0.1426 | 423.5 | 2.3 | 0 | 0 | 118.4 | 321 | 515.585 | 3.7 | 0 | 0 | 144.452 | 391.632 | 515.585 | 3.5 |
| DBM-26-007 | 0 | 473.6 | 2 | 0 | 0 | 133.1 | 353 | 473.6 | 2 | 0 | 0 | 133.1 | 353 | 473.6 | 2.3 |
| DBM-26-008 | 0.1616 | 465.4 | 2.6 | 0 | 0 | 131.4 | 386 | 576.797 | 4.3 | 1 | 0 | 153.439 | 450.74 | 576.797 | 3.2 |
| DBM-26-009 | 0.0035 | 628.8 | 3.8 | 0 | 0 | 178.5 | 488 | 631.514 | 3.8 | 0 | 0 | 179.276 | 490.123 | 631.514 | 2.3 |
| DBM-26-010 | 0.181 | 476.6 | 2.7 | 0 | 0 | 133 | 381.5 | 616.737 | 5 | 1 | 0 | 162.085 | 464.929 | 616.737 | 3.1 |
| DBM-26-011 | 0.0229 | 666.5 | 4.2 | 1 | 0 | 175.7 | 512 | 685.703 | 4.5 | 1 | 0 | 180.801 | 526.864 | 685.703 | 2.2 |
| DBM-26-012 | 0 | 556.9 | 2.6 | 0 | 0 | 158.5 | 435 | 556.9 | 2.6 | 0 | 0 | 158.5 | 435 | 556.9 | 2.1 |
| DBM-26-013 | 0.0429 | 453.2 | 2.3 | 0 | 0 | 129.3 | 371.5 | 478.463 | 2.6 | 0 | 0 | 136.588 | 392.44 | 478.463 | 3 |
| DBM-26-014 | 0 | 555.7 | 3.2 | 0 | 0 | 153.6 | 423 | 555.7 | 3.2 | 0 | 0 | 153.6 | 423 | 555.7 | 2.6 |
| DBM-26-015 | 0.0608 | 457 | 2.3 | 0 | 0 | 130 | 349.5 | 493.063 | 2.8 | 0 | 0 | 140.372 | 377.385 | 493.063 | 2.9 |
| DBM-26-016 | -0.0045 | 556.5 | 2.7 | 0 | 0 | 151 | 439.5 | 553.417 | 2.7 | 0 | 0 | 150.156 | 437.043 | 553.417 | 2.1 |
| DBM-26-017 | -0.002 | 537.2 | 2.9 | 0 | 0 | 145.4 | 412.5 | 535.895 | 2.9 | 0 | 0 | 145.043 | 411.489 | 535.895 | 2.5 |
| DBM-26-018 | 0 | 567.7 | 3.8 | 0 | 0 | 159.4 | 441 | 567.7 | 3.8 | 0 | 0 | 159.4 | 441 | 567.7 | 2.9 |
| DBM-26-019 | 0 | 564.2 | 3.7 | 0 | 0 | 157.9 | 434 | 564.2 | 3.7 | 0 | 0 | 157.9 | 434 | 564.2 | 2.8 |
| DBM-26-020 | 0 | 474.9 | 1.9 | 0 | 0 | 128.9 | 374.5 | 474.9 | 1.9 | 0 | 0 | 128.9 | 374.5 | 474.9 | 2.2 |
| DBM-26-021 | 0 | 579 | 4.1 | 1 | 0 | 153.6 | 392.5 | 579 | 4.1 | 1 | 0 | 153.6 | 392.5 | 579 | 3 |
| DBM-26-022 | 0 | 477.2 | 2.3 | 0 | 0 | 135.5 | 368 | 477.2 | 2.3 | 0 | 0 | 135.5 | 368 | 477.2 | 2.6 |
| DBM-26-023 | 0 | 591.9 | 4.2 | 1 | 0 | 158.6 | 451 | 591.9 | 4.2 | 1 | 0 | 158.6 | 451 | 591.9 | 2.9 |
| DBM-26-024 | 0 | 525.2 | 3 | 0 | 0 | 146.5 | 417 | 525.2 | 3 | 0 | 0 | 146.5 | 417 | 525.2 | 2.7 |
| DBM-26-025 | 0.002 | 504.8 | 3 | 0 | 0 | 142.6 | 409 | 506.069 | 3 | 0 | 0 | 142.962 | 410.039 | 506.069 | 3 |
| DBM-26-026 | 0.0135 | 548.2 | 3.4 | 0 | 0 | 149 | 401.5 | 557.462 | 3.5 | 0 | 0 | 151.54 | 408.346 | 557.462 | 2.8 |
| DBM-26-027 | 0.017 | 466.7 | 2.3 | 0 | 0 | 125.7 | 377.5 | 476.684 | 2.4 | 0 | 0 | 128.418 | 385.663 | 476.684 | 2.8 |
| DBM-26-029 | 0 | 459 | 2.8 | 0 | 0 | 129.6 | 363 | 459 | 2.8 | 0 | 0 | 129.6 | 363 | 459 | 3.5 |
| DBM-26-030 | 0.0489 | 574.1 | 3.4 | 0 | 0 | 160.7 | 446 | 610.242 | 3.9 | 0 | 0 | 170.906 | 474.325 | 610.242 | 2.5 |
| DBM-26-031 | 0 | 558.9 | 3.3 | 0 | 0 | 161.8 | 470 | 558.9 | 3.3 | 0 | 0 | 161.8 | 470 | 558.9 | 2.6 |
| DBM-26-032 | 0.0698 | 633.2 | 3.9 | 0 | 0 | 178.3 | 491 | 692.155 | 4.8 | 1 | 0 | 183.31 | 504.798 | 692.155 | 2.3 |
| DBM-26-033 | 0 | 633.2 | 4.4 | 1 | 0 | 163.5 | 436.5 | 633.2 | 4.4 | 1 | 0 | 163.5 | 436.5 | 633.2 | 2.6 |
| DBM-26-034 | 0.0903 | 619.2 | 3.8 | 0 | 0 | 172.8 | 496 | 695.655 | 5 | 1 | 0 | 182.528 | 523.922 | 695.655 | 2.3 |
| DBM-26-035 | 0 | 577.5 | 4.5 | 1 | 0 | 151.1 | 425.5 | 577.5 | 4.5 | 1 | 0 | 151.1 | 425.5 | 577.5 | 3.3 |
| DBM-26-036 | 0.1082 | 459.3 | 2.1 | 0 | 0 | 128.8 | 364.5 | 529.699 | 2.9 | 0 | 0 | 148.759 | 420.984 | 529.699 | 2.6 |
| DBM-26-037 | 0 | 354.7 | 1.2 | 0 | 0 | 102.9 | 282.5 | 354.7 | 1.2 | 0 | 0 | 102.9 | 282.5 | 354.7 | 2.8 |
| DBM-26-038 | 0.1252 | 500.7 | 2.6 | 0 | 0 | 138.2 | 368 | 590.841 | 3.8 | 0 | 0 | 163.331 | 434.919 | 590.841 | 2.7 |
| DBM-26-039 | 0 | 463.1 | 1.7 | 0 | 0 | 132.8 | 344 | 463.1 | 1.7 | 0 | 0 | 132.8 | 344 | 463.1 | 2.1 |
| DBM-26-040 | 0.1416 | 385.1 | 1.5 | 0 | 0 | 108.4 | 291 | 465.396 | 2.4 | 0 | 0 | 131.299 | 352.474 | 465.396 | 2.9 |

… (45 more rows and more columns in the original file)

**Sheet: Gains**

| Expected annual gain by change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Six-month effect doubled (C. Phillips, 06/04/2026). Net recovery \$34.00 per extra accepted cc, less running costs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | cc accepted, six months | Re-demins | Non-transplant lots | Knife changes | Acid, first cycle (L) | Milling yield | First-pass calcium | Overall yield (cc/g) | Extra cc per year | Value per year | Extra knife cost | Re-demin cost change | Acid cost change | FS-2 set-up time | Net gain per year |
| 0 Actual | 36760.5 | 10 | 4 | 8 | 970 | 0.7717 | 0.8557 | 0.5835 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 Knife limit | 39261.2 | 15 | 1 | 16 | 970 | 0.811 | 0.8351 | 0.6232 | 5001.35 | 170046 | 8840 | 6200 | 0 | 0 | 155006 |
| 1+2 Knife + acid | 39993.1 | 0 | 0 | 16 | 1012.12 | 0.811 | 1 | 0.6348 | 6465.21 | 219817 | 8840 | -12400 | 547.602 | 0 | 222830 |
| 1+2+3 All | 40777 | 0 | 0 | 16 | 1012.12 | 0.811 | 1 | 0.6473 | 8033 | 273122 | 8840 | -12400 | 547.602 | 780 | 275354 |
| 2 alone: acid | 38038.5 | 0 | 0 | 8 | 962.574 | 0.7717 | 1 | 0.6038 | 2556.02 | 86904.6 | 0 | -12400 | -96.538 | 0 | 99401.1 |
| 3 alone: FS-2 | 37487.4 | 10 | 4 | 8 | 970 | 0.7717 | 0.8557 | 0.595 | 1453.81 | 49429.7 | 0 | 0 | 0 | 780 | 48649.7 |
| Gain credited to each recommendation (in priority order; each added to the ones before it, so nothing is counted twice) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recommendation | Extra cc per year | Net gain per year | If it were the only change: cc | If it were the only change: net \$ | Why the two differ |   |   |   |   |   |   |   |   |   |   |
| 1. Knife-hour limit of 10 h at set-up | 5001.35 | 155006 | 5001.35 | 155006 |   |   |   |   |   |   |   |   |   |   |   |
| 2. Acid by bone weight, 20 mL/g | 1463.87 | 67823.9 | 2556.02 | 99401.1 | The knife limit already saves three of the four non-transplant lots |   |   |   |   |   |   |   |   |   |   |
| 3. FS-2 set by the average of five jars | 1567.79 | 52524.8 | 1453.81 | 48649.7 | More DBM reaches the fill step |   |   |   |   |   |   |   |   |   |   |
| Total | 8033 | 275354 |   |   | Equals scenario 1+2+3 |   |   |   |   |   |   |   |   |   |   |
| Cautious case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife limit: cc per year from non-transplant lots saved | 1939.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife limit: cc per year from all other lots | 3061.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife limit: net \$ if no lot is saved | 89066.3 | If the three lots stayed non-transplant under change 1, change 2 would save them instead, so the total barely moves. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 calendar-year gain (1 and 3 from July 1; 2 from October 1) | 119753 | Share of the annual net gain, for planning. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Re-demineralization loses DBM as well as costing \$620 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DBM recovery, lots not re-demineralized | 0.2825 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DBM recovery, re-demineralized lots | 0.2655 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Recovery lost per re-demineralization | 0.0171 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| in accepted cc, average lot | 29.3937 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| full cost of one re-demineralization | 1619.38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cross-check: hand estimates from period totals, without the model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change on its own | Hand estimate, cc per year | Model, cc per year | How |   |   |   |   |   |   |   |   |   |   |   |   |
| Knife limit | 5034.86 | 5001.35 | Lots started at 10 h or more brought to the sharp-knife yield, plus DBM in the three saved lots (all but DBM-26-082), less DBM lost in the extra re-demins |   |   |   |   |   |   |   |   |   |   |   |   |
| Acid by weight | 2549.72 | 2556.02 | DBM in the four non-transplant lots, plus DBM lost in ten re-demins |   |   |   |   |   |   |   |   |   |   |   |   |
| FS-2 set-up | 1455.57 | 1453.81 | FS-2 grams at the FS-1 fill yield |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Data checks |   |   |   |   |
|---|---|---|---|---|
| Check | Result | Expected | Status | Comment |
| Lots milled | 98 | 98 | OK |   |
| Lots demineralized | 97 | 97 | OK | DBM-26-028 withdrawn after milling |
| Lots filled | 93 | 93 | OK | Four non-transplant lots not filled |
| Lots with check weights | 93 | 93 | OK |   |
| Bone charge differs from in-range less 5.0 g (lots) | 0 | 0 | OK |   |
| cc filled differs from jar counts (lots) | 0 | 0 | OK |   |
| cc accepted differs from filled less rejected (lots) | 0 | 0 | OK |   |
| Station on fill record differs from check weights (lots) | 0 | 0 | OK | Both lists are in the same lot order |
| Model block 0 less actual accepted cc | 0 | 0 | OK |   |
| Knife changes in the period, from the log | 8 | 8 | OK |   |
| Lots outside 0.57 - 0.63 N | 0 | 0 | OK |   |
| Lots outside 165 - 195 min | 0 | 0 | OK |   |
| Lots outside 20 - 25 C | 1 | 0 | CHECK | DBM-26-046, 03/23/2026, 19.8 C (validated 20 - 25 C). Ca 1.5%, released. Quality to confirm a deviation is on file. |
| Lots with residual moisture above 6.0% | 0 | 0 | OK | DBM-26-060 was re-lyophilized after 6.8% (door gasket) |
| Largest bone charge with the knife limit (g) | 694.607 | &lt;= 700 | OK | Stays inside 250 - 700 g, so no lot needs splitting |
| Acid for that charge at the chosen ratio (L) | 13.8921 | &lt;= 15 | OK | Vessel working volume 5 - 15 L |

**Sheet: Lots**

| One row per lot: source data joined, with lot-level calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All columns look up the Data sheets. The withdrawn lot is kept for knife hours but has Counted = 0 and is left out of every yield (MP-214 sec. 7). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Mill | Mill date | Mill charge (g) | Hours start | Hours end | In-range (g) | Fines (g) | Oversize (g) | Passes | Counted (1/0) | Knife hours at start | Knife hours, mid-run | Milling yield | Fines, % of charge | Bone charge (g) |
| DBM-25-213 | M-1 | 2025-12-04 | 745.1 | 2214.7 | 2216.6 | 613.1 | 95.7 | 21 | 2 | 1 | 3.5 | 4.45 | 0.8228 | 0.1284 | 608.1 |
| DBM-25-214 | M-2 | 2025-12-05 | 477.8 | 1987.4 | 1988.9 | 393.4 | 61.6 | 15.5 | 2 | 1 | 6.2 | 6.95 | 0.8234 | 0.1289 | 388.4 |
| DBM-25-215 | M-1 | 2025-12-09 | 613.2 | 2216.7 | 2218.3 | 471.7 | 102.1 | 25.1 | 2 | 1 | 5.5 | 6.3 | 0.7692 | 0.1665 | 466.7 |
| DBM-25-216 | M-2 | 2025-12-10 | 689.5 | 1989 | 1990.7 | 576.3 | 86.9 | 17.7 | 2 | 1 | 7.8 | 8.65 | 0.8358 | 0.126 | 571.3 |
| DBM-25-217 | M-1 | 2025-12-11 | 487.9 | 2218.4 | 2219.7 | 388.3 | 70.9 | 13.7 | 3 | 1 | 7.2 | 7.85 | 0.7959 | 0.1453 | 383.3 |
| DBM-25-218 | M-2 | 2025-12-15 | 723.4 | 1990.8 | 1992.9 | 601 | 87.8 | 19.5 | 3 | 1 | 9.6 | 10.65 | 0.8308 | 0.1214 | 596 |
| DBM-25-219 | M-1 | 2025-12-15 | 781.2 | 2219.8 | 2221.7 | 610 | 130.5 | 27.2 | 2 | 1 | 8.6 | 9.55 | 0.7808 | 0.1671 | 605 |
| DBM-25-220 | M-1 | 2025-12-16 | 730.5 | 2221.8 | 2223.5 | 580.2 | 117.4 | 16.7 | 2 | 1 | 10.6 | 11.45 | 0.7943 | 0.1607 | 575.2 |
| DBM-25-221 | M-1 | 2025-12-16 | 705.7 | 2223.6 | 2225.1 | 552.6 | 119.8 | 21.4 | 3 | 1 | 12.4 | 13.15 | 0.7831 | 0.1698 | 547.6 |
| DBM-25-222 | M-2 | 2025-12-17 | 606.7 | 1993 | 1995 | 491.7 | 96.9 | 11.8 | 2 | 1 | 11.8 | 12.8 | 0.8104 | 0.1597 | 486.7 |
| DBM-25-223 | M-1 | 2025-12-19 | 832 | 2225.2 | 2227.1 | 663.1 | 133 | 19.1 | 2 | 1 | 0.1 | 1.05 | 0.797 | 0.1599 | 658.1 |
| DBM-25-224 | M-2 | 2025-12-23 | 749.8 | 1995.1 | 1997 | 571.1 | 144.2 | 21.8 | 3 | 1 | 13.9 | 14.85 | 0.7617 | 0.1923 | 566.1 |
| DBM-25-225 | M-1 | 2025-12-23 | 710.9 | 2227.2 | 2229.1 | 569.6 | 112.1 | 17.7 | 2 | 1 | 2.1 | 3.05 | 0.8012 | 0.1577 | 564.6 |
| DBM-25-226 | M-2 | 2025-12-30 | 731.6 | 1997.1 | 1999.1 | 536.4 | 158 | 18.9 | 2 | 1 | 15.9 | 16.9 | 0.7332 | 0.216 | 531.4 |
| DBM-26-001 | M-1 | 2026-01-05 | 476.2 | 2229.2 | 2230.7 | 386.7 | 68.3 | 11.7 | 2 | 1 | 4.1 | 4.85 | 0.8121 | 0.1434 | 381.7 |
| DBM-26-002 | M-2 | 2026-01-06 | 832.5 | 1999.2 | 2001.1 | 625.3 | 176.7 | 19 | 3 | 1 | 18 | 18.95 | 0.7511 | 0.2123 | 620.3 |
| DBM-26-003 | M-2 | 2026-01-06 | 557.4 | 2001.2 | 2002.7 | 369.6 | 156.5 | 20.4 | 3 | 1 | 20 | 20.75 | 0.6631 | 0.2808 | 364.6 |
| DBM-26-004 | M-2 | 2026-01-08 | 654.2 | 2002.8 | 2004.5 | 453.4 | 170.4 | 14.1 | 2 | 1 | 21.6 | 22.45 | 0.6931 | 0.2605 | 448.4 |
| DBM-26-005 | M-1 | 2026-01-09 | 806.6 | 2230.8 | 2232.7 | 676.7 | 101.1 | 13.3 | 2 | 1 | 5.7 | 6.65 | 0.839 | 0.1253 | 671.7 |
| DBM-26-006 | M-2 | 2026-01-12 | 645.7 | 2004.6 | 2006.4 | 423.5 | 184.9 | 21.3 | 3 | 1 | 23.4 | 24.3 | 0.6559 | 0.2864 | 418.5 |
| DBM-26-007 | M-1 | 2026-01-20 | 561.9 | 2232.8 | 2234.5 | 473.6 | 66.7 | 9.3 | 2 | 1 | 7.7 | 8.55 | 0.8429 | 0.1187 | 468.6 |
| DBM-26-008 | M-2 | 2026-01-20 | 689.5 | 2006.5 | 2008.3 | 465.4 | 199.5 | 17.3 | 2 | 1 | 25.3 | 26.2 | 0.675 | 0.2893 | 460.4 |
| DBM-26-009 | M-1 | 2026-01-21 | 777.4 | 2234.6 | 2236.3 | 628.8 | 107.4 | 25.3 | 2 | 1 | 9.5 | 10.35 | 0.8089 | 0.1382 | 623.8 |
| DBM-26-010 | M-2 | 2026-01-23 | 774.2 | 2008.4 | 2010.3 | 476.6 | 266.4 | 16.2 | 3 | 1 | 27.2 | 28.15 | 0.6156 | 0.3441 | 471.6 |
| DBM-26-011 | M-1 | 2026-01-23 | 837.2 | 2236.4 | 2238.4 | 666.5 | 128 | 29.8 | 2 | 1 | 11.3 | 12.3 | 0.7961 | 0.1529 | 661.5 |
| DBM-26-012 | M-2 | 2026-01-26 | 686.3 | 2010.4 | 2012.2 | 556.9 | 100.4 | 12.6 | 2 | 1 | 0.1 | 1 | 0.8115 | 0.1463 | 551.9 |
| DBM-26-013 | M-1 | 2026-01-27 | 589.1 | 2238.5 | 2240.3 | 453.2 | 109.8 | 16.4 | 2 | 1 | 13.4 | 14.3 | 0.7693 | 0.1864 | 448.2 |
| DBM-26-014 | M-2 | 2026-02-02 | 699.2 | 2012.3 | 2014 | 555.7 | 103.1 | 20.7 | 2 | 1 | 2 | 2.85 | 0.7948 | 0.1475 | 550.7 |
| DBM-26-015 | M-1 | 2026-02-06 | 592.8 | 2240.4 | 2242 | 457 | 110.5 | 18.4 | 2 | 1 | 15.3 | 16.1 | 0.7709 | 0.1864 | 452 |
| DBM-26-016 | M-2 | 2026-02-06 | 687 | 2014.1 | 2015.8 | 556.5 | 98.7 | 14.6 | 2 | 1 | 3.8 | 4.65 | 0.81 | 0.1437 | 551.5 |
| DBM-26-017 | M-1 | 2026-02-10 | 654.2 | 2242.1 | 2243.7 | 537.2 | 91.4 | 10.4 | 2 | 1 | 0.1 | 0.9 | 0.8212 | 0.1397 | 532.2 |
| DBM-26-018 | M-1 | 2026-02-10 | 705.8 | 2243.8 | 2245.5 | 567.7 | 106.4 | 20.2 | 2 | 1 | 1.8 | 2.65 | 0.8043 | 0.1508 | 562.7 |
| DBM-26-019 | M-1 | 2026-02-12 | 687.5 | 2245.6 | 2247.4 | 564.2 | 92.8 | 15.4 | 2 | 1 | 3.6 | 4.5 | 0.8207 | 0.135 | 559.2 |
| DBM-26-020 | M-2 | 2026-02-12 | 583.9 | 2015.9 | 2017.2 | 474.9 | 82 | 14.3 | 2 | 1 | 5.6 | 6.25 | 0.8133 | 0.1404 | 469.9 |
| DBM-26-021 | M-1 | 2026-02-13 | 708.6 | 2247.5 | 2249.2 | 579 | 97.6 | 19.1 | 2 | 1 | 5.5 | 6.35 | 0.8171 | 0.1377 | 574 |
| DBM-26-022 | M-2 | 2026-02-16 | 581.5 | 2017.3 | 2018.9 | 477.2 | 75.5 | 12.7 | 2 | 1 | 7 | 7.8 | 0.8206 | 0.1298 | 472.2 |
| DBM-26-023 | M-1 | 2026-02-17 | 712.8 | 2249.3 | 2251.2 | 591.9 | 89.3 | 23.7 | 3 | 1 | 7.3 | 8.25 | 0.8304 | 0.1253 | 586.9 |
| DBM-26-024 | M-2 | 2026-02-18 | 653.5 | 2019 | 2020.6 | 525.2 | 97.1 | 14.7 | 3 | 1 | 8.7 | 9.5 | 0.8037 | 0.1486 | 520.2 |
| DBM-26-025 | M-1 | 2026-02-18 | 636.4 | 2251.3 | 2253.1 | 504.8 | 102.6 | 17 | 2 | 1 | 9.3 | 10.2 | 0.7932 | 0.1612 | 499.8 |
| DBM-26-026 | M-2 | 2026-02-19 | 687.9 | 2020.7 | 2022.6 | 548.2 | 95.9 | 25.2 | 3 | 1 | 10.4 | 11.35 | 0.7969 | 0.1394 | 543.2 |
| DBM-26-027 | M-1 | 2026-02-20 | 588.9 | 2253.2 | 2254.7 | 466.7 | 91 | 19 | 3 | 1 | 11.2 | 11.95 | 0.7925 | 0.1545 | 461.7 |
| DBM-26-028 | M-2 | 2026-02-20 | 445.3 | 2022.7 | 2024.1 | 341.5 | 87.2 | 10.8 | 2 | 0 | 12.4 | 13.1 | 0.7669 | 0.1958 |   |
| DBM-26-029 | M-1 | 2026-02-23 | 580.8 | 2254.8 | 2256.4 | 459 | 100.2 | 12.3 | 3 | 1 | 0.1 | 0.9 | 0.7903 | 0.1725 | 454 |
| DBM-26-030 | M-2 | 2026-02-24 | 739.6 | 2024.2 | 2026.2 | 574.1 | 128.8 | 21.9 | 2 | 1 | 13.9 | 14.9 | 0.7762 | 0.1741 | 569.1 |
| DBM-26-031 | M-1 | 2026-02-24 | 694.4 | 2256.5 | 2258.2 | 558.9 | 99.6 | 21.9 | 2 | 1 | 1.8 | 2.65 | 0.8049 | 0.1434 | 553.9 |
| DBM-26-032 | M-2 | 2026-02-25 | 844.5 | 2026.3 | 2028.3 | 633.2 | 176.6 | 15.9 | 2 | 1 | 16 | 17 | 0.7498 | 0.2091 | 628.2 |
| DBM-26-033 | M-1 | 2026-02-25 | 772.7 | 2258.3 | 2260.3 | 633.2 | 119.9 | 12 | 2 | 1 | 3.6 | 4.6 | 0.8195 | 0.1552 | 628.2 |
| DBM-26-034 | M-2 | 2026-03-02 | 847.1 | 2028.4 | 2030.3 | 619.2 | 184.6 | 25.1 | 2 | 1 | 18.1 | 19.05 | 0.731 | 0.2179 | 614.2 |
| DBM-26-035 | M-1 | 2026-03-03 | 703 | 2260.4 | 2262.1 | 577.5 | 96 | 15.8 | 2 | 1 | 5.7 | 6.55 | 0.8215 | 0.1366 | 572.5 |
| DBM-26-036 | M-2 | 2026-03-04 | 650.6 | 2030.4 | 2031.9 | 459.3 | 160 | 17.4 | 2 | 1 | 20.1 | 20.85 | 0.706 | 0.2459 | 454.3 |
| DBM-26-037 | M-1 | 2026-03-04 | 436.5 | 2262.2 | 2263.7 | 354.7 | 60.9 | 11.5 | 2 | 1 | 7.5 | 8.25 | 0.8126 | 0.1395 | 349.7 |
| DBM-26-038 | M-2 | 2026-03-05 | 720.2 | 2032 | 2033.7 | 500.7 | 189.8 | 17.1 | 2 | 1 | 21.7 | 22.55 | 0.6952 | 0.2635 | 495.7 |
| DBM-26-039 | M-1 | 2026-03-06 | 553.6 | 2263.8 | 2265.4 | 463.1 | 66.4 | 16.5 | 3 | 1 | 9.1 | 9.9 | 0.8365 | 0.1199 | 458.1 |
| DBM-26-040 | M-2 | 2026-03-09 | 567 | 2033.8 | 2035.2 | 385.1 | 156.8 | 10.5 | 3 | 1 | 23.5 | 24.2 | 0.6792 | 0.2765 | 380.1 |
| DBM-26-041 | M-1 | 2026-03-12 | 644.3 | 2265.5 | 2267.2 | 521.3 | 90.9 | 20.6 | 2 | 1 | 10.8 | 11.65 | 0.8091 | 0.1411 | 516.3 |
| DBM-26-042 | M-2 | 2026-03-13 | 673.9 | 2035.3 | 2037.2 | 456.6 | 188.2 | 16.2 | 2 | 1 | 25 | 25.95 | 0.6775 | 0.2793 | 451.6 |
| DBM-26-043 | M-1 | 2026-03-13 | 743.9 | 2267.3 | 2269.3 | 581.5 | 136.5 | 11.6 | 2 | 1 | 12.6 | 13.6 | 0.7817 | 0.1835 | 576.5 |

… (41 more rows and more columns in the original file)

**Sheet: Data\_Mill**

| Source: lot history, sheet 1 Milling |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot | Donor ID | Donor age | Sex | Mill date | Mill | Tech | Mill charge (g) | Hourmeter start | Hourmeter end | Passes | In-range 125-850 um (g) | Fines &lt;125 um (g) | Oversize &gt;850 um (g) | Remarks |
| DBM-25-213 | D25-0620 | 47 | M | 2025-12-04 | M-1 | AJ | 745.1 | 2214.7 | 2216.6 | 2 | 613.1 | 95.7 | 21 |   |
| DBM-25-214 | D25-0622 | 36 | M | 2025-12-05 | M-2 | SC | 477.8 | 1987.4 | 1988.9 | 2 | 393.4 | 61.6 | 15.5 |   |
| DBM-25-215 | D25-0623 | 27 | M | 2025-12-09 | M-1 | SC | 613.2 | 2216.7 | 2218.3 | 2 | 471.7 | 102.1 | 25.1 |   |
| DBM-25-216 | D25-0625 | 34 | F | 2025-12-10 | M-2 | MS | 689.5 | 1989 | 1990.7 | 2 | 576.3 | 86.9 | 17.7 |   |
| DBM-25-217 | D25-0627 | 44 | F | 2025-12-11 | M-1 | MS | 487.9 | 2218.4 | 2219.7 | 3 | 388.3 | 70.9 | 13.7 |   |
| DBM-25-218 | D25-0631 | 34 | M | 2025-12-15 | M-2 | AJ | 723.4 | 1990.8 | 1992.9 | 3 | 601 | 87.8 | 19.5 |   |
| DBM-25-219 | D25-0633 | 65 | M | 2025-12-15 | M-1 | SC | 781.2 | 2219.8 | 2221.7 | 2 | 610 | 130.5 | 27.2 |   |
| DBM-25-220 | D25-0636 | 67 | M | 2025-12-16 | M-1 | SC | 730.5 | 2221.8 | 2223.5 | 2 | 580.2 | 117.4 | 16.7 |   |
| DBM-25-221 | D25-0640 | 25 | M | 2025-12-16 | M-1 | AJ | 705.7 | 2223.6 | 2225.1 | 3 | 552.6 | 119.8 | 21.4 |   |
| DBM-25-222 | D25-0641 | 37 | M | 2025-12-17 | M-2 | AJ | 606.7 | 1993 | 1995 | 2 | 491.7 | 96.9 | 11.8 |   |
| DBM-25-223 | D25-0644 | 70 | F | 2025-12-19 | M-1 | MS | 832 | 2225.2 | 2227.1 | 2 | 663.1 | 133 | 19.1 |   |
| DBM-25-224 | D25-0646 | 69 | M | 2025-12-23 | M-2 | MS | 749.8 | 1995.1 | 1997 | 3 | 571.1 | 144.2 | 21.8 |   |
| DBM-25-225 | D25-0649 | 67 | M | 2025-12-23 | M-1 | SC | 710.9 | 2227.2 | 2229.1 | 2 | 569.6 | 112.1 | 17.7 |   |
| DBM-25-226 | D25-0652 | 46 | M | 2025-12-30 | M-2 | AJ | 731.6 | 1997.1 | 1999.1 | 2 | 536.4 | 158 | 18.9 |   |
| DBM-26-001 | D26-0006 | 40 | M | 2026-01-05 | M-1 | SC | 476.2 | 2229.2 | 2230.7 | 2 | 386.7 | 68.3 | 11.7 |   |
| DBM-26-002 | D26-0009 | 45 | M | 2026-01-06 | M-2 | AJ | 832.5 | 1999.2 | 2001.1 | 3 | 625.3 | 176.7 | 19 |   |
| DBM-26-003 | D26-0010 | 73 | M | 2026-01-06 | M-2 | SC | 557.4 | 2001.2 | 2002.7 | 3 | 369.6 | 156.5 | 20.4 |   |
| DBM-26-004 | D26-0011 | 32 | M | 2026-01-08 | M-2 | AJ | 654.2 | 2002.8 | 2004.5 | 2 | 453.4 | 170.4 | 14.1 |   |
| DBM-26-005 | D26-0014 | 23 | M | 2026-01-09 | M-1 | SC | 806.6 | 2230.8 | 2232.7 | 2 | 676.7 | 101.1 | 13.3 |   |
| DBM-26-006 | D26-0016 | 46 | M | 2026-01-12 | M-2 | AJ | 645.7 | 2004.6 | 2006.4 | 3 | 423.5 | 184.9 | 21.3 |   |
| DBM-26-007 | D26-0019 | 36 | F | 2026-01-20 | M-1 | MS | 561.9 | 2232.8 | 2234.5 | 2 | 473.6 | 66.7 | 9.3 |   |
| DBM-26-008 | D26-0020 | 53 | M | 2026-01-20 | M-2 | AJ | 689.5 | 2006.5 | 2008.3 | 2 | 465.4 | 199.5 | 17.3 |   |
| DBM-26-009 | D26-0022 | 57 | M | 2026-01-21 | M-1 | MS | 777.4 | 2234.6 | 2236.3 | 2 | 628.8 | 107.4 | 25.3 |   |
| DBM-26-010 | D26-0026 | 73 | F | 2026-01-23 | M-2 | SC | 774.2 | 2008.4 | 2010.3 | 3 | 476.6 | 266.4 | 16.2 |   |
| DBM-26-011 | D26-0029 | 59 | M | 2026-01-23 | M-1 | AJ | 837.2 | 2236.4 | 2238.4 | 2 | 666.5 | 128 | 29.8 |   |
| DBM-26-012 | D26-0031 | 21 | M | 2026-01-26 | M-2 | AJ | 686.3 | 2010.4 | 2012.2 | 2 | 556.9 | 100.4 | 12.6 |   |
| DBM-26-013 | D26-0032 | 59 | M | 2026-01-27 | M-1 | MS | 589.1 | 2238.5 | 2240.3 | 2 | 453.2 | 109.8 | 16.4 |   |
| DBM-26-014 | D26-0036 | 44 | M | 2026-02-02 | M-2 | SC | 699.2 | 2012.3 | 2014 | 2 | 555.7 | 103.1 | 20.7 |   |
| DBM-26-015 | D26-0039 | 69 | F | 2026-02-06 | M-1 | MS | 592.8 | 2240.4 | 2242 | 2 | 457 | 110.5 | 18.4 |   |
| DBM-26-016 | D26-0041 | 33 | M | 2026-02-06 | M-2 | MS | 687 | 2014.1 | 2015.8 | 2 | 556.5 | 98.7 | 14.6 |   |
| DBM-26-017 | D26-0045 | 56 | F | 2026-02-10 | M-1 | MS | 654.2 | 2242.1 | 2243.7 | 2 | 537.2 | 91.4 | 10.4 |   |
| DBM-26-018 | D26-0049 | 50 | M | 2026-02-10 | M-1 | AJ | 705.8 | 2243.8 | 2245.5 | 2 | 567.7 | 106.4 | 20.2 |   |
| DBM-26-019 | D26-0053 | 31 | M | 2026-02-12 | M-1 | SC | 687.5 | 2245.6 | 2247.4 | 2 | 564.2 | 92.8 | 15.4 |   |
| DBM-26-020 | D26-0057 | 46 | F | 2026-02-12 | M-2 | AJ | 583.9 | 2015.9 | 2017.2 | 2 | 474.9 | 82 | 14.3 |   |
| DBM-26-021 | D26-0059 | 63 | M | 2026-02-13 | M-1 | AJ | 708.6 | 2247.5 | 2249.2 | 2 | 579 | 97.6 | 19.1 |   |
| DBM-26-022 | D26-0063 | 48 | F | 2026-02-16 | M-2 | SC | 581.5 | 2017.3 | 2018.9 | 2 | 477.2 | 75.5 | 12.7 |   |
| DBM-26-023 | D26-0064 | 39 | F | 2026-02-17 | M-1 | SC | 712.8 | 2249.3 | 2251.2 | 3 | 591.9 | 89.3 | 23.7 |   |
| DBM-26-024 | D26-0068 | 32 | M | 2026-02-18 | M-2 | MS | 653.5 | 2019 | 2020.6 | 3 | 525.2 | 97.1 | 14.7 |   |
| DBM-26-025 | D26-0072 | 45 | M | 2026-02-18 | M-1 | AJ | 636.4 | 2251.3 | 2253.1 | 2 | 504.8 | 102.6 | 17 |   |
| DBM-26-026 | D26-0073 | 21 | M | 2026-02-19 | M-2 | MS | 687.9 | 2020.7 | 2022.6 | 3 | 548.2 | 95.9 | 25.2 |   |
| DBM-26-027 | D26-0076 | 44 | M | 2026-02-20 | M-1 | SC | 588.9 | 2253.2 | 2254.7 | 3 | 466.7 | 91 | 19 |   |
| DBM-26-028 | D26-0080 | 68 | F | 2026-02-20 | M-2 | MS | 445.3 | 2022.7 | 2024.1 | 2 | 341.5 | 87.2 | 10.8 | WD - donor eligibility, withdrawn after milling |
| DBM-26-029 | D26-0081 | 62 | F | 2026-02-23 | M-1 | AJ | 580.8 | 2254.8 | 2256.4 | 3 | 459 | 100.2 | 12.3 |   |
| DBM-26-030 | D26-0083 | 41 | F | 2026-02-24 | M-2 | SC | 739.6 | 2024.2 | 2026.2 | 2 | 574.1 | 128.8 | 21.9 |   |
| DBM-26-031 | D26-0086 | 48 | M | 2026-02-24 | M-1 | MS | 694.4 | 2256.5 | 2258.2 | 2 | 558.9 | 99.6 | 21.9 |   |
| DBM-26-032 | D26-0090 | 74 | F | 2026-02-25 | M-2 | MS | 844.5 | 2026.3 | 2028.3 | 2 | 633.2 | 176.6 | 15.9 |   |
| DBM-26-033 | D26-0094 | 50 | F | 2026-02-25 | M-1 | MS | 772.7 | 2258.3 | 2260.3 | 2 | 633.2 | 119.9 | 12 |   |
| DBM-26-034 | D26-0095 | 31 | M | 2026-03-02 | M-2 | SC | 847.1 | 2028.4 | 2030.3 | 2 | 619.2 | 184.6 | 25.1 |   |
| DBM-26-035 | D26-0096 | 26 | M | 2026-03-03 | M-1 | AJ | 703 | 2260.4 | 2262.1 | 2 | 577.5 | 96 | 15.8 |   |
| DBM-26-036 | D26-0098 | 67 | M | 2026-03-04 | M-2 | MS | 650.6 | 2030.4 | 2031.9 | 2 | 459.3 | 160 | 17.4 |   |
| DBM-26-037 | D26-0102 | 42 | M | 2026-03-04 | M-1 | AJ | 436.5 | 2262.2 | 2263.7 | 2 | 354.7 | 60.9 | 11.5 |   |
| DBM-26-038 | D26-0104 | 70 | M | 2026-03-05 | M-2 | AJ | 720.2 | 2032 | 2033.7 | 2 | 500.7 | 189.8 | 17.1 |   |
| DBM-26-039 | D26-0106 | 52 | F | 2026-03-06 | M-1 | MS | 553.6 | 2263.8 | 2265.4 | 3 | 463.1 | 66.4 | 16.5 |   |
| DBM-26-040 | D26-0107 | 45 | F | 2026-03-09 | M-2 | MS | 567 | 2033.8 | 2035.2 | 3 | 385.1 | 156.8 | 10.5 |   |
| DBM-26-041 | D26-0111 | 39 | M | 2026-03-12 | M-1 | SC | 644.3 | 2265.5 | 2267.2 | 2 | 521.3 | 90.9 | 20.6 |   |
| DBM-26-042 | D26-0113 | 35 | F | 2026-03-13 | M-2 | MS | 673.9 | 2035.3 | 2037.2 | 2 | 456.6 | 188.2 | 16.2 |   |
| DBM-26-043 | D26-0117 | 45 | M | 2026-03-13 | M-1 | AJ | 743.9 | 2267.3 | 2269.3 | 2 | 581.5 | 136.5 | 11.6 |   |
| DBM-26-044 | D26-0121 | 55 | F | 2026-03-17 | M-2 | SC | 688.3 | 2037.3 | 2038.9 | 3 | 401 | 214.3 | 59.9 | 850 um screen blinded, 3 passes; screen replaced |

… (40 more rows in the original file)

… (4 more sheets in the original file: Data\_Demin, Data\_Fill, Data\_Checkwt, Data\_Maint)

## DBM\_Process\_Review\_June2026.docx

[Open the file](output/DBM_Process_Review_June2026.docx) · Word document, 266 KB

Lots milled December 2025 - May 2026. For the Process Review Committee meeting of June 25, 2026.  
From: Benjamin Kim, Process Engineering. Date: June 18, 2026.

#### 1. Summary and decisions needed

The line yielded 0.584 accepted cc per gram of mill charge, against a standard of 0.64 and 0.608 in the previous six months. Three causes explain most of the shortfall: knives run too long, a fixed acid volume whatever the bone weight, and overfilling at FS-2. All three can be corrected this year with the equipment we have. Together they should bring the line to about 0.647 cc/g.

**The committee is asked to approve these three changes:**

Table 1. Recommended changes in priority order

| **Change**                                                                  | **Gain, cc per year** | **Net gain per year** | **MP-214 class** |
|-----------------------------------------------------------------------------|-----------------------|-----------------------|------------------|
| 1\. Change mill knives at set-up once they have run 10 hours                | 5,000                 | \$155,000             | A                |
| 2\. Measure acid by bone weight, 20 mL per gram, in place of a fixed 10.0 L | 1,460                 | \$67,800              | B                |
| 3\. Set FS-2 by the average of five trial jars, not by one jar              | 1,570                 | \$52,500              | A                |
| **All three**                                                               | **8,030**             | **\$275,400**         |                  |

Each gain is counted on top of the changes above it, so there is no double counting. Dollar figures are net of running costs and are rounded.

- **Action 25-31: do not replace M-2.** At equal knife hours it mills as well as M-1. Its knives were left in about twice as long.

- **Action 25-32: the cause is bone charge, not titer.** Every lot gets 10.0 L of acid, so large lots come out high in calcium and small lots low.

- **Needed now, before the meeting:** M-2 was at 26.4 knife hours on May 21, with no change in the log since April 2. Its knives should be changed before the next lot, if that has not been done. MP-214 already allows this on request.

#### 2. Performance against standard

Table 2. Results by step (period totals, withdrawn lot excluded)

| **Measure**               | **Standard** | **Jun - Nov 2025**    | **Dec 2025 - May 2026** | **Result**         |
|---------------------------|--------------|-----------------------|-------------------------|--------------------|
| Lots / mill charge        |              | 94 / 61,420 g         | 97 / 63,000 g           |                    |
| Milling yield             | 80.0%        | 78.6%                 | 77.2%                   | Below, and falling |
| First-pass calcium        | 95%          | 88.3% (8 high, 3 low) | 85.6% (10 high, 4 low)  | Below, and falling |
| Demineralization recovery | 28.0%        | 28.1%                 | 28.0%                   | Meets              |
| Fill yield                | 2.90 cc/g    | 2.86 cc/g             | 2.85 cc/g               | Below              |
| Jar acceptance            | 98.5%        | 98.4%                 | 98.2%                   | Slightly below     |
| Accepted                  |              | 37,340 cc             | 36,761 cc               |                    |
| Overall yield             | 0.64 cc/g    | 0.61 cc/g             | 0.58 cc/g               | Below, and falling |

We milled 1,580 g more bone than in the previous period and accepted 580 cc less. Against standard, the six months fell 3,550 cc short: milling yield accounts for 1,390 cc, the four lots sent to research for 1,010 cc, fill yield for 690 cc and jar rejects for 120 cc. Most of the rest is the 5.0 g retain, which the standard does not allow for. Freeze-drying stayed within the moisture limit, apart from one repeat cycle for a door gasket (DBM-26-060).

#### 3. Where we lose product, and why

##### Milling: worn knives turn bone into fines

Milling yield holds at about 81% for the first 10 hours on a knife set. After that it falls by one point for every further hour, and the lost bone becomes fines below 125 um, which we discard. Both mills follow the same curve (Figure 1).

(picture: Scatter of milling yield against knife hours for M-1 and M-2. Both follow one curve: flat near 81% to 10 hours, then falling to about 58% at 33 hours.)

Figure 1. Milling yield falls with knife hours, and equally on both mills

- **Same hours, same yield.** Between 10 and 15 knife hours M-1 gave 78.7% and M-2 78.8%. Once knife hours are allowed for, the mills differ by less than half a point, which is within the scatter.

- **New knives cure M-2 at once.** Fines fell from 34% to 15% of charge after the January 26 change, and from 38% to 14% after April 2.

- **The poor months match.** Milling yield was 75%, 72% and 74% in January, March and May, when M-2 ran past 20 hours on its knives. It was 79 - 80% in the other three months.

- **The difference is the change interval.** M-1 knives were changed after 13 to 18 hours and M-2 knives after 29 and 33. MP-214 says to change knives when "visibly worn" and gives no number of hours.

Technician, a third pass and lot size each made less than one point of difference. Older donors give slightly more fines, about half a point of yield per ten years, which we cannot control.

##### Calcium: one acid volume for every lot size

Bone charges ran from 276 to 672 g, and every lot received 10.0 L of acid. A small lot therefore gets more than twice as much acid per gram as a large one. Bone charge alone explains 86% of the variation in first calcium (Figure 2).

(picture: Two scatter plots of first residual calcium. It rises steadily with bone charge and shows no pattern against HCl titer.)

Figure 2. First calcium follows bone charge, not titer (97 lots)

- **All 40 lots between 450 and 550 g passed.** All ten high results came from lots above 570 g, and all four low results from lots below 360 g.

- **Titer is not the cause.** It stayed between 0.579 and 0.622 N, inside the validated 0.57 - 0.63 N. At a fixed bone charge, acid weaker by 0.01 N adds only about 0.1 point of calcium.

- **Worn knives cause the small charges.** All four research lots were milled on M-2 after about 18 knife hours or more. The low milling yield left too little bone for 10.0 L of acid.

A low result costs the whole lot. A high one costs about \$1,620: the \$620 repeat, plus some 29 cc of DBM lost in the second acid cycle.

##### Filling: FS-2 is set too high

FS-1 averages 1.680 g per 5 cc jar, exactly on the set point. FS-2 averages 1.754 g, or 4.4% over, and 43 of its 45 lots were above the set point (Figure 3).

(picture: Lot mean check weight by fill date. FS-1 lots cluster on 1.680 g. FS-2 lots scatter mostly between 1.70 and 1.85 g.)

Figure 3. FS-2 lots run above the set point and vary more

The set-up rule causes this. The technician raises the dial until one jar reaches 1.680 g, and nothing later brings a high setting down. Once set, FS-2 repeats almost as well as FS-1 (jar-to-jar SD 0.022 g against 0.019 g), and all three technicians overfill on it. The station is capable; the set-up needs to change.

#### 4. Recommendations

**1. Knife-hour limit (Class A).** At set-up, read the hourmeter. If the knives have run 10 hours or more since the last change, change them before milling. A lot runs up to about 2 hours, so every lot would finish by about 12. This means about 16 changes in six months instead of 8, at \$552.50 each. Any limit from 8 to 12 hours gives a similar net result. It is Class A because it adds a limit and leaves the validated settings alone.

About 1,900 of the 5,000 cc comes from three of the four research lots, whose larger charges should bring calcium to 1.0% or above. One of them only just reaches the limit. Until change 2 is in place, expect **more** re-demineralizations, about 15 in six months instead of 10, because more lots will exceed 570 g. That cost is included in the figures.

**2. Acid by bone weight (Class B).** Add 20 mL of 0.60 N HCl per gram of bone, with time, temperature and titer unchanged. That ratio should give about 2.5% calcium, the process target, with about 95% of lots between 1.9% and 3.4%. Charges of 250 to 700 g would take 5.0 to 14.0 L, inside the vessels' 5 - 15 L working volume. Done alone, this change would be worth 2,560 cc and \$99,400 a year; after change 1, fewer lots are left for it to save.

It is Class B because the acid-to-bone ratio stays inside the 14.3 - 40 mL/g studied in PV-19-07. However, every validation run used 10.0 L, so the volume itself has not been varied. **Ms. Tanaka should confirm the class before the meeting.** If Quality treats volume as outside the studied range, it becomes Class C with full revalidation, and the gain comes later.

**3. FS-2 set-up by average (Class A).** Fill five trial jars and adjust the dial until their average is 1.665 - 1.695 g. During the run, stop and reset if a check jar falls outside 1.62 - 1.74 g. The set point does not change. I assumed 10 extra minutes per lot. In the meantime, use FS-1 whenever it is free: 32 of the 45 FS-2 lots were filled on days when FS-1 was not used. Mr. Rios should confirm whether it was available.

Table 3. How we will confirm each change (dates and owners are proposals)

| **Change**         | **Start and owner**                                                                                | **First check**                                                                                          | **It has worked if, by the December review**                                                                 |
|--------------------|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| 1\. Knife limit    | CR in June; start July 1. O. Rios, P. Singh                                                        | First three lots, at least one started at 8 - 10 knife hours: average yield 79.5% or better              | Milling yield is 80.0% or better on each mill, and no lot was started at 10 hours or more                    |
| 2\. Acid by weight | CR and PV addendum in July; routine use about October 1, after Quality approval. B. Kim, M. Tanaka | Three PV lots, about 350, 500 and 650 g or more of bone: first calcium 1.0 - 4.0% on each, and near 2.5% | At least 39 of the first 40 routine lots pass first time, and none goes to research for low calcium          |
| 3\. FS-2 set-up    | CR in June; start July 1. O. Rios, B. Kim                                                          | First three FS-2 lots: five-jar average 1.665 - 1.695 g, no jar below 1.600 g                            | FS-2 fill yield is 2.88 cc/g or better (now 2.79), and the SD of lot averages is 0.015 g or less (now 0.049) |

On these dates the changes would bring in about \$120,000 in calendar 2026. If change 2 takes longer than 40 lots to judge by December, I will report the count to date.

#### 5. Looked at, not recommended now

- **Lowering the fill set point.** A jar below minimum is topped up before its weight is recorded, so our data cannot show how often jars run light. I suggest recording the first weight as well.

- **10 cc jar rejects.** These jars are rejected at 3.1%, against 1.2% for the other sizes, and make up half of the cc rejected. The record gives one reason per lot, not per jar, so the cause is unknown. I suggest recording the reason by jar size.

- **DBM left at the fill step.** About 3.3 g per lot is not explained by the check weights, at either station. I suggest weighing what is left after each lot.

#### 6. Two lot records for Quality to check

- **DBM-26-027** (FS-2, March 2): the five check jars averaged 1.624 g and the lowest was 1.601 g. At that setting about one jar in seven would be under the 1.600 g minimum. All 113 jars were accepted, and only five were weighed.

- **DBM-26-046** (demineralized March 23): acid temperature was 19.8 C, below the validated 20 - 25 C. Calcium was 1.5% and the lot was released. The extract does not show whether a deviation was opened.

#### 7. Basis of the figures

Gains come from re-running the 97 lots with each change applied, then doubling the six months. Extra cc are valued at \$34.00, using Ms. Phillips's figures of June 4. The gain from change 2 assumes that calcium depends on acid per gram of bone; the PV lots will test this. Engineering and Quality time for the change requests and the PV addendum is not deducted, because I have no figure for it. The workbook holds the inputs, the lot-level calculations and a cross-check.

Table 4. How the annual net gain is built (rounded)

| **Change**         | **Extra cc at \$34.00** | **Knife changes** | **Re-demins** | **Acid**   | **Set-up time** | **Net gain**  |
|--------------------|-------------------------|-------------------|---------------|------------|-----------------|---------------|
| 1\. Knife limit    | \$170,000               | -\$8,800          | -\$6,200      |            |                 | \$155,000     |
| 2\. Acid by weight | \$49,800                |                   | +\$18,600     | -\$500     |                 | \$67,800      |
| 3\. FS-2 set-up    | \$53,300                |                   |               |            | -\$800          | \$52,500      |
| **All three**      | **\$273,100**           | **-\$8,800**      | **+\$12,400** | **-\$500** | **-\$800**      | **\$275,400** |
