# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FPS-240\_calculations.xlsx

[Open the file](output/FPS-240_calculations.xlsx) · Excel workbook, 289 KB

**Sheet: Results**

| FPS-240 Rev A: results and where each is calculated |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue = input copied from a source file. Black = formula. Yellow = value carried into FPS-240. |   |   |   |   |   |
| FPS-240 section 2: production test limits | Lower | Upper | Unit |   | Calculated in |
| C1 Flow | 0.384 | 0.496 | gpm |   | Test limits |
| C2 Sensing range | 4.65 | 7.35 | in |   | Test limits |
| C3 Shut-off delay | 0.53 | 1.47 | s |   | Test limits |
| C4 Standby current | none | 38.9 | µA |   | Test limits |
| C5 Leak rate | none | 2.87 | sccm |   | Test limits |
| FPS-240 section 3: capability | Pilot Ppk | Objective Ppk | Outside spec, ppm | Met? | Calculated in |
| C1 Flow | 1.4602 | 1.67 | 5.9194 | No, gap | Capability |
| C2 Sensing range | 1.4569 | 1.33 | 12.1775 | Yes | Capability |
| C3 Shut-off delay | 1.5056 | 1.33 | 4.3633 | Yes | Capability |
| C4 Standby current | 0.9602 | 1.33 | 1984.28 | No, gap | Capability |
| C5 Leak rate | 1.9052 | 1.67 | 0.0055 | Yes | Capability |
| FPS-240 sections 4 to 6 | Estimate | 90% lower bound | Objective | Requirement met? | Calculated in |
| First-pass yield | 0.9667 | n/a | 0.965 | n/a | Yield |
| B10 life, actuations | 665959 | 582007 | 550000 | Yes | Reliability |
| Reliability at 328,500 actuations | 0.9973 | 0.9833 | 0.98 | n/a | Reliability |
| Field returns per 1,000, 12 months (estimate = SF-200 baseline) | 16.9627 | n/a | 10.9 | n/a | Field returns |
| Issue status under QP-14 section 9 | Preliminary |   |   |   |   |
| An open class A gap (C1) sets Preliminary. C4 is class B. |   |   |   |   |   |
| Sheets |   |   |   |   |   |
| Test limits | Guard band and rounding |   |   |   |   |
| Capability | Ppk, ppm, normality result, lot averages |   |   |   |   |
| Gaps | Average or spread needed, and checks on the fixes |   |   |   |   |
| Yield | Count and the four losses |   |   |   |   |
| Reliability | Weibull fit, information matrix, bounds |   |   |   |   |
| Field returns | Baseline window, cause table, claim count |   |   |   |   |
| Data left out | Lot switches, void records, effect on Ppk |   |   |   |   |
| Normality | Anderson-Darling working |   |   |   |   |
| Pilot data, LT-2601 data, Claims, Shipments | Source records with flags |   |   |   |   |

**Sheet: Test limits**

| Production test limits (QP-14 section 5) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Sources: PS-240 Rev C section 3; gauge study GS-2604, station FT-03. |   |   |   |   |   |   |   |   |   |   |
| Characteristic | Unit | Class | Spec lower | Spec upper | Gauge R&amp;R, 1 SD | Tester resolution | Lower + 2 SD | Upper - 2 SD | Production lower | Production upper |
| C1 Flow | gpm | A | 0.38 | 0.5 | 0.0018 | 0.001 | 0.3836 | 0.4964 | 0.384 | 0.496 |
| C2 Sensing range | in | B | 4.5 | 7.5 | 0.059 | 0.05 | 4.618 | 7.382 | 4.65 | 7.35 |
| C3 Shut-off delay | s | B | 0.5 | 1.5 | 0.0121 | 0.01 | 0.5242 | 1.4758 | 0.53 | 1.47 |
| C4 Standby current | µA | B | none | 40 | 0.524 | 0.1 | none | 38.952 | none | 38.9 |
| C5 Leak rate | sccm | A | none | 3 | 0.0626 | 0.01 | none | 2.8748 | none | 2.87 |
| Lower limits round up and upper limits round down, so both move toward the inside of the specification. |   |   |   |   |   |   |   |   |   |   |
| The pilot 'Tester result' column was judged against PS-240 limits, so station FT-03 still has to be loaded with columns J and K. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capability**

| Capability (QP-14 section 4) |   |   |   |   |   |
|---|---|---|---|---|---|
| Data: sheet Pilot data, columns P to V. Overall standard deviation (n-1) of the pooled units. |   |   |   |   |   |
| Item | C1 Flow | C2 Sensing range | C3 Shut-off delay | C4 Standby current | C5 Leak rate |
| Class | A | B | B | B | A |
| Unit | gpm | in | s | µA | sccm |
| Lots used | P1, P2, P3 | P2, P3 | P1, P2, P3 | P1, P2, P3 | P1, P2, P3 |
| Distribution | Normal | Normal | Normal | Lognormal | Lognormal |
| Spec lower limit | 0.38 | 4.5 | 0.5 | none | none |
| Spec upper limit | 0.5 | 7.5 | 1.5 | 40 | 3 |
| Units, n | 180 | 120 | 180 | 180 | 180 |
| Average of analyzed data | 0.4623 | 6.0012 | 0.9894 | 3.1754 | -0.0938 |
| Std. deviation of analyzed data | 0.0086 | 0.3429 | 0.1084 | 0.1783 | 0.2086 |
| Average, original units | 0.4623 | 6.0012 | 0.9894 | 23.9353 | 0.9105 |
| Std. deviation, original units | 0.0086 | 0.3429 | 0.1084 | 4.4343 | 0.2016 |
| Lower limit, analyzed scale | 0.38 | 4.5 | 0.5 | none | none |
| Upper limit, analyzed scale | 0.5 | 7.5 | 1.5 | 3.6889 | 1.0986 |
| Anderson-Darling p | 0.3445 | 0.5846 | 0.9133 | 0.5613 | 0.8706 |
| Ppl | 3.1883 | 1.4594 | 1.5056 | none | none |
| Ppu | 1.4602 | 1.4569 | 1.5709 | 0.9602 | 1.9052 |
| Ppk | 1.4602 | 1.4569 | 1.5056 | 0.9602 | 1.9052 |
| Below lower limit, ppm | 0 | 5.987 | 3.1403 | 0 | 0 |
| Above upper limit, ppm | 5.9194 | 6.1905 | 1.223 | 1984.28 | 0.0055 |
| Expected outside spec, ppm | 5.9194 | 12.1775 | 4.3633 | 1984.28 | 0.0055 |
| Objective Ppk | 1.67 | 1.33 | 1.33 | 1.33 | 1.67 |
| Met? | No, gap | Yes | Yes | No, gap | Yes |
| C4 and C5: natural logarithm of the data and of the limit. The average in original units is the geometric mean, exp(average of ln). The standard deviation analyzed is that of ln. |   |   |   |   |   |
| Average by lot, valid records, original units |   |   |   |   |   |
| Lot | C1 Flow | C2 Sensing range | C3 Shut-off delay | C4 Standby current | C5 Leak rate |
| P1 | 0.4627 | 6.9625 | 0.997 | 24.2267 | 0.9315 |
| P2 | 0.4605 | 6.0567 | 0.9877 | 25.2017 | 0.9227 |
| P3 | 0.4637 | 5.9458 | 0.9835 | 23.5333 | 0.938 |
| Only C2 moves between P1 and the later lots, which agrees with the ECN 26-011 description. |   |   |   |   |   |

**Sheet: Gaps**

| What would close the two capability gaps (QP-14 section 4.5) |   |   |   |   |   |
|---|---|---|---|---|---|
| Feeds FPS-240 section 7. |   |   |   |   |   |
| C1 Flow, class A |   |   |   |   |   |
| Average now, gpm | 0.4623 |   |   |   |   |
| Std. deviation now, gpm | 0.0086 |   |   |   |   |
| Ppk now | 1.4602 |   |   |   |   |
| Ppk if centered at 0.440 with the same spread | 2.3242 |   |   |   |   |
| Highest average that gives 1.67 at this spread, gpm | 0.4569 |   |   |   |   |
| Lowest average that gives 1.67 at this spread, gpm | 0.4231 |   |   |   |   |
| Std. deviation that gives 1.67 at this average, gpm | 0.0075 |   |   |   |   |
| Shift needed to reach the highest average, gpm | -0.0054 |   |   |   |   |
| The gap comes from the average: 0.022 gpm above nominal. The spread is good enough for a Ppk above 2 if centered. |   |   |   |   |   |
| Is the flow average real, or supply pressure at FT-03? Two void records show the sensitivity |   |   |   |   |   |
| Unit | Supply, psi | Void flow, gpm | Retest at 60 psi | gpm per psi |   |
| PB5050-023 | 47 | 0.391 | 0.459 | 0.0052 |   |
| PB6007-012 | 49 | 0.402 | 0.465 | 0.0057 |   |
| Pressure error that would equal the shift needed, psi |   |   |   | 0.9886 |   |
| Pressure error that would explain the whole offset from 0.440, psi |   |   |   | 4.0711 |   |
| A supply reading about 1 psi wrong is enough to decide this gap, and the gauge study does not test for it. Check FT-03 before changing the part. (Straight-line estimate from 47 and 49 psi.) |   |   |   |   |   |
| C4 Standby current, class B (natural logarithm) |   |   |   |   |   |
| Average now (geometric mean), µA | 23.9353 |   |   |   |   |
| Design total, µA | 24 |   |   |   |   |
| Std. deviation of ln now | 0.1783 |   |   |   |   |
| Ppk now | 0.9602 |   |   |   |   |
| Std. deviation of ln that gives 1.33 at this average | 0.1287 |   |   |   |   |
| the same, as a std. deviation in µA (now: 4.4) | 3.1191 |   |   |   |   |
| Average that gives 1.33 at this ln spread, µA | 19.6405 |   |   |   |   |
| The gap comes from the spread: the average is already at the design total. PS-240 section 4 names the voltage regulator quiescent current as the load that varies most. |   |   |   |   |   |
| Would a slower infrared scan close it? Every reading lowered by the scan saving |   |   |   |   |   |
| Scans per second | Saving, µA | Average (geo.), µA | Std. dev. of ln | Ppk, spread in µA unchanged | Ppk, spread shrinks with average |
| 4 | 0 | 23.9353 | 0.1783 | 0.9602 | 0.9602 |
| 3 | 3.25 | 20.6259 | 0.2064 | 1.0696 | 1.2331 |
| 2 | 6.5 | 17.2933 | 0.2458 | 1.137 | 1.5527 |
| Three scans per second fails either way. Two passes only if the spread shrinks with the average, which is not expected if the voltage regulator is what varies. |   |   |   |   |   |
| A new scan rate would also reopen C2, C3 and VR-2602. The part-to-part spread has to come down. |   |   |   |   |   |
| Histogram data |   |   |   |   |   |
| C1 bin, gpm (upper edge) | Units |   | C4 bin, µA (upper edge) | Units |   |
| 0.44 | 0 |   | 16 | 2 |   |
| 0.445 | 3 |   | 18 | 4 |   |
| 0.45 | 11 |   | 20 | 27 |   |
| 0.455 | 23 |   | 22 | 24 |   |
| 0.46 | 40 |   | 24 | 37 |   |
| 0.465 | 40 |   | 26 | 32 |   |
| 0.47 | 32 |   | 28 | 20 |   |
| 0.475 | 21 |   | 30 | 14 |   |
| 0.48 | 4 |   | 32 | 9 |   |
| 0.485 | 5 |   | 34 | 4 |   |
| 0.49 | 1 |   | 36 | 5 |   |
| 0.495 | 0 |   | 38 | 1 |   |
| 0.5 | 0 |   | 40 | 1 |   |

