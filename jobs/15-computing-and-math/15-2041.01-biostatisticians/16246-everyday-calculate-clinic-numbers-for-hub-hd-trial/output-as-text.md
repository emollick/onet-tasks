# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HUB-HD\_sample\_size.xlsx

[Open the file](output/HUB-HD_sample_size.xlsx) · Excel workbook, 111 KB

**Sheet: Method**

| HUB-HD sample size calculation |   |
|---|---|
| Protocol CRD-2026-011. Prepared under WI-BST-012 rev 4 for the steering committee of 11 June 2026. |   |
| Design | Two-arm cluster-randomized trial, unmatched, clinics allocated 1:1. No credit is taken for stratification by region. |
| Primary outcome | BSIs per 1,000 CVC-days for each clinic over the intervention period (synopsis section 7.1). |
| Primary analysis | Unpaired t test on clinic-level rates, each clinic counting equally (synopsis section 9.4). |
| Method | Hayes RJ, Bennett S. Simple sample size calculation for cluster-randomized trials. Int J Epidemiol 1999;28:319-326. Unmatched design, event rate per person-time, with one extra clinic per arm and the same k in both arms (WI-BST-012 section 3). |
| Formula | c = 1 + (zα/2 + zβ)² × \[(λ0 + λ1)/t + k²(λ0² + λ1²)\] / (λ0 - λ1)² |
| Symbols | c: clinics per arm at analysis. λ0, λ1: BSI rates in the control and intervention arms. t: evaluable CVC-days per clinic over the intervention period. k: between-clinic coefficient of variation, the standard deviation of the true clinic rates divided by their mean. zα/2, zβ: normal quantiles for … |
| Power and detectable reduction | The same formula solved for zβ and for the reduction, with the number of clinics fixed. |
| Rounding | c is rounded up, divided by (1 - loss), and rounded up again. With a fixed number randomized, multiply by (1 - loss) and round down (WI-BST-012 par. 2.4). Nothing else is rounded. The ROUND(…,9) inside these steps only stops binary arithmetic from tipping an exact whole number over to the next one. |
| Sheet | Contents |
| Assumptions | Every input, with unit and source. Change inputs here |
| Planning\_values | Clinics excluded by reason; control rate, CVC-days per clinic and k |
| Planning\_case | Clinics per arm and in total for the case agreed on 2 June |
| Grid | Clinics per arm for every combination; cells beyond the eligible clinics are marked |
| Supply\_case | Power and smallest detectable reduction with the committed cap supply |
| Text\_figures | The figures quoted in protocol section 9.2 |
| Checks | Reconciliations and round trips |
| Grid\_calc | Step-by-step workings for the grid |
| Clinic\_calc | Eligibility, CVC-days, BSIs and rate for each clinic |
| Data\_Notes, Data\_Clinics, Data\_Monthly | Extract DR-26-0419 as received |
| Checks: All checks pass. |   |
| Sign-off (WI-BST-012 par. 5.4) | Name, signature and date |
| Prepared by |   |
| QC by second statistician |   |

**Sheet: Assumptions**

| HUB-HD sample size: assumptions |   |   |   |
|---|---|---|---|
| Blue on yellow = input, change here only. Black = calculated from the extract. Every result in the workbook refers to this sheet. |   |   |   |
| Assumption | Value | Unit | Source |
| Planning case |   |   |   |
| Reduction in BSI rate | 0.35 | of the control rate | Minutes of 2 June 2026, item 1: smallest reduction that would justify buying the caps for every clinic |
| Power | 0.9 | probability | Minutes of 2 June 2026, item 2 |
| Significance level, two-sided | 0.05 | probability | Minutes of 2 June 2026, item 2; synopsis section 9.4; WI-BST-012 par. 2.2. No interim efficacy analysis, so no adjustment |
| Intervention period | 18 | months | Minutes of 2 June 2026, item 3; synopsis section 4.3 |
| Other values for the grid |   |   |   |
| Reduction, value 1 | 0.3 | of the control rate | Minutes of 2 June 2026, item 1 |
| Reduction, value 2 | 0.35 | of the control rate | Minutes of 2 June 2026, item 1 |
| Reduction, value 3 | 0.4 | of the control rate | Minutes of 2 June 2026, item 1 |
| Intervention period, value 1 | 12 | months | Minutes of 2 June 2026, item 3 |
| Intervention period, value 2 | 18 | months | Minutes of 2 June 2026, item 3 |
| Intervention period, value 3 | 24 | months | Minutes of 2 June 2026, item 3 |
| Power, value 1 | 0.8 | probability | Minutes of 2 June 2026, item 2 |
| Power, value 2 | 0.9 | probability | Minutes of 2 June 2026, item 2 |
| k, lower value | 0.25 | ratio (SD / mean) | Minutes of 2 June 2026, item 7; WI-BST-012 par. 4.5 |
| k, higher value | 0.5 | ratio (SD / mean) | Minutes of 2 June 2026, item 7; WI-BST-012 par. 4.5 |
| Follow-up, loss and supply |   |   |   |
| Share of CVC-days evaluable | 0.9 | of CVC-days, both arms | Minutes of 2 June 2026, item 4: opt-outs and chlorhexidine allergy |
| Clinics leaving before the end | 0.05 | of randomized clinics, each arm | Minutes of 2 June 2026, item 5: any trial length; a clinic that leaves contributes nothing |
| Clinics per arm in the supply case | 40 | clinics per arm | Minutes of 2 June 2026, item 6: caps committed for this many intervention clinics, up to 24 months (supplier letter of 28 May 2026, SC-26-1187). Allocation 1:1 |
| Extra clusters per arm | 1 | clinics per arm | Hayes and Bennett (1999); WI-BST-012 section 3 |
| Clinic eligibility |   |   |   |
| In-center modality code | ICHD | text in "modality" | Synopsis v0.6 section 5.1, criterion 1. Matches ICHD and ICHD+HOME; HOME alone fails |
| Latest first-treatment date | 2024-04-01 | date | Synopsis v0.6 section 5.1, criterion 2 |
| Status required | Active | text in "status" | Synopsis v0.6 section 5.1, criterion 3. The extract notes say no other closures were planned at 5 June 2026 |
| Baseline year, first month | 2025-04-01 | date | Synopsis v0.6 section 5.1, criterion 4; extract DR-26-0419 |
| Baseline year, last month | 2026-03-01 | date (month start) | Synopsis v0.6 section 5.1, criterion 4; extract DR-26-0419 |
| Months of surveillance data required | 12 | months | Synopsis v0.6 section 5.1, criterion 4 |
| Minimum CVC-days in the baseline year | 2500 | CVC-days | Synopsis v0.6 section 5.1, criterion 5 |
| Other infection-prevention study | none |   | Synopsis v0.6 section 5.1, criterion 6. Any name in "concurrent\_ip\_study" fails |
| Length of the baseline year | 12 | months | Minutes of 2 June 2026, item 3: CVC-days build up at the baseline-year rate. Used to scale follow-up |
| Planning values calculated from the extract (see Planning\_values) |   |   |   |
| Eligible clinics | 99 | clinics | Extract DR-26-0419, eligible clinics. WI-BST-012 par. 4.1 |
| Control-arm BSI rate | 0.0007 | BSIs per CVC-day | Extract DR-26-0419, eligible clinics. WI-BST-012 par. 4.2 |
| CVC-days per clinic per year, harmonic mean | 5357.36 | CVC-days | Extract DR-26-0419, eligible clinics. WI-BST-012 par. 4.3, before scaling |
| k as estimated | 0.3442 | ratio (SD / mean) | Extract DR-26-0419, eligible clinics. WI-BST-012 par. 4.4. Assumed the same in both arms |

