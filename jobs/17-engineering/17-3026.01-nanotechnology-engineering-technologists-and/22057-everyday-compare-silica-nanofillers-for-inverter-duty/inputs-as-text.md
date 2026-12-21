# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SC-26-01\_trial\_plan.docx

[Open the file](inputs/SC-26-01_trial_plan.docx) · Word document, 39 KB

#### Trial Plan SC-26-01: Silica size, shape and structure in the inverter-duty shield coat

Owner: Rebecca Chapman Coating: Randy Franklin Microscopy and sizing: Ama Sims Wire tests: Jessica Walker  
Issue 1: 12/11/2025 Issue 2: 01/15/2026 Charge no. 7140-26

##### 1. Why

Our inverter-duty wire (WT-200 ID) gets its pulse life from fumed silica in the shield coat. It works, but the fumed grade is clumpy, it costs us flexibility, and customers winding tight end turns have noticed. This trial puts the same weight of silica in the same resin and changes only how the silica is built: how big the particles are, what shape they are, and whether they are fused into aggregates or sit apart.

##### 2. Wire

18 AWG round copper, heavy build, 0.0403 in. nominal bare. Polyester-imide base / filled PAI shield / unfilled PAI topcoat. Filler target in the shield coat is 15 wt% of cured solids, ± 1. All seven wires were coated on the pilot oven from one copper lot (CU-5518) at 98 ft/min, 01/07 to 01/09/2026.

| **Wire**   | **Filler** | **What it is**                                                                      | **Build, mil** | **Shield, mil** | **Filler by ash, wt%** |
|------------|------------|-------------------------------------------------------------------------------------|----------------|-----------------|------------------------|
| SC-26-01-A | none       | Unfilled control, same PAI in the shield position                                   | 3.02           | 0.91            | 0.1                    |
| SC-26-01-B | FS-200     | Fumed silica, the grade in WT-200 ID today. Fused chain aggregates. Bead-milled 4 h | 3.05           | 0.93            | 15.2                   |
| SC-26-01-C | OS-22      | Colloidal silica sol, discrete spheres                                              | 3.01           | 0.90            | 14.9                   |
| SC-26-01-D | OS-80      | Colloidal silica sol, discrete spheres                                              | 3.06           | 0.93            | 15.1                   |
| SC-26-01-E | OS-12      | Colloidal silica sol, discrete spheres                                              | 3.00           | 0.90            | 15.0                   |
| SC-26-01-F | OS-E       | Colloidal silica sol, elongated particles                                           | 3.04           | 0.92            | 14.7                   |
| SC-26-01-G | OS-45      | Colloidal silica sol, discrete spheres                                              | 3.03           | 0.91            | 15.3                   |

Build is the increase in diameter. Wires are lettered in coating order.

##### 3. Fillers, from the supplier certificates

| **Filler** | **Supplier lot** | **Nominal size, nm** | **BET, m²/g** | **Surface**   | **Carrier** | **Silica in carrier, wt%** | **Price, \$/kg silica** |
|------------|------------------|----------------------|---------------|---------------|-------------|----------------------------|-------------------------|
| FS-200     | F5-20931         | 12 (primary)         | 198           | dimethylsilyl | dry powder  | n/a                        | 21                      |
| OS-12      | N25-1107-12      | 12                   | 214           | phenylsilane  | NMP         | 20                         | 64                      |
| OS-22      | N25-1107-22      | 22                   | 121           | phenylsilane  | NMP         | 30                         | 46                      |
| OS-45      | N25-1031-45      | 45                   | 61            | phenylsilane  | NMP         | 30                         | 44                      |
| OS-80      | N25-1031-80      | 80                   | 35            | phenylsilane  | NMP         | 40                         | 44                      |
| OS-E       | N25-1114-E       | 12 x 40 to 100       | 163           | phenylsilane  | NMP         | 15                         | 88                      |

##### 4. What we want from a new filler

Longest pulse life we can get, without giving up the rest. It has to meet all of these:

| **Property**                       | **Must**                                                 | **Would like**               |
|------------------------------------|----------------------------------------------------------|------------------------------|
| Pulse endurance                    | Better than FS-200                                       | As long as possible          |
| Dielectric breakdown, twisted pair | 5.70 kV minimum, every specimen                          | Average no lower than FS-200 |
| Flexibility after 20% stretch      | 3X                                                       | 1X, same as unfilled wire    |
| Elongation at break                | 32% minimum                                              |                              |
| Heat shock, 220 °C, 3X             | Pass                                                     |                              |
| Shield varnish viscosity as coated | 4,000 cP maximum at 20 1/s, 30 °C (Line 3 pump and dies) | 3,000 cP or less             |

##### 5. Testing

Sizing, film sections and pulse endurance per WI-LAB-042. Seventy pairs (ten per wire) go on racks PE-1 and PE-2 on 01/26 and come off at 400 h. One candidate goes to Line 3 for a 2,000 lb run in the week of March 9.

##### 6. As-run notes (R. Franklin)

- OS-12 and OS-E both came up thick once the PAI went in. Coated OK on the pilot oven at higher pressure. Line 3 has no headroom for that.