(2 charts on this sheet)

**Sheet: Yield**

| First-pass yield (QP-14 section 6) |   |   |   |   |   |
|---|---|---|---|---|---|
| Lots built to the full release configuration, first valid test, production test limits plus visual check. |   |   |   |   |   |
| Item | P2 | P3 | Total |   |   |
| Units counted | 60 | 60 | 120 |   |   |
| Units passing all limits and visual | 57 | 59 | 116 |   |   |
| Fail C1 flow | 0 | 0 | 0 |   |   |
| Fail C2 sensing range | 0 | 0 | 0 |   |   |
| Fail C3 shut-off delay | 0 | 0 | 0 |   |   |
| Fail C4 standby current | 1 | 0 | 1 |   |   |
| Fail C5 leak rate | 0 | 0 | 0 |   |   |
| Fail visual | 2 | 1 | 3 |   |   |
| First-pass yield | 0.95 | 0.9833 | 0.9667 |   |   |
| Objective: rounded down to next 0.5% |   |   | 0.965 |   |   |
| The units that fail |   |   |   |   |   |
| Serial no. | Lot | Current, µA | Visual | Loss | Note in the test log |
| PB6004-009 | P2 | 23.4 | F | Visual | Scratch, spout underside |
| PB6004-044 | P2 | 19.1 | F | Visual | Pit in chrome at base |
| PB6004-045 | P2 | 39.3 | P | C4 over limit | None. Passed PS-240 limit of 40 µA; over the production limit |
| PB6007-031 | P3 | 18.2 | F | Visual | Lens not flush |
| The three void records are not counted as failures: the test condition was wrong, and the retest is the first valid test. |   |   |   |   |   |

**Sheet: Reliability**

| Weibull fit to life test LT-2601 (QP-14 section 7) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Two-parameter Weibull, maximum likelihood, suspended units right-censored. Bounds: 90% one-sided, normal approximation, observed Fisher information. |   |   |   |   |   |   |   |   |
| Step 1. Shape by Newton iteration on the likelihood equation, t in millions of actuations |   |   |   |   |   |   |   |   |
| Iteration | Shape β | Σ t^β | Σ t^β·ln t | Σ t^β·(ln t)² | Equation = 0 | Slope | Next β |   |
| 1 | 2 | 17.9354 | -1.9598 | 0.685 | -0.359 | 0.2763 | 3.2997 |   |
| 2 | 3.2997 | 15.861 | -1.2979 | 0.3777 | -0.1347 | 0.109 | 4.5354 |   |
| 3 | 4.5354 | 14.5048 | -0.9251 | 0.24 | -0.034 | 0.0611 | 5.0925 |   |
| 4 | 5.0925 | 14.0245 | -0.8031 | 0.1999 | -0.0034 | 0.0495 | 5.161 |   |
| 5 | 5.161 | 13.97 | -0.7895 | 0.1956 | -0 | 0.0484 | 5.1618 |   |
| 6 | 5.1618 | 13.9693 | -0.7894 | 0.1955 | -0 | 0.0483 | 5.1618 |   |
| 7 | 5.1618 | 13.9693 | -0.7894 | 0.1955 | 0 | 0.0483 | 5.1618 |   |
| 8 | 5.1618 | 13.9693 | -0.7894 | 0.1955 | 0 | 0.0483 | 5.1618 |   |
| 9 | 5.1618 | 13.9693 | -0.7894 | 0.1955 | 0 | 0.0483 | 5.1618 |   |
| 10 | 5.1618 | 13.9693 | -0.7894 | 0.1955 | 0 | 0.0483 | 5.1618 |   |
| Step 2. Fit |   |   | Weibull plot: failures at adjusted median ranks, and fitted line |   |   |   |   |   |
| Units on test | 24 |   | Failure | Actuations | Adj. rank | Median rank F | ln(-ln(1-F)) | Fit |
| Failures, r | 12 |   | 1 | 602640 | 1.087 | 0.0323 | -3.4178 | -2.7661 |
| Shape β | 5.1618 |   | 2 | 612900 | 2.1739 | 0.0768 | -2.5269 | -2.6789 |
| Scale η, actuations | 1,029,876.15 |   | 3 | 755480 | 3.2609 | 0.1213 | -2.0451 | -1.5993 |
| σ = 1/β | 0.1937 |   | 4 | 759850 | 4.3478 | 0.1659 | -1.7071 | -1.5696 |
| μ = ln η (millions) | 0.0294 |   | 5 | 768260 | 5.4348 | 0.2104 | -1.4427 | -1.5127 |
|   |   |   | 6 | 780030 | 6.5217 | 0.255 | -1.223 | -1.4343 |
| Step 3. Observed information and covariance of (μ, σ) |   |   | 7 | 811670 | 7.6087 | 0.2995 | -1.0328 | -1.229 |
| I(μ,μ) | 319.73 |   | 8 | 821790 | 8.6957 | 0.3441 | -0.8634 | -1.1651 |
| I(μ,σ) | -141.843 |   | 9 | 832640 | 9.7826 | 0.3886 | -0.7092 | -1.0974 |
| I(σ,σ) | 474.698 |   | 10 | 883910 | 10.8696 | 0.4332 | -0.5661 | -0.7889 |
| Determinant | 131655 |   | 11 | 886130 | 11.9565 | 0.4777 | -0.4315 | -0.776 |
| Var(μ) | 0.0036 |   | 12 | 898160 | 13.0435 | 0.5223 | -0.3028 | -0.7064 |
| Var(σ) | 0.0024 |   |   |   |   |   |   |   |
| Cov(μ,σ) | 0.0011 |   |   |   |   |   |   |   |
| z, 90% one-sided | 1.2816 |   |   |   |   |   |   |   |
| Step 4. B10 life |   |   |   |   |   |   |   |   |
| w = ln(-ln 0.90) | -2.2504 |   |   |   |   |   |   |   |
| ln B10 = μ + w·σ | -0.4065 |   |   |   |   |   |   |   |
| Standard error of ln B10 | 0.1051 |   |   |   |   |   |   |   |
| B10 estimate, actuations | 665959 |   |   |   |   |   |   |   |
| B10 90% lower bound | 582007 |   |   |   |   |   |   |   |
| PS-240 requirement | 500000 |   |   |   |   |   |   |   |
| Rounded down to next 50,000 | 550000 |   |   |   |   |   |   |   |
| B10 objective (not below requirement) | 550000 |   |   |   |   |   |   |   |
| Requirement met by the lower bound? | Yes |   |   |   |   |   |   |   |
| Step 5. Reliability at the end of warranty, heavy duty |   |   |   |   |   |   |   |   |
| Actuations per day, heavy duty | 300 |   |   |   |   |   |   |   |
| Warranty, days (3 years × 365) | 1095 |   |   |   |   |   |   |   |
| Actuations in warranty | 328500 |   |   |   |   |   |   |   |
| u = (ln t - μ)/σ | -5.8982 |   |   |   |   |   |   |   |
| Standard error of u | 1.4172 |   |   |   |   |   |   |   |
| Reliability estimate | 0.9973 |   |   |   |   |   |   |   |
| 90% lower bound | 0.9833 |   |   |   |   |   |   |   |
| Objective: rounded down to whole percent | 0.98 |   |   |   |   |   |   |   |
| Unit 7 (hose burst, 298,600) and unit 20 (planned removal, 600,000) had not failed, so both stay in as suspended. |   |   |   |   |   |   |   |   |
| Unit 7 matters: counted as a failure, the B10 lower bound would be 494,913, under the requirement. The log and QP-14 7.1 both make it a suspension. |   |   |   |   |   |   |   |   |
| All 12 failures are in the valve cartridge (diaphragm or seat). The first came at 602,640 actuations, so the figure at 328,500 is read from the fitted curve below the observed range. |   |   |   |   |   |   |   |   |
| The test does not cover battery life. At heavy duty and 24 µA standby, 2,500 mAh lasts about 2.3 years, so batteries will be changed inside the warranty. |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Field returns**