**Sheet: Planning\_values**

| Planning values from the baseline extract, eligible clinics only |   |   |   |   |
|---|---|---|---|---|
| Extract DR-26-0419, run 5 June 2026. Baseline year 1 April 2025 to 31 March 2026. |   |   |   |   |
| Clinics excluded, by reason (synopsis section 5.1) | Fail this criterion | Excluded, first reason | Clinics remaining | Note |
| Clinics in the extract |   |   | 131 | All clinics in the four regions |
| 1. Home program only | 5 | 5 | 126 |   |
| 2. First treatment after the cut-off date | 7 | 7 | 119 |   |
| 3. Closed | 3 | 3 | 116 |   |
| 4. Surveillance data missing for one or more months | 7 | 1 | 115 |   |
| 5. Fewer than the minimum CVC-days | 17 | 10 | 105 | Home-only programs have no in-center CVC-days, so they fail here too |
| 6. Enrolled in another infection-prevention study | 6 | 6 | 99 |   |
| Excluded clinics |   | 32 | 99 | The last figure is the number of eligible clinics |
| A clinic can fail more than one criterion, so the first column adds to more than the number excluded. The second counts each clinic once, under the first criterion it fails in the synopsis order. |   |   |   |   |
| Clinic 1385 (Wichita Midtown) is excluded: it reported 11 of 12 months, having been shut in July 2025 for water system repairs. |   |   |   |   |
| Planning values | Value | Unit | WI-BST-012 | How calculated |
| Eligible clinics (J) | 99 | clinics | 4.1 | Clinics failing no criterion |
| BSIs | 443 | events | 4.2 | Sum over eligible clinics |
| CVC-days | 609625 | CVC-days | 4.2 | Sum over eligible clinics |
| Control-arm rate (λ0) | 0.0007 | per CVC-day | 4.2 | BSIs / CVC-days |
| Control-arm rate, per 1,000 | 0.7267 | per 1,000 CVC-days | 4.2 | λ0 × 1,000, for display |
| Harmonic mean CVC-days per clinic, one year (T) | 5357.36 | CVC-days | 4.3 | J / sum of (1 / CVC-days). Unscaled; scaling to follow-up is in the calculation sheets |
| Sample variance of the clinic rates | 0 | (per CVC-day)² | 4.4 | n - 1 divisor, each eligible clinic counted once |
| Variance expected from Poisson counts | 0 | (per CVC-day)² | 4.4 | λ0 / T |
| Between-clinic variance | 0 | (per CVC-day)² | 4.4 | Difference of the two variances |
| Is the difference negative? | No |   | 4.4 | If negative, k is set to zero |
| Between-clinic coefficient of variation (k) | 0.3442 | ratio | 4.4 | Square root of the between-clinic variance / λ0 |

**Sheet: Planning\_case**

| Planning case agreed on 2 June 2026 |   |   |   |
|---|---|---|---|
| 35% reduction, 90% power, two-sided 5%, 18 months, k as estimated |   |   |   |
| Step | Value | Unit | How calculated |
| Control-arm rate (λ0) | 0.0007 | per CVC-day | Assumptions |
| Intervention-arm rate (λ1) | 0.0005 | per CVC-day | λ0 × (1 - reduction) |
| Evaluable CVC-days per clinic (t) | 7232.44 | CVC-days | Harmonic mean × months / 12 × share evaluable |
| Between-clinic coefficient of variation (k) | 0.3442 | ratio | Assumptions |
| Normal quantile, significance (zα/2) | 1.96 |   | Unrounded |
| Normal quantile, power (zβ) | 1.2816 |   | Unrounded |
| Clinics per arm at analysis, before rounding (c) | 42.3847 | clinics per arm | 1 + (zα/2 + zβ)² × \[(λ0 + λ1)/t + k²(λ0² + λ1²)\] / (λ0 - λ1)² |
| Clinics per arm at analysis | 43 | clinics per arm | Rounded up |
| Allowance for clinics leaving | 45.2632 | clinics per arm | Clinics at analysis / (1 - loss) |
| Clinics to randomize per arm | 46 | clinics per arm | Rounded up |
| Clinics to randomize in total | 92 | clinics | Two arms, 1:1 |
| Against clinics and caps available | Value | Unit | How calculated |
| Eligible clinics | 99 | clinics | Assumptions |
| Eligible clinics left over | 7 | clinics | Eligible - total to randomize. Negative = not enough |
| Enough eligible clinics? | Yes |   |   |
| Intervention clinics with caps committed | 40 | clinics | Assumptions |
| Intervention clinics without committed caps | 6 | clinics | Clinics per arm - caps committed. Above zero needs a new supplier quote |
| How much k the eligible clinics can absorb | Value | Unit | How calculated |
| Most clinics per arm the eligible clinics allow | 49 | clinics per arm | Eligible / 2, rounded down |
| Of these, at analysis | 46 | clinics per arm | × (1 - loss), rounded down |
| Largest k at which the planning case still fits | 0.3848 | ratio | The sample size formula solved for k, all else as in the planning case |

**Sheet: Grid**

