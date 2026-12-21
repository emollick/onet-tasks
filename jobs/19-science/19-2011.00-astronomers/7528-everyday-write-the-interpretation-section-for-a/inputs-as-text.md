# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## J0347-5208\_draft\_v3.docx

[Open the file](inputs/J0347-5208_draft_v3.docx) · Word document, 253 KB

**Colour, drift and flare-driven loss of corotating dips in the young M dwarf PARC J0347−5208**

D. Marshall, D. Le, L. Hunt, D. Garza, A. Greene, G. Schmidt, et al. (order tbc)

Piedmont Astronomical Research Consortium, Atlanta, GA 30308, USA

DRAFT v3, 2026 March 20. Internal, not for circulation

#### Abstract

\[DM to write last\]

#### 1. Introduction

A small fraction of rapidly rotating, pre-main-sequence M dwarfs show periodic optical light curves that are far too structured to be explained by a handful of starspots. First recognised as a group in *K2* photometry of Upper Scorpius and ρ Ophiuchus (Stauffer et al. 2017, 2018) and since found in quantity with *TESS* (Zhan et al. 2019; Günther et al. 2022; Bouma et al. 2024), these stars have periods of typically less than two days, no sign of accretion or of a primordial disk, and narrow dips or scallops that can hold their shape for tens to hundreds of rotations and then change from one rotation to the next.

Several explanations are on the table. Cool spots alone, or spots combined with a misaligned ring or disk of dust, have been discussed by Zhan et al. (2019) and Günther et al. (2022). Stauffer et al. (2017) proposed clouds of material held near the Keplerian corotation radius. Corotating condensations of cool gas have been known around active stars since the Hα work on AB Dor (Collier Cameron & Robinson 1989), and the same physics in a different regime describes the magnetospheres of rapidly rotating magnetic B stars (Townsend & Owocki 2005). Whether the occulting material in the M dwarfs is gas or dust, where it comes from, and what keeps it in place are all unsettled (Bouma et al. 2024; Sanderson et al. 2023).

PARC J0347−5208 was picked up in our survey of southern young moving groups. It is nearby, bright enough for simultaneous four-band photometry on a 1 m telescope, and during the 2025 season it did three useful things at once: it showed one dip that stayed put, one that vanished after a flare and came back, and one that drifted steadily in phase. Here we present the 2025 observations (Sections 2–4) and our interpretation of them (Section 5).

#### 2. The star

PARC J0347−5208 (α = 03^(h)47^(m)12.6^(s), δ = −52°08′41″, J2000) is an M4.5 member of the Tucana–Horologium association on the basis of its *Gaia* DR3 astrometry, systemic velocity and lithium depletion. We adopt the association age of 45 ± 4 Myr (Bell et al. 2015). Mass and radius come from the Baraffe et al. (2015) isochrones together with the fitted luminosity and effective temperature. Properties are collected in Table 1. The *Gaia* RUWE is 1.08 and adaptive-optics imaging shows no companion brighter than Δ*K*_(s) = 5 outside 0.15″.

Table 1. Adopted properties of PARC J0347−5208.

| Quantity                 | Value                   | Source                       |
|--------------------------|-------------------------|------------------------------|
| Distance                 | 44.1 ± 0.1 pc           | *Gaia* DR3                   |
| *G*, *K*_(s)             | 14.27, 10.16 mag        | *Gaia*, 2MASS                |
| Spectral type            | M4.5 Ve                 | this work                    |
| *T*_(eff)                | 3180 ± 70 K             | SED fit                      |
| *L*_(★)                  | 0.0107 ± 0.0008 *L*_(⊙) | SED fit                      |
| *M*_(★)                  | 0.20 ± 0.02 *M*_(⊙)     | isochrones                   |
| *R*_(★)                  | 0.34 ± 0.02 *R*_(⊙)     | SED fit, isochrones          |
| *P*_(rot)                | 0.51520 ± 0.00001 d     | spot modulation, 2025        |
| *v* sin *i*              | 33.1 ± 1.2 km s⁻¹       | MIKE                         |
| ⟨*B*⟩ (surface-averaged) | 3.2 ± 0.4 kG            | Zeeman intensification, MIKE |
| Hα equivalent width      | 7.1 Å, emission         | MIKE, median                 |

#### 3. Observations

##### 3.1. Four-band photometry

We observed the star with the PARC-South 1.0 m telescope in Chile and its four-arm camera, which records *g*, *r*, *i* and *z* simultaneously, on 63 nights between 2025 September 14 and December 12. Typical runs lasted 5 to 7 hours, so any given night covers 0.4 to 0.5 of a rotation. Exposure times were 120 s (*g*) and 60 s (*r*, *i*, *z*). Light curves were extracted with respect to an ensemble of eight comparison stars. All times are BJD_(TDB). Phases throughout follow

*φ* = (*t* − *T*₀) / *P*_(rot) − *E*, *T*₀ = BJD 2460933.2140, (1)

where *E* is the integer cycle count and φ = 0 is close to maximum light of the spot modulation in September. *T*₀ falls on the night of 2025 September 14.

##### 3.2. TESS

*TESS* observed the star in Sectors 3 and 4 (2018) and 30 and 31 (2020). The rotation period is the same as ours within the errors. The period uncertainty accumulated between the *TESS* epochs and 2025 is too large to place the old dips on the 2025 phase scale.

##### 3.3. High-resolution spectroscopy

We obtained 50 spectra with MIKE on the 6.5 m Magellan Clay telescope on the nights of 2025 November 4 and 21 (N052 and N069), at a cadence of 15 min and *R* ≈ 35,000 around Hα. Between them they cover phases 0.75–1.27. Phases 0.28–0.75 were not covered, so we have no Hα information at the phase of dip B.

#### 4. Results

##### 4.1. Spot modulation and dips