| 12-month field return objective (QP-14 section 8) |   |   |   |   |   |
|---|---|---|---|---|---|
| Data: sheets Claims and Shipments. |   |   |   |   |   |
| Baseline ship months | Mar 2024 | Feb 2025 |   |   |   |
| Units shipped | 24996 |   |   |   |   |
| Cause | Units returned | Baseline per 1,000 | Design change and verification (PS-240 section 6) | Reduction | Objective per 1,000 |
| 10 Valve cartridge | 102 | 4.0807 | VC-118. LT-2601 verified 26 Feb 2026 | 0.5 | 2.0403 |
| 20 Sensor | 138 | 5.5209 | FW 1.04. VR-2602 verified 6 Mar 2026 | 0.5 | 2.7604 |
| 30 Battery box water ingress | 63 | 2.5204 | BB-31. VR-2519 verified 14 Nov 2025 | 0.5 | 1.2602 |
| 40 Control module | 47 | 1.8803 | CM-77. VR-2607 open, report due 30 Apr 2026 | 0 | 1.8803 |
| 50 Low flow, regulator clogged | 19 | 0.7601 | No change | 0 | 0.7601 |
| 60 Finish or cosmetic | 14 | 0.5601 | No change | 0 | 0.5601 |
| 80 No fault found | 41 | 1.6403 | No change | 0 | 1.6403 |
| Total | 424 | 16.9627 |   | 0.3573 | 10.9017 |
| Objective, rounded to 0.1 |   |   |   |   | 10.9 |
| If VR-2607 passes: cause 40 also cut by 50% |   |   |   |   | 10 |
| From claim lines to units counted |   |   |   |   |   |
| Step | Claim lines |   |   |   |   |
| Claims in extract | 1101 |   |   |   |   |
| less shipped outside the baseline window | -399 |   |   |   |   |
| less cause 70 or 90, not chargeable | -51 |   |   |   |   |
| less repeat claim on a unit already claimed | -3 |   |   |   |   |
| less received more than 365 days after shipment | -224 |   |   |   |   |
| Units counted | 424 |   |   |   |   |
| Check against table above | Agrees |   |   |   |   |
| Cause codes (extract, sheet Cause codes) |   |   |   |   |   |
| Code | Chargeable | Description |   |   |   |
| 10 | Y | Valve cartridge leaks or will not shut off |   |   |   |
| 20 | Y | Sensor false trigger or no response |   |   |   |
| 30 | Y | Battery box water ingress, corroded contacts |   |   |   |
| 40 | Y | Control module dead |   |   |   |
| 50 | Y | Low flow, regulator clogged |   |   |   |
| 60 | Y | Finish or cosmetic |   |   |   |
| 70 | N | Damaged in installation |   |   |   |
| 80 | Y | No fault found |   |   |   |
| 90 | N | Misuse or vandalism |   |   |   |

**Sheet: Data left out**

| Data used and left out (QP-14 sections 3 and 10) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Feeds FPS-240 section 8. |   |   |   |   |   |   |
| Lots used, by characteristic. These switches drive Pilot data. |   |   |   |   |   |   |
| Lot: 1 = used, 0 = left out | C1 Flow | C2 Range | C3 Delay | C4 Current | C5 Leak | First-pass yield (1 = used) and reason |
| P1 | 1 | 0 | 1 | 1 | 1 | 0 |
| P2 | 1 | 1 | 1 | 1 | 1 | 1 |
| P3 | 1 | 1 | 1 | 1 | 1 | 1 |
| P1 left out for C2: built with firmware 1.02, before ECN 26-011 replaced the infrared gain table. The ECN changes detection distance only, so P1 stays in for C1, C3, C4, C5. |   |   |   |   |   |   |
| P1 left out for yield: not the full release configuration (firmware 1.02, release is 1.04). |   |   |   |   |   |   |
| Build log |   |   |   |   |   |   |
| Lot | Built | Qty | Firmware | Valve | Regulator | Configuration note |
| P1 | 9-10 Dec 2025 | 60 | 1.02 | VC-118 rev B | FR-050 rev A | Built before ECN 26-011. Units 001-024 sent to the reliability lab for LT-2601 after final test. |
| P2 | 20-21 Jan 2026 | 60 | 1.04 | VC-118 rev B | FR-050 rev A | First lot with firmware 1.04 (ECN 26-011, effective 12 Jan 2026). |
| P3 | 10-11 Feb 2026 | 60 | 1.04 | VC-118 rev B | FR-050 rev A | Release configuration. Same as P2. |
| Void final test records left out (the retest of the same serial is used) |   |   |   |   |   |   |
| Serial no. | Lot | Void flow | Void leak | Retest flow | Retest leak | Note in the test log |
| PB5050-023 | P1 | 0.391 | 0.89 | 0.459 | 0.89 | Supply at 47 psi, regulator drifted. Void, retested |
| PB6004-038 | P2 | 0.456 | 6.42 | 0.456 | 0.86 | Fixture seal not seated. Void, retested |
| PB6007-012 | P3 | 0.402 | 0.91 | 0.465 | 0.91 | Supply at 49 psi. Void, retested |
| Record counts |   |   |   |   |   |   |
| Check | Count |   |   |   |   |   |
| Final test records in export | 183 |   |   |   |   |   |
| Void records | 3 |   |   |   |   |   |
| Valid records, one per unit | 180 |   |   |   |   |   |
| Life test units, all used | 24 |   |   |   |   |   |
| failed | 12 |   |   |   |   |   |
| suspended, censored | 12 |   |   |   |   |   |
| Effect of the lot choice on Ppk |   |   |   |   |   |   |
| Characteristic | P1+P2+P3 | P2+P3 | Objective | Used in FPS |   |   |
| C1 Flow | 1.4602 | 1.5386 | 1.67 | P1+P2+P3 |   |   |
| C2 Sensing range | 0.6904 | 1.4569 | 1.33 | P2+P3 |   |   |
| C3 Shut-off delay | 1.5056 | 1.5236 | 1.33 | P1+P2+P3 |   |   |
| C4 Standby current | 0.9602 | 0.9032 | 1.33 | P1+P2+P3 |   |   |
| C5 Leak rate | 1.9052 | 1.851 | 1.67 | P1+P2+P3 |   |   |
| C1 and C4 miss the objective either way. C2 fails only if firmware 1.02 units are mixed in. |   |   |   |   |   |   |

**Sheet: Normality**