| Clinics to randomize per arm |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Two-sided 5%, 5% loss and 90% evaluable CVC-days included. Double for the total. 99 clinics are eligible, so no more than 49 per arm are possible. |   |   |   |   |   |   |   |   |   |   |
| Intervention period | Power | k = 0.344 (as estimated) |   |   | k = 0.25 |   |   | k = 0.50 |   |   |
|   |   | 30% reduction | 35% reduction | 40% reduction | 30% reduction | 35% reduction | 40% reduction | 30% reduction | 35% reduction | 40% reduction |
| 12 | 0.8 | 63 | 45 | 34 | 55 | 39 | 30 | 80 | 57 | 44 |
| 12 | 0.9 | 84 | 59 | 45 | 73 | 53 | 39 | 108 | 76 | 57 |
| 18 | 0.8 | 48 | 34 | 26 | 40 | 29 | 23 | 66 | 47 | 35 |
| 18 | 0.9 | 64 | 46 | 34 | 53 | 38 | 29 | 88 | 63 | 47 |
| 24 | 0.8 | 40 | 29 | 23 | 33 | 24 | 18 | 58 | 42 | 31 |
| 24 | 0.9 | 53 | 38 | 29 | 44 | 31 | 24 | 77 | 55 | 42 |
| red, \* | Needs more clinics than are eligible: 20 of 54 cells. |   |   |   |   |   |   |   |   |   |
| green | Planning case. More than 40 per arm, in any cell, also needs caps beyond the supplier's commitment. |   |   |   |   |   |   |   |   |   |
| Values the marking uses (from Assumptions) |   |   |   |   |   |   |   |   |   |   |
| Eligible clinics |   | 99 |   |   |   |   |   |   |   |   |
| Planning case, months |   | 18 |   |   |   |   |   |   |   |   |
| Planning case, power |   | 0.9 |   |   |   |   |   |   |   |   |
| Planning case, reduction |   | 0.35 |   |   |   |   |   |   |   |   |
| Grid reductions |   | 0.3 | 0.35 | 0.4 |   |   |   |   |   |   |

**Sheet: Supply\_case**

| Supply case: 40 clinics randomized to each arm |   |   |   |   |
|---|---|---|---|---|
| k as estimated (0.344), two-sided 5%. Caps are committed for 40 intervention clinics for up to 24 months (SC-26-1187). |   |   |   |   |
| Result | 12 months | 18 months | 24 months | How calculated |
| Power for a 35% reduction | 0.7588 | 0.8654 | 0.9177 | From the workings below |
| Smallest reduction detectable with 80% power | 0.3663 | 0.323 | 0.2984 | Smallest reduction the trial would detect with this power |
| Smallest reduction detectable with 90% power | 0.4165 | 0.3678 | 0.34 |   |
| This case uses 80 of the 99 eligible clinics. |   |   |   |   |
| Workings | 12 months | 18 months | 24 months | How calculated |
| Clinics per arm at analysis (m) | 38 | 38 | 38 | Clinics randomized × (1 - loss), rounded down |
| Evaluable CVC-days per clinic (t) | 4821.63 | 7232.44 | 9643.25 | Harmonic mean × months / 12 × share evaluable |
| Control-arm rate (λ0) | 0.0007 | 0.0007 | 0.0007 | per CVC-day |
| k as estimated | 0.3442 | 0.3442 | 0.3442 | Assumptions |
| zα/2 | 1.96 | 1.96 | 1.96 | Unrounded |
| Power |   |   |   |   |
| Intervention-arm rate (λ1) | 0.0005 | 0.0005 | 0.0005 | λ0 × (1 - planning reduction) |
| Variance term (V) | 0 | 0 | 0 | (λ0 + λ1)/t + k²(λ0² + λ1²) |
| zβ reached | 0.7024 | 1.105 | 1.3896 | √\[(m - 1)(λ0 - λ1)² / V\] - zα/2: the sample size formula solved for zβ |
| Power | 0.7588 | 0.8654 | 0.9177 | Normal probability below zβ |
| Smallest reduction (R) detectable with 80% power |   |   |   |   |
| Z = (zα/2 + zβ)² | 7.8489 | 7.8489 | 7.8489 | zβ is the normal quantile for this power |
| a | 36.0701 | 36.0701 | 36.0701 | (m - 1) - Zk² |
| b | 4.0999 | 3.3532 | 2.9799 | Z\[1/(λ0t) + 2k²\] |
| d | 6.3401 | 4.8466 | 4.0999 | 2Z\[1/(λ0t) + k²\] |
| R | 0.3663 | 0.323 | 0.2984 | Positive root of aR² + bR - d = 0: the sample size formula with λ1 = λ0(1 - R), solved for R |
| Smallest reduction (R) detectable with 90% power |   |   |   |   |
| Z = (zα/2 + zβ)² | 10.5074 | 10.5074 | 10.5074 | zβ is the normal quantile for this power |
| a | 35.7551 | 35.7551 | 35.7551 | (m - 1) - Zk² |
| b | 5.4887 | 4.489 | 3.9892 | Z\[1/(λ0t) + 2k²\] |
| d | 8.4876 | 6.4883 | 5.4887 | 2Z\[1/(λ0t) + k²\] |
| R | 0.4165 | 0.3678 | 0.34 | Positive root of aR² + bR - d = 0: the sample size formula with λ1 = λ0(1 - R), solved for R |

**Sheet: Text\_figures**