The light curve is the sum of a smooth, two-harmonic modulation with a peak-to-peak amplitude of 4.9% in *r*, which we attribute to spots, and up to three narrow dips, labelled A, B and C (Figure 1). We removed the modulation and fitted each dip with a symmetric trapezoid, which gives the mid-time, the depth in each band, the full width at half depth (FWHM) and the first-to-last contact duration *T*₁₄. Uncertainties on the mid-times are about 0.0010 d. Table 2 gives the weighted means, and the full log is in the machine-readable file. The dips have sloping sides and rounded shoulders, and their widths do not differ significantly between bands.

(picture)

Figure 1. Phase-folded *r*-band light curves at three epochs of the 2025 season, binned to 0.006 in phase. The orange curve is the spot model. Each epoch is repeated over half a cycle for clarity.

Table 2. Dip parameters, weighted means for 2025. The recovered B entry is for cycles 150–154. FWHM and *T*₁₄ are in minutes, and depths are in per cent of the spot-corrected flux. Figures in parentheses are 1σ errors in the last digit(s).

| Dip           | *N* | φ_(mid) | Period (d) | *g*      | *r*     | *i*     | *z*     | FWHM      | *T*₁₄     |
|---------------|-----|---------|------------|----------|---------|---------|---------|-----------|-----------|
| A (all)       | 21  | 0.120   | 0.51519(1) | 4.84(5)  | 4.27(2) | 3.41(2) | 2.55(3) | 47.6(2)   | 64.4(4)   |
| B (pre-flare) | 10  | 0.411   | 0.51521(2) | 3.80(7)  | 3.47(4) | 2.75(3) | 1.98(3) | 48.6(5)   | 66.0(8)   |
| B (recovered) | 3   | 0.411   | …          | 2.81(12) | 2.55(7) | 2.00(5) | 1.56(6) | 48.5(1.1) | 64.3(1.9) |
| C (all)       | 15  | drifts  | 0.51675(1) | 2.77(5)  | 2.48(3) | 1.94(2) | 1.34(3) | 48.3(5)   | 66.1(9)   |

Dip A was present on every night that covered its phase, from cycle 1 to cycle 160, with no significant change in depth, width or phase.

Dip C was absent through cycle 22 (September 26) and was first seen at cycle 45 (October 8). It then moved steadily to later phase. A linear fit to 15 mid-times gives φ_(C) = 0.4598 + 0.00301(1) *E*, equivalent to a period of 0.51675 ± 0.00001 d, 0.30% longer than *P*_(rot). There is no detectable curvature in the drift and no trend in the depth.

In the 2018 *TESS* data the star had two dips separated by 0.37 in phase. In 2020 it had three, with different spacings, one of which disappeared between two consecutive rotations in Sector 31. No dip pattern has therefore lasted from one epoch to the next, although the rotation period has.

##### 4.2. Wavelength dependence

All three dips are deepest in *g* and shallowest in *z* (Table 2, Figure 2). The ratio of *g* to *z* depth is 1.90 ± 0.03 for A, 1.92 ± 0.05 for B and 2.06 ± 0.06 for C. The colours did not change over the season, and dip B had the same colours, within the errors, after its recovery as before the flare.

(picture)

Figure 2. Dip A in the four bands, from all nights combined, after removal of the spot modulation.

##### 4.3. The October 27 flare and dip B

Dip B was measured at its usual depth at cycle 82 (2025 October 27). About 2.3 hours later, at BJD 2460975.77, the star produced a white-light flare with a total bolometric energy of about 3 × 10³⁴ erg and a duration of 1.6 hours. The next night was lost to cloud. At the next opportunity, cycle 86, dip B was gone. The combined *r* depth at φ = 0.411 over cycles 86–90 is −0.09 ± 0.06%. A shallow dip had reappeared at the same phase, within 0.005, by cycle 113, and it deepened to 2.55 ± 0.07% by cycles 150–154. Dips A and C were not affected, and the spot modulation did not change measurably.

##### 4.4. Moving features in Hα

Two features move through the Hα profile on both nights (Figure 3). Each is in emission at high velocity and turns into absorption as it crosses the stellar disk. We measured their velocities by Gaussian fitting in the residuals from the median profile; they are unmeasurable when blended with the edges of the stellar line core. The velocities follow *V*(φ) = *K* sin\[2π(φ − φ₀)\] with the parameters in Table 3. The fit is the same for the two nights, which are 33 rotations apart.

Table 3. Moving Hα features, both nights combined.

| Feature | *K* (km s⁻¹) | φ₀            | Emission EW (Å) | *L*(Hα) (erg s⁻¹)  |
|---------|--------------|---------------|-----------------|--------------------|
| F1      | 155.8 ± 1.5  | 0.118 ± 0.002 | 0.25 ± 0.07     | (3.1 ± 0.9) × 10²⁶ |
| F2      | 137.8 ± 1.5  | 0.872 ± 0.002 | 0.22 ± 0.07     | (2.7 ± 0.9) × 10²⁶ |

Feature F1 crosses the disk at the phase of dip A. Feature F2 has no broadband counterpart: photometry from N048–N053, before dip C had drifted as far as this phase, limits any dip at φ = 0.87 to less than 0.2% in all of *r*, *i* and *z* (3σ). By the second night dip C had reached φ = 0.85, close enough to F2 that any Hα feature of its own would be blended with it. The velocity curve and equivalent width of F2 had not changed, so a contribution from C is at most about 0.1 Å.

(picture)

Figure 3. Velocities of the two Hα features. The shaded band is ± *v* sin *i*, and the dotted line marks the mid-phase of dip A.

##### 4.5. Limits on a disk, accretion and companions