| Normality check, Anderson-Darling (QP-14 section 4.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| p below 0.05 rejects the distribution. p from the D'Agostino and Stephens formulas, as Minitab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | C1 Flow |   |   | C2 Range |   |   | C3 Delay |   |   | C4 raw |   |   | C4 ln |   |   |
| n | 180 |   |   | 120 |   |   | 180 |   |   | 180 |   |   | 180 |   |   |
| Average | 0.4623 |   |   | 6.0012 |   |   | 0.9894 |   |   | 24.3206 |   |   | 3.1754 |   |   |
| Std. dev. | 0.0086 |   |   | 0.3429 |   |   | 0.1084 |   |   | 4.4343 |   |   | 0.1783 |   |   |
| AD | 0.4077 |   |   | 0.2974 |   |   | 0.1809 |   |   | 1.3017 |   |   | 0.3065 |   |   |
| AD\* | 0.4094 |   |   | 0.2993 |   |   | 0.1817 |   |   | 1.3072 |   |   | 0.3078 |   |   |
| p | 0.3445 |   |   | 0.5846 |   |   | 0.9133 |   |   | 0.0022 |   |   | 0.5613 |   |   |
| C4 and C5 fail the normal distribution as measured and pass after the logarithm, so both are analyzed as lognormal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| i | Sorted | F(x) | Term | Sorted | F(x) | Term | Sorted | F(x) | Term | Sorted | F(x) | Term | Sorted | F(x) | Term |
| 1 | 0.442 | 0.0091 | -11.6428 | 5.15 | 0.0065 | -10.8997 | 0.68 | 0.0021 | -11.2176 | 15.7 | 0.0259 | -11.5675 | 2.7537 | 0.009 | -10.6231 |
| 2 | 0.444 | 0.0167 | -27.7023 | 5.2 | 0.0097 | -27.7379 | 0.74 | 0.0107 | -28.074 | 15.8 | 0.0273 | -27.8062 | 2.76 | 0.0099 | -27.7382 |
| 3 | 0.445 | 0.0222 | -44.7557 | 5.3 | 0.0204 | -37.1143 | 0.77 | 0.0214 | -39.6875 | 16.5 | 0.0389 | -43.5731 | 2.8034 | 0.0185 | -42.5012 |
| 4 | 0.446 | 0.0291 | -56.3092 | 5.35 | 0.0288 | -49.5627 | 0.78 | 0.0266 | -54.0415 | 16.6 | 0.0408 | -60.1987 | 2.8094 | 0.02 | -58.6372 |
| 5 | 0.446 | 0.0291 | -69.7001 | 5.5 | 0.0719 | -55.4792 | 0.78 | 0.0266 | -67.4499 | 16.8 | 0.0449 | -70.8085 | 2.8214 | 0.0235 | -70.313 |
| 6 | 0.447 | 0.0376 | -82.339 | 5.5 | 0.0719 | -67.8079 | 0.78 | 0.0266 | -77.7208 | 17.6 | 0.0648 | -82.5167 | 2.8679 | 0.0423 | -79.4916 |
| 7 | 0.448 | 0.0482 | -83.3443 | 5.5 | 0.0719 | -75.9398 | 0.8 | 0.0402 | -83.8526 | 18.2 | 0.0838 | -92.6049 | 2.9014 | 0.0622 | -87.8999 |
| 8 | 0.449 | 0.061 | -92.6315 | 5.5 | 0.0719 | -83.0576 | 0.8 | 0.0402 | -93.8157 | 18.2 | 0.0838 | -94.8402 | 2.9014 | 0.0622 | -93.2975 |
| 9 | 0.449 | 0.061 | -96.617 | 5.5 | 0.0719 | -94.132 | 0.8 | 0.0402 | -106.325 | 18.3 | 0.0873 | -100.544 | 2.9069 | 0.066 | -100.276 |
| 10 | 0.449 | 0.061 | -107.984 | 5.5 | 0.0719 | -105.206 | 0.81 | 0.0489 | -115.13 | 18.4 | 0.0909 | -108.735 | 2.9124 | 0.0701 | -108.866 |
| 11 | 0.449 | 0.061 | -114.55 | 5.5 | 0.0719 | -110.273 | 0.82 | 0.059 | -119.352 | 18.5 | 0.0947 | -118.297 | 2.9178 | 0.0742 | -118.347 |
| 12 | 0.449 | 0.061 | -125.459 | 5.55 | 0.0941 | -114.588 | 0.82 | 0.059 | -130.719 | 18.5 | 0.0947 | -120.854 | 2.9178 | 0.0742 | -123.067 |
| 13 | 0.45 | 0.0764 | -130.765 | 5.55 | 0.0941 | -117.85 | 0.82 | 0.059 | -142.086 | 18.6 | 0.0985 | -129.231 | 2.9232 | 0.0786 | -131.475 |
| 14 | 0.45 | 0.0764 | -135.364 | 5.6 | 0.121 | -120.493 | 0.83 | 0.0706 | -143.694 | 18.8 | 0.1066 | -137.446 | 2.9339 | 0.0878 | -139.01 |
| 15 | 0.451 | 0.0945 | -139.221 | 5.6 | 0.121 | -122.158 | 0.84 | 0.084 | -149.319 | 18.8 | 0.1066 | -147.627 | 2.9339 | 0.0878 | -149.307 |
| 16 | 0.451 | 0.0945 | -148.823 | 5.65 | 0.1528 | -116.111 | 0.84 | 0.084 | -159.617 | 19 | 0.1151 | -154.03 | 2.9444 | 0.0976 | -155.231 |
| 17 | 0.451 | 0.0945 | -151.632 | 5.65 | 0.1528 | -123.602 | 0.84 | 0.084 | -169.915 | 19.1 | 0.1195 | -155.521 | 2.9497 | 0.1028 | -157.892 |
| 18 | 0.451 | 0.0945 | -160.822 | 5.65 | 0.1528 | -131.094 | 0.84 | 0.084 | -180.213 | 19.1 | 0.1195 | -159.11 | 2.9497 | 0.1028 | -162.774 |
| 19 | 0.452 | 0.1155 | -162.558 | 5.65 | 0.1528 | -138.585 | 0.85 | 0.0991 | -177.936 | 19.2 | 0.1241 | -165.314 | 2.9549 | 0.1081 | -168.979 |
| 20 | 0.452 | 0.1155 | -171.344 | 5.65 | 0.1528 | -137.655 | 0.85 | 0.0991 | -187.555 | 19.2 | 0.1241 | -172.682 | 2.9549 | 0.1081 | -176.831 |
| 21 | 0.452 | 0.1155 | -180.131 | 5.65 | 0.1528 | -144.714 | 0.85 | 0.0991 | -190.335 | 19.2 | 0.1241 | -178.293 | 2.9549 | 0.1081 | -183.227 |
| 22 | 0.452 | 0.1155 | -188.918 | 5.7 | 0.1898 | -142.453 | 0.86 | 0.1162 | -185.924 | 19.4 | 0.1336 | -175.636 | 2.9653 | 0.1193 | -181.064 |
| 23 | 0.453 | 0.1398 | -189.139 | 5.7 | 0.1898 | -140.115 | 0.86 | 0.1162 | -194.572 | 19.4 | 0.1336 | -182.147 | 2.9653 | 0.1193 | -188.074 |
| 24 | 0.453 | 0.1398 | -188.396 | 5.7 | 0.1898 | -146.342 | 0.87 | 0.1353 | -188.908 | 19.4 | 0.1336 | -188.53 | 2.9653 | 0.1193 | -194.967 |
| 25 | 0.453 | 0.1398 | -196.413 | 5.7 | 0.1898 | -152.569 | 0.87 | 0.1353 | -196.947 | 19.5 | 0.1385 | -193.015 | 2.9704 | 0.1251 | -199.402 |
| 26 | 0.453 | 0.1398 | -204.43 | 5.75 | 0.2319 | -148.595 | 0.87 | 0.1353 | -204.986 | 19.6 | 0.1435 | -193.684 | 2.9755 | 0.1312 | -200.467 |
| 27 | 0.453 | 0.1398 | -212.447 | 5.75 | 0.2319 | -154.422 | 0.88 | 0.1563 | -197.62 | 19.6 | 0.1435 | -199.458 | 2.9755 | 0.1312 | -206.728 |
| 28 | 0.454 | 0.1672 | -210.595 | 5.75 | 0.2319 | -150.187 | 0.88 | 0.1563 | -205.078 | 19.7 | 0.1487 | -203.172 | 2.9806 | 0.1373 | -210.35 |
| 29 | 0.454 | 0.1672 | -207.785 | 5.75 | 0.2319 | -155.649 | 0.88 | 0.1563 | -212.535 | 19.8 | 0.154 | -208.568 | 2.9857 | 0.1437 | -215.428 |
| 30 | 0.454 | 0.1672 | -215.076 | 5.75 | 0.2319 | -161.11 | 0.89 | 0.1795 | -211.847 | 19.8 | 0.154 | -213.906 | 2.9857 | 0.1437 | -221.229 |
| 31 | 0.454 | 0.1672 | -222.367 | 5.75 | 0.2319 | -166.571 | 0.89 | 0.1795 | -219.028 | 19.8 | 0.154 | -219.134 | 2.9857 | 0.1437 | -226.923 |
| 32 | 0.455 | 0.1979 | -208.144 | 5.8 | 0.2786 | -160.457 | 0.89 | 0.1795 | -217.459 | 19.9 | 0.1594 | -222.079 | 2.9907 | 0.1502 | -229.726 |
| 33 | 0.455 | 0.1979 | -214.752 | 5.8 | 0.2786 | -165.551 | 0.89 | 0.1795 | -224.362 | 20 | 0.1649 | -226.91 | 2.9957 | 0.1568 | -234.199 |
| 34 | 0.455 | 0.1979 | -221.36 | 5.8 | 0.2786 | -170.645 | 0.9 | 0.2047 | -213.612 | 20.1 | 0.1706 | -229.465 | 3.0007 | 0.1636 | -236.601 |
| 35 | 0.455 | 0.1979 | -227.967 | 5.8 | 0.2786 | -175.739 | 0.9 | 0.2047 | -219.989 | 20.1 | 0.1706 | -231.932 | 3.0007 | 0.1636 | -239.682 |
| 36 | 0.455 | 0.1979 | -234.575 | 5.8 | 0.2786 | -180.833 | 0.9 | 0.2047 | -226.365 | 20.3 | 0.1823 | -233.951 | 3.0106 | 0.1777 | -240.767 |
| 37 | 0.455 | 0.1979 | -241.183 | 5.8 | 0.2786 | -173.726 | 0.9 | 0.2047 | -232.742 | 20.4 | 0.1883 | -238.167 | 3.0155 | 0.185 | -244.623 |
| 38 | 0.456 | 0.2318 | -235.933 | 5.8 | 0.2786 | -178.486 | 0.9 | 0.2047 | -229.706 | 20.4 | 0.1883 | -240.048 | 3.0155 | 0.185 | -247.061 |
| 39 | 0.456 | 0.2318 | -229.737 | 5.8 | 0.2786 | -183.246 | 0.9 | 0.2047 | -235.831 | 20.4 | 0.1883 | -246.449 | 3.0155 | 0.185 | -253.649 |
| 40 | 0.456 | 0.2318 | -235.704 | 5.85 | 0.3296 | -174.741 | 0.91 | 0.2319 | -232.106 | 20.5 | 0.1945 | -245.545 | 3.0204 | 0.1924 | -252.71 |
| 41 | 0.456 | 0.2318 | -241.672 | 5.85 | 0.3296 | -179.165 | 0.91 | 0.2319 | -237.982 | 20.5 | 0.1945 | -246.999 | 3.0204 | 0.1924 | -254.644 |
| 42 | 0.456 | 0.2318 | -247.639 | 5.85 | 0.3296 | -183.589 | 0.91 | 0.2319 | -243.858 | 20.5 | 0.1945 | -246.019 | 3.0204 | 0.1924 | -254.209 |
| 43 | 0.456 | 0.2318 | -253.606 | 5.85 | 0.3296 | -188.013 | 0.91 | 0.2319 | -239.623 | 20.6 | 0.2007 | -242.294 | 3.0253 | 0.2 | -250.351 |
| 44 | 0.456 | 0.2318 | -259.573 | 5.85 | 0.3296 | -192.436 | 0.92 | 0.261 | -234.981 | 20.8 | 0.2136 | -240.271 | 3.035 | 0.2155 | -247.491 |
| 45 | 0.456 | 0.2318 | -265.54 | 5.9 | 0.3839 | -169.772 | 0.92 | 0.261 | -240.383 | 21 | 0.227 | -238.067 | 3.0445 | 0.2315 | -244.512 |
| 46 | 0.456 | 0.2318 | -257.699 | 5.9 | 0.3839 | -173.587 | 0.92 | 0.261 | -245.784 | 21.2 | 0.2408 | -238.038 | 3.054 | 0.248 | -243.736 |
| 47 | 0.456 | 0.2318 | -263.363 | 5.9 | 0.3839 | -177.402 | 0.92 | 0.261 | -251.186 | 21.2 | 0.2408 | -238.509 | 3.054 | 0.248 | -244.394 |
| 48 | 0.456 | 0.2318 | -269.026 | 5.9 | 0.3839 | -181.217 | 0.92 | 0.261 | -256.588 | 21.4 | 0.2551 | -238.17 | 3.0634 | 0.265 | -243.365 |
| 49 | 0.456 | 0.2318 | -274.69 | 5.9 | 0.3839 | -185.032 | 0.92 | 0.261 | -251.075 | 21.5 | 0.2624 | -240.448 | 3.0681 | 0.2736 | -245.378 |

… (131 more rows and more columns in the original file)

**Sheet: Pilot data**

| SF-240 final test records with use flags |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to N: export of 4 Mar 2026, unchanged. Columns O onward: formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Serial no. | Test time | Station | Operator | Flow (gpm) | Sensing range (in) | Shut-off delay (s) | Standby current (µA) | Leak rate (sccm) | Visual (P/F) | Tester result | Record status | Note | Valid record | C1 used |
| P1 | PB5050-001 | 2025-12-10 07:20 | FT-03 | OP-1147 | 0.466 | 7.4 | 0.98 | 24.8 | 1.06 | P | PASS | VALID |   | 1 | 0.466 |
| P1 | PB5050-002 | 2025-12-10 07:25 | FT-03 | OP-1147 | 0.461 | 7.75 | 1.26 | 26.4 | 0.75 | P | FAIL | VALID |   | 1 | 0.461 |
| P1 | PB5050-003 | 2025-12-10 07:29 | FT-03 | OP-1147 | 0.468 | 6.5 | 0.89 | 24.1 | 1.01 | P | PASS | VALID |   | 1 | 0.468 |
| P1 | PB5050-004 | 2025-12-10 07:34 | FT-03 | OP-1147 | 0.472 | 7 | 1.02 | 26.3 | 1.02 | P | PASS | VALID |   | 1 | 0.472 |
| P1 | PB5050-005 | 2025-12-10 07:39 | FT-03 | OP-1147 | 0.484 | 6.9 | 1.01 | 27.8 | 0.8 | P | PASS | VALID |   | 1 | 0.484 |
| P1 | PB5050-006 | 2025-12-10 07:43 | FT-03 | OP-1147 | 0.467 | 7.85 | 0.97 | 25.3 | 1.11 | P | FAIL | VALID |   | 1 | 0.467 |
| P1 | PB5050-007 | 2025-12-10 07:48 | FT-03 | OP-1147 | 0.463 | 7.2 | 0.97 | 23.1 | 0.8 | P | PASS | VALID |   | 1 | 0.463 |
| P1 | PB5050-008 | 2025-12-10 07:53 | FT-03 | OP-1147 | 0.455 | 6.8 | 0.97 | 25.6 | 0.96 | P | PASS | VALID |   | 1 | 0.455 |
| P1 | PB5050-009 | 2025-12-10 07:56 | FT-03 | OP-1147 | 0.458 | 7.2 | 1.1 | 27.1 | 0.85 | P | PASS | VALID |   | 1 | 0.458 |
| P1 | PB5050-010 | 2025-12-10 07:59 | FT-03 | OP-1147 | 0.45 | 7.1 | 1 | 24.2 | 1.22 | P | PASS | VALID |   | 1 | 0.45 |
| P1 | PB5050-011 | 2025-12-10 08:02 | FT-03 | OP-1147 | 0.462 | 6.7 | 1.01 | 20.4 | 0.82 | P | PASS | VALID |   | 1 | 0.462 |
| P1 | PB5050-012 | 2025-12-10 08:05 | FT-03 | OP-1147 | 0.458 | 6.65 | 0.83 | 34.7 | 0.75 | P | PASS | VALID |   | 1 | 0.458 |
| P1 | PB5050-013 | 2025-12-10 08:10 | FT-03 | OP-1147 | 0.481 | 6.35 | 1.12 | 19.8 | 0.81 | P | PASS | VALID |   | 1 | 0.481 |
| P1 | PB5050-014 | 2025-12-10 08:15 | FT-03 | OP-1147 | 0.473 | 6.95 | 1.06 | 25.1 | 0.78 | P | PASS | VALID |   | 1 | 0.473 |
| P1 | PB5050-015 | 2025-12-10 08:18 | FT-03 | OP-1147 | 0.464 | 7.15 | 0.74 | 31.3 | 1.21 | P | PASS | VALID |   | 1 | 0.464 |
| P1 | PB5050-016 | 2025-12-10 08:22 | FT-03 | OP-1147 | 0.457 | 7.35 | 0.85 | 19.4 | 0.84 | P | PASS | VALID |   | 1 | 0.457 |
| P1 | PB5050-017 | 2025-12-10 08:27 | FT-03 | OP-1147 | 0.472 | 7.35 | 0.98 | 26 | 1.04 | F | PASS | VALID | Fingerprint under clear coat | 1 | 0.472 |
| P1 | PB5050-018 | 2025-12-10 08:30 | FT-03 | OP-1147 | 0.456 | 6.95 | 1.05 | 19.9 | 0.79 | P | PASS | VALID |   | 1 | 0.456 |
| P1 | PB5050-019 | 2025-12-10 08:35 | FT-03 | OP-1147 | 0.466 | 6.65 | 0.89 | 30.2 | 1.3 | P | PASS | VALID |   | 1 | 0.466 |
| P1 | PB5050-020 | 2025-12-10 08:38 | FT-03 | OP-1147 | 0.456 | 7.2 | 0.78 | 25.2 | 0.89 | P | PASS | VALID |   | 1 | 0.456 |
| P1 | PB5050-021 | 2025-12-10 08:42 | FT-03 | OP-1147 | 0.478 | 6.5 | 1.02 | 25.2 | 0.99 | P | PASS | VALID |   | 1 | 0.478 |
| P1 | PB5050-022 | 2025-12-10 08:47 | FT-03 | OP-1147 | 0.474 | 6.75 | 1.07 | 19.5 | 1.38 | P | PASS | VALID |   | 1 | 0.474 |
| P1 | PB5050-023 | 2025-12-10 08:50 | FT-03 | OP-1147 | 0.391 | 6.9 | 1.25 | 21 | 0.89 | P | PASS | VOID | Supply at 47 psi, regulator drifted. Void, retested | 0 |   |
| P1 | PB5050-023 | 2025-12-10 08:57 | FT-03 | OP-1147 | 0.459 | 6.9 | 1.25 | 21 | 0.89 | P | PASS | VALID | Retest | 1 | 0.459 |
| P1 | PB5050-024 | 2025-12-10 09:00 | FT-03 | OP-1147 | 0.463 | 7.35 | 1.15 | 23.5 | 1.28 | P | PASS | VALID |   | 1 | 0.463 |
| P1 | PB5050-025 | 2025-12-10 09:05 | FT-03 | OP-1147 | 0.47 | 7.1 | 0.96 | 26.2 | 0.9 | P | PASS | VALID |   | 1 | 0.47 |
| P1 | PB5050-026 | 2025-12-10 09:08 | FT-03 | OP-1147 | 0.456 | 7 | 1 | 25 | 0.97 | P | PASS | VALID |   | 1 | 0.456 |
| P1 | PB5050-027 | 2025-12-10 09:13 | FT-03 | OP-1147 | 0.466 | 7.15 | 0.98 | 27.8 | 0.77 | P | PASS | VALID |   | 1 | 0.466 |
| P1 | PB5050-028 | 2025-12-10 09:17 | FT-03 | OP-1147 | 0.455 | 7.15 | 0.95 | 20.1 | 0.83 | P | PASS | VALID |   | 1 | 0.455 |
| P1 | PB5050-029 | 2025-12-10 09:21 | FT-03 | OP-1147 | 0.468 | 6.1 | 1.08 | 25.4 | 0.93 | P | PASS | VALID |   | 1 | 0.468 |
| P1 | PB5050-030 | 2025-12-10 09:25 | FT-03 | OP-1147 | 0.455 | 7.15 | 0.97 | 24.7 | 0.63 | P | PASS | VALID |   | 1 | 0.455 |
| P1 | PB5050-031 | 2025-12-10 10:10 | FT-03 | OP-1147 | 0.47 | 6.75 | 1.22 | 23.1 | 0.74 | P | PASS | VALID |   | 1 | 0.47 |
| P1 | PB5050-032 | 2025-12-10 10:14 | FT-03 | OP-1147 | 0.475 | 6.75 | 1.08 | 26.8 | 0.81 | P | PASS | VALID |   | 1 | 0.475 |
| P1 | PB5050-033 | 2025-12-10 10:18 | FT-03 | OP-1147 | 0.465 | 6.85 | 0.96 | 22.3 | 1.1 | P | PASS | VALID |   | 1 | 0.465 |
| P1 | PB5050-034 | 2025-12-10 10:23 | FT-03 | OP-1147 | 0.476 | 7.4 | 1.01 | 21.6 | 0.97 | P | PASS | VALID |   | 1 | 0.476 |
| P1 | PB5050-035 | 2025-12-10 10:28 | FT-03 | OP-1147 | 0.463 | 6.85 | 1.08 | 21.2 | 0.67 | P | PASS | VALID |   | 1 | 0.463 |
| P1 | PB5050-036 | 2025-12-10 10:33 | FT-03 | OP-1147 | 0.482 | 7.05 | 0.82 | 27.4 | 1.13 | P | PASS | VALID |   | 1 | 0.482 |
| P1 | PB5050-037 | 2025-12-10 10:38 | FT-03 | OP-1147 | 0.467 | 6.85 | 0.9 | 15.8 | 1.07 | P | PASS | VALID |   | 1 | 0.467 |
| P1 | PB5050-038 | 2025-12-10 10:42 | FT-03 | OP-1147 | 0.469 | 7.25 | 1.06 | 19.7 | 1.38 | P | PASS | VALID |   | 1 | 0.469 |
| P1 | PB5050-039 | 2025-12-10 10:46 | FT-03 | OP-1147 | 0.456 | 6.85 | 0.98 | 24 | 0.89 | P | PASS | VALID |   | 1 | 0.456 |
| P1 | PB5050-040 | 2025-12-10 10:51 | FT-03 | OP-1147 | 0.453 | 7 | 0.95 | 26.2 | 0.9 | P | PASS | VALID |   | 1 | 0.453 |
| P1 | PB5050-041 | 2025-12-10 10:55 | FT-03 | OP-1147 | 0.461 | 6.95 | 0.88 | 19.8 | 0.95 | P | PASS | VALID |   | 1 | 0.461 |
| P1 | PB5050-042 | 2025-12-10 10:58 | FT-03 | OP-1147 | 0.463 | 6.55 | 0.8 | 30.3 | 1.05 | P | PASS | VALID |   | 1 | 0.463 |
| P1 | PB5050-043 | 2025-12-10 11:03 | FT-03 | OP-1147 | 0.469 | 6.35 | 1.16 | 20.3 | 0.71 | P | PASS | VALID |   | 1 | 0.469 |
| P1 | PB5050-044 | 2025-12-10 11:06 | FT-03 | OP-1147 | 0.449 | 7.3 | 0.85 | 20.5 | 1.08 | P | PASS | VALID |   | 1 | 0.449 |
| P1 | PB5050-045 | 2025-12-10 11:11 | FT-03 | OP-1147 | 0.446 | 7.35 | 0.96 | 32.6 | 0.65 | P | PASS | VALID |   | 1 | 0.446 |
| P1 | PB5050-046 | 2025-12-10 11:15 | FT-03 | OP-1147 | 0.459 | 7.05 | 1.01 | 23.8 | 1.27 | P | PASS | VALID |   | 1 | 0.459 |
| P1 | PB5050-047 | 2025-12-10 11:18 | FT-03 | OP-1147 | 0.457 | 6.4 | 1.14 | 18.8 | 0.99 | P | PASS | VALID |   | 1 | 0.457 |
| P1 | PB5050-048 | 2025-12-10 11:21 | FT-03 | OP-1147 | 0.464 | 7.2 | 0.9 | 23.9 | 0.74 | P | PASS | VALID |   | 1 | 0.464 |
| P1 | PB5050-049 | 2025-12-10 11:25 | FT-03 | OP-1147 | 0.442 | 7.2 | 1.1 | 25.6 | 0.86 | P | PASS | VALID |   | 1 | 0.442 |
| P1 | PB5050-050 | 2025-12-10 11:28 | FT-03 | OP-1147 | 0.463 | 6.9 | 0.92 | 23.5 | 0.9 | P | PASS | VALID |   | 1 | 0.463 |
| P1 | PB5050-051 | 2025-12-10 11:31 | FT-03 | OP-1147 | 0.444 | 6.9 | 1.15 | 22.4 | 0.83 | P | PASS | VALID |   | 1 | 0.444 |
| P1 | PB5050-052 | 2025-12-10 11:35 | FT-03 | OP-1147 | 0.449 | 6.9 | 1.01 | 29.2 | 0.86 | P | PASS | VALID |   | 1 | 0.449 |
| P1 | PB5050-053 | 2025-12-10 11:40 | FT-03 | OP-1147 | 0.472 | 7.55 | 1.14 | 20.5 | 0.79 | P | FAIL | VALID |   | 1 | 0.472 |
| P1 | PB5050-054 | 2025-12-10 11:44 | FT-03 | OP-1147 | 0.461 | 6.6 | 0.92 | 28 | 0.7 | P | PASS | VALID |   | 1 | 0.461 |
| P1 | PB5050-055 | 2025-12-10 11:49 | FT-03 | OP-1147 | 0.458 | 7.1 | 1 | 20.8 | 0.85 | P | PASS | VALID |   | 1 | 0.458 |
| P1 | PB5050-056 | 2025-12-10 11:54 | FT-03 | OP-1147 | 0.473 | 6.75 | 1.02 | 28.8 | 1.04 | P | PASS | VALID |   | 1 | 0.473 |

… (126 more rows and more columns in the original file)

**Sheet: LT-2601 data**

| LT-2601 life test log with likelihood terms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I: log closed 26 Feb 2026, unchanged. Columns J onward: formulas. To test another reading of a unit, change F or S in column H and the fit updates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Serial no. | Rack | Position | Start | End | Actuations at end | Status | Finding at teardown | Failed = 1 | t, millions | z | exp(z) | z·exp(z) | z²·exp(z) |
| 1 | PB5050-001 | B | 1 | 2026-01-05 | 2026-02-18 | 886130 | F | Diaphragm tear at bleed hole, valve would not close | 1 | 0.8861 | -0.776 | 0.4603 | -0.3571 | 0.2771 |
| 2 | PB5050-002 | A | 1 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 3 | PB5050-003 | B | 2 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 4 | PB5050-004 | A | 2 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 5 | PB5050-005 | B | 3 | 2026-01-05 | 2026-02-11 | 755480 | F | Seat eroded, slow leak past cartridge | 1 | 0.7555 | -1.5993 | 0.202 | -0.3231 | 0.5168 |
| 6 | PB5050-006 | A | 3 | 2026-01-05 | 2026-02-14 | 811670 | F | Diaphragm tear at bleed hole, valve would not close | 1 | 0.8117 | -1.229 | 0.2926 | -0.3596 | 0.4419 |
| 7 | PB5050-007 | B | 4 | 2026-01-05 | 2026-01-19 | 298600 | S | Rack B supply hose burst, unit flooded from outside. Removed. No product failure. | 0 | 0.2986 | -6.3908 | 0.0017 | -0.0107 | 0.0685 |
| 8 | PB5050-008 | A | 4 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 9 | PB5050-009 | B | 5 | 2026-01-05 | 2026-02-04 | 602640 | F | Diaphragm worn through, leak over limit | 1 | 0.6026 | -2.7661 | 0.0629 | -0.174 | 0.4813 |
| 10 | PB5050-010 | A | 5 | 2026-01-05 | 2026-02-12 | 768260 | F | Diaphragm worn through, leak over limit | 1 | 0.7683 | -1.5127 | 0.2203 | -0.3333 | 0.5041 |
| 11 | PB5050-011 | B | 6 | 2026-01-05 | 2026-02-13 | 780030 | F | Diaphragm tear at bleed hole, valve would not close | 1 | 0.78 | -1.4343 | 0.2383 | -0.3418 | 0.4902 |
| 12 | PB5050-012 | A | 6 | 2026-01-05 | 2026-02-11 | 759850 | F | Seat eroded, slow leak past cartridge | 1 | 0.7599 | -1.5696 | 0.2081 | -0.3267 | 0.5127 |
| 13 | PB5050-013 | B | 7 | 2026-01-05 | 2026-02-18 | 883910 | F | Diaphragm tear at bleed hole, valve would not close | 1 | 0.8839 | -0.7889 | 0.4543 | -0.3584 | 0.2828 |
| 14 | PB5050-014 | A | 7 | 2026-01-05 | 2026-02-15 | 832640 | F | Diaphragm worn through, leak over limit | 1 | 0.8326 | -1.0974 | 0.3338 | -0.3662 | 0.4019 |
| 15 | PB5050-015 | B | 8 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 16 | PB5050-016 | A | 8 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 17 | PB5050-017 | B | 9 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 18 | PB5050-018 | A | 9 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 19 | PB5050-019 | B | 10 | 2026-01-05 | 2026-02-15 | 821790 | F | Diaphragm worn through, leak over limit | 1 | 0.8218 | -1.1651 | 0.3119 | -0.3634 | 0.4234 |
| 20 | PB5050-020 | A | 10 | 2026-01-05 | 2026-02-04 | 600000 | S | Pulled at 600,000 for planned wear inspection. Working normally. | 0 | 0.6 | -2.7887 | 0.0615 | -0.1715 | 0.4783 |
| 21 | PB5050-021 | B | 11 | 2026-01-05 | 2026-02-04 | 612900 | F | Diaphragm tear at bleed hole, valve would not close | 1 | 0.6129 | -2.6789 | 0.0686 | -0.1839 | 0.4926 |
| 22 | PB5050-022 | A | 11 | 2026-01-05 | 2026-02-18 | 898160 | F | Seat eroded, slow leak past cartridge | 1 | 0.8982 | -0.7064 | 0.4934 | -0.3485 | 0.2462 |
| 23 | PB5050-023 | B | 12 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |
| 24 | PB5050-024 | A | 12 | 2026-01-05 | 2026-02-24 | 1000000 | S | Ran to end of test | 0 | 1 | -0.152 | 0.859 | -0.1305 | 0.0198 |

**Sheet: Claims**

| SF-200 warranty claims with count flags |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to I: returns system extract of 2 Mar 2026, unchanged. Columns J onward: formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Claim no. | Received | Model | Serial no. | Ship date | Cause code | Cause | Branch | Disposition | Chargeable | In baseline window | Days from shipment | First chargeable claim of unit | Within 365 days | Counted |
| RC-24026 | 2024-01-22 | SF-200 | SF22352-0195 | 2024-01-04 | 40 | Control module dead | Atlanta | Replaced | Y | 0 | 18 | 1 | 1 | 0 |
| RC-24029 | 2024-02-01 | SF-200 | SF22351-0168 | 2024-01-11 | 50 | Low flow, regulator clogged | Ontario CA | Repaired | Y | 0 | 21 | 1 | 1 | 0 |
| RC-24030 | 2024-02-12 | SF-200 | SF22404-0320 | 2024-01-30 | 10 | Valve cartridge leaks or will not shut off | Indianapolis | Replaced | Y | 0 | 13 | 1 | 1 | 0 |
| RC-24031 | 2024-02-20 | SF-200 | SF22350-0613 | 2024-01-05 | 40 | Control module dead | Denver | Replaced | Y | 0 | 46 | 1 | 1 | 0 |
| RC-24039 | 2024-02-20 | SF-200 | SF22402-0311 | 2024-01-18 | 10 | Valve cartridge leaks or will not shut off | Denver | Replaced | Y | 0 | 33 | 1 | 1 | 0 |
| RC-24044 | 2024-02-20 | SF-200 | SF22404-0099 | 2024-02-06 | 60 | Finish or cosmetic | Newark | Replaced | Y | 0 | 14 | 1 | 1 | 0 |
| RC-24046 | 2024-03-01 | SF-200 | SF22402-0208 | 2024-01-24 | 30 | Battery box water ingress, corroded contacts | Ontario CA | Replaced | Y | 0 | 37 | 1 | 1 | 0 |
| RC-24050 | 2024-03-04 | SF-200 | SF22405-0606 | 2024-02-09 | 90 | Misuse or vandalism | Indianapolis | Denied | N | 0 | 24 | 0 | 1 | 0 |
| RC-24057 | 2024-03-07 | SF-200 | SF22352-0583 | 2024-01-17 | 20 | Sensor false trigger or no response | Milwaukee | Repaired | Y | 0 | 50 | 1 | 1 | 0 |
| RC-24063 | 2024-03-07 | SF-200 | SF22408-0570 | 2024-02-28 | 20 | Sensor false trigger or no response | Milwaukee | Replaced | Y | 0 | 8 | 1 | 1 | 0 |
| RC-24069 | 2024-03-11 | SF-200 | SF22405-0479 | 2024-02-06 | 10 | Valve cartridge leaks or will not shut off | Denver | Replaced | Y | 0 | 34 | 1 | 1 | 0 |
| RC-24075 | 2024-03-14 | SF-200 | SF22406-0156 | 2024-02-15 | 10 | Valve cartridge leaks or will not shut off | Indianapolis | Replaced | Y | 0 | 28 | 1 | 1 | 0 |
| RC-24079 | 2024-03-28 | SF-200 | SF22408-0593 | 2024-03-07 | 20 | Sensor false trigger or no response | Milwaukee | Replaced | Y | 1 | 21 | 1 | 1 | 1 |
| RC-24081 | 2024-04-04 | SF-200 | SF22407-0220 | 2024-02-26 | 60 | Finish or cosmetic | Milwaukee | Repaired | Y | 0 | 38 | 1 | 1 | 0 |
| RC-24084 | 2024-04-05 | SF-200 | SF22409-0058 | 2024-03-07 | 20 | Sensor false trigger or no response | Chicago | Replaced | Y | 1 | 29 | 1 | 1 | 1 |
| RC-24089 | 2024-04-08 | SF-200 | SF22404-0311 | 2024-02-13 | 50 | Low flow, regulator clogged | Atlanta | Repaired | Y | 0 | 55 | 1 | 1 | 0 |
| RC-24096 | 2024-04-10 | SF-200 | SF22406-0611 | 2024-02-26 | 20 | Sensor false trigger or no response | Ontario CA | Repaired | Y | 0 | 44 | 1 | 1 | 0 |
| RC-24100 | 2024-04-15 | SF-200 | SF22408-0471 | 2024-03-06 | 30 | Battery box water ingress, corroded contacts | Newark | Replaced | Y | 1 | 40 | 1 | 1 | 1 |
| RC-24108 | 2024-04-15 | SF-200 | SF22409-0447 | 2024-03-15 | 60 | Finish or cosmetic | Indianapolis | Replaced | Y | 1 | 31 | 1 | 1 | 1 |
| RC-24110 | 2024-04-16 | SF-200 | SF22401-0437 | 2024-01-11 | 90 | Misuse or vandalism | Ontario CA | Denied | N | 0 | 96 | 0 | 1 | 0 |
| RC-24113 | 2024-04-19 | SF-200 | SF22401-0268 | 2024-01-25 | 20 | Sensor false trigger or no response | Atlanta | Replaced | Y | 0 | 85 | 1 | 1 | 0 |
| RC-24120 | 2024-04-19 | SF-200 | SF22407-0323 | 2024-03-01 | 60 | Finish or cosmetic | Denver | Replaced | Y | 1 | 49 | 1 | 1 | 1 |
| RC-24126 | 2024-04-22 | SF-200 | SF22351-0411 | 2024-01-05 | 20 | Sensor false trigger or no response | Newark | Replaced | Y | 0 | 108 | 1 | 1 | 0 |
| RC-24127 | 2024-04-23 | SF-200 | SF22351-0118 | 2024-01-10 | 10 | Valve cartridge leaks or will not shut off | Indianapolis | Replaced | Y | 0 | 104 | 1 | 1 | 0 |
| RC-24134 | 2024-04-23 | SF-200 | SF22411-0076 | 2024-03-18 | 10 | Valve cartridge leaks or will not shut off | Ontario CA | Replaced | Y | 1 | 36 | 1 | 1 | 1 |
| RC-24139 | 2024-04-26 | SF-200 | SF22412-0119 | 2024-04-09 | 20 | Sensor false trigger or no response | Milwaukee | Replaced | Y | 1 | 17 | 1 | 1 | 1 |
| RC-24142 | 2024-04-26 | SF-200 | SF22412-0381 | 2024-04-04 | 20 | Sensor false trigger or no response | Milwaukee | Replaced | Y | 1 | 22 | 1 | 1 | 1 |
| RC-24146 | 2024-04-29 | SF-200 | SF22352-0372 | 2024-01-08 | 20 | Sensor false trigger or no response | Denver | Repaired | Y | 0 | 112 | 1 | 1 | 0 |
| RC-24149 | 2024-04-30 | SF-200 | SF22411-0048 | 2024-03-20 | 20 | Sensor false trigger or no response | Milwaukee | Repaired | Y | 1 | 41 | 1 | 1 | 1 |
| RC-24153 | 2024-05-02 | SF-200 | SF22411-0031 | 2024-04-03 | 10 | Valve cartridge leaks or will not shut off | Atlanta | Repaired | Y | 1 | 29 | 1 | 1 | 1 |
| RC-24155 | 2024-05-03 | SF-200 | SF22410-0050 | 2024-03-12 | 50 | Low flow, regulator clogged | Denver | Repaired | Y | 1 | 52 | 1 | 1 | 1 |
| RC-24158 | 2024-05-06 | SF-200 | SF22412-0458 | 2024-04-10 | 20 | Sensor false trigger or no response | Dallas | Replaced | Y | 1 | 26 | 1 | 1 | 1 |
| RC-24166 | 2024-05-09 | SF-200 | SF22410-0071 | 2024-03-28 | 70 | Damaged in installation | Atlanta | Denied | N | 1 | 42 | 0 | 1 | 0 |
| RC-24172 | 2024-05-09 | SF-200 | SF22413-0558 | 2024-04-16 | 90 | Misuse or vandalism | Newark | Denied | N | 1 | 23 | 0 | 1 | 0 |
| RC-24179 | 2024-05-13 | SF-200 | SF22410-0048 | 2024-03-21 | 20 | Sensor false trigger or no response | Indianapolis | Replaced | Y | 1 | 53 | 1 | 1 | 1 |
| RC-24185 | 2024-05-20 | SF-200 | SF22404-0044 | 2024-02-06 | 10 | Valve cartridge leaks or will not shut off | Chicago | Replaced | Y | 0 | 104 | 1 | 1 | 0 |
| RC-24189 | 2024-05-20 | SF-200 | SF22405-0584 | 2024-02-06 | 20 | Sensor false trigger or no response | Newark | Replaced | Y | 0 | 104 | 1 | 1 | 0 |
| RC-24196 | 2024-05-20 | SF-200 | SF22415-0262 | 2024-05-03 | 60 | Finish or cosmetic | Atlanta | Repaired | Y | 1 | 17 | 1 | 1 | 1 |
| RC-24201 | 2024-06-03 | SF-200 | SF22405-0414 | 2024-02-06 | 70 | Damaged in installation | Chicago | Denied | N | 0 | 118 | 0 | 1 | 0 |
| RC-24206 | 2024-06-03 | SF-200 | SF22407-0347 | 2024-02-27 | 30 | Battery box water ingress, corroded contacts | Newark | Replaced | Y | 0 | 97 | 1 | 1 | 0 |
| RC-24208 | 2024-06-03 | SF-200 | SF22414-0345 | 2024-04-15 | 30 | Battery box water ingress, corroded contacts | Denver | Replaced | Y | 1 | 49 | 1 | 1 | 1 |
| RC-24210 | 2024-06-03 | SF-200 | SF22417-0486 | 2024-05-02 | 30 | Battery box water ingress, corroded contacts | Milwaukee | Replaced | Y | 1 | 32 | 1 | 1 | 1 |
| RC-24214 | 2024-06-04 | SF-200 | SF22406-0335 | 2024-02-23 | 80 | No fault found | Indianapolis | Replaced | Y | 0 | 102 | 1 | 1 | 0 |
| RC-24219 | 2024-06-07 | SF-200 | SF22403-0493 | 2024-01-30 | 20 | Sensor false trigger or no response | Denver | Replaced | Y | 0 | 129 | 1 | 1 | 0 |
| RC-24222 | 2024-06-07 | SF-200 | SF22409-0055 | 2024-03-13 | 30 | Battery box water ingress, corroded contacts | Indianapolis | Repaired | Y | 1 | 86 | 1 | 1 | 1 |
| RC-24225 | 2024-06-10 | SF-200 | SF22351-0503 | 2024-01-08 | 60 | Finish or cosmetic | Atlanta | Replaced | Y | 0 | 154 | 1 | 1 | 0 |
| RC-24226 | 2024-06-10 | SF-200 | SF22413-0063 | 2024-04-10 | 60 | Finish or cosmetic | Ontario CA | Replaced | Y | 1 | 61 | 1 | 1 | 1 |
| RC-24230 | 2024-06-11 | SF-200 | SF22419-0313 | 2024-05-24 | 80 | No fault found | Ontario CA | Replaced | Y | 1 | 18 | 1 | 1 | 1 |
| RC-24236 | 2024-06-17 | SF-200 | SF22412-0521 | 2024-04-02 | 80 | No fault found | Newark | Replaced | Y | 1 | 76 | 1 | 1 | 1 |
| RC-24239 | 2024-06-20 | SF-200 | SF22420-0618 | 2024-05-28 | 30 | Battery box water ingress, corroded contacts | Denver | Replaced | Y | 1 | 23 | 1 | 1 | 1 |
| RC-24242 | 2024-06-20 | SF-200 | SF22421-0300 | 2024-05-30 | 80 | No fault found | Indianapolis | Replaced | Y | 1 | 21 | 1 | 1 | 1 |
| RC-24248 | 2024-06-24 | SF-200 | SF22351-0359 | 2024-01-12 | 30 | Battery box water ingress, corroded contacts | Milwaukee | Replaced | Y | 0 | 164 | 1 | 1 | 0 |
| RC-24256 | 2024-06-24 | SF-200 | SF22416-0558 | 2024-04-24 | 20 | Sensor false trigger or no response | Atlanta | Repaired | Y | 1 | 61 | 1 | 1 | 1 |
| RC-24258 | 2024-06-24 | SF-200 | SF22421-0387 | 2024-05-29 | 60 | Finish or cosmetic | Dallas | Replaced | Y | 1 | 26 | 1 | 1 | 1 |
| RC-24260 | 2024-06-25 | SF-200 | SF22352-0108 | 2024-01-12 | 40 | Control module dead | Dallas | Replaced | Y | 0 | 165 | 1 | 1 | 0 |
| RC-24266 | 2024-06-26 | SF-200 | SF22402-0360 | 2024-01-19 | 20 | Sensor false trigger or no response | Milwaukee | Replaced | Y | 0 | 159 | 1 | 1 | 0 |
| RC-24267 | 2024-06-26 | SF-200 | SF22406-0416 | 2024-02-22 | 80 | No fault found | Dallas | Replaced | Y | 0 | 125 | 1 | 1 | 0 |

… (1,044 more rows in the original file)

… (1 more sheets in the original file: Shipments)

## FPS-240\_RevA.docx

[Open the file](output/FPS-240_RevA.docx) · Word document, 42 KB

| **Standard no.** | FPS-240                                                                                                                           | **Product and model**              | SF-240 sensor lavatory faucet                                                                                                        |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------|------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| **Revision**     | A                                                                                                                                 | **Product specification and rev.** | PS-240 Rev C, 9 March 2026                                                                                                           |
| **Issue date**   | On signature. Release review 24 March 2026                                                                                        | **Release configuration**          | Firmware FW-240 1.04, valve cartridge VC-118 rev B, flow regulator FR-050 rev A, control module CM-77 rev A, battery box BB-31 rev C |
| **Issue status** | **PRELIMINARY. Class A gap open on flow (section 7). Ship only with 100% final test to the production test limits in section 2.** | **Replaces**                       | None, first issue. The SF-240 replaces the SF-200.                                                                                   |
| **Prepared by**  | Jordan Moreno, Industrial Engineering                                                                                             | **Calculation workbook**           | FPS-240_calculations.xlsx                                                                                                            |

#### 1. Product and use

Hands-free, battery-powered, deck-mount faucet with a cast brass body, for public and commercial washrooms such as schools, offices, airports and stadiums. Typical duty is 150 actuations per day. Heavy duty is 300 per day, every day. Warranty is 3 years from installation, parts.

#### 2. Final test standards

| **Characteristic** | **Test condition**             | **Class** | **Specification limits** | **Gauge R&R (1 SD)** | **Production test limits** |
|--------------------|--------------------------------|-----------|--------------------------|----------------------|----------------------------|
| C1 Flow            | 60 psi flowing                 | A         | 0.38 to 0.50 gpm         | 0.0018 gpm           | **0.384 to 0.496 gpm**     |
| C2 Sensing range   | 90% white card, square to lens | B         | 4.5 to 7.5 in            | 0.059 in             | **4.65 to 7.35 in**        |
| C3 Shut-off delay  | Target removed to flow stopped | B         | 0.5 to 1.5 s             | 0.0121 s             | **0.53 to 1.47 s**         |
| C4 Standby current | 6.0 V, no target, 10 s average | B         | 40 µA maximum            | 0.524 µA             | **38.9 µA maximum**        |
| C5 Leak rate       | Valve closed, air at 125 psi   | A         | 3.0 sccm maximum         | 0.0626 sccm          | **2.87 sccm maximum**      |

Every unit is tested. FT-03 judged the pilot against the PS-240 limits, so the production test limits must be loaded before the first shipment. All limits apply at 70 F ambient.

#### 3. Capability

| **Characteristic** | **Units / lots used** | **Distribution** | **Average**           | **Std. deviation** | **Pilot Ppk** | **Expected outside spec (ppm)** | **Objective Ppk** | **Met?** |
|--------------------|-----------------------|------------------|-----------------------|--------------------|---------------|---------------------------------|-------------------|----------|
| C1 Flow            | 180 / P1, P2, P3      | Normal           | 0.4623 gpm            | 0.0086 gpm         | **1.46**      | 5.9                             | 1.67              | **No**   |
| C2 Sensing range   | 120 / P2, P3          | Normal           | 6.00 in               | 0.34 in            | 1.46          | 12.2                            | 1.33              | Yes      |
| C3 Shut-off delay  | 180 / P1, P2, P3      | Normal           | 0.989 s               | 0.108 s            | 1.51          | 4.4                             | 1.33              | Yes      |
| C4 Standby current | 180 / P1, P2, P3      | Lognormal        | 23.9 µA (geometric)   | 0.178 (ln)         | **0.96**      | 1,980                           | 1.33              | **No**   |
| C5 Leak rate       | 180 / P1, P2, P3      | Lognormal        | 0.91 sccm (geometric) | 0.209 (ln)         | 1.91          | less than 0.1                   | 1.67              | Yes      |

C4 and C5 are skewed, so the natural logarithm of the data and of the limit was analyzed. Their standard deviations are those of the logarithm. C2 uses lots P2 and P3 only (section 8).

#### 4. First-pass yield

| **Pilot yield at production test limits** | **Units counted** | **Main losses**                                                                                                               | **Objective** |
|-------------------------------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------|
| 96.7% (116 of 120)                        | 120 (P2 and P3)   | Visual, 3: scratch on spout, pit in chrome, lens not flush. Standby current, 1: 39.3 µA against the 38.9 µA production limit. | 96.5%         |

#### 5. Reliability

| **Measure**                                | **Specification requirement**    | **Life test estimate** | **90% lower bound** | **Objective**             |
|--------------------------------------------|----------------------------------|------------------------|---------------------|---------------------------|
| B10 life, actuations                       | 500,000 minimum, 90% confidence  | 665,959                | 582,007             | 550,000                   |
| Reliability at end of warranty, heavy duty | None stated. Warranty is 3 years | 99.7%                  | 98.3%               | 98% at 328,500 actuations |

Weibull fit: shape 5.16, scale 1,029,876 actuations, 24 units, 12 failures, all in the valve cartridge. The lower bound meets the B10 requirement. End of warranty is 300 actuations × 365 days × 3 years. The test does not cover battery life.

#### 6. Field returns in first 12 months

*Per 1,000 units shipped.*

| **Cause**                      | **Baseline units returned** | **Baseline rate** | **Design change and verification**                                     | **Reduction** | **Objective rate** |
|--------------------------------|-----------------------------|-------------------|------------------------------------------------------------------------|---------------|--------------------|
| 10 Valve cartridge             | 102                         | 4.08              | Reinforced diaphragm, larger bleed hole. LT-2601, verified 26 Feb 2026 | 50%           | 2.04               |
| 20 Sensor                      | 138                         | 5.52              | Firmware 1.04. VR-2602, verified 6 Mar 2026                            | 50%           | 2.76               |
| 30 Battery box water ingress   | 63                          | 2.52              | One-piece gasket, potted leads. VR-2519, verified 14 Nov 2025          | 50%           | 1.26               |
| 40 Control module              | 47                          | 1.88              | Conformal coating. VR-2607 in progress, report due 30 Apr 2026         | None          | 1.88               |
| 50 Low flow, regulator clogged | 19                          | 0.76              | No change                                                              | None          | 0.76               |
| 60 Finish or cosmetic          | 14                          | 0.56              | No change                                                              | None          | 0.56               |
| 80 No fault found              | 41                          | 1.64              | No change                                                              | None          | 1.64               |
| **Total**                      | **424**                     | **16.96**         |                                                                        |               | **10.9**           |

The total is the objective, rounded to 0.1. Baseline: SF-200 shipped March 2024 to February 2025, 24,996 units, chargeable claims within 365 days of shipment, each unit counted once. If VR-2607 passes, the objective becomes 10.0 at the next issue.

#### 7. Gaps and actions

| **Gap**                                            | **Source (average or spread)**                                                                       | **Needed to meet objective**                                                                                                                  | **Action**                                                                                                                                                                                                      | **Owner**                             | **Due**     |
|----------------------------------------------------|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|-------------|
| C1 Flow, class A. Ppk 1.46 against 1.67            | Average. It is 0.4623 gpm, 0.022 above nominal. The spread is adequate: centered, Ppk would be 2.32. | Average of 0.4568 gpm or less at the present spread (or standard deviation of 0.0075 gpm or less at the present average).                     | Step 1. Check FT-03 supply pressure and flow meter against a reference. A pressure error of about 1 psi would be as large as the shift needed. If FT-03 is off, correct it and retest P2 and P3.                | Adam Weber, Manufacturing Engineering | 27 Mar 2026 |
| C1 Flow, as above                                  | As above                                                                                             | As above. Aim for the 0.44 gpm nominal.                                                                                                       | Step 2. If FT-03 is correct, re-target the FR-050 insert to 0.44 gpm and release the new revision by 17 Apr. Confirm Ppk on at least 100 units from two lots, then reissue this standard.                       | Caleb George, Product Engineering     | 15 May 2026 |
| C4 Standby current, class B. Ppk 0.96 against 1.33 | Spread. The average, 23.9 µA, is at the 24 µA design total.                                          | Standard deviation of the logarithm of 0.128 or less, now 0.178 (about 3.1 µA, now 4.4). Or average of 19.6 µA or less at the present spread. | Measure the three standby loads separately on pilot units, including PB6004-045 (39.3 µA). Tighten the part that varies, expected to be the voltage regulator. Confirm Ppk on at least 100 units from two lots. | Caleb George, Product Engineering     | 29 May 2026 |

Owners and dates are proposed, to be confirmed at the release review on 24 March 2026. Slowing the infrared scan from 4 to 3 per second would not close the C4 gap (workbook, sheet Gaps).

#### 8. Data used and left out

| **Record**                               | **Used for**                                                                                | **Left out, and why**                                                                                                                                                                                                                             |
|------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SF-240 pilot final test, lots P1, P2, P3 | Capability: 180 units for C1, C3, C4, C5 and 120 units for C2. First-pass yield: 120 units. | P1 (60 units) for C2: built with firmware 1.02, before ECN 26-011 changed the detection distance. P1 for yield: not the release configuration. Three void records (PB5050-023, PB6004-038, PB6007-012): wrong test condition. The retest is used. |
| Gauge study GS-2604, 16 Feb 2026         | Production test limits                                                                      | Nothing left out.                                                                                                                                                                                                                                 |
| LT-2601 life test, closed 26 Feb 2026    | B10 life and warranty reliability: 24 units, 12 failed, 12 suspended                        | Nothing left out. Unit 7 (hose burst at 298,600) and unit 20 (planned removal at 600,000) had not failed and are kept as suspended. Units are from P1. The firmware change does not affect valve timing or wetted parts.                          |
| SF-200 warranty extract, 2 Mar 2026      | Field return baseline: 424 units returned, from 1,101 claims                                | 399 claims on units shipped outside the baseline months. 51 not chargeable (installation damage, misuse). 3 repeat claims on the same unit. 224 received after 365 days.                                                                          |

#### 9. Reporting

Quality reports Ppk and first-pass yield monthly and field returns quarterly against this standard.

#### 10. Approval

| **Function**        | **Name**           | **Signature** | **Date** |
|---------------------|--------------------|---------------|----------|
| Quality             | Winona Greene      |               |          |
| Product Engineering | Caleb George       |               |          |
| Operations          | Guadalupe Williams |               |          |