| Figures quoted in protocol section 9.2 |   |   |
|---|---|---|
| Each figure as it should read in the text. If an input changes, compare this column with the protocol and correct the text. |   |   |
| Figure | As quoted | From |
| Planning case: clinics per arm | 46 | Planning\_case!B14 |
| Planning case: clinics in total | 92 | Planning\_case!B15 |
| Eligible clinics | 99 | Assumptions!B37 |
| Planning power | 90% | Assumptions!B7 |
| Significance level, two-sided | 5% | Assumptions!B8 |
| Planning reduction | 35% | Assumptions!B6 |
| Planning intervention period, months | 18 | Assumptions!B9 |
| Control-arm rate per 1,000 CVC-days | 0.727 | Planning\_values!B22 |
| BSIs in the baseline year, eligible clinics | 443 | Planning\_values!B19 |
| CVC-days in the baseline year, eligible clinics | 609,625 | Planning\_values!B20 |
| Intervention-arm rate per 1,000 CVC-days | 0.47 | Planning\_case!B6 × 1,000 |
| CVC-days per clinic per year, harmonic mean | 5,357 | Planning\_values!B23 |
| Share of CVC-days evaluable | 90% | Assumptions!B22 |
| Evaluable CVC-days per clinic over the planning period | 7,232 | Planning\_case!B7 |
| k as estimated | 0.344 | Planning\_values!B28 |
| Planning case: clinics per arm at analysis | 43 | Planning\_case!B12 |
| Clinics leaving | 5% | Assumptions!B23 |
| Share of clinics staying (1 - loss), the divisor | 0.95 | 1-Assumptions!B23 |
| k, lower value | 0.25 | Assumptions!B19 |
| k, higher value | 0.50 | Assumptions!B20 |
| Clinics per arm at the lower k | 38 | Grid\_calc, matching row |
| Clinics in total at the lower k | 76 | Grid\_calc, matching row |
| Clinics per arm at the higher k | 63 | Grid\_calc, matching row |
| Clinics in total at the higher k | 126 | Grid\_calc, matching row |
| Largest k at which the planning case still fits (rounded down) | 0.38 | Planning\_case!B27 |
| Supply case: clinics per arm | 40 | Assumptions!B24 |
| Clinics per arm beyond the committed caps, planning case (spelled out in the text) | 6 | Planning\_case!B22 |
| Supply case: clinics per arm at analysis | 38 | Supply\_case!B12 |
| Supply case: lower power | 80% | Assumptions!B17 |
| Supply case: higher power | 90% | Assumptions!B18 |
| Supply case: intervention period 1, months | 12 | Assumptions!B14 |
| Supply case, 12 months: power for a 35% reduction | 75.9% | Supply\_case!B5 |
| Supply case, 12 months: smallest reduction with 80% power | 36.6% | Supply\_case!B6 |
| Supply case, 12 months: smallest reduction with 90% power | 41.6% | Supply\_case!B7 |
| Supply case: intervention period 2, months | 18 | Assumptions!B15 |
| Supply case, 18 months: power for a 35% reduction | 86.5% | Supply\_case!C5 |
| Supply case, 18 months: smallest reduction with 80% power | 32.3% | Supply\_case!C6 |
| Supply case, 18 months: smallest reduction with 90% power | 36.8% | Supply\_case!C7 |
| Supply case: intervention period 3, months | 24 | Assumptions!B16 |
| Supply case, 24 months: power for a 35% reduction | 91.8% | Supply\_case!D5 |
| Supply case, 24 months: smallest reduction with 80% power | 29.8% | Supply\_case!D6 |
| Supply case, 24 months: smallest reduction with 90% power | 34.0% | Supply\_case!D7 |

**Sheet: Checks**

| Internal checks |   |   |   |
|---|---|---|---|
| All checks pass. |   |   |   |
| Check | Value | Compare with | Result |
| Clinic numbers are unique in the extract | 131 | 131 | OK |
| Clinic-months: all rows of the monthly data are matched to a clinic | 1558 | 1558 | OK |
| Clinic-months: none duplicated (most months for any one clinic, limit is the baseline year) | 12 | 12 | OK |
| BSIs: clinic totals against the monthly data | 504 | 504 | OK |
| CVC-days: clinic totals against the monthly data | 715806 | 715806 | OK |
| Excluded plus eligible clinics against all clinics | 131 | 131 | OK |
| Planning case against the same cell of the grid | 46 | 46 | OK |
| Power with the planning number at analysis is at least the target | 0.9041 | 0.9 | OK |
| Power with one clinic fewer per arm at analysis is below the target | 0.8973 | 0.9 | OK |
| Supply case, 12 months: power at the smallest reduction listed for 80% power | 0.8 | 0.8 | OK |
| Supply case, 18 months: power at the smallest reduction listed for 90% power | 0.9 | 0.9 | OK |
| Supply case, 24 months: power at the smallest reduction listed for 90% power | 0.9 | 0.9 | OK |

**Sheet: Grid\_calc**