The 2MASS and WISE photometry (W1–W4) agrees with a bare photosphere. For blackbody dust we find *L*_(dust)/*L*_(★) \< 8 × 10⁻³ at 1000 K and \< 4 × 10⁻³ at 300 K (3σ). The Hα equivalent width of 7.1 Å is chromospheric by the White & Basri (2003) criterion, the Hα 10% width is below 200 km s⁻¹, and there is no veiling at 6500 Å (\< 3%). The radial velocities scatter by 0.6 km s⁻¹, consistent with spot jitter, and limit any companion on the rotation period to less than about 3 *M*_(Jup).

#### 5. Interpretation

\[to come\]

#### 6. Conclusions

\[DM to write once Section 5 is in\]

#### References

Baraffe, I., Homeier, D., Allard, F., & Chabrier, G. 2015, A&A, 577, A42

Bell, C. P. M., Mamajek, E. E., & Naylor, T. 2015, MNRAS, 454, 593

Bouma, L. G., Jayaraman, R., Rappaport, S., et al. 2024, AJ, 167, 38

Collier Cameron, A., & Robinson, R. D. 1989, MNRAS, 236, 57

Günther, M. N., Berardo, D. A., Ducrot, E., et al. 2022, AJ, 163, 144

Sanderson, H., Jardine, M., Collier Cameron, A., et al. 2023, MNRAS, 518, 4734

Stauffer, J., Collier Cameron, A., Jardine, M., et al. 2017, AJ, 153, 152

Stauffer, J., Rebull, L., David, T. J., et al. 2018, AJ, 155, 63

Townsend, R. H. D., & Owocki, S. P. 2005, MNRAS, 357, 251

White, R. J., & Basri, G. 2003, ApJ, 582, 1109

Zhan, Z., Günther, M. N., Rappaport, S., et al. 2019, ApJ, 876, 127

## dipA\_phasebinned\_griz.csv

[Open the file](inputs/dipA_phasebinned_griz.csv) · CSV table, 3 KB

| dphase | flux\_g | e\_g | flux\_r | e\_r | flux\_i | e\_i | flux\_z | e\_z |
|---|---|---|---|---|---|---|---|---|
| -0.1 | 1.00029 | 0.00087 | 0.99967 | 0.00046 | 0.99997 | 0.00043 | 0.99965 | 0.00048 |
| -0.095 | 0.99983 | 0.00092 | 0.99994 | 0.00048 | 0.99965 | 0.00044 | 1.00039 | 0.00049 |
| -0.09 | 1.0012 | 0.00098 | 1.00067 | 0.00049 | 0.99992 | 0.00042 | 0.99974 | 0.00052 |
| -0.085 | 1.00038 | 0.0009 | 1.00002 | 0.00047 | 1.00056 | 0.00038 | 1.00079 | 0.00052 |
| -0.08 | 1.00123 | 0.00082 | 0.99966 | 0.00049 | 0.99938 | 0.00043 | 0.99989 | 0.00053 |
| -0.075 | 1.00079 | 0.00084 | 0.99991 | 0.00052 | 1.0006 | 0.00037 | 1.00071 | 0.00055 |
| -0.07 | 1.00187 | 0.00098 | 0.99952 | 0.00052 | 0.99979 | 0.00039 | 1.00069 | 0.00051 |
| -0.065 | 1.00113 | 0.00097 | 1.00019 | 0.00049 | 1.00051 | 0.00036 | 1.0004 | 0.0005 |
| -0.06 | 1.00143 | 0.00094 | 1.00035 | 0.00046 | 0.99984 | 0.00042 | 0.99995 | 0.00055 |
| -0.055 | 0.9996 | 0.00084 | 0.99977 | 0.00052 | 0.99983 | 0.00038 | 0.99973 | 0.00051 |
| -0.05 | 0.99862 | 0.00095 | 1.00024 | 0.00049 | 1.00036 | 0.00038 | 1.00019 | 0.0005 |
| -0.045 | 0.99887 | 0.00092 | 0.99846 | 0.00046 | 0.99902 | 0.00042 | 0.99854 | 0.0005 |
| -0.04 | 0.992 | 0.00096 | 0.99277 | 0.00048 | 0.99448 | 0.00039 | 0.9956 | 0.00054 |
| -0.035 | 0.98335 | 0.00088 | 0.98522 | 0.00048 | 0.98746 | 0.00042 | 0.99119 | 0.00046 |
| -0.03 | 0.97097 | 0.00084 | 0.97448 | 0.00053 | 0.97943 | 0.00037 | 0.98548 | 0.00047 |
| -0.025 | 0.96088 | 0.00089 | 0.96404 | 0.00054 | 0.97196 | 0.00043 | 0.97906 | 0.00047 |
| -0.02 | 0.9521 | 0.00096 | 0.95825 | 0.00046 | 0.96685 | 0.00044 | 0.97512 | 0.00052 |
| -0.015 | 0.95106 | 0.00095 | 0.95716 | 0.00052 | 0.96509 | 0.00042 | 0.9745 | 0.00047 |
| -0.01 | 0.95139 | 0.00084 | 0.95698 | 0.00045 | 0.96509 | 0.00043 | 0.97521 | 0.00045 |
| -0.005 | 0.94998 | 0.00097 | 0.95606 | 0.00055 | 0.96604 | 0.00043 | 0.97514 | 0.00054 |
| 0.0 | 0.9535 | 0.00094 | 0.95634 | 0.00051 | 0.96542 | 0.00043 | 0.9748 | 0.00053 |
| 0.005 | 0.95077 | 0.00098 | 0.95773 | 0.00054 | 0.96532 | 0.00039 | 0.97502 | 0.00048 |
| 0.01 | 0.95175 | 0.00085 | 0.95676 | 0.00053 | 0.96604 | 0.00043 | 0.97514 | 0.00053 |
| 0.015 | 0.95062 | 0.00085 | 0.95636 | 0.00046 | 0.96561 | 0.00037 | 0.97453 | 0.00045 |
| 0.02 | 0.95307 | 0.00088 | 0.95784 | 0.00054 | 0.96694 | 0.00042 | 0.97481 | 0.0005 |
| 0.025 | 0.95989 | 0.00083 | 0.96436 | 0.00052 | 0.97119 | 0.00037 | 0.97933 | 0.00051 |
| 0.03 | 0.97091 | 0.00083 | 0.97428 | 0.00048 | 0.98004 | 0.00042 | 0.98544 | 0.00052 |
| 0.035 | 0.98195 | 0.00096 | 0.98544 | 0.00053 | 0.98713 | 0.00038 | 0.99191 | 0.00046 |
| 0.04 | 0.99341 | 0.00092 | 0.99357 | 0.00051 | 0.99467 | 0.00037 | 0.99592 | 0.00046 |
| 0.045 | 0.99767 | 0.0009 | 0.99869 | 0.00051 | 0.99914 | 0.00042 | 0.99928 | 0.00052 |
| 0.05 | 1.0016 | 0.00086 | 0.99935 | 0.00053 | 1.00066 | 0.00037 | 1.00088 | 0.00053 |
| 0.055 | 1.00035 | 0.00092 | 0.99938 | 0.00052 | 0.99984 | 0.00043 | 0.99998 | 0.00053 |
| 0.06 | 0.9998 | 0.00086 | 1.0006 | 0.00053 | 0.99997 | 0.0004 | 0.99985 | 0.00052 |
| 0.065 | 0.99998 | 0.00098 | 0.99913 | 0.00054 | 0.99948 | 0.00038 | 0.99912 | 0.0005 |
| 0.07 | 0.99892 | 0.00097 | 1.00061 | 0.00051 | 1.00015 | 0.00037 | 1.00009 | 0.00053 |
| 0.075 | 1.00194 | 0.00094 | 1.00021 | 0.0005 | 0.99964 | 0.00036 | 1.00037 | 0.00049 |
| 0.08 | 0.99902 | 0.00083 | 0.99974 | 0.00049 | 1.00031 | 0.00039 | 1.00002 | 0.00052 |
| 0.085 | 0.99857 | 0.00094 | 0.99979 | 0.00048 | 1.00028 | 0.00042 | 0.99957 | 0.00053 |
| 0.09 | 0.99929 | 0.00087 | 0.9998 | 0.00046 | 0.9997 | 0.00036 | 1.00007 | 0.00048 |
| 0.095 | 0.99953 | 0.00091 | 0.99994 | 0.00046 | 1.00008 | 0.00037 | 0.99992 | 0.00052 |
| 0.1 | 1.00159 | 0.00094 | 1.00068 | 0.00048 | 0.99961 | 0.00038 | 0.99987 | 0.00049 |

## dip\_log\_2025.csv

[Open the file](inputs/dip_log_2025.csv) · CSV table, 6 KB

| night | ut\_date | dip | cycle | bjd\_tdb\_mid | phase\_mid | depth\_r | e\_r | depth\_g | e\_g | depth\_i | e\_i | depth\_z | e\_z | fwhm\_min | e\_fwhm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| N002 | 2025-09-15 | A | 1 | 2460933.7933 | 0.1244 | 4.39 | 0.12 | 4.65 | 0.21 | 3.48 | 0.09 | 2.66 | 0.12 | 46.8 | 1.1 |
| N004 | 2025-09-17 | A | 5 | 2460935.8524 | 0.1211 | 4.18 | 0.11 | 4.53 | 0.24 | 3.45 | 0.10 | 2.49 | 0.10 | 46.1 | 1.1 |
| N011 | 2025-09-24 | B | 18 | 2460942.6985 | 0.4094 | 3.27 | 0.11 | 3.85 | 0.23 | 2.68 | 0.08 | 1.90 | 0.10 | 47.4 | 1.4 |
| N013 | 2025-09-26 | B | 22 | 2460944.7610 | 0.4127 | 3.49 | 0.10 | 3.70 | 0.20 | 2.90 | 0.09 | 1.97 | 0.10 | 46.9 | 1.3 |
| N014 | 2025-09-27 | B | 24 | 2460945.7901 | 0.4101 | 3.46 | 0.12 | 3.78 | 0.24 | 2.87 | 0.08 | 1.97 | 0.12 | 49.1 | 1.4 |
| N015 | 2025-09-28 | B | 26 | 2460946.8202 | 0.4095 | 3.59 | 0.11 | 3.49 | 0.22 | 2.59 | 0.09 | 1.88 | 0.11 | 50.4 | 1.4 |
| N016 | 2025-09-29 | A | 28 | 2460947.7011 | 0.1194 | 4.24 | 0.11 | 4.57 | 0.23 | 3.20 | 0.09 | 2.35 | 0.10 | 44.6 | 1.1 |
| N018 | 2025-10-01 | A | 32 | 2460949.7610 | 0.1176 | 4.33 | 0.10 | 4.52 | 0.23 | 3.28 | 0.09 | 2.27 | 0.10 | 46.9 | 1.1 |
| N019 | 2025-10-02 | A | 34 | 2460950.7936 | 0.1219 | 4.31 | 0.10 | 4.87 | 0.21 | 3.37 | 0.09 | 2.44 | 0.11 | 48.3 | 1.1 |
| N025 | 2025-10-08 | C | 45 | 2460956.7034 | 0.5928 | 2.44 | 0.12 | 2.68 | 0.20 | 2.07 | 0.09 | 1.35 | 0.10 | 50.1 | 2.0 |
| N026 | 2025-10-09 | C | 47 | 2460957.7381 | 0.6011 | 2.41 | 0.13 | 2.78 | 0.22 | 1.83 | 0.09 | 1.08 | 0.11 | 49.6 | 2.0 |
| N028 | 2025-10-11 | B | 51 | 2460959.7017 | 0.4125 | 3.50 | 0.11 | 3.71 | 0.22 | 2.71 | 0.09 | 2.10 | 0.12 | 48.0 | 1.4 |
| N028 | 2025-10-11 | C | 51 | 2460959.8062 | 0.6153 | 2.42 | 0.11 | 2.83 | 0.22 | 1.94 | 0.09 | 1.41 | 0.11 | 46.6 | 2.0 |
| N029 | 2025-10-12 | B | 53 | 2460960.7303 | 0.4090 | 3.48 | 0.18 | 3.69 | 0.42 | 2.91 | 0.17 | 2.02 | 0.18 | 50.5 | 2.5 |
| N030 | 2025-10-13 | B | 55 | 2460961.7621 | 0.4117 | 3.37 | 0.11 | 3.56 | 0.20 | 2.59 | 0.09 | 1.92 | 0.11 | 46.8 | 1.4 |
| N031 | 2025-10-14 | B | 57 | 2460962.7906 | 0.4080 | 3.66 | 0.12 | 4.33 | 0.21 | 2.80 | 0.09 | 2.11 | 0.10 | 48.9 | 1.3 |
| N032 | 2025-10-15 | A | 59 | 2460963.6732 | 0.1211 | 4.22 | 0.12 | 5.14 | 0.20 | 3.57 | 0.09 | 2.65 | 0.12 | 48.5 | 1.1 |
| N032 | 2025-10-15 | B | 59 | 2460963.8230 | 0.4119 | 3.35 | 0.10 | 3.80 | 0.19 | 2.75 | 0.09 | 2.05 | 0.10 | 50.1 | 1.4 |
| N033 | 2025-10-16 | A | 61 | 2460964.7022 | 0.1184 | 4.14 | 0.12 | 4.54 | 0.23 | 3.36 | 0.08 | 2.65 | 0.11 | 47.3 | 1.1 |
| N034 | 2025-10-17 | A | 63 | 2460965.7337 | 0.1205 | 4.14 | 0.10 |   |   | 3.38 | 0.10 | 2.56 | 0.12 | 49.4 | 1.1 |
| N036 | 2025-10-19 | A | 67 | 2460967.7944 | 0.1203 | 4.35 | 0.11 | 4.80 | 0.19 | 3.39 | 0.08 | 2.65 | 0.11 | 46.0 | 1.1 |
| N041 | 2025-10-24 | C | 76 | 2460972.7244 | 0.6894 | 2.38 | 0.11 | 2.77 | 0.21 | 1.98 | 0.10 | 1.42 | 0.11 | 45.9 | 2.0 |
| N043 | 2025-10-26 | C | 80 | 2460974.7913 | 0.7013 | 2.66 | 0.12 | 2.47 | 0.22 | 1.97 | 0.08 | 1.57 | 0.11 | 46.0 | 1.9 |
| N044 | 2025-10-27 | B | 82 | 2460975.6731 | 0.4128 | 3.56 | 0.12 | 4.08 | 0.24 | 2.80 | 0.10 | 1.89 | 0.10 | 49.1 | 1.4 |
| N046 | 2025-10-29 | B | 86 |   |   | -0.05 | 0.11 | 0.09 | 0.22 | -0.03 | 0.10 | 0.06 | 0.11 |   |   |
| N047 | 2025-10-30 | B | 88 |   |   | -0.15 | 0.12 | 0.03 | 0.21 | 0.21 | 0.10 | 0.04 | 0.12 |   |   |
| N048 | 2025-10-31 | A | 90 | 2460979.6436 | 0.1196 | 4.20 | 0.11 | 4.93 | 0.20 | 3.25 | 0.09 | 2.69 | 0.10 | 48.0 | 1.1 |
| N048 | 2025-10-31 | B | 90 |   |   | -0.07 | 0.10 | -0.18 | 0.22 | -0.01 | 0.10 | -0.10 | 0.10 |   |   |
| N049 | 2025-11-01 | A | 92 | 2460980.6736 | 0.1188 | 4.39 | 0.13 | 4.94 | 0.24 | 3.52 | 0.09 | 2.49 | 0.11 | 47.8 | 1.1 |
| N051 | 2025-11-03 | A | 96 | 2460982.7354 | 0.1207 | 4.52 | 0.21 | 4.93 | 0.35 | 3.30 | 0.16 | 2.53 | 0.22 | 51.0 | 2.0 |
| N052 | 2025-11-04 | A | 98 | 2460983.7661 | 0.1213 | 4.27 | 0.12 | 4.73 | 0.22 | 3.68 | 0.10 | 2.79 | 0.12 | 46.9 | 1.1 |
| N053 | 2025-11-05 | A | 100 | 2460984.7960 | 0.1203 | 4.08 | 0.10 | 4.96 | 0.23 | 3.39 | 0.10 | 2.43 | 0.11 | 47.1 | 1.1 |
| N054 | 2025-11-06 | C | 101 | 2460985.6424 | 0.7632 | 2.56 | 0.10 | 2.94 | 0.20 | 1.87 | 0.09 | 1.36 | 0.11 | 49.9 | 2.0 |
| N055 | 2025-11-07 | C | 103 | 2460986.6761 | 0.7696 | 2.26 | 0.10 | 2.85 | 0.20 | 1.95 | 0.09 | 1.06 | 0.12 | 47.7 | 2.0 |
| N056 | 2025-11-08 | C | 105 | 2460987.7096 | 0.7756 | 2.37 | 0.12 | 2.34 | 0.20 | 1.85 | 0.09 | 1.37 | 0.10 | 48.7 | 2.0 |
| N057 | 2025-11-09 | C | 107 | 2460988.7430 | 0.7814 | 2.54 | 0.10 | 2.88 | 0.23 | 1.94 | 0.10 | 1.43 | 0.10 | 46.4 | 1.9 |
| N060 | 2025-11-12 | B | 113 | 2460991.6447 | 0.4136 | 0.60 | 0.13 | 0.99 | 0.22 | 0.56 | 0.09 | 0.29 | 0.12 | 49.1 | 4.7 |
| N061 | 2025-11-13 | B | 115 | 2460992.6761 | 0.4156 | 0.68 | 0.12 | 0.80 | 0.20 | 0.64 | 0.10 | 0.50 | 0.10 | 42.9 | 4.7 |
| N062 | 2025-11-14 | B | 117 | 2460993.7051 | 0.4128 | 0.95 | 0.11 | 1.01 | 0.24 | 0.76 | 0.10 | 0.52 | 0.11 | 44.6 | 4.7 |
| N063 | 2025-11-15 | B | 119 | 2460994.7365 | 0.4148 | 0.85 | 0.12 | 0.89 | 0.22 | 0.68 | 0.10 | 0.47 | 0.11 | 44.8 | 4.7 |
| N065 | 2025-11-17 | A | 123 | 2460996.6461 | 0.1213 | 4.35 | 0.12 | 4.80 | 0.24 | 3.31 | 0.10 | 2.50 | 0.11 | 48.2 | 1.1 |
| N067 | 2025-11-19 | A | 127 | 2460998.7070 | 0.1215 | 4.28 | 0.11 | 4.87 | 0.21 | 3.47 | 0.09 | 2.42 | 0.12 | 48.3 | 1.1 |
| N068 | 2025-11-20 | A | 129 | 2460999.7360 | 0.1188 | 4.76 | 0.23 | 5.83 | 0.38 | 3.30 | 0.17 | 2.32 | 0.22 | 49.2 | 2.0 |
| N069 | 2025-11-21 | C | 130 | 2461000.6287 | 0.8515 | 2.45 | 0.12 | 2.74 | 0.19 | 1.91 | 0.10 | 1.26 | 0.11 | 51.1 | 1.9 |
| N069 | 2025-11-21 | A | 131 | 2461000.7681 | 0.1221 | 4.46 | 0.11 | 4.97 | 0.19 | 3.54 | 0.10 | 2.69 | 0.12 | 48.0 | 1.1 |
| N070 | 2025-11-22 | C | 132 | 2461001.6609 | 0.8550 | 2.62 | 0.12 | 2.97 | 0.22 | 2.05 | 0.10 | 1.48 | 0.11 | 47.4 | 1.9 |
| N072 | 2025-11-24 | C | 136 | 2461003.7309 | 0.8729 | 2.51 | 0.12 | 2.96 | 0.20 | 1.96 | 0.08 | 1.35 | 0.10 | 48.2 | 1.9 |
| N073 | 2025-11-25 | C | 138 | 2461004.7630 | 0.8762 | 2.63 | 0.11 | 2.95 | 0.23 | 1.89 | 0.09 | 1.15 | 0.12 | 48.9 | 2.0 |
| N079 | 2025-12-01 | B | 150 | 2461010.7042 | 0.4080 | 2.38 | 0.12 | 2.66 | 0.22 | 1.90 | 0.10 | 1.56 | 0.10 | 46.0 | 2.0 |
| N080 | 2025-12-02 | B | 152 | 2461011.7381 | 0.4148 | 2.74 | 0.11 | 3.10 | 0.22 | 2.06 | 0.09 | 1.57 | 0.11 | 47.0 | 1.9 |
| N081 | 2025-12-03 | A | 154 | 2461012.6177 | 0.1221 | 4.30 | 0.11 | 4.88 | 0.21 | 3.56 | 0.10 | 2.61 | 0.11 | 48.5 | 1.1 |
| N081 | 2025-12-03 | B | 154 | 2461012.7663 | 0.4105 | 2.49 | 0.13 | 2.70 | 0.20 | 2.01 | 0.09 | 1.56 | 0.12 | 51.9 | 1.8 |
| N082 | 2025-12-04 | A | 156 | 2461013.6444 | 0.1149 | 4.27 | 0.10 | 4.79 | 0.23 | 3.47 | 0.09 | 2.67 | 0.12 | 47.3 | 1.1 |
| N084 | 2025-12-06 | C | 159 | 2461015.6143 | 0.9385 | 2.47 | 0.10 | 2.61 | 0.22 | 2.11 | 0.10 | 1.35 | 0.12 | 47.3 | 1.9 |
| N084 | 2025-12-06 | A | 160 | 2461015.7064 | 0.1172 | 4.20 | 0.10 | 4.96 | 0.21 | 3.33 | 0.10 | 2.63 | 0.12 | 48.7 | 1.1 |
| N087 | 2025-12-09 | C | 165 | 2461018.7138 | 0.9546 | 2.47 | 0.11 | 2.79 | 0.20 | 1.80 | 0.09 | 1.41 | 0.12 | 51.6 | 2.0 |

… (more columns in the original file)

## halpha\_features\_2025.csv

[Open the file](inputs/halpha_features_2025.csv) · CSV table, 3 KB

| night | bjd\_tdb | phase | rv\_F1 | e\_rv\_F1 | type\_F1 | rv\_F2 | e\_rv\_F2 | type\_F2 |
|---|---|---|---|---|---|---|---|---|
| N052 | 2460983.5931 | 0.7855 | -148.6 | 6.1 | em | -75.7 | 8.5 | em |
| N052 | 2460983.6035 | 0.8057 | -143.8 | 8.6 | em | -50.8 | 6.3 | em |
| N052 | 2460983.6139 | 0.8259 | -155.2 | 7.3 | em |   |   | blend |
| N052 | 2460983.6243 | 0.8461 | -155.1 | 7.2 | em | -20.3 | 3.6 | abs |
| N052 | 2460983.6347 | 0.8664 | -143.6 | 6.5 | em | -2.6 | 4.4 | abs |
| N052 | 2460983.6452 | 0.8866 | -145.2 | 8.8 | em | 10.4 | 4.6 | abs |
| N052 | 2460983.6556 | 0.9068 | -150.2 | 8.8 | em | 26.7 | 4.8 | abs |
| N052 | 2460983.6660 | 0.9270 | -166.3 | 7.2 | em |   |   | blend |
| N052 | 2460983.6764 | 0.9472 | -143.1 | 7.6 | em | 68.3 | 7.6 | em |
| N052 | 2460983.6868 | 0.9675 | -128.5 | 8.9 | em | 73.8 | 8.3 | em |
| N052 | 2460983.6972 | 0.9877 | -119.4 | 7.9 | em | 79.1 | 9.0 | em |
| N052 | 2460983.7077 | 0.0079 | -97.0 | 7.3 | em | 93.1 | 6.4 | em |
| N052 | 2460983.7181 | 0.0281 | -86.3 | 6.8 | em | 114.7 | 6.5 | em |
| N052 | 2460983.7285 | 0.0483 | -71.4 | 8.9 | em | 112.9 | 7.1 | em |
| N052 | 2460983.7389 | 0.0685 |   |   | blend | 129.9 | 6.9 | em |
| N052 | 2460983.7493 | 0.0888 | -32.6 | 4.9 | abs | 131.4 | 8.1 | em |
| N052 | 2460983.7597 | 0.1090 | -1.4 | 4.5 | abs | 150.0 | 8.5 | em |
| N052 | 2460983.7702 | 0.1292 | 14.2 | 3.7 | abs | 136.3 | 6.0 | em |
| N052 | 2460983.7806 | 0.1494 | 40.4 | 4.7 | abs | 120.8 | 8.7 | em |
| N052 | 2460983.7910 | 0.1696 |   |   | blend | 142.5 | 8.5 | em |
| N052 | 2460983.8014 | 0.1899 | 63.7 | 7.2 | em | 127.9 | 7.4 | em |
| N052 | 2460983.8118 | 0.2101 | 82.8 | 8.2 | em | 119.1 | 7.8 | em |
| N052 | 2460983.8222 | 0.2303 | 96.6 | 7.4 | em | 111.1 | 6.2 | em |
| N052 | 2460983.8327 | 0.2505 | 108.1 | 6.2 | em | 86.5 | 6.4 | em |
| N052 | 2460983.8431 | 0.2707 | 117.0 | 7.9 | em | 89.9 | 8.9 | em |
| N069 | 2461000.5772 | 0.7515 | -117.8 | 6.1 | em | -96.8 | 6.7 | em |
| N069 | 2461000.5876 | 0.7717 | -113.6 | 8.9 | em | -81.2 | 6.4 | em |
| N069 | 2461000.5980 | 0.7919 | -141.7 | 8.4 | em | -62.6 | 8.4 | em |
| N069 | 2461000.6084 | 0.8121 | -146.4 | 8.2 | em |   |   | blend |
| N069 | 2461000.6188 | 0.8324 | -161.1 | 8.1 | em | -37.2 | 5.0 | abs |
| N069 | 2461000.6292 | 0.8526 | -140.9 | 8.9 | em | -14.7 | 5.0 | abs |
| N069 | 2461000.6397 | 0.8728 | -154.0 | 8.7 | em | -2.4 | 4.7 | abs |
| N069 | 2461000.6501 | 0.8930 | -156.9 | 8.6 | em | 18.0 | 4.3 | abs |
| N069 | 2461000.6605 | 0.9132 | -158.6 | 7.6 | em |   |   | blend |
| N069 | 2461000.6709 | 0.9334 | -138.6 | 7.2 | em | 46.6 | 7.1 | em |
| N069 | 2461000.6813 | 0.9537 | -136.1 | 6.3 | em | 76.7 | 7.1 | em |
| N069 | 2461000.6917 | 0.9739 | -118.2 | 6.7 | em | 82.0 | 8.6 | em |
| N069 | 2461000.7022 | 0.9941 | -120.0 | 7.9 | em | 105.9 | 8.9 | em |
| N069 | 2461000.7126 | 0.0143 | -72.5 | 6.6 | em | 111.4 | 8.4 | em |
| N069 | 2461000.7230 | 0.0345 | -82.1 | 6.8 | em | 124.7 | 8.1 | em |
| N069 | 2461000.7334 | 0.0548 | -56.6 | 6.7 | em | 118.4 | 9.0 | em |
| N069 | 2461000.7438 | 0.0750 |   |   | blend | 134.6 | 7.0 | em |
| N069 | 2461000.7542 | 0.0952 | -25.8 | 4.6 | abs | 154.6 | 8.4 | em |
| N069 | 2461000.7647 | 0.1154 | 1.5 | 4.9 | abs | 144.2 | 6.7 | em |
| N069 | 2461000.7751 | 0.1356 | 9.7 | 4.6 | abs | 129.6 | 8.4 | em |
| N069 | 2461000.7855 | 0.1559 |   |   | blend | 138.1 | 8.1 | em |
| N069 | 2461000.7959 | 0.1761 | 43.9 | 8.6 | em | 118.6 | 6.4 | em |
| N069 | 2461000.8063 | 0.1963 | 56.7 | 8.0 | em | 133.6 | 6.8 | em |
| N069 | 2461000.8167 | 0.2165 | 91.3 | 6.8 | em | 105.7 | 8.0 | em |
| N069 | 2461000.8272 | 0.2367 | 115.5 | 7.8 | em | 105.0 | 6.9 | em |

## mie\_silicate\_qext.csv

[Open the file](inputs/mie_silicate_qext.csv) · CSV table, 1 KB

| # Extinction efficiency Q\_ext per unit geometric cross-section (Mie | homogeneous spheres). D. Garza | 2026-02-11 |   |   |   |   |
|---|---|---|---|---|---|---|
| # Silicate | m = 1.71 + 0.03i at all bands | grain density 3.3 g cm^-3 |   |   |   |   |
| # Narrow lognormal size distribution about a\_um | sigma(ln a) = 0.2 | area-weighted |   |   |   |   |
| # Effective wavelengths (um): g 0.477 | r 0.623 | i 0.762 | z 0.913 | J 1.235 | Ks 2.159 |   |
| a\_um | Qext\_g | Qext\_r | Qext\_i | Qext\_z | Qext\_J | Qext\_Ks |
| 0.05 | 0.201 | 0.087 | 0.05 | 0.033 | 0.018 | 0.009 |
| 0.08 | 0.9 | 0.388 | 0.202 | 0.114 | 0.048 | 0.016 |
| 0.1 | 1.669 | 0.787 | 0.416 | 0.232 | 0.09 | 0.023 |
| 0.12 | 2.447 | 1.341 | 0.742 | 0.418 | 0.158 | 0.034 |
| 0.15 | 3.329 | 2.258 | 1.421 | 0.845 | 0.324 | 0.058 |
| 0.18 | 3.81 | 3.017 | 2.176 | 1.427 | 0.581 | 0.098 |
| 0.2 | 3.906 | 3.398 | 2.626 | 1.852 | 0.809 | 0.135 |
| 0.22 | 3.852 | 3.675 | 3.015 | 2.262 | 1.076 | 0.184 |
| 0.25 | 3.584 | 3.885 | 3.468 | 2.802 | 1.529 | 0.278 |
| 0.28 | 3.223 | 3.88 | 3.762 | 3.241 | 1.999 | 0.4 |
| 0.3 | 2.991 | 3.784 | 3.868 | 3.473 | 2.296 | 0.499 |
| 0.35 | 2.582 | 3.37 | 3.857 | 3.834 | 2.941 | 0.811 |
| 0.4 | 2.447 | 2.925 | 3.579 | 3.898 | 3.427 | 1.204 |
| 0.5 | 2.524 | 2.468 | 2.857 | 3.452 | 3.892 | 2.09 |
| 0.6 | 2.512 | 2.482 | 2.483 | 2.853 | 3.767 | 2.863 |
| 0.8 | 2.384 | 2.503 | 2.524 | 2.446 | 2.897 | 3.778 |
| 1.0 | 2.334 | 2.395 | 2.491 | 2.535 | 2.461 | 3.846 |
| 1.5 | 2.254 | 2.304 | 2.348 | 2.388 | 2.527 | 2.7 |
| 2.0 | 2.21 | 2.251 | 2.287 | 2.325 | 2.393 | 2.464 |

## reading\_notes\_LH.docx

[Open the file](inputs/reading_notes_LH.docx) · Word document, 38 KB

#### Reading notes: complex periodic variables and corotating material

L. Hunt, for the J0347 paper. Last touched 26 Feb 2026. One entry per paper, what they say and what bears on our star. Use whatever helps.

##### Stauffer et al. 2017 (S17); 2018

Stauffer, J., Collier Cameron, A., Jardine, M., et al. 2017, AJ, 153, 152; Stauffer, J., Rebull, L., David, T. J., et al. 2018, AJ, 155, 63

- *K2* stars in Upper Sco and ρ Oph. Mid to late M, weak-lined, periods mostly under a day. Scalloped curves, persistent dips and transient dips.

- Argue for orbiting clouds at or near the Keplerian corotation radius. Spots on the surface cannot give features that narrow.

- Some light curves change abruptly, and in some cases the change follows a flare. They do not say how the flare does it.

##### Zhan et al. 2019

Zhan, Z., Günther, M. N., Rappaport, S., et al. 2019, ApJ, 876, 127

- Ten *TESS* M dwarfs. They go through spots alone, accreting dust, and spots plus a dusty ring tilted to the spin axis.

- Spots alone cannot produce the sharpness. The tilted ring works geometrically because the ring hides spots as they rotate in and out behind it. It needs the ring to sit at a few stellar radii and to have enough dust to be opaque.

- A ring in that picture is fixed in space. The features follow the spots.

##### Günther et al. 2022

Günther, M. N., Berardo, D. A., Ducrot, E., et al. 2022, AJ, 163, 144

- More objects, with multi-colour follow-up. Structure is chromatic, larger in the blue. Patterns survive for months to years in some stars.

- Still lean toward spots with a misaligned ring or disk for some objects. A single mechanism for the whole class is not established.

##### Bouma et al. 2024

Bouma, L. G., Jayaraman, R., Rappaport, S., et al. 2024, AJ, 167, 38

- Largest set so far, 50 good ones from *TESS* 2-min data. Low-mass stars, young, fast.

- Conclude that clumps corotate with the star, and that either dust or gas could be the absorber. Dip periods within one star can differ slightly from each other.

- If dust, the mass needed is very small (asteroid scale). Open question where it comes from: wind condensation, leftover planetesimals, comets.

##### Collier Cameron & Robinson 1989

Collier Cameron, A., & Robinson, R. D. 1989, MNRAS, 236, 57

- AB Dor. Absorption transients cross Hα as cool clouds pass in front of the disk. For a corotating cloud the rate at which the transient drifts through the line gives the distance from the rotation axis directly.

- Clouds sit at and beyond corotation. Lifetimes of days, and they are replaced.

##### Townsend & Owocki 2005 (RRM model)

Townsend, R. H. D., & Owocki, S. P. 2005, MNRAS, 357, 251

- Built for magnetic B stars, but the argument is general. Plasma that is forced to rotate rigidly with the star settles where the effective potential (gravity + centrifugal) has a minimum along a field line.

- For a dipole aligned with the spin axis there are such minima in the equatorial plane at all radii beyond (2/3)^(1/3) *R*_(K) ≈ 0.87 *R*_(K). With a tilted dipole, the material piles up mostly at two longitudes, where the magnetic and rotational equators cross. Higher-order fields give more places.

- Mass builds up until the field cannot hold it, then breaks out. Their breakout estimate balances magnetic tension against the *net* outward force, not the full centrifugal force.

##### Jardine & Collier Cameron 2019

Jardine, M., & Collier Cameron, A. 2019, MNRAS, 482, 2853

- Slingshot prominences on cool stars. Loops whose summits lie beyond corotation fill from the surface by the hot wind, cool, and are ejected or drain. Gives a way to turn prominence masses and lifetimes into wind mass-loss rates.

##### Sanderson et al. 2023

Sanderson, H., Jardine, M., Collier Cameron, A., et al. 2023, MNRAS, 518, 4734

- Ask whether a scallop-shell star can hold dust magnetically. The grain has to be charged enough that it is tied to the field. Easier for small grains and strong fields, since charge goes as *a* and mass as *a*³.

- They treat the grains as test particles. Drag from any cool plasma that shares the trap is a separate route, worth our looking at since we have the Hα.

##### Odds and ends

- Continuum opacity of warm hydrogen (10⁴ K) across *g* to *i* is bound-free from *n* = 3, going as λ³ up to the edge at 820 nm. Electron scattering is grey.

- Silicates last to roughly 1300–1500 K at these densities, corundum somewhat hotter.

- Differential rotation on mid-M dwarfs, where measured, is small: up to a few hundredths of a rad per day.

- Donald’s Mie table is the one to use for grains (mie_silicate_qext.csv). It has *J* and *K*_(s) in it as well.