- OS-E showed slight die lines in the first 300 ft; that footage was scrapped and the samples are from after it.

- FS-200 filters loaded up at about 3 h, which is normal for it. Use mixed FS-200 varnish within 3 days, as on Line 3.

- OS-22, OS-45 and OS-80 ran like unfilled varnish.

## WI-LAB-042\_RevC.pdf

[Open the file](inputs/WI-LAB-042_RevC.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
Wayne Trace Magnet Wire Co.   Materials Laboratory
WI-LAB-042   Rev C
Effective 06/02/2025      Approved: M. Bryant, Laboratory Manager
Page 1
Comparing nanofillers: particle size, film dispersion and pulse
endurance
1. Scope
Comparison of nanofilled enamels where the fillers differ in size, shape or structure. Covers what is
calculated and how it is reported. Sample preparation is in WI-LAB-038 (TEM, FE-SEM) and WI-LAB-029
(twisted pairs).
2. Particle size and shape (TEM)
2.1 Measure dried sol or milled dispersion on carbon film. For aggregated fillers, outline the primary
particles. Count at least 150 usable particles.
2.2 Leave out particles flagged edge (cut by the frame) or overlap (outline not resolved). Report the
number counted and the number left out.
2.3 Particle diameter d = (Feret + MinFeret) / 2. Aspect ratio AR = Feret / MinFeret. Report mean, standard
deviation, D10, D50, D90, and median AR.
2.4 If median AR is above 2, do not report a single diameter. Report width (MinFeret) and length (Feret)
separately.
2.5 Specific surface area, with silica density 2.2 g/cm³ and sizes in nm:
    spheres: SSA = 6000 / (2.2 × d32) m²/g, where d32 = Σd³ / Σd²
    elongated: SSA = 4000 / (2.2 × mean width) + 2000 / (2.2 × mean length) m²/g
Compare with the supplier BET value. Within 15% is normal for dense silica.
3. Size in liquid (DLS)
3.1 Average three runs for Z-average and PdI.
3.2 For particles with median AR of 2 or less, report the ratio Z-average / mean TEM diameter. Discrete
spheres normally give 1.1 to 1.5. A ratio well above that means the particles are travelling in groups. The
ratio is not meaningful for elongated particles; give the Z-average only.
4. Dispersion in the film (FE-SEM sections)
4.1 Eight 5 × 5 µm fields per wire.
4.2 A cluster is a touching group with an equivalent circle diameter of 150 nm or more.
4.3 Clustered filler, % = 100 × (sum of filler area in clusters, all fields) / (sum of total filler area, all fields).
Also report the largest cluster seen.
5. Pulse endurance
5.1 Ten twisted pairs per wire. Only a film failure in the twist (code F) is a failure. Lead or clamp failures (L)
and pairs still running at stop (R) are suspensions at their meter hours. Keep them in the analysis.
5.2 Fit a two-parameter Weibull by maximum likelihood with suspensions treated as right-censored. Report
the number of failures and suspensions, characteristic life η, shape β, B10 life, and the 90% two-sided
confidence bounds on η (normal approximation on ln η).
5.3 Call two wires different only where their 90% bounds on η do not overlap. Otherwise report them as no
difference shown.
5.4 Show all wires on one Weibull probability plot. Show η against filler specific surface area on a second
plot.

--- page 2 of 2 ---
Wayne Trace Magnet Wire Co.   Materials Laboratory
WI-LAB-042   Rev C
Effective 06/02/2025      Approved: M. Bryant, Laboratory Manager
Page 2
6. Other wire tests
6.1 Report averages. Where the tester has noted handling damage to a specimen and run a retest, use the
retest value and say so.
6.2 Flexibility is the smallest mandrel at which all three specimens pass.
7. Report
7.1 Two to four pages with figures. Lead with the finding. Include one side-by-side table of all wires, the
comparison by size, by shape and by structure as applicable, and the recommendation if one was asked for.
State anything that limits the comparison.
7.2 File the calculation workbook with the report under the same number. Formulas or code output are both
acceptable, provided each reported value can be traced to the raw file.
Rev
Date
Change
A
03/14/2022
First issue
B
10/09/2023
Added elongated particles (2.4, 2.5)
C
06/02/2025
Clamp failures treated as suspensions, not discarded (5.1)
```

## dls\_export\_SC-26-01.csv

[Open the file](inputs/dls_export_SC-26-01.csv) · CSV table, 1 KB

| Record | Sample Name | Measurement Date | T (C) | Z-Average (d.nm) | PdI | Pk 1 Mean Int (d.nm) | Mean Count Rate (kcps) | Operator Notes |
|---|---|---|---|---|---|---|---|---|
| 41 | FS-200 in NMP 0.1wt% run 1 | 01/14/2026 08:52 | 25.0 | 189.6 | 0.244 | 240.3 | 288.5 | sonicated 10 min |
| 42 | FS-200 in NMP 0.1wt% run 2 | 01/14/2026 08:56 | 25.0 | 188.0 | 0.237 | 235.8 | 259.9 | sonicated 10 min |
| 43 | FS-200 in NMP 0.1wt% run 3 | 01/14/2026 09:00 | 25.0 | 187.4 | 0.236 | 235.2 | 354.2 | sonicated 10 min |
| 44 | OS-12 in NMP 0.1wt% run 1 | 01/14/2026 09:17 | 25.0 | 28.4 | 0.206 | 34.7 | 329.1 |   |
| 45 | OS-12 in NMP 0.1wt% run 2 | 01/14/2026 09:21 | 25.0 | 27.9 | 0.217 | 35.0 | 258.8 |   |
| 46 | OS-12 in NMP 0.1wt% run 3 | 01/14/2026 09:25 | 25.0 | 28.2 | 0.213 | 34.3 | 228.1 |   |
| 47 | OS-22 in NMP 0.1wt% run 1 | 01/14/2026 09:42 | 25.0 | 31.7 | 0.087 | 34.3 | 235.3 |   |
| 48 | OS-22 in NMP 0.1wt% run 2 | 01/14/2026 09:46 | 25.0 | 30.9 | 0.085 | 33.9 | 219.4 |   |
| 49 | OS-22 in NMP 0.1wt% run 3 | 01/14/2026 09:50 | 25.0 | 31.2 | 0.102 | 34.0 | 259.1 |   |
| 50 | OS-45 in NMP 0.1wt% run 1 | 01/14/2026 10:07 | 25.0 | 56.7 | 0.066 | 61.5 | 342.6 |   |
| 51 | OS-45 in NMP 0.1wt% run 2 | 01/14/2026 10:11 | 25.0 | 57.6 | 0.065 | 61.0 | 320.0 |   |
| 52 | OS-45 in NMP 0.1wt% run 3 | 01/14/2026 10:15 | 25.0 | 55.3 | 0.06 | 59.7 | 288.1 |   |
| 53 | OS-80 in NMP 0.1wt% run 1 | 01/14/2026 10:32 | 25.0 | 94.0 | 0.048 | 98.5 | 315.2 |   |
| 54 | OS-80 in NMP 0.1wt% run 2 | 01/14/2026 10:36 | 25.0 | 93.3 | 0.051 | 98.1 | 278.9 |   |
| 55 | OS-80 in NMP 0.1wt% run 3 | 01/14/2026 10:40 | 25.0 | 95.7 | 0.041 | 101.2 | 267.4 |   |
| 56 | OS-E in NMP 0.1wt% run 1 | 01/14/2026 10:57 | 25.0 | 51.2 | 0.221 | 63.2 | 308.9 |   |
| 57 | OS-E in NMP 0.1wt% run 2 | 01/14/2026 11:01 | 25.0 | 52.1 | 0.225 | 63.9 | 252.8 |   |
| 58 | OS-E in NMP 0.1wt% run 3 | 01/14/2026 11:05 | 25.0 | 50.4 | 0.218 | 62.8 | 228.3 |   |

## film\_sections\_SC-26-01.xlsx

[Open the file](inputs/film_sections_SC-26-01.xlsx) · Excel workbook, 7 KB

**Sheet: Fields**

| SC-26-01  Shield coat cross-sections, FE-SEM field data |   |   |   |   |   |
|---|---|---|---|---|---|
| Ion-milled cross-sections, in-lens BSE, 5.0 x 5.0 µm fields, 8 fields per wire spaced around the shield coat |   |   |   |   |   |
| Cluster = touching group with equivalent circle diameter 150 nm or more (WI-LAB-042, 4.3). Areas are filler area, not envelope. |   |   |   |   |   |
| Imaged 01/20 - 01/22/2026   A. Sims      Wire A not sectioned (no filler) |   |   |   |   |   |
| Wire | Field | Filler area, total (µm²) | Filler area in clusters (µm²) | Clusters (count) | Largest cluster ECD (nm) |
| SC-26-01-B | 1 | 2.345 | 1.092 | 6 | 610 |
| SC-26-01-B | 2 | 2.536 | 1.385 | 7 | 885 |
| SC-26-01-B | 3 | 2.282 | 0.9 | 5 | 882 |
| SC-26-01-B | 4 | 2.425 | 1.227 | 7 | 775 |
| SC-26-01-B | 5 | 2.72 | 0.859 | 4 | 688 |
| SC-26-01-B | 6 | 2.401 | 1.35 | 8 | 651 |
| SC-26-01-B | 7 | 2.373 | 0.736 | 4 | 713 |
| SC-26-01-B | 8 | 2.447 | 1.195 | 6 | 751 |
| SC-26-01-C | 1 | 2.422 | 0.103 | 4 | 245 |
| SC-26-01-C | 2 | 2.472 | 0.113 | 5 | 222 |
| SC-26-01-C | 3 | 2.405 | 0.087 | 3 | 252 |
| SC-26-01-C | 4 | 2.519 | 0.09 | 4 | 209 |
| SC-26-01-C | 5 | 2.468 | 0.087 | 4 | 200 |
| SC-26-01-C | 6 | 2.73 | 0.116 | 5 | 231 |
| SC-26-01-C | 7 | 2.389 | 0.093 | 4 | 218 |
| SC-26-01-C | 8 | 2.385 | 0.099 | 4 | 235 |
| SC-26-01-D | 1 | 2.355 | 0.029 | 1 | 192 |
| SC-26-01-D | 2 | 2.352 | 0.076 | 3 | 222 |
| SC-26-01-D | 3 | 2.284 | 0.019 | 1 | 155 |
| SC-26-01-D | 4 | 2.458 | 0.042 | 2 | 172 |
| SC-26-01-D | 5 | 2.668 | 0.107 | 4 | 256 |
| SC-26-01-D | 6 | 2.6 | 0.109 | 4 | 260 |
| SC-26-01-D | 7 | 2.54 | 0.019 | 1 | 155 |
| SC-26-01-D | 8 | 2.415 | 0.067 | 2 | 248 |
| SC-26-01-E | 1 | 2.163 | 0.261 | 7 | 408 |
| SC-26-01-E | 2 | 2.292 | 0.334 | 10 | 314 |
| SC-26-01-E | 3 | 2.335 | 0.242 | 6 | 372 |
| SC-26-01-E | 4 | 2.357 | 0.237 | 7 | 304 |
| SC-26-01-E | 5 | 2.447 | 0.323 | 9 | 296 |
| SC-26-01-E | 6 | 2.271 | 0.286 | 8 | 280 |
| SC-26-01-E | 7 | 2.584 | 0.331 | 11 | 263 |
| SC-26-01-E | 8 | 2.393 | 0.431 | 13 | 368 |
| SC-26-01-F | 1 | 2.304 | 0.177 | 5 | 280 |
| SC-26-01-F | 2 | 2.387 | 0.258 | 9 | 301 |
| SC-26-01-F | 3 | 2.221 | 0.255 | 7 | 379 |
| SC-26-01-F | 4 | 2.364 | 0.174 | 5 | 283 |
| SC-26-01-F | 5 | 2.414 | 0.198 | 5 | 321 |
| SC-26-01-F | 6 | 2.475 | 0.211 | 6 | 354 |
| SC-26-01-F | 7 | 2.318 | 0.229 | 8 | 319 |
| SC-26-01-F | 8 | 2.704 | 0.236 | 8 | 282 |
| SC-26-01-G | 1 | 2.325 | 0.08 | 3 | 230 |
| SC-26-01-G | 2 | 2.358 | 0.086 | 3 | 249 |
| SC-26-01-G | 3 | 2.264 | 0.041 | 1 | 228 |
| SC-26-01-G | 4 | 2.731 | 0.074 | 2 | 265 |
| SC-26-01-G | 5 | 2.432 | 0.083 | 3 | 242 |
| SC-26-01-G | 6 | 2.847 | 0.073 | 3 | 214 |
| SC-26-01-G | 7 | 2.354 | 0.052 | 2 | 206 |
| SC-26-01-G | 8 | 2.567 | 0.094 | 4 | 221 |

## film\_sections\_plate\_SC-26-01.png

[Open the file](inputs/film_sections_plate_SC-26-01.png) · picture, 1.7 MB

Picture, 1976 x 1456 pixels (1,749 KB).

## pulse\_endurance\_SC-26-01.xlsx

[Open the file](inputs/pulse_endurance_SC-26-01.xlsx) · Excel workbook, 9 KB

**Sheet: Log**

| SC-26-01  Pulse endurance, twisted pairs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 18 AWG heavy, 2.0 kV peak, 20 kHz, 50% duty, 83 kV/µs rise, oven 90 °C. Test stopped at 400.0 h on the rack meter. |   |   |   |   |   |   |   |   |
| Codes:  F = film failure in the twist   L = lead or clamp failure, outside the twist   R = still running at stop |   |   |   |   |   |   |   |   |
| J. Walker   Racks PE-1 and PE-2, cal due 08/2026 |   |   |   |   |   |   |   |   |
| Rack | Pos | Wire | Specimen | On | Off | Hours (meter) | Code | Remarks |
| 1 | 1 | SC-26-01-A | 1 | 2026-01-26 09:15 | 2026-01-26 15:03 | 5.8 | F |   |
| 1 | 2 | SC-26-01-B | 1 | 2026-01-26 09:15 | 2026-02-01 13:39 | 148.4 | F |   |
| 1 | 3 | SC-26-01-C | 1 | 2026-01-26 09:15 | 2026-02-11 18:21 | 393.1 | F |   |
| 1 | 4 | SC-26-01-D | 1 | 2026-01-26 09:15 | 2026-01-27 23:21 | 38.1 | F |   |
| 1 | 5 | SC-26-01-E | 1 | 2026-01-26 09:15 | 2026-02-06 18:27 | 273.2 | F |   |
| 1 | 6 | SC-26-01-F | 1 | 2026-01-26 09:15 | 2026-02-07 15:27 | 294.2 | F |   |
| 1 | 7 | SC-26-01-G | 1 | 2026-01-26 09:15 | 2026-02-01 06:21 | 141.1 | F |   |
| 1 | 8 | SC-26-01-A | 2 | 2026-01-26 09:15 | 2026-01-26 17:51 | 8.6 | F |   |
| 1 | 9 | SC-26-01-B | 2 | 2026-01-26 09:15 | 2026-02-05 23:15 | 254 | F |   |
| 1 | 10 | SC-26-01-C | 2 | 2026-01-26 09:15 | 2026-02-02 07:15 | 166 | F |   |
| 1 | 11 | SC-26-01-D | 2 | 2026-01-26 09:15 | 2026-01-27 22:39 | 37.4 | F |   |
| 1 | 12 | SC-26-01-E | 2 | 2026-01-26 09:15 | 2026-02-09 02:57 | 329.7 | F |   |
| 1 | 13 | SC-26-01-F | 2 | 2026-01-26 09:15 | 2026-02-08 13:21 | 316.1 | F |   |
| 1 | 14 | SC-26-01-G | 2 | 2026-01-26 09:15 | 2026-01-28 11:33 | 50.3 | F |   |
| 1 | 15 | SC-26-01-A | 3 | 2026-01-26 09:15 | 2026-01-26 14:33 | 5.3 | F |   |
| 1 | 16 | SC-26-01-B | 3 | 2026-01-26 09:15 | 2026-01-31 12:21 | 123.1 | F |   |
| 1 | 17 | SC-26-01-C | 3 | 2026-01-26 09:15 | 2026-02-11 20:09 | 394.9 | F |   |
| 1 | 18 | SC-26-01-D | 3 | 2026-01-26 09:15 | 2026-01-27 23:51 | 38.6 | F |   |
| 1 | 19 | SC-26-01-E | 3 | 2026-01-26 09:15 | 2026-02-06 13:33 | 268.3 | F |   |
| 1 | 20 | SC-26-01-F | 3 | 2026-01-26 09:15 | 2026-02-03 17:15 | 200 | F |   |
| 1 | 21 | SC-26-01-G | 3 | 2026-01-26 09:15 | 2026-01-30 09:09 | 95.9 | F |   |
| 1 | 22 | SC-26-01-A | 4 | 2026-01-26 09:15 | 2026-01-26 16:21 | 7.1 | F |   |
| 1 | 23 | SC-26-01-B | 4 | 2026-01-26 09:15 | 2026-02-02 01:27 | 160.2 | F |   |
| 1 | 24 | SC-26-01-C | 4 | 2026-01-26 09:15 | 2026-02-07 17:45 | 296.5 | F |   |
| 1 | 25 | SC-26-01-D | 4 | 2026-01-26 09:15 | 2026-01-27 14:15 | 29 | F |   |
| 1 | 26 | SC-26-01-E | 4 | 2026-01-26 09:15 | 2026-02-02 19:57 | 178.7 | F |   |
| 1 | 27 | SC-26-01-F | 4 | 2026-01-26 09:15 | 2026-02-04 13:09 | 219.9 | F |   |
| 1 | 28 | SC-26-01-G | 4 | 2026-01-26 09:15 | 2026-01-28 16:03 | 54.8 | L | lead burned off at clamp, twist intact |
| 1 | 29 | SC-26-01-A | 5 | 2026-01-26 09:15 | 2026-01-26 13:51 | 4.6 | F |   |
| 1 | 30 | SC-26-01-B | 5 | 2026-01-26 09:15 | 2026-01-31 15:03 | 125.8 | F |   |
| 1 | 31 | SC-26-01-C | 5 | 2026-01-26 09:15 | 2026-02-06 18:21 | 273.1 | F |   |
| 1 | 32 | SC-26-01-D | 5 | 2026-01-26 09:15 | 2026-01-28 10:33 | 49.3 | F |   |
| 1 | 33 | SC-26-01-E | 5 | 2026-01-26 09:15 | 2026-02-12 01:15 | 400 | R | running at stop, pulled |
| 1 | 34 | SC-26-01-F | 5 | 2026-01-26 09:15 | 2026-02-12 01:15 | 400 | R | running at stop, pulled |
| 1 | 35 | SC-26-01-G | 5 | 2026-01-26 09:15 | 2026-01-30 22:09 | 108.9 | F |   |
| 2 | 1 | SC-26-01-A | 6 | 2026-01-26 13:30 | 2026-01-26 19:30 | 6 | F |   |
| 2 | 2 | SC-26-01-B | 6 | 2026-01-26 13:30 | 2026-02-02 21:00 | 175.5 | F |   |
| 2 | 3 | SC-26-01-C | 6 | 2026-01-26 13:30 | 2026-02-03 06:36 | 185.1 | F |   |
| 2 | 4 | SC-26-01-D | 6 | 2026-01-26 13:30 | 2026-01-28 14:48 | 49.3 | F |   |
| 2 | 5 | SC-26-01-E | 6 | 2026-01-26 13:30 | 2026-02-02 14:18 | 168.8 | F |   |
| 2 | 6 | SC-26-01-F | 6 | 2026-01-26 13:30 | 2026-02-12 05:30 | 400 | R | running at stop, pulled |
| 2 | 7 | SC-26-01-G | 6 | 2026-01-26 13:30 | 2026-01-30 01:42 | 84.2 | F |   |
| 2 | 8 | SC-26-01-A | 7 | 2026-01-26 13:30 | 2026-01-26 18:18 | 4.8 | F |   |
| 2 | 9 | SC-26-01-B | 7 | 2026-01-26 13:30 | 2026-01-31 06:24 | 112.9 | F |   |
| 2 | 10 | SC-26-01-C | 7 | 2026-01-26 13:30 | 2026-02-05 08:06 | 234.6 | F |   |
| 2 | 11 | SC-26-01-D | 7 | 2026-01-26 13:30 | 2026-01-28 13:24 | 47.9 | F |   |
| 2 | 12 | SC-26-01-E | 7 | 2026-01-26 13:30 | 2026-01-30 10:06 | 92.6 | L | arced at lead/clamp, film OK in twist |
| 2 | 13 | SC-26-01-F | 7 | 2026-01-26 13:30 | 2026-02-06 10:42 | 261.2 | F |   |
| 2 | 14 | SC-26-01-G | 7 | 2026-01-26 13:30 | 2026-01-28 18:12 | 52.7 | F |   |
| 2 | 15 | SC-26-01-A | 8 | 2026-01-26 13:30 | 2026-01-27 02:12 | 12.7 | F |   |
| 2 | 16 | SC-26-01-B | 8 | 2026-01-26 13:30 | 2026-01-30 06:30 | 89 | F |   |
| 2 | 17 | SC-26-01-C | 8 | 2026-01-26 13:30 | 2026-02-06 15:42 | 266.2 | F |   |
| 2 | 18 | SC-26-01-D | 8 | 2026-01-26 13:30 | 2026-01-29 23:42 | 82.2 | F |   |
| 2 | 19 | SC-26-01-E | 8 | 2026-01-26 13:30 | 2026-02-12 05:30 | 400 | R | running at stop, pulled |
| 2 | 20 | SC-26-01-F | 8 | 2026-01-26 13:30 | 2026-02-06 21:30 | 272 | F |   |

… (15 more rows in the original file)

## tem\_particles\_SC-26-01.csv

[Open the file](inputs/tem_particles_SC-26-01.csv) · CSV table, 61 KB

| No | Label | Roi | Area\_nm2 | Feret\_nm | MinFeret\_nm | Circ | Flag |
|---|---|---|---|---|---|---|---|
| 1 | FS-200\_150kx\_01.tif | 1 | 174.8 | 16.99 | 13.09 | 0.933 |   |
| 2 | FS-200\_150kx\_01.tif | 2 | 126.0 | 13.89 | 11.55 | 0.946 |   |
| 3 | FS-200\_150kx\_01.tif | 3 | 96.1 | 11.26 | 10.87 | 0.97 |   |
| 4 | FS-200\_150kx\_01.tif | 4 | 109.9 | 13.09 | 10.69 | 0.966 |   |
| 5 | FS-200\_150kx\_01.tif | 5 | 96.3 | 11.87 | 10.33 | 0.957 |   |
| 6 | FS-200\_150kx\_01.tif | 6 | 297.6 | 19.95 | 18.99 | 0.938 |   |
| 7 | FS-200\_150kx\_01.tif | 7 | 114.0 | 14.58 | 9.95 | 0.891 | edge |
| 8 | FS-200\_150kx\_01.tif | 8 | 67.1 | 9.54 | 8.96 | 0.978 |   |
| 9 | FS-200\_150kx\_01.tif | 9 | 177.2 | 15.44 | 14.61 | 0.936 |   |
| 10 | FS-200\_150kx\_01.tif | 10 | 74.0 | 10.54 | 8.94 | 0.947 |   |
| 11 | FS-200\_150kx\_01.tif | 11 | 98.7 | 11.68 | 10.76 | 0.932 |   |
| 12 | FS-200\_150kx\_01.tif | 12 | 154.9 | 14.33 | 13.76 | 0.985 |   |
| 13 | FS-200\_150kx\_01.tif | 13 | 50.0 | 8.11 | 7.84 | 0.958 |   |
| 14 | FS-200\_150kx\_01.tif | 14 | 198.0 | 16.75 | 15.04 | 0.947 |   |
| 15 | FS-200\_150kx\_01.tif | 15 | 320.8 | 23.27 | 17.55 | 0.906 |   |
| 16 | FS-200\_150kx\_01.tif | 16 | 85.8 | 12.99 | 8.41 | 0.873 | edge |
| 17 | FS-200\_150kx\_01.tif | 17 | 89.0 | 12.29 | 9.23 | 0.951 |   |
| 18 | FS-200\_150kx\_01.tif | 18 | 136.9 | 13.68 | 12.74 | 0.97 |   |
| 19 | FS-200\_150kx\_01.tif | 19 | 81.6 | 11.16 | 9.31 | 0.962 |   |
| 20 | FS-200\_150kx\_01.tif | 20 | 208.9 | 17.65 | 15.07 | 0.927 |   |
| 21 | FS-200\_150kx\_01.tif | 21 | 105.9 | 11.88 | 11.35 | 0.963 |   |
| 22 | FS-200\_150kx\_01.tif | 22 | 84.0 | 11.28 | 9.49 | 0.975 |   |
| 23 | FS-200\_150kx\_01.tif | 23 | 319.5 | 20.81 | 19.55 | 0.948 |   |
| 24 | FS-200\_150kx\_01.tif | 24 | 368.7 | 24.97 | 18.8 | 0.916 |   |
| 25 | FS-200\_150kx\_01.tif | 25 | 373.6 | 23.69 | 20.08 | 0.933 |   |
| 26 | FS-200\_150kx\_01.tif | 26 | 198.1 | 16.84 | 14.98 | 0.93 |   |
| 27 | FS-200\_150kx\_01.tif | 27 | 183.1 | 15.87 | 14.68 | 0.953 |   |
| 28 | FS-200\_150kx\_01.tif | 28 | 519.4 | 26.71 | 24.76 | 0.987 |   |
| 29 | FS-200\_150kx\_01.tif | 29 | 260.3 | 19.67 | 16.85 | 0.938 |   |
| 30 | FS-200\_150kx\_01.tif | 30 | 163.5 | 14.95 | 13.93 | 0.944 |   |
| 31 | FS-200\_150kx\_01.tif | 31 | 149.9 | 14.91 | 12.8 | 0.96 |   |
| 32 | FS-200\_150kx\_01.tif | 32 | 131.2 | 13.08 | 12.77 | 0.951 |   |
| 33 | FS-200\_150kx\_01.tif | 33 | 146.6 | 14.11 | 13.23 | 0.937 |   |
| 34 | FS-200\_150kx\_01.tif | 34 | 81.2 | 11.78 | 8.78 | 0.921 |   |
| 35 | FS-200\_150kx\_01.tif | 35 | 36.2 | 6.94 | 6.65 | 0.942 |   |
| 36 | FS-200\_150kx\_02.tif | 1 | 98.4 | 11.86 | 10.56 | 0.928 |   |
| 37 | FS-200\_150kx\_02.tif | 2 | 70.8 | 11.26 | 8.0 | 0.931 | edge |
| 38 | FS-200\_150kx\_02.tif | 3 | 49.8 | 8.5 | 7.47 | 0.936 |   |
| 39 | FS-200\_150kx\_02.tif | 4 | 120.6 | 12.78 | 12.01 | 0.976 |   |
| 40 | FS-200\_150kx\_02.tif | 5 | 100.1 | 11.71 | 10.89 | 0.962 |   |
| 41 | FS-200\_150kx\_02.tif | 6 | 288.7 | 26.21 | 14.02 | 0.818 | overlap |
| 42 | FS-200\_150kx\_02.tif | 7 | 112.7 | 13.09 | 10.96 | 0.94 |   |
| 43 | FS-200\_150kx\_02.tif | 8 | 154.9 | 15.65 | 12.6 | 0.938 |   |
| 44 | FS-200\_150kx\_02.tif | 9 | 136.9 | 13.71 | 12.71 | 0.942 |   |
| 45 | FS-200\_150kx\_02.tif | 10 | 82.2 | 11.37 | 9.2 | 0.966 | edge |
| 46 | FS-200\_150kx\_02.tif | 11 | 47.6 | 7.93 | 7.64 | 0.976 |   |
| 47 | FS-200\_150kx\_02.tif | 12 | 84.6 | 10.56 | 10.2 | 0.983 |   |
| 48 | FS-200\_150kx\_02.tif | 13 | 209.8 | 19.17 | 13.93 | 0.928 |   |
| 49 | FS-200\_150kx\_02.tif | 14 | 111.2 | 12.14 | 11.66 | 0.942 |   |
| 50 | FS-200\_150kx\_02.tif | 15 | 169.8 | 15.4 | 14.04 | 0.929 |   |
| 51 | FS-200\_150kx\_02.tif | 16 | 108.9 | 12.43 | 11.15 | 0.963 |   |
| 52 | FS-200\_150kx\_02.tif | 17 | 88.8 | 10.99 | 10.29 | 0.938 |   |
| 53 | FS-200\_150kx\_02.tif | 18 | 147.6 | 14.48 | 12.98 | 0.954 |   |
| 54 | FS-200\_150kx\_02.tif | 19 | 76.5 | 10.09 | 9.66 | 0.983 |   |
| 55 | FS-200\_150kx\_02.tif | 20 | 264.4 | 18.97 | 17.75 | 0.952 |   |
| 56 | FS-200\_150kx\_02.tif | 21 | 196.2 | 16.3 | 15.32 | 0.942 |   |
| 57 | FS-200\_150kx\_02.tif | 22 | 405.3 | 23.24 | 22.21 | 0.963 |   |
| 58 | FS-200\_150kx\_02.tif | 23 | 297.4 | 19.9 | 19.03 | 0.972 |   |
| 59 | FS-200\_150kx\_02.tif | 24 | 73.1 | 10.1 | 9.22 | 0.927 |   |

… (1,143 more rows in the original file)

## wire\_varnish\_tests\_SC-26-01.xlsx

[Open the file](inputs/wire_varnish_tests_SC-26-01.xlsx) · Excel workbook, 9 KB

**Sheet: BDV**

| SC-26-01  Dielectric breakdown, twisted pair, kV |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Room temp, 500 V/s rise, 10 pairs per wire |   |   |   |   |   |   |   |   |   |   |   |
| Tested 01/19/2026   J. Walker |   |   |   |   |   |   |   |   |   |   |   |
| Wire | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Remarks |
| SC-26-01-A | 11.62 | 10.86 | 10.86 | 11.54 | 11.12 | 12.61 | 11.34 | 10.6 | 11.07 | 12.1 |   |
| SC-26-01-B | 10.13 | 9.94 | 9.09 | 9.68 | 10.01 | 8.75 | 9.93 | 9.31 | 9.6 | 9.64 |   |
| SC-26-01-C | 11.17 | 11.32 | 10.21 | 10.75 | 10.77 | 5.94 | 11.14 | 10.94 | 11.66 | 10.81 | No. 6 nicked in twisting, retest 6R = 11.20 |
| SC-26-01-D | 9.7 | 9.02 | 8.76 | 9.93 | 9.34 | 8.7 | 8.57 | 8.96 | 10.35 | 9.47 |   |
| SC-26-01-E | 10.14 | 10.38 | 10.17 | 11.12 | 10.26 | 11.08 | 11.58 | 10.9 | 10.56 | 10.74 |   |
| SC-26-01-F | 10.29 | 10.14 | 10.88 | 11.02 | 10.37 | 10.72 | 9.52 | 11.13 | 10.72 | 10.43 |   |
| SC-26-01-G | 11.25 | 10.6 | 11.23 | 10.71 | 10.36 | 11.38 | 10.4 | 10.94 | 11.43 | 10.04 |   |

**Sheet: Flex**

| SC-26-01  Flexibility, 20% pre-stretch then mandrel wrap |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 3 specimens per mandrel, 10 turns, 10x inspection.  OK = no cracks   CR = crack in film |   |   |   |   |   |   |   |   |   |
| Tested 01/20/2026   J. Walker |   |   |   |   |   |   |   |   |   |
| Wire | 1X - 1 | 1X - 2 | 1X - 3 | 2X - 1 | 2X - 2 | 2X - 3 | 3X - 1 | 3X - 2 | 3X - 3 |
| SC-26-01-A | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| SC-26-01-B | CR | CR | OK | CR | OK | OK | OK | OK | OK |
| SC-26-01-C | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| SC-26-01-D | CR | CR | CR | CR | CR | OK | OK | OK | OK |
| SC-26-01-E | CR | CR | OK | OK | OK | OK | OK | OK | OK |
| SC-26-01-F | OK | CR | CR | OK | OK | OK | OK | OK | OK |
| SC-26-01-G | CR | OK | OK | OK | OK | OK | OK | OK | OK |

**Sheet: Other wire**

| SC-26-01  Other wire tests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cut-through and dissipation factor are single determinations |   |   |   |   |   |   |
| Tested 01/20 - 01/21/2026   J. Walker |   |   |   |   |   |   |
| Wire | Elong. 1 (%) | Elong. 2 (%) | Elong. 3 (%) | Cut-through (°C) | DF intersection (°C) | Heat shock 3X, 220 °C / 30 min |
| SC-26-01-A | 38.2 | 38.9 | 38.8 | 382 | 246 | Pass |
| SC-26-01-B | 36.4 | 36.4 | 34.9 | 391 | 243 | Pass |
| SC-26-01-C | 38 | 39.4 | 37.4 | 394 | 248 | Pass |
| SC-26-01-D | 36 | 35.9 | 35.3 | 388 | 245 | Pass |
| SC-26-01-E | 36.7 | 37 | 37.4 | 396 | 247 | Pass |
| SC-26-01-F | 36.8 | 37.9 | 36.3 | 397 | 244 | Pass |
| SC-26-01-G | 37 | 37.3 | 37.2 | 391 | 247 | Pass |

**Sheet: Varnish**

| SC-26-01  Shield coat varnish as coated |   |   |   |   |   |
|---|---|---|---|---|---|
| Cone and plate, 30 °C, at run solids |   |   |   |   |   |
| R. Franklin   pulled at the applicator, 01/07 - 01/09/2026 |   |   |   |   |   |
| Wire | Filler | Solids (wt%) | Viscosity, 20 1/s (cP) | Viscosity, 200 1/s (cP) | Viscosity after 7 days, 20 1/s (cP) |
| SC-26-01-A | none (unfilled PAI) | 30.1 | 2140 | 2110 | 2140 |
| SC-26-01-B | FS-200 | 29.8 | 3780 | 3290 | 4570 |
| SC-26-01-C | OS-22 | 30.2 | 2910 | 2840 | 2970 |
| SC-26-01-D | OS-80 | 30 | 2330 | 2280 | 2350 |
| SC-26-01-E | OS-12 | 30.1 | 4680 | 4350 | 5100 |
| SC-26-01-F | OS-E | 29.9 | 5260 | 4410 | 5940 |
| SC-26-01-G | OS-45 | 30 | 2520 | 2470 | 2550 |