| Grid workings: one row per cell of the grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formula and rounding as Planning\_case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | k used | k | Months | Power | Reduction | λ0 per CVC-day | λ1 per CVC-day | t, evaluable CVC-days | zα/2 | zβ | c, before rounding | Clinics per arm at analysis | Clinics per arm to randomize | Total to randomize | More than eligible? (1 = yes) |
| 1 | as estimated | 0.3442 | 12 | 0.8 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 58.7086 | 59 | 63 | 126 | 1 |
| 2 | as estimated | 0.3442 | 12 | 0.8 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 41.9714 | 42 | 45 | 90 | 0 |
| 3 | as estimated | 0.3442 | 12 | 0.8 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 0.8416 | 31.3055 | 32 | 34 | 68 | 0 |
| 4 | as estimated | 0.3442 | 12 | 0.9 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 78.2555 | 79 | 84 | 168 | 1 |
| 5 | as estimated | 0.3442 | 12 | 0.9 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 55.8491 | 56 | 59 | 118 | 1 |
| 6 | as estimated | 0.3442 | 12 | 0.9 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 1.2816 | 41.5704 | 42 | 45 | 90 | 0 |
| 7 | as estimated | 0.3442 | 18 | 0.8 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 44.6041 | 45 | 48 | 96 | 0 |
| 8 | as estimated | 0.3442 | 18 | 0.8 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 31.9137 | 32 | 34 | 68 | 0 |
| 9 | as estimated | 0.3442 | 18 | 0.8 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 0.8416 | 23.8384 | 24 | 26 | 52 | 0 |
| 10 | as estimated | 0.3442 | 18 | 0.9 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 59.3735 | 60 | 64 | 128 | 1 |
| 11 | as estimated | 0.3442 | 18 | 0.9 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 42.3847 | 43 | 46 | 92 | 0 |
| 12 | as estimated | 0.3442 | 18 | 0.9 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 1.2816 | 31.5741 | 32 | 34 | 68 | 0 |
| 13 | as estimated | 0.3442 | 24 | 0.8 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 37.5519 | 38 | 40 | 80 | 0 |
| 14 | as estimated | 0.3442 | 24 | 0.8 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 26.8849 | 27 | 29 | 58 | 0 |
| 15 | as estimated | 0.3442 | 24 | 0.8 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 0.8416 | 20.1048 | 21 | 23 | 46 | 0 |
| 16 | as estimated | 0.3442 | 24 | 0.9 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 49.9326 | 50 | 53 | 106 | 1 |
| 17 | as estimated | 0.3442 | 24 | 0.9 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 35.6525 | 36 | 38 | 76 | 0 |
| 18 | as estimated | 0.3442 | 24 | 0.9 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 1.2816 | 26.5759 | 27 | 29 | 58 | 0 |
| 19 | lower | 0.25 | 12 | 0.8 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 51.435 | 52 | 55 | 110 | 1 |
| 20 | lower | 0.25 | 12 | 0.8 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 36.8696 | 37 | 39 | 78 | 0 |
| 21 | lower | 0.25 | 12 | 0.8 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 0.8416 | 27.571 | 28 | 30 | 60 | 0 |
| 22 | lower | 0.25 | 12 | 0.9 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 68.5181 | 69 | 73 | 146 | 1 |
| 23 | lower | 0.25 | 12 | 0.9 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 49.0193 | 50 | 53 | 106 | 1 |
| 24 | lower | 0.25 | 12 | 0.9 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 1.2816 | 36.5711 | 37 | 39 | 78 | 0 |
| 25 | lower | 0.25 | 18 | 0.8 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 37.3305 | 38 | 40 | 80 | 0 |
| 26 | lower | 0.25 | 18 | 0.8 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 26.8119 | 27 | 29 | 58 | 0 |
| 27 | lower | 0.25 | 18 | 0.8 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 0.8416 | 20.1039 | 21 | 23 | 46 | 0 |
| 28 | lower | 0.25 | 18 | 0.9 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 49.6362 | 50 | 53 | 106 | 1 |
| 29 | lower | 0.25 | 18 | 0.9 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 35.5548 | 36 | 38 | 76 | 0 |
| 30 | lower | 0.25 | 18 | 0.9 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 1.2816 | 26.5747 | 27 | 29 | 58 | 0 |
| 31 | lower | 0.25 | 24 | 0.8 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 30.2782 | 31 | 33 | 66 | 0 |
| 32 | lower | 0.25 | 24 | 0.8 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 21.783 | 22 | 24 | 48 | 0 |
| 33 | lower | 0.25 | 24 | 0.8 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 0.8416 | 16.3704 | 17 | 18 | 36 | 0 |
| 34 | lower | 0.25 | 24 | 0.9 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 40.1952 | 41 | 44 | 88 | 0 |
| 35 | lower | 0.25 | 24 | 0.9 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 28.8226 | 29 | 31 | 62 | 0 |
| 36 | lower | 0.25 | 24 | 0.9 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 1.2816 | 21.5766 | 22 | 24 | 48 | 0 |
| 37 | higher | 0.5 | 12 | 0.8 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 75.7992 | 76 | 80 | 160 | 1 |
| 38 | higher | 0.5 | 12 | 0.8 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 0.8416 | 53.959 | 54 | 57 | 114 | 1 |
| 39 | higher | 0.5 | 12 | 0.8 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 0.8416 | 40.0802 | 41 | 44 | 88 | 0 |
| 40 | higher | 0.5 | 12 | 0.9 | 0.3 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 101.135 | 102 | 108 | 216 | 1 |
| 41 | higher | 0.5 | 12 | 0.9 | 0.35 | 0.0007 | 0.0005 | 4821.63 | 1.96 | 1.2816 | 71.897 | 72 | 76 | 152 | 1 |
| 42 | higher | 0.5 | 12 | 0.9 | 0.4 | 0.0007 | 0.0004 | 4821.63 | 1.96 | 1.2816 | 53.3173 | 54 | 57 | 114 | 1 |
| 43 | higher | 0.5 | 18 | 0.8 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 61.6947 | 62 | 66 | 132 | 1 |
| 44 | higher | 0.5 | 18 | 0.8 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 0.8416 | 43.9012 | 44 | 47 | 94 | 0 |
| 45 | higher | 0.5 | 18 | 0.8 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 0.8416 | 32.6131 | 33 | 35 | 70 | 0 |
| 46 | higher | 0.5 | 18 | 0.9 | 0.3 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 82.253 | 83 | 88 | 176 | 1 |
| 47 | higher | 0.5 | 18 | 0.9 | 0.35 | 0.0007 | 0.0005 | 7232.44 | 1.96 | 1.2816 | 58.4326 | 59 | 63 | 126 | 1 |
| 48 | higher | 0.5 | 18 | 0.9 | 0.4 | 0.0007 | 0.0004 | 7232.44 | 1.96 | 1.2816 | 43.3209 | 44 | 47 | 94 | 0 |
| 49 | higher | 0.5 | 24 | 0.8 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 54.6424 | 55 | 58 | 116 | 1 |
| 50 | higher | 0.5 | 24 | 0.8 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 0.8416 | 38.8724 | 39 | 42 | 84 | 0 |
| 51 | higher | 0.5 | 24 | 0.8 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 0.8416 | 28.8795 | 29 | 31 | 62 | 0 |
| 52 | higher | 0.5 | 24 | 0.9 | 0.3 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 72.812 | 73 | 77 | 154 | 1 |
| 53 | higher | 0.5 | 24 | 0.9 | 0.35 | 0.0007 | 0.0005 | 9643.25 | 1.96 | 1.2816 | 51.7004 | 52 | 55 | 110 | 1 |
| 54 | higher | 0.5 | 24 | 0.9 | 0.4 | 0.0007 | 0.0004 | 9643.25 | 1.96 | 1.2816 | 38.3228 | 39 | 42 | 84 | 0 |

… (more columns in the original file)

**Sheet: Clinic\_calc**

| Eligibility and baseline rate, clinic by clinic |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Failing a criterion = 1. Excluded clinics are gray. Columns R to T hold eligible clinics only and feed Planning\_values. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Clinic | Name | Region | Modality | First treatment | Status | Other study | Months reported | CVC-days | BSIs | 1 Not in-center | 2 Opened too late | 3 Not active | 4 Months missing | 5 Too few CVC-days | 6 Other study |
| 1013 | Muskogee | Oklahoma | ICHD | 2018-09-19 | Active | APEX-Scrub | 12 | 2855 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1014 | Raytown | Ozark-Missouri | ICHD | 1996-10-25 | Active |   | 12 | 6085 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1018 | Fort Smith | Ozark-Missouri | ICHD | 2020-06-18 | Active |   | 12 | 3671 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1025 | Topeka Central | Central Plains | ICHD | 2017-07-17 | Active |   | 12 | 1439 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1026 | Liberty | Ozark-Missouri | ICHD | 1996-07-25 | Active |   | 12 | 6108 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1032 | Hot Springs | Ozark-Missouri | ICHD | 2009-03-02 | Active |   | 12 | 2034 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1034 | Fayetteville | Ozark-Missouri | ICHD+HOME | 2009-11-11 | Active |   | 12 | 4775 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1045 | Lincoln North | Northern Plains | ICHD+HOME | 2000-08-10 | Active |   | 12 | 7382 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1046 | Enid | Oklahoma | ICHD+HOME | 2000-11-16 | Active |   | 12 | 8498 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1048 | Woodward | Oklahoma | ICHD+HOME | 2003-02-19 | Active |   | 12 | 9816 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1049 | Jefferson City | Ozark-Missouri | HOME | 2005-07-26 | Active |   | 12 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1055 | Liberal | Central Plains | ICHD | 2002-07-15 | Active |   | 12 | 4969 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1056 | Shawnee | Oklahoma | ICHD | 2001-05-04 | Active | APEX-Scrub | 12 | 6461 | 5 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1061 | Conway | Ozark-Missouri | ICHD | 2012-05-28 | Active |   | 12 | 1754 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1063 | Edmond | Oklahoma | ICHD | 2014-12-15 | Closed |   | 6 | 1327 | 2 | 0 | 0 | 1 | 1 | 1 | 0 |
| 1064 | Hutchinson | Central Plains | ICHD | 1996-12-17 | Active |   | 12 | 5601 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1067 | Independence | Central Plains | ICHD | 2021-03-22 | Active |   | 12 | 3249 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1068 | Ada | Oklahoma | ICHD | 2005-06-13 | Active |   | 12 | 11653 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1072 | Kansas City Wyandotte | Central Plains | ICHD | 2013-09-10 | Active |   | 12 | 3837 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1079 | Des Moines South | Northern Plains | ICHD | 2017-11-02 | Active |   | 12 | 7844 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1080 | Duncan | Oklahoma | ICHD | 2002-09-16 | Active |   | 12 | 4143 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1087 | Kirksville | Ozark-Missouri | ICHD | 1997-02-24 | Active |   | 12 | 7295 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1088 | Miami | Oklahoma | ICHD+HOME | 2007-11-19 | Active |   | 12 | 3051 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1089 | Ponca City | Oklahoma | ICHD | 2003-12-18 | Active |   | 12 | 6178 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1095 | Warrensburg | Ozark-Missouri | ICHD+HOME | 2003-11-11 | Active |   | 12 | 4161 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1096 | Ames | Northern Plains | ICHD | 2022-11-21 | Active |   | 12 | 1052 | 4 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1101 | Augusta | Central Plains | ICHD | 2018-03-09 | Active |   | 12 | 6850 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1103 | Springfield North | Ozark-Missouri | ICHD | 2014-07-24 | Active |   | 12 | 3123 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1104 | Guymon | Oklahoma | ICHD | 2014-05-26 | Active |   | 12 | 4360 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1106 | Springfield South | Ozark-Missouri | ICHD | 2013-01-14 | Active | APEX-Scrub | 12 | 6982 | 7 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1108 | Fort Dodge | Northern Plains | ICHD | 2003-07-21 | Active |   | 12 | 6116 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1110 | Blue Springs | Ozark-Missouri | ICHD+HOME | 2009-01-12 | Active |   | 12 | 5291 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1114 | Oklahoma City Capitol | Oklahoma | ICHD | 2019-08-15 | Active |   | 12 | 15735 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1116 | Kansas City Northland | Ozark-Missouri | ICHD | 2016-10-04 | Active |   | 12 | 9325 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1117 | Kearney | Northern Plains | ICHD | 2007-05-21 | Active |   | 12 | 2819 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1120 | La Junta | Central Plains | ICHD | 2005-09-06 | Active |   | 12 | 9318 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1126 | Broken Arrow | Oklahoma | ICHD | 2003-06-18 | Active |   | 12 | 2804 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1131 | Derby | Central Plains | ICHD | 2021-04-20 | Active |   | 12 | 5764 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1132 | Lincoln South | Northern Plains | ICHD | 2022-10-10 | Active |   | 12 | 6053 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1133 | Bentonville | Ozark-Missouri | ICHD | 2015-04-06 | Active |   | 12 | 4811 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1136 | Lamar | Central Plains | ICHD | 2014-10-20 | Active |   | 12 | 7250 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1140 | Winfield | Central Plains | ICHD | 1998-03-06 | Active | APEX-Scrub | 12 | 5141 | 3 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1143 | Okmulgee | Oklahoma | ICHD | 2003-07-21 | Active |   | 12 | 3348 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1146 | Oklahoma City North | Oklahoma | ICHD | 2010-08-16 | Active |   | 12 | 4754 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1149 | Lee's Summit | Ozark-Missouri | ICHD | 2024-05-20 | Active |   | 12 | 4110 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 1150 | Manhattan | Central Plains | ICHD | 2013-04-22 | Active |   | 12 | 3489 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1151 | Columbia | Ozark-Missouri | ICHD+HOME | 2004-02-19 | Active |   | 12 | 5808 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1158 | Branson | Ozark-Missouri | ICHD | 2020-10-13 | Active |   | 12 | 4586 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1160 | Hastings | Northern Plains | ICHD | 2011-11-08 | Active |   | 12 | 9020 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1163 | Omaha Benson | Northern Plains | ICHD | 1999-05-24 | Closed |   | 9 | 2375 | 1 | 0 | 0 | 1 | 1 | 1 | 0 |
| 1167 | Bellevue | Northern Plains | ICHD | 1998-11-27 | Closed |   | 11 | 3026 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| 1170 | Independence Noland | Ozark-Missouri | ICHD+HOME | 2018-09-10 | Active |   | 12 | 1516 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1172 | Kansas City Troost | Ozark-Missouri | ICHD | 2003-12-12 | Active |   | 12 | 7809 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1173 | Moore | Oklahoma | ICHD | 2012-07-17 | Active |   | 12 | 14153 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1178 | Lawrence | Central Plains | ICHD+HOME | 1996-01-09 | Active |   | 12 | 4671 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1181 | Tahlequah | Oklahoma | ICHD | 2013-04-24 | Active |   | 12 | 1557 | 3 | 0 | 0 | 0 | 0 | 1 | 0 |
| 1182 | Tulsa North | Oklahoma | ICHD | 2019-05-14 | Active |   | 12 | 4775 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |

… (74 more rows and more columns in the original file)

**Sheet: Data\_Notes**

| HUB-HD baseline extract: clinic-level BSI and catheter-days |   |
|---|---|
| Request | DR-26-0419 (Clinical Research Division, for Biostatistics) |
| Prepared by | Tammy Alvarado, Infection Surveillance Data |
| Run date | 5 June 2026 |
| Source | Treatment record (census, access type) and infection surveillance register |
| Period | 1 April 2025 to 31 March 2026, by calendar month |
| Scope | All 131 clinics in the four regions taking part in HUB-HD (Central Plains, Oklahoma, Ozark-Missouri, Northern Plains). No study eligibility criteria applied. |
| Sheet: Clinics | One row per clinic |
| modality | ICHD = in-center hemodialysis; HOME = home program only; ICHD+HOME = both |
| hd\_stations | Certified in-center stations at 31 March 2026 |
| first\_treatment\_date | Date of first treatment at the clinic |
| status | Active or Closed at 5 June 2026. status\_date is the closure date. No other closures were planned at that date |
| concurrent\_ip\_study | Name of any other infection-prevention study the clinic is enrolled in. Blank = none |
| Sheet: Monthly | One row per clinic per month in which the clinic operated |
| hd\_census | Patients on the clinic roll at month end |
| cvc\_patients | In-center patients dialyzing through a central venous catheter at month end |
| cvc\_days | Catheter-days in the month, in-center patients only |
| bsi\_events | Positive blood cultures in patients with a CVC, 21-day rule already applied. Same definition as the HUB-HD primary outcome |
| Remarks | Clinic 1385 (Wichita Midtown) has no row for July 2025. It was shut that month for water system repairs and its patients dialyzed at neighboring clinics. |
|   | Clinics that opened or closed during the period have rows only for the months they operated. Part months are included. |
|   | March 2026 blood cultures are final (register locked 15 May 2026). |

**Sheet: Data\_Clinics**

| clinic\_id | clinic\_name | state | region | modality | hd\_stations | first\_treatment\_date | status | status\_date | concurrent\_ip\_study |
|---|---|---|---|---|---|---|---|---|---|
| 1013 | Muskogee | OK | Oklahoma | ICHD | 10 | 2018-09-19 | Active |   | APEX-Scrub |
| 1014 | Raytown | MO | Ozark-Missouri | ICHD | 26 | 1996-10-25 | Active |   |   |
| 1018 | Fort Smith | AR | Ozark-Missouri | ICHD | 14 | 2020-06-18 | Active |   |   |
| 1025 | Topeka Central | KS | Central Plains | ICHD | 8 | 2017-07-17 | Active |   |   |
| 1026 | Liberty | MO | Ozark-Missouri | ICHD | 24 | 1996-07-25 | Active |   |   |
| 1032 | Hot Springs | AR | Ozark-Missouri | ICHD | 8 | 2009-03-02 | Active |   |   |
| 1034 | Fayetteville | AR | Ozark-Missouri | ICHD+HOME | 16 | 2009-11-11 | Active |   |   |
| 1045 | Lincoln North | NE | Northern Plains | ICHD+HOME | 28 | 2000-08-10 | Active |   |   |
| 1046 | Enid | OK | Oklahoma | ICHD+HOME | 28 | 2000-11-16 | Active |   |   |
| 1048 | Woodward | OK | Oklahoma | ICHD+HOME | 36 | 2003-02-19 | Active |   |   |
| 1049 | Jefferson City | MO | Ozark-Missouri | HOME | 0 | 2005-07-26 | Active |   |   |
| 1055 | Liberal | KS | Central Plains | ICHD | 20 | 2002-07-15 | Active |   |   |
| 1056 | Shawnee | OK | Oklahoma | ICHD | 28 | 2001-05-04 | Active |   | APEX-Scrub |
| 1061 | Conway | AR | Ozark-Missouri | ICHD | 8 | 2012-05-28 | Active |   |   |
| 1063 | Edmond | OK | Oklahoma | ICHD | 8 | 2014-12-15 | Closed | 2025-09-26 |   |
| 1064 | Hutchinson | KS | Central Plains | ICHD | 24 | 1996-12-17 | Active |   |   |
| 1067 | Independence | KS | Central Plains | ICHD | 10 | 2021-03-22 | Active |   |   |
| 1068 | Ada | OK | Oklahoma | ICHD | 36 | 2005-06-13 | Active |   |   |
| 1072 | Kansas City Wyandotte | KS | Central Plains | ICHD | 16 | 2013-09-10 | Active |   |   |
| 1079 | Des Moines South | IA | Northern Plains | ICHD | 26 | 2017-11-02 | Active |   |   |
| 1080 | Duncan | OK | Oklahoma | ICHD | 12 | 2002-09-16 | Active |   |   |
| 1087 | Kirksville | MO | Ozark-Missouri | ICHD | 30 | 1997-02-24 | Active |   |   |
| 1088 | Miami | OK | Oklahoma | ICHD+HOME | 10 | 2007-11-19 | Active |   |   |
| 1089 | Ponca City | OK | Oklahoma | ICHD | 18 | 2003-12-18 | Active |   |   |
| 1095 | Warrensburg | MO | Ozark-Missouri | ICHD+HOME | 12 | 2003-11-11 | Active |   |   |
| 1096 | Ames | IA | Northern Plains | ICHD | 8 | 2022-11-21 | Active |   |   |
| 1101 | Augusta | KS | Central Plains | ICHD | 22 | 2018-03-09 | Active |   |   |
| 1103 | Springfield North | MO | Ozark-Missouri | ICHD | 10 | 2014-07-24 | Active |   |   |
| 1104 | Guymon | OK | Oklahoma | ICHD | 18 | 2014-05-26 | Active |   |   |
| 1106 | Springfield South | MO | Ozark-Missouri | ICHD | 26 | 2013-01-14 | Active |   | APEX-Scrub |
| 1108 | Fort Dodge | IA | Northern Plains | ICHD | 18 | 2003-07-21 | Active |   |   |
| 1110 | Blue Springs | MO | Ozark-Missouri | ICHD+HOME | 24 | 2009-01-12 | Active |   |   |
| 1114 | Oklahoma City Capitol | OK | Oklahoma | ICHD | 36 | 2019-08-15 | Active |   |   |
| 1116 | Kansas City Northland | MO | Ozark-Missouri | ICHD | 28 | 2016-10-04 | Active |   |   |
| 1117 | Kearney | NE | Northern Plains | ICHD | 10 | 2007-05-21 | Active |   |   |
| 1120 | La Junta | CO | Central Plains | ICHD | 28 | 2005-09-06 | Active |   |   |
| 1126 | Broken Arrow | OK | Oklahoma | ICHD | 12 | 2003-06-18 | Active |   |   |
| 1131 | Derby | KS | Central Plains | ICHD | 22 | 2021-04-20 | Active |   |   |
| 1132 | Lincoln South | NE | Northern Plains | ICHD | 24 | 2022-10-10 | Active |   |   |
| 1133 | Bentonville | AR | Ozark-Missouri | ICHD | 14 | 2015-04-06 | Active |   |   |
| 1136 | Lamar | CO | Central Plains | ICHD | 24 | 2014-10-20 | Active |   |   |
| 1140 | Winfield | KS | Central Plains | ICHD | 16 | 1998-03-06 | Active |   | APEX-Scrub |
| 1143 | Okmulgee | OK | Oklahoma | ICHD | 10 | 2003-07-21 | Active |   |   |
| 1146 | Oklahoma City North | OK | Oklahoma | ICHD | 20 | 2010-08-16 | Active |   |   |
| 1149 | Lee's Summit | MO | Ozark-Missouri | ICHD | 14 | 2024-05-20 | Active |   |   |
| 1150 | Manhattan | KS | Central Plains | ICHD | 10 | 2013-04-22 | Active |   |   |
| 1151 | Columbia | MO | Ozark-Missouri | ICHD+HOME | 24 | 2004-02-19 | Active |   |   |
| 1158 | Branson | MO | Ozark-Missouri | ICHD | 14 | 2020-10-13 | Active |   |   |
| 1160 | Hastings | NE | Northern Plains | ICHD | 32 | 2011-11-08 | Active |   |   |
| 1163 | Omaha Benson | NE | Northern Plains | ICHD | 12 | 1999-05-24 | Closed | 2025-12-19 |   |
| 1167 | Bellevue | NE | Northern Plains | ICHD | 14 | 1998-11-27 | Closed | 2026-02-27 |   |
| 1170 | Independence Noland | MO | Ozark-Missouri | ICHD+HOME | 8 | 2018-09-10 | Active |   |   |
| 1172 | Kansas City Troost | MO | Ozark-Missouri | ICHD | 26 | 2003-12-12 | Active |   |   |
| 1173 | Moore | OK | Oklahoma | ICHD | 36 | 2012-07-17 | Active |   |   |
| 1178 | Lawrence | KS | Central Plains | ICHD+HOME | 16 | 1996-01-09 | Active |   |   |
| 1181 | Tahlequah | OK | Oklahoma | ICHD | 8 | 2013-04-24 | Active |   |   |
| 1182 | Tulsa North | OK | Oklahoma | ICHD | 18 | 2019-05-14 | Active |   |   |
| 1183 | Belton | MO | Ozark-Missouri | ICHD+HOME | 32 | 2001-04-02 | Active |   |   |
| 1184 | Sapulpa | OK | Oklahoma | ICHD | 34 | 2022-11-07 | Active |   |   |

… (72 more rows in the original file)

… (1 more sheets in the original file: Data\_Monthly)

## HUB-HD\_section\_9-2.docx

[Open the file](output/HUB-HD_section_9-2.docx) · Word document, 39 KB

#### 9.2 Sample size determination

**Planning case.** The trial needs 46 clinics randomized to each arm, 92 in total. It then has 90% power to detect a 35% reduction in the rate of bloodstream infection (BSI) over an 18-month intervention period, at a two-sided 5% significance level. Power is the chance that the trial finds a reduction of that size if the caps truly achieve it. A 35% reduction is the smallest that would justify buying the caps for every clinic.

**Basis.** The calculation matches the primary outcome (section 7.1), each clinic’s rate of BSI per 1,000 central venous catheter (CVC) days, and the primary analysis (section 9.4), an unpaired t test in which every clinic counts equally. The planning values come from the 99 Chisholm clinics that met the eligibility criteria (section 5.1) in the baseline year, 1 April 2025 to 31 March 2026. They recorded 443 BSIs in 609,625 CVC-days, a control rate of 0.727 per 1,000 CVC-days. A 35% reduction would lower it to about 0.47. Clinic size is taken as 5,357 CVC-days a year, the harmonic mean, an average that gives small clinics their due weight. CVC-days are assumed to build up at the same rate during the trial. With 90% of them evaluable, each clinic contributes 7,232 CVC-days over 18 months.

Infection rates also differ between clinics by more than chance. The between-clinic coefficient of variation, *k*, measures this: it is the standard deviation of the clinics’ true rates divided by their mean. The baseline year gives *k* = 0.344, and the same value is assumed in both arms.

**Calculation.** The method of Hayes and Bennett (1999) for unmatched cluster-randomized trials with event rates, including its one extra clinic per arm, gives 43 clinics per arm at analysis. We assume that 5% of randomized clinics will leave and contribute nothing, so 43 is divided by 0.95 and rounded up to 46. No credit is taken for stratifying by region, and the significance level is not adjusted because no interim analysis is planned for efficacy or futility. Figures are rounded here for reading; the calculation carries full precision.

**How the number depends on *k*.** One year of data gives only a rough estimate of *k*, and the number of clinics is sensitive to it. If *k* were 0.25, the planning case would need 38 clinics per arm (76 in total). If *k* were 0.50, it would need 63 per arm (126 in total), more than the 99 eligible. With 99 eligible clinics, the planning case is possible only if *k* is no higher than 0.38.

**Forty clinics per arm.** The supplier has committed caps for 40 intervention clinics for up to 24 months, six fewer than the planning case needs. If 40 clinics were randomized to each arm, 38 per arm would remain at analysis. At 18 months the trial would have 86.5% power to detect a 35% reduction, and the smallest reduction it could detect with 90% power would be 36.8%. At 24 months, power for a 35% reduction would rise to 91.8%. The table gives the results for each length of trial, with *k* = 0.344.

| **Intervention period** | **Power to detect a 35% reduction** | **Smallest reduction detectable with 80% power** | **Smallest reduction detectable with 90% power** |
|-------------------------|-------------------------------------|--------------------------------------------------|--------------------------------------------------|
| 12 months               | 75.9%                               | 36.6%                                            | 41.6%                                            |
| 18 months               | 86.5%                               | 32.3%                                            | 36.8%                                            |
| 24 months               | 91.8%                               | 29.8%                                            | 34.0%                                            |

Reference: Hayes RJ, Bennett S. Simple sample size calculation for cluster-randomized trials. Int J Epidemiol 1999;28:319-326.
