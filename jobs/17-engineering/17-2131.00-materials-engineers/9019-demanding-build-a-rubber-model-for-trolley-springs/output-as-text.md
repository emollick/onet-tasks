# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_RB5540\_RS1147\_to\_Hollis.docx

[Open the file](output/Memo_RB5540_RS1147_to_Hollis.docx) · Word document, 176 KB

**Readville Bonded Products**

**To:** Stephen Hollis, Quabbin Rail Dynamics

**From:** Judith Nichols and Anna Gomez

**Date:** July 10, 2026

**Subject:** RB-5540 material and RS-1147 spring results, cars 311 and 318

Dear Stephen,

The measured material for RB-5540 is in RB5540.inp and replaces your placeholder. At nominal stiffness the springs keep your 6 mm: **7.5 mm is left to the stop** at the end of a crush trip on day 30. **At the soft bound they do not: 5.5 mm is left.** Two things are different from what you asked for:

- **One block cannot do every run.** The static block keeps the name RB5540. Each vibration case has its own block in the same file, on the same mesh.

- **The −10 °C numbers do not cover a car that has stood in the cold.** Please do not use them for the first departure of a winter Saturday, or show them to the board as winter ride. The reason is in section 4.

#### 1. Spring results

One RS-1147 spring at 23 °C, travel in mm from the free position of a run-in spring:

|                                     | **Nominal** | **Soft (0.90)** | **Stiff (1.10)** | **Expect from your mesh, nominal** |
|-------------------------------------|-------------|-----------------|------------------|------------------------------------|
| Empty car, 1 hour                   | **12.0**    | 13.3            | 11.0             | 12.5                               |
| Empty car, 30 days                  | **13.8**    | 15.3            | 12.6             | 14.4                               |
| Crush, end of 40 min trip on day 30 | **20.5**    | 22.5            | 18.8             | 21.3                               |
| Left to the 28 mm stop              | **7.5**     | 5.5             | 9.2              | 6.7                                |

In-phase stiffness K′ of one spring in kN/mm, with the loss factor after the slash, about the empty-car position:

| **Case**            | **−10 °C, short soak only** | **23 °C**   | **40 °C**   |
|---------------------|-----------------------------|-------------|-------------|
| A: 1.5 Hz, ± 5.0 mm | 1.17 / 0.27                 | 1.04 / 0.09 | 1.09 / 0.06 |
| B: 12 Hz, ± 1.0 mm  | 1.75 / 0.39                 | 1.27 / 0.13 | 1.24 / 0.10 |
| C: 60 Hz, ± 0.05 mm | 3.37 / 0.25                 | 1.89 / 0.07 | 1.68 / 0.05 |

**Bounds.** Run 0.90 and 1.10 times nominal stiffness, with the loss factor unchanged. That is two standard deviations across our 45 released batches, and it also covers the softest and stiffest of them. Our release limits are wider than that, so see the point on clearance below.

**Comparing with your model.** We used shear stress times bonded area. The free ends of the pads carry less load, so a solid mesh should read about 4% softer, as in the last column above. K′ should come within about 5% of the table. A bigger gap means the file or the units are being read differently from what we intended.

**Check on a real spring.** The same method predicts the press pull on serial 0003 within 2% at 15 mm. That pull was on a new spring. Once run in, the same spring is about 20% softer, so please do not tune the model to the press record.

#### 2. Why the vibration cases need their own blocks

This rubber gets softer the further it moves (right-hand plot). At 23 °C the stiffness in Case C is nearly twice that in Case A. Abaqus viscoelasticity has no dependence on amplitude, so one block can be right for only one of them. The static block, used in a vibration run, would give about 1.1 kN/mm and almost no damping for all nine results.

(picture)

#### 3. How to use the file

- **Set-down, creep, stop contact, bond edges:** RB5540. Apply the load in about 1 s, then use \*VISCO with real time in seconds. Plain \*STATIC gives the instantaneous answer, which is too stiff. \*STATIC, LONG TERM gives roughly one year, not 30 days.

- **Vibration:** change the name on \*SOLID SECTION to RB5540_A_P23, for example. The letter is the case and M10, P23 or P40 is the temperature. Load to 9.9 kN in \*STATIC, which goes straight to the 30-day height, then run direct steady-state dynamics. Do not use these blocks for crush or stop contact.

- **Bounds:** add \_SOFT or \_STIFF to any name.

- **Damping:** we left out your \*DAMPING, STRUCTURAL=0.12. The loss is already in the material, and adding it back would count it twice.

- We have no Abaqus seat, so **the file has not been run in Abaqus**. We read the constants back from it and they reproduce the lab tests: within 7% in tension, planar and biaxial loading, about 1% in relaxation, and 3% in the dynamic moduli (left-hand plot above, and the workbook). Please start with a data check and one element.

#### 4. Before you rely on it

- **Winter.** RB-5540 is based on polychloroprene, which slowly crystallizes when held for days near −10 °C. It can become several times stiffer, and a loaded spring may also settle further. It recovers on warming. The lab held each temperature for only 10 minutes, so none of this is in the data, and nobody has measured static height at −10 °C. Treat the −10 °C values as the least stiffness to expect in winter. We propose holding loaded pieces at −10 °C for two weeks and measuring them as they stiffen, before the cars run in December.

- **Clearance.** The margin depends on which springs go in. Our drawing accepts a press check as low as 15.0 kN at 15 mm, and a spring that soft would leave only about 3.8 mm. To keep 6 mm, the springs on a car should average at least 16.7 kN, or 17.2 kN for a spring that takes 3% more load. Serial 0003 pulled 17.09 kN. We suggest selecting the springs for these cars on that basis.

- **Thirty days is extrapolated.** The relaxation test ran for 2.8 hours. A different but equally good fit adds about 0.4 mm at 30 days. Overall we put the nominal deflections at about ± 1 mm, so the 7.5 mm is a pass but not a wide one. Creep continues slowly after day 30.

- **Test rubber was scaled.** The lab’s static pieces came from a hard laboratory mix and the dynamic pieces from our softest released batch. We scaled them to the average released batch, by 0.88 and 1.12.

- **Case C on the move.** The 60 Hz value is for a spring with no other motion. While the body is bouncing the rubber is softer, so the true value on jointed rail lies lower, toward Case A. Sixty hertz is also just past the lab’s 50 Hz limit.

- **Bond edges.** The data support about 50% tension, 25% biaxial strain and 75% shear, which is the strain at the stop. Corners will go beyond that locally. Use the model to compare shapes there, not to predict failure: we have no strength or fatigue data for it.

- **Ride height.** The placeholder was about twice as stiff as the rubber is after 30 days. Expect the empty car to sit about 6 mm lower than in your current model.

#### 5. What we need from you

- Please confirm that the truck is clear below the center plate. On RS-1147 rev C its lower edge starts 18 mm above that of the outer plates, so at the 28 mm stop it stands 10 mm below them.

- Please tell us whether the winter runs matter enough to wait for the cold-hold test. If so, we will arrange it now. Bay Circuit keeps the remaining material until December 9.

The workbook, RB5540_RS1147_data_reduction.xlsx, has the data, the fits, the playback checks and the spring calculations.

With best regards,

Judith Nichols and Anna Gomez

## RB5540.inp

[Open the file](output/RB5540.inp) · INP file, 15 KB

```
** =====================================================================
** RB5540.inp   Rubber material for RS-1147 sandwich spring, compound RB-5540
** Readville Bonded Products.  Cars 311/318.  Replaces RB5540_placeholder.inp
** Units: mm, tonne, s, N, MPa.  Time in seconds, frequency in Hz.
** Source: test report BCP-26-0588. Workbook: RB5540_RS1147_data_reduction.xlsx
** NOT YET RUN IN ABAQUS. Constants were read back from this file and
** checked against the test data in the workbook. Run a data check first.
** =====================================================================
** WHICH BLOCK TO USE  (change MATERIAL= on *SOLID SECTION, same mesh)
**
**  RB5540            set-down, creep, stop contact, bond edges. 23 C only.
**  RB5540_A_xxx      Case A,  1.5 Hz, +/-5.0 mm   ) about the settled
**  RB5540_B_xxx      Case B,  12 Hz,  +/-1.0 mm   ) empty-car position,
**  RB5540_C_xxx      Case C,  60 Hz,  +/-0.05 mm  ) 9.9 kN per spring
**     xxx = M10 (-10 C), P23 (23 C), P40 (40 C) rubber temperature
**  add _SOFT or _STIFF to any name for the 0.90 and 1.10 bounds.
**
** All blocks are nominal production rubber (mean of 45 released batches)
** in the run-in state (worked to 75% shear, the strain set by the stop).
** Zero deflection is the free position of a RUN-IN spring.
**
** WHY NOT ONE BLOCK: this rubber's stiffness falls by about 40% (23 C) to
** 55% (-10 C) as the motion grows from +/-0.05 mm to +/-5 mm. Linear
** viscoelasticity in Abaqus has no amplitude dependence, so each vibration
** case needs its own block.
**
** STATIC RUN, block RB5540, NLGEOM=YES:
**   load 9.9 kN in about 1 s, then *VISCO with CETOL and real time:
**   hold to 3600 s; hold to 2.592E6 s (30 days); 16.0 kN for 2400 s.
**   Plain *STATIC gives the instantaneous (too stiff) answer.
**   *STATIC, LONG TERM gives roughly the one-year answer, not 30 days.
**   Do not use RB5540 in *STEADY STATE DYNAMICS.
** VIBRATION RUN, block RB5540_A_P23 etc., NLGEOM=YES:
**   *STATIC to 9.9 kN (these blocks go straight to the 30-day height),
**   then *STEADY STATE DYNAMICS, DIRECT. Do not use these blocks for
**   crush load, creep or stop contact.
**
** DAMPING: the placeholder's *DAMPING, STRUCTURAL=0.12 is gone on purpose.
**   Loss is in the *VISCOELASTIC data. Adding it back counts it twice.
** -10 C BLOCKS: from 10 minute soaks. They do NOT cover a car that has
**   stood in the cold for days. Polychloroprene can crystallize and stiffen
**   well beyond them. Provisional until the cold-hold test is done.
** RANGE: fitted to 50% tension, 50% planar, 25% biaxial, 75% shear.
**   Stress beyond those strains is extrapolation.
** =====================================================================
**
** ---------------------------------------------------------------------
** 1. STATIC AND CREEP BLOCKS  (23 C, valid 1 s to about 1E7 s;
**    data end at 1E4 s, beyond that is extrapolated)
**    *HYPERELASTIC data:  C10, C20, D1, D2    (Yeoh, two terms)
**    *VISCOELASTIC data:  g_i, k_i, tau_i
** ---------------------------------------------------------------------
*MATERIAL, NAME=RB5540
*DENSITY
1.38E-09,
*HYPERELASTIC, REDUCED POLYNOMIAL, N=2, MODULI=LONG TERM
0.23593, 0.02402, 9.187E-04, 0.0
*VISCOELASTIC, TIME=PRONY
0.05043, 0.0, 1.0E-01
0.04667, 0.0, 1.0E+00
0.04474, 0.0, 1.0E+01
0.04236, 0.0, 1.0E+02
0.04042, 0.0, 1.0E+03
0.03814, 0.0, 1.0E+04
0.03691, 0.0, 1.0E+05
0.03323, 0.0, 1.0E+06
0.04050, 0.0, 1.0E+07
*MATERIAL, NAME=RB5540_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, REDUCED POLYNOMIAL, N=2, MODULI=LONG TERM
0.21233, 0.02162, 9.187E-04, 0.0
*VISCOELASTIC, TIME=PRONY
0.05043, 0.0, 1.0E-01
0.04667, 0.0, 1.0E+00
0.04474, 0.0, 1.0E+01
0.04236, 0.0, 1.0E+02
0.04042, 0.0, 1.0E+03
0.03814, 0.0, 1.0E+04
0.03691, 0.0, 1.0E+05
0.03323, 0.0, 1.0E+06
0.04050, 0.0, 1.0E+07
*MATERIAL, NAME=RB5540_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, REDUCED POLYNOMIAL, N=2, MODULI=LONG TERM
0.25952, 0.02642, 9.187E-04, 0.0
*VISCOELASTIC, TIME=PRONY
0.05043, 0.0, 1.0E-01
0.04667, 0.0, 1.0E+00
0.04474, 0.0, 1.0E+01
0.04236, 0.0, 1.0E+02
0.04042, 0.0, 1.0E+03
0.03814, 0.0, 1.0E+04
0.03691, 0.0, 1.0E+05
0.03323, 0.0, 1.0E+06
0.04050, 0.0, 1.0E+07
**
** ---------------------------------------------------------------------
** 2. VIBRATION BLOCKS
**    *HYPERELASTIC data:  C10, D1   (neo-Hookean, set so that 9.9 kN gives
**    the 30-day height. Constant shear modulus, because the lab found the
**    dynamic modulus does not change with static shear up to 40%.)
**    *VISCOELASTIC data:  wRe(g*), wIm(g*), wRe(k*), wIm(k*), f in Hz
**      wRe(g*) = G''/Ginf     wIm(g*) = 1 - G'/Ginf     Ginf = 2 x C10
**    The negative second value is correct.
** ---------------------------------------------------------------------
** Case A, -10 C, +/-5.0 mm, nominal. Short soak only, see note above
*MATERIAL, NAME=RB5540_A_M10
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.36653, -0.55689, 0.0, 0.0, 0.5
0.40778, -0.60127, 0.0, 0.0, 1.0
0.43789, -0.63168, 0.0, 0.0, 1.5
0.46242, -0.65537, 0.0, 0.0, 2.0
0.50214, -0.69188, 0.0, 0.0, 3.0
0.56226, -0.74337, 0.0, 0.0, 5.0
** Case A, 23 C, +/-5.0 mm, nominal
*MATERIAL, NAME=RB5540_A_P23
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.12207, -0.43262, 0.0, 0.0, 0.5
0.12576, -0.44378, 0.0, 0.0, 1.0
0.12810, -0.45109, 0.0, 0.0, 1.5
0.12983, -0.45663, 0.0, 0.0, 2.0
0.13240, -0.46494, 0.0, 0.0, 3.0
0.13585, -0.47627, 0.0, 0.0, 5.0
** Case A, 40 C, +/-5.0 mm, nominal
*MATERIAL, NAME=RB5540_A_P40
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.09259, -0.51002, 0.0, 0.0, 0.5
0.09377, -0.52065, 0.0, 0.0, 1.0
0.09463, -0.52672, 0.0, 0.0, 1.5
0.09532, -0.53096, 0.0, 0.0, 2.0
0.09641, -0.53685, 0.0, 0.0, 3.0
0.09797, -0.54410, 0.0, 0.0, 5.0
** Case B, -10 C, +/-1.0 mm, nominal. Short soak only, see note above
*MATERIAL, NAME=RB5540_B_M10
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.76204, -1.31441, 0.0, 0.0, 5.0
0.83978, -1.37485, 0.0, 0.0, 7.5
0.90328, -1.42126, 0.0, 0.0, 10.0
0.94759, -1.45226, 0.0, 0.0, 12.0
1.00660, -1.49194, 0.0, 0.0, 15.0
1.09132, -1.54605, 0.0, 0.0, 20.0
1.22980, -1.62825, 0.0, 0.0, 30.0
** Case B, 23 C, +/-1.0 mm, nominal
*MATERIAL, NAME=RB5540_B_P23
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.22788, -0.74867, 0.0, 0.0, 5.0
0.23275, -0.76014, 0.0, 0.0, 7.5
0.23638, -0.76873, 0.0, 0.0, 10.0
0.23875, -0.77437, 0.0, 0.0, 12.0
0.24173, -0.78148, 0.0, 0.0, 15.0
0.24570, -0.79098, 0.0, 0.0, 20.0
0.25156, -0.80505, 0.0, 0.0, 30.0
** Case B, 40 C, +/-1.0 mm, nominal
*MATERIAL, NAME=RB5540_B_P40
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16239, -0.72170, 0.0, 0.0, 5.0
0.16472, -0.72798, 0.0, 0.0, 7.5
0.16652, -0.73235, 0.0, 0.0, 10.0
0.16772, -0.73509, 0.0, 0.0, 12.0
0.16927, -0.73841, 0.0, 0.0, 15.0
0.17138, -0.74263, 0.0, 0.0, 20.0
0.17460, -0.74846, 0.0, 0.0, 30.0
** Case C, -10 C, +/-0.05 mm, nominal. Short soak only, see note above
*MATERIAL, NAME=RB5540_C_M10
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.85480, -3.30551, 0.0, 0.0, 20.0
0.96327, -3.44451, 0.0, 0.0, 30.0
1.05264, -3.55069, 0.0, 0.0, 40.0
1.13018, -3.63761, 0.0, 0.0, 50.0
1.19953, -3.71172, 0.0, 0.0, 60.0
** Case C, 23 C, +/-0.05 mm, nominal
*MATERIAL, NAME=RB5540_C_P23
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16817, -1.58415, 0.0, 0.0, 20.0
0.17218, -1.60444, 0.0, 0.0, 30.0
0.17516, -1.61954, 0.0, 0.0, 40.0
0.17755, -1.63165, 0.0, 0.0, 50.0
0.17956, -1.64180, 0.0, 0.0, 60.0
** Case C, 40 C, +/-0.05 mm, nominal
*MATERIAL, NAME=RB5540_C_P40
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.25556, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.11818, -1.32599, 0.0, 0.0, 20.0
0.12040, -1.33378, 0.0, 0.0, 30.0
0.12209, -1.33920, 0.0, 0.0, 40.0
0.12347, -1.34334, 0.0, 0.0, 50.0
0.12465, -1.34668, 0.0, 0.0, 60.0
** Case A, -10 C, +/-5.0 mm, soft 0.90. Short soak only, see note above
*MATERIAL, NAME=RB5540_A_M10_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.36653, -0.55689, 0.0, 0.0, 0.5
0.40778, -0.60127, 0.0, 0.0, 1.0
0.43789, -0.63168, 0.0, 0.0, 1.5
0.46242, -0.65537, 0.0, 0.0, 2.0
0.50214, -0.69188, 0.0, 0.0, 3.0
0.56226, -0.74337, 0.0, 0.0, 5.0
** Case A, 23 C, +/-5.0 mm, soft 0.90
*MATERIAL, NAME=RB5540_A_P23_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.12207, -0.43262, 0.0, 0.0, 0.5
0.12576, -0.44378, 0.0, 0.0, 1.0
0.12810, -0.45109, 0.0, 0.0, 1.5
0.12983, -0.45663, 0.0, 0.0, 2.0
0.13240, -0.46494, 0.0, 0.0, 3.0
0.13585, -0.47627, 0.0, 0.0, 5.0
** Case A, 40 C, +/-5.0 mm, soft 0.90
*MATERIAL, NAME=RB5540_A_P40_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.09259, -0.51002, 0.0, 0.0, 0.5
0.09377, -0.52065, 0.0, 0.0, 1.0
0.09463, -0.52672, 0.0, 0.0, 1.5
0.09532, -0.53096, 0.0, 0.0, 2.0
0.09641, -0.53685, 0.0, 0.0, 3.0
0.09797, -0.54410, 0.0, 0.0, 5.0
** Case B, -10 C, +/-1.0 mm, soft 0.90. Short soak only, see note above
*MATERIAL, NAME=RB5540_B_M10_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.76204, -1.31441, 0.0, 0.0, 5.0
0.83978, -1.37485, 0.0, 0.0, 7.5
0.90328, -1.42126, 0.0, 0.0, 10.0
0.94759, -1.45226, 0.0, 0.0, 12.0
1.00660, -1.49194, 0.0, 0.0, 15.0
1.09132, -1.54605, 0.0, 0.0, 20.0
1.22980, -1.62825, 0.0, 0.0, 30.0
** Case B, 23 C, +/-1.0 mm, soft 0.90
*MATERIAL, NAME=RB5540_B_P23_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.22788, -0.74867, 0.0, 0.0, 5.0
0.23275, -0.76014, 0.0, 0.0, 7.5
0.23638, -0.76873, 0.0, 0.0, 10.0
0.23875, -0.77437, 0.0, 0.0, 12.0
0.24173, -0.78148, 0.0, 0.0, 15.0
0.24570, -0.79098, 0.0, 0.0, 20.0
0.25156, -0.80505, 0.0, 0.0, 30.0
** Case B, 40 C, +/-1.0 mm, soft 0.90
*MATERIAL, NAME=RB5540_B_P40_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16239, -0.72170, 0.0, 0.0, 5.0
0.16472, -0.72798, 0.0, 0.0, 7.5
0.16652, -0.73235, 0.0, 0.0, 10.0
0.16772, -0.73509, 0.0, 0.0, 12.0
0.16927, -0.73841, 0.0, 0.0, 15.0
0.17138, -0.74263, 0.0, 0.0, 20.0
0.17460, -0.74846, 0.0, 0.0, 30.0
** Case C, -10 C, +/-0.05 mm, soft 0.90. Short soak only, see note above
*MATERIAL, NAME=RB5540_C_M10_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.85480, -3.30551, 0.0, 0.0, 20.0
0.96327, -3.44451, 0.0, 0.0, 30.0
1.05264, -3.55069, 0.0, 0.0, 40.0
1.13018, -3.63761, 0.0, 0.0, 50.0
1.19953, -3.71172, 0.0, 0.0, 60.0
** Case C, 23 C, +/-0.05 mm, soft 0.90
*MATERIAL, NAME=RB5540_C_P23_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16817, -1.58415, 0.0, 0.0, 20.0
0.17218, -1.60444, 0.0, 0.0, 30.0
0.17516, -1.61954, 0.0, 0.0, 40.0
0.17755, -1.63165, 0.0, 0.0, 50.0
0.17956, -1.64180, 0.0, 0.0, 60.0
** Case C, 40 C, +/-0.05 mm, soft 0.90
*MATERIAL, NAME=RB5540_C_P40_SOFT
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.23000, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.11818, -1.32599, 0.0, 0.0, 20.0
0.12040, -1.33378, 0.0, 0.0, 30.0
0.12209, -1.33920, 0.0, 0.0, 40.0
0.12347, -1.34334, 0.0, 0.0, 50.0
0.12465, -1.34668, 0.0, 0.0, 60.0
** Case A, -10 C, +/-5.0 mm, stiff 1.10. Short soak only, see note above
*MATERIAL, NAME=RB5540_A_M10_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.36653, -0.55689, 0.0, 0.0, 0.5
0.40778, -0.60127, 0.0, 0.0, 1.0
0.43789, -0.63168, 0.0, 0.0, 1.5
0.46242, -0.65537, 0.0, 0.0, 2.0
0.50214, -0.69188, 0.0, 0.0, 3.0
0.56226, -0.74337, 0.0, 0.0, 5.0
** Case A, 23 C, +/-5.0 mm, stiff 1.10
*MATERIAL, NAME=RB5540_A_P23_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.12207, -0.43262, 0.0, 0.0, 0.5
0.12576, -0.44378, 0.0, 0.0, 1.0
0.12810, -0.45109, 0.0, 0.0, 1.5
0.12983, -0.45663, 0.0, 0.0, 2.0
0.13240, -0.46494, 0.0, 0.0, 3.0
0.13585, -0.47627, 0.0, 0.0, 5.0
** Case A, 40 C, +/-5.0 mm, stiff 1.10
*MATERIAL, NAME=RB5540_A_P40_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.09259, -0.51002, 0.0, 0.0, 0.5
0.09377, -0.52065, 0.0, 0.0, 1.0
0.09463, -0.52672, 0.0, 0.0, 1.5
0.09532, -0.53096, 0.0, 0.0, 2.0
0.09641, -0.53685, 0.0, 0.0, 3.0
0.09797, -0.54410, 0.0, 0.0, 5.0
** Case B, -10 C, +/-1.0 mm, stiff 1.10. Short soak only, see note above
*MATERIAL, NAME=RB5540_B_M10_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.76204, -1.31441, 0.0, 0.0, 5.0
0.83978, -1.37485, 0.0, 0.0, 7.5
0.90328, -1.42126, 0.0, 0.0, 10.0
0.94759, -1.45226, 0.0, 0.0, 12.0
1.00660, -1.49194, 0.0, 0.0, 15.0
1.09132, -1.54605, 0.0, 0.0, 20.0
1.22980, -1.62825, 0.0, 0.0, 30.0
** Case B, 23 C, +/-1.0 mm, stiff 1.10
*MATERIAL, NAME=RB5540_B_P23_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.22788, -0.74867, 0.0, 0.0, 5.0
0.23275, -0.76014, 0.0, 0.0, 7.5
0.23638, -0.76873, 0.0, 0.0, 10.0
0.23875, -0.77437, 0.0, 0.0, 12.0
0.24173, -0.78148, 0.0, 0.0, 15.0
0.24570, -0.79098, 0.0, 0.0, 20.0
0.25156, -0.80505, 0.0, 0.0, 30.0
** Case B, 40 C, +/-1.0 mm, stiff 1.10
*MATERIAL, NAME=RB5540_B_P40_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16239, -0.72170, 0.0, 0.0, 5.0
0.16472, -0.72798, 0.0, 0.0, 7.5
0.16652, -0.73235, 0.0, 0.0, 10.0
0.16772, -0.73509, 0.0, 0.0, 12.0
0.16927, -0.73841, 0.0, 0.0, 15.0
0.17138, -0.74263, 0.0, 0.0, 20.0
0.17460, -0.74846, 0.0, 0.0, 30.0
** Case C, -10 C, +/-0.05 mm, stiff 1.10. Short soak only, see note above
*MATERIAL, NAME=RB5540_C_M10_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.85480, -3.30551, 0.0, 0.0, 20.0
0.96327, -3.44451, 0.0, 0.0, 30.0
1.05264, -3.55069, 0.0, 0.0, 40.0
1.13018, -3.63761, 0.0, 0.0, 50.0
1.19953, -3.71172, 0.0, 0.0, 60.0
** Case C, 23 C, +/-0.05 mm, stiff 1.10
*MATERIAL, NAME=RB5540_C_P23_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.16817, -1.58415, 0.0, 0.0, 20.0
0.17218, -1.60444, 0.0, 0.0, 30.0
0.17516, -1.61954, 0.0, 0.0, 40.0
0.17755, -1.63165, 0.0, 0.0, 50.0
0.17956, -1.64180, 0.0, 0.0, 60.0
** Case C, 40 C, +/-0.05 mm, stiff 1.10
*MATERIAL, NAME=RB5540_C_P40_STIFF
*DENSITY
1.38E-09,
*HYPERELASTIC, NEO HOOKE, MODULI=LONG TERM
0.28112, 9.187E-04
*VISCOELASTIC, FREQUENCY=TABULAR
0.11818, -1.32599, 0.0, 0.0, 20.0
0.12040, -1.33378, 0.0, 0.0, 30.0
0.12209, -1.33920, 0.0, 0.0, 40.0
0.12347, -1.34334, 0.0, 0.0, 50.0
0.12465, -1.34668, 0.0, 0.0, 60.0
** End of RB5540.inp
```

## RB5540\_RS1147\_data\_reduction.xlsx

[Open the file](output/RB5540_RS1147_data_reduction.xlsx) · Excel workbook, 337 KB

**Sheet: Summary**

| RB-5540 and RS-1147: data reduction, fits and spring results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Data: BCP-26-0588. Duty: QRD-TN-0417 rev 1. Spring: RS-1147 rev C. Companion file: RB5540.inp. Results are for one spring, nominal production rubber, run-in. |   |   |   |   |   |   |
| Static, 23 °C, mm from the run-in free position |   |   |   |   |   |   |
|   | Nominal | Soft 0.90 | Stiff 1.10 | Serials 0001-0006 | Solid mesh, expected |   |
| Empty car, 1 hour | 12.0431 | 13.3219 | 10.9853 | 12.7008 | 12.5168 |   |
| Empty car, 30 days | 13.8349 | 15.284 | 12.6325 | 14.5809 | 14.3723 |   |
| Crush, end of 40 min trip, day 30 | 20.5018 | 22.52 | 18.8052 | 21.5444 | 21.2536 |   |
| Clearance to the 28 mm stop | 7.4982 | 5.48 | 9.1948 | 6.4556 | 6.7464 |   |
| Keeps 6 mm? | Yes | No | Yes | Yes | Yes |   |
| Vibration about the empty-car position, K' in kN/mm |   |   |   |   |   |   |
| Case | K' -10 °C\* | K' 23 °C | K' 40 °C | Loss -10 °C\* | Loss 23 °C | Loss 40 °C |
| A: 1.5 Hz, ±5.0 mm | 1.1676 | 1.0384 | 1.0925 | 0.2684 | 0.0883 | 0.062 |
| B: 12 Hz, ±1.0 mm | 1.7548 | 1.2697 | 1.2416 | 0.3864 | 0.1346 | 0.0967 |
| C: 60 Hz, ±0.05 mm | 3.3716 | 1.8904 | 1.6792 | 0.2546 | 0.068 | 0.0531 |
| \* Rubber cooled for 10 minutes. Not valid for cars that have stood in the cold for days: polychloroprene can crystallize and stiffen well beyond this. |   |   |   |   |   |   |
| Bounds: multiply K' by 0.90 and 1.10. Loss factor unchanged. |   |   |   |   |   |   |
| Does the file play back the tests? |   |   |   |   |   |   |
| Check | Mean error | Largest error | Where |   |   |   |
| Simple tension, 5th ramp to 50% | 0.0215 | 0.0358 | Playback\_QS |   |   |   |
| Planar tension, 5th ramp to 50% | 0.0527 | 0.0676 | Playback\_QS. Piece over-worked, see Conditioning |   |   |   |
| Equal biaxial, 5th ramp to 25% | -0.0111 | 0.0471 | Playback\_QS |   |   |   |
| Shear relaxation, 1 to 10,000 s | -0.0078 | 0.0119 | Relaxation |   |   |   |
| Storage modulus, vibration blocks |   | 0.0211 | Playback\_DMA |   |   |   |
| Loss modulus, vibration blocks |   | 0.0301 | Playback\_DMA |   |   |   |
| Spring, press pull of serial 0003 at 15 mm | -0.0188 |   | Press\_check |   |   |   |
| Sheets |   |   |   |   |   |   |
| Inputs | Geometry, loads, motions |   |   |   |   |   |
| Batch | Batch log, scaling to nominal, bounds |   |   |   |   |   |
| Conditioning | Why the 50/50/25% ramps |   |   |   |   |   |
| QS\_data | Raw and corrected ramps |   |   |   |   |   |
| Fit | Model choice |   |   |   |   |   |
| Relaxation, Volumetric, DMA | Reduction of each test |   |   |   |   |   |
| Inp\_constants | Constants read back from the file |   |   |   |   |   |
| Playback\_QS, Playback\_DMA | File against test data |   |   |   |   |   |
| Creep, Static | Deflections |   |   |   |   |   |
| Vibration | K' and loss factor |   |   |   |   |   |
| Press\_check | Real spring against prediction |   |   |   |   |   |
| Solid\_mesh | What a solid mesh should read |   |   |   |   |   |
| Blue = typed or pasted values. Black = live formulas. No Abaqus run has been made. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: geometry, loads, motions |   |   |   |
|---|---|---|---|
| Blue = typed from a source document. Black = calculated. |   |   |   |
| Item | Value | Unit | Source |
| Rubber thickness, each pad | 38 | mm | RS-1147 rev C, 38 ±0.5 |
| Bonded width | 140 | mm | RS-1147 rev C (rev B was 150) |
| Bonded length, load direction | 190 | mm | RS-1147 rev C |
| Pads in parallel | 2 |   | RS-1147 rev C |
| Total shear area | 53200 | mm² | n × width × length |
| Empty car, per spring | 9900 | N | QRD-TN-0417 section 1 |
| Crush total, per spring | 16000 | N | QRD-TN-0417 section 1. Total, not an addition |
| Vertical stop travel | 28 | mm | QRD-TN-0417 section 1, from run-in free position |
| Clearance wanted | 6 | mm | QRD-TN-0417 section 1 |
| Set-down hold | 3600 | s | 1 hour |
| Long hold | 2592000 | s | 30 days |
| Crush trip | 2400 | s | 40 minutes |
| Shear strain at the stop | 0.7368 |   | Sets the conditioning level: springs reach the stop, usually on day one |
| Case A frequency | 1.5 | Hz | QRD-TN-0417 section 2 |
| Case A motion, single amplitude | 5 | mm | ± value |
| Case B frequency | 12 | Hz |   |
| Case B motion, single amplitude | 1 | mm | ± value |
| Case C frequency | 60 | Hz | Lab data stop at 50 Hz |
| Case C motion, single amplitude | 0.05 | mm | ± value |
| Soft bound on nominal | 0.9 |   | Batch sheet |
| Stiff bound on nominal | 1.1 |   | Batch sheet |

**Sheet: Static**

| Static deflection of one RS-1147 spring, 23 °C |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the free position of a run-in spring. Crush is the empty load held throughout plus 6.1 kN more for the 40 minute trip. |   |   |   |   |   |   |   |
| Solved from the .inp constants: load/area = shear stress, x from the Creep sheet, then strain from stress = 2 γ (C10 + 2 C20 γ²). |   |   |   |   |   |   |   |
|   | Nominal | Soft 0.90 | Stiff 1.10 | Serials 0001-0006, batch 26-0361 | Nominal, log-line extrapolation | Nominal, +3% load share | Solid mesh, nominal, expected |
| Inst. C10, MPa | 0.3765 | 0.3389 | 0.4142 | 0.3562 | 0.3765 | 0.3765 | 0.3617 |
| Inst. C20, MPa | 0.0383 | 0.0345 | 0.0422 | 0.0363 | 0.0383 | 0.0383 | 0.0368 |
| Load factor | 1 | 1 | 1 | 1 | 1 | 1.03 | 1 |
| Creep factor, 1 hour | 1.3087 | 1.3087 | 1.3087 | 1.3087 | 1.3087 | 1.3087 | 1.3087 |
| Creep factor, 30 days | 1.5131 | 1.5131 | 1.5131 | 1.5131 | 1.5547 | 1.5131 | 1.5131 |
| Creep factor, 40 minutes | 1.2977 | 1.2977 | 1.2977 | 1.2977 | 1.2977 | 1.2977 | 1.2977 |
| Creep factor, 30 days + 40 minutes | 1.5131 | 1.5131 | 1.5131 | 1.5131 | 1.5547 | 1.5131 | 1.5131 |
| Shear measure, empty 1 hour, MPa | 0.2435 | 0.2435 | 0.2435 | 0.2435 | 0.2435 | 0.2508 | 0.2435 |
| Shear measure, empty 30 days, MPa | 0.2816 | 0.2816 | 0.2816 | 0.2816 | 0.2893 | 0.29 | 0.2816 |
| Shear measure, crush, MPa | 0.4304 | 0.4304 | 0.4304 | 0.4304 | 0.4381 | 0.4433 | 0.4304 |
| Empty car, 1 hour, mm | 12.0431 | 13.3219 | 10.9853 | 12.7008 | 12.0431 | 12.3898 | 12.5168 |
| Empty car, 30 days, mm | 13.8349 | 15.284 | 12.6325 | 14.5809 | 14.196 | 14.2284 | 14.3723 |
| Crush, end of trip on day 30, mm | 20.5018 | 22.52 | 18.8052 | 21.5444 | 20.833 | 21.0527 | 21.2536 |
| Clearance to the stop, mm | 7.4982 | 5.48 | 9.1948 | 6.4556 | 7.167 | 6.9473 | 6.7464 |
| Meets 6 mm? | Yes | No | Yes | Yes | Yes | Yes | Yes |
| What it takes to keep 6 mm, crush on day 30 |   |   |   |   |   |   |   |
| Stiffness needed, fraction of nominal | 0.9241 |   |   |   |   |   |   |
| Equivalent batch M100, MPa | 1.2111 |   |   |   |   |   |   |
| Equivalent press check at 15 mm, kN, scaled from serial 0003 | 16.6923 |   |   |   |   |   |   |
| Same with a spring taking 3% more load | 17.193 |   |   |   |   |   |   |
| Fraction of nominal of a spring at the 15.0 kN drawing minimum | 0.8304 |   |   |   |   |   |   |
| Its shear measure at crush, MPa scaled to nominal | 0.5183 |   |   |   |   |   |   |
| Its clearance at crush, mm | 3.8366 |   |   |   |   |   |   |
| For comparison: the placeholder (C10 = 0.48, no creep) |   |   |   |   |   |   |   |
| Empty car / crush, mm | 7.3661 | 11.9048 |   |   |   |   |   |
| Estimated uncertainty on the nominal deflections is about ±1 mm: fit and batch scaling about 4%, extrapolation to 30 days about 3%. |   |   |   |   |   |   |   |
| Not for winter. Nothing in the test program gives a static deflection at -10 °C. |   |   |   |   |   |   |   |

**Sheet: Vibration**

| Stiffness and loss factor of one spring about the empty-car position |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K' = A × G' / h. Nominal = DMA batch × batch factor. Lab loss factors carry ±0.01. -10 °C rows are for rubber cooled for 10 minutes, not for a car that has stood in the cold. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Temp, °C | f, Hz | Strain p-p, % | G' at 5 Hz, MPa | G'' at 5 Hz, MPa | Ratio to f, G' | Ratio to f, G'' | G' nominal, MPa | G'' nominal, MPa | K' nominal, kN/mm | K' soft, kN/mm | K' stiff, kN/mm | Loss factor | K' from .inp, kN/mm | Loss from .inp |
| A | -10 | 1.5 | 26.3158 | 0.7954 | 0.2565 | 0.9359 | 0.7788 | 0.834 | 0.2238 | 1.1676 | 1.0508 | 1.2843 | 0.2684 | 1.1676 | 0.2684 |
| A | 23 | 1.5 | 26.3158 | 0.6736 | 0.062 | 0.9829 | 0.943 | 0.7417 | 0.0655 | 1.0384 | 0.9345 | 1.1422 | 0.0883 | 1.0384 | 0.0883 |
| A | 40 | 1.5 | 26.3158 | 0.7045 | 0.0447 | 0.9887 | 0.9659 | 0.7803 | 0.0484 | 1.0925 | 0.9832 | 1.2017 | 0.062 | 1.0925 | 0.062 |
| B | -10 | 12 | 5.2632 | 1.056 | 0.3477 | 1.0596 | 1.2435 | 1.2534 | 0.4843 | 1.7548 | 1.5793 | 1.9302 | 0.3864 | 1.7548 | 0.3864 |
| B | 23 | 12 | 5.2632 | 0.7979 | 0.104 | 1.0147 | 1.0477 | 0.9069 | 0.122 | 1.2697 | 1.1427 | 1.3967 | 0.1346 | 1.2697 | 0.1346 |
| B | 40 | 12 | 5.2632 | 0.7856 | 0.0741 | 1.0078 | 1.0328 | 0.8868 | 0.0857 | 1.2416 | 1.1174 | 1.3657 | 0.0967 | 1.2416 | 0.0967 |
| C | -10 | 60 | 0.2632 | 1.7857 | 0.2723 | 1.2039 | 2.0097 | 2.4083 | 0.6131 | 3.3716 | 3.0344 | 3.7087 | 0.2546 | 3.3716 | 0.2546 |
| C | 23 | 60 | 0.2632 | 1.1512 | 0.0712 | 1.047 | 1.1512 | 1.3503 | 0.0918 | 1.8904 | 1.7014 | 2.0794 | 0.068 | 1.8904 | 0.068 |
| C | 40 | 60 | 0.2632 | 1.0485 | 0.0511 | 1.0212 | 1.1132 | 1.1994 | 0.0637 | 1.6792 | 1.5113 | 1.8471 | 0.0531 | 1.6792 | 0.0531 |
| What one block would have given |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | f, Hz |   |   | K' from RB5540 | Loss from RB5540 | Storage ratio |   |   |   |   |   |   |   |   |   |
| A | 1.5 |   |   | 1.1086 | 0.0314 | 0.9728 |   |   |   |   |   |   |   |   |   |
| B | 12 |   |   | 1.1386 | 0.0073 | 0.9991 |   |   |   |   |   |   |   |   |   |
| C | 60 |   |   | 1.1396 | 0.0015 | 1 |   |   |   |   |   |   |   |   |   |
| Used in steady-state dynamics, the static block gives nearly the same stiffness for every case, almost no loss, and no temperature effect. Compare with K' and loss factor above. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case C assumes nothing else is moving. While the body bounces ±5 mm the rubber is softer at all frequencies, so the 60 Hz stiffness on jointed rail will lie below the value shown, toward Case A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case C at 60 Hz is a short extrapolation from 50 Hz. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inp\_constants**

| Constants as read back from RB5540.inp |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| These values were parsed from the text of the finished .inp file, not copied from the fit. Every playback and spring result in this workbook uses them. |   |   |   |   |   |   |   |   |   |   |
| Static and creep blocks |   |   |   |   |   |   |   |   |   |   |
| Block | C10, MPa | C20, MPa | D1, 1/MPa | Density, t/mm³ | Inst. C10, MPa | Inst. C20, MPa | Bulk modulus, MPa |   |   |   |
| RB5540 | 0.2359 | 0.024 | 0.0009 | 0 | 0.3765 | 0.0383 | 2176.99 |   |   |   |
| RB5540\_SOFT | 0.2123 | 0.0216 | 0.0009 | 0 | 0.3389 | 0.0345 | 2176.99 |   |   |   |
| RB5540\_STIFF | 0.2595 | 0.0264 | 0.0009 | 0 | 0.4142 | 0.0422 | 2176.99 |   |   |   |
| Prony term | g\_i | tau\_i, s |   |   |   |   |   |   |   |   |
| 1 | 0.0504 | 0.1 |   |   |   |   |   |   |   |   |
| 2 | 0.0467 | 1 |   |   |   |   |   |   |   |   |
| 3 | 0.0447 | 10 |   |   |   |   |   |   |   |   |
| 4 | 0.0424 | 100 |   |   |   |   |   |   |   |   |
| 5 | 0.0404 | 1000 |   |   |   |   |   |   |   |   |
| 6 | 0.0381 | 10000 |   |   |   |   |   |   |   |   |
| 7 | 0.0369 | 100000 |   |   |   |   |   |   |   |   |
| 8 | 0.0332 | 1000000 |   |   |   |   |   |   |   |   |
| 9 | 0.0405 | 10000000 |   |   |   |   |   |   |   |   |
| Sum of g\_i | 0.3734 |   |   |   |   |   |   |   |   |   |
| Vibration blocks |   |   |   |   |   |   |   |   |   |   |
| Block | Case | Temp, °C | Bound | C10, MPa | f, Hz | wRe(g\*) | wIm(g\*) | G', MPa | G'', MPa | Loss factor |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 0.5 | 0.3665 | -0.5569 | 0.7958 | 0.1873 | 0.2354 |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 1 | 0.4078 | -0.6013 | 0.8184 | 0.2084 | 0.2547 |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 1.5 | 0.4379 | -0.6317 | 0.834 | 0.2238 | 0.2684 |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 2 | 0.4624 | -0.6554 | 0.8461 | 0.2364 | 0.2793 |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 3 | 0.5021 | -0.6919 | 0.8648 | 0.2567 | 0.2968 |
| RB5540\_A\_M10 | A | -10 | Nominal | 0.2556 | 5 | 0.5623 | -0.7434 | 0.8911 | 0.2874 | 0.3225 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 0.5 | 0.1221 | -0.4326 | 0.7322 | 0.0624 | 0.0852 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 1 | 0.1258 | -0.4438 | 0.7379 | 0.0643 | 0.0871 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 1.5 | 0.1281 | -0.4511 | 0.7417 | 0.0655 | 0.0883 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 2 | 0.1298 | -0.4566 | 0.7445 | 0.0664 | 0.0891 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 3 | 0.1324 | -0.4649 | 0.7488 | 0.0677 | 0.0904 |
| RB5540\_A\_P23 | A | 23 | Nominal | 0.2556 | 5 | 0.1358 | -0.4763 | 0.7546 | 0.0694 | 0.092 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 0.5 | 0.0926 | -0.51 | 0.7718 | 0.0473 | 0.0613 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 1 | 0.0938 | -0.5206 | 0.7772 | 0.0479 | 0.0617 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 1.5 | 0.0946 | -0.5267 | 0.7803 | 0.0484 | 0.062 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 2 | 0.0953 | -0.531 | 0.7825 | 0.0487 | 0.0623 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 3 | 0.0964 | -0.5369 | 0.7855 | 0.0493 | 0.0627 |
| RB5540\_A\_P40 | A | 40 | Nominal | 0.2556 | 5 | 0.098 | -0.5441 | 0.7892 | 0.0501 | 0.0634 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 5 | 0.762 | -1.3144 | 1.1829 | 0.3895 | 0.3293 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 7.5 | 0.8398 | -1.3748 | 1.2138 | 0.4292 | 0.3536 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 10 | 0.9033 | -1.4213 | 1.2376 | 0.4617 | 0.3731 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 12 | 0.9476 | -1.4523 | 1.2534 | 0.4843 | 0.3864 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 15 | 1.0066 | -1.4919 | 1.2737 | 0.5145 | 0.4039 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 20 | 1.0913 | -1.546 | 1.3013 | 0.5578 | 0.4286 |
| RB5540\_B\_M10 | B | -10 | Nominal | 0.2556 | 30 | 1.2298 | -1.6282 | 1.3434 | 0.6286 | 0.4679 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 5 | 0.2279 | -0.7487 | 0.8938 | 0.1165 | 0.1303 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 7.5 | 0.2328 | -0.7601 | 0.8996 | 0.119 | 0.1322 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 10 | 0.2364 | -0.7687 | 0.904 | 0.1208 | 0.1336 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 12 | 0.2387 | -0.7744 | 0.9069 | 0.122 | 0.1346 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 15 | 0.2417 | -0.7815 | 0.9106 | 0.1236 | 0.1357 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 20 | 0.2457 | -0.791 | 0.9154 | 0.1256 | 0.1372 |
| RB5540\_B\_P23 | B | 23 | Nominal | 0.2556 | 30 | 0.2516 | -0.8051 | 0.9226 | 0.1286 | 0.1394 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 5 | 0.1624 | -0.7217 | 0.88 | 0.083 | 0.0943 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 7.5 | 0.1647 | -0.728 | 0.8832 | 0.0842 | 0.0953 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 10 | 0.1665 | -0.7323 | 0.8854 | 0.0851 | 0.0961 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 12 | 0.1677 | -0.7351 | 0.8868 | 0.0857 | 0.0967 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 15 | 0.1693 | -0.7384 | 0.8885 | 0.0865 | 0.0974 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 20 | 0.1714 | -0.7426 | 0.8907 | 0.0876 | 0.0983 |
| RB5540\_B\_P40 | B | 40 | Nominal | 0.2556 | 30 | 0.1746 | -0.7485 | 0.8937 | 0.0892 | 0.0999 |
| RB5540\_C\_M10 | C | -10 | Nominal | 0.2556 | 20 | 0.8548 | -3.3055 | 2.2006 | 0.4369 | 0.1985 |

… (122 more rows in the original file)

**Sheet: Playback\_QS**

| Playback of the fifth loading ramps from the constants in the .inp |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each ramp is followed in time, so relaxation during the ramp is included. Constants are divided by the batch factor to compare with the lab-mill rubber that was tested. Errors are summarized above 5% strain. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Mean error | RMS error | Largest | Reading |   |   |   |   |   |   |   |   |   |   |   |
| ST\_50 | 0.0215 | 0.0231 | 0.0358 | Simple tension |   |   |   |   |   |   |   |   |   |   |   |
| PT\_50 | 0.0527 | 0.0542 | 0.0676 | Planar tension. High because this piece was over-worked, see Conditioning |   |   |   |   |   |   |   |   |   |   |   |
| EB\_25 | -0.0111 | 0.0201 | 0.0471 | Equal biaxial |   |   |   |   |   |   |   |   |   |   |   |
| Test | t, s | Strain | Stress test, MPa | Inst. Kirchhoff stress, MPa | h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | Stress playback, MPa | Error |
| ST\_50 | 0 | 0 | -0.0006 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| ST\_50 | 0.53 | 0.0053 | 0.0119 | 0.0137 | 0.0006 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0129 |   |
| ST\_50 | 1.06 | 0.0101 | 0.0231 | 0.026 | 0.0012 | 0.0005 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0241 |   |
| ST\_50 | 1.59 | 0.016 | 0.0346 | 0.0411 | 0.0019 | 0.0009 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0374 |   |
| ST\_50 | 2.13 | 0.0212 | 0.0467 | 0.0546 | 0.0026 | 0.0015 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0492 |   |
| ST\_50 | 2.66 | 0.0262 | 0.0578 | 0.0674 | 0.0033 | 0.0021 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0 | 0.06 |   |
| ST\_50 | 3.19 | 0.0312 | 0.0683 | 0.0803 | 0.0039 | 0.0026 | 0.0005 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0709 |   |
| ST\_50 | 3.72 | 0.0365 | 0.0805 | 0.0939 | 0.0046 | 0.0032 | 0.0007 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0823 |   |
| ST\_50 | 4.25 | 0.0419 | 0.0912 | 0.1078 | 0.0053 | 0.0039 | 0.0009 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.0938 |   |
| ST\_50 | 4.78 | 0.0473 | 0.1025 | 0.1216 | 0.006 | 0.0045 | 0.0011 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.1049 |   |
| ST\_50 | 5.31 | 0.0523 | 0.1133 | 0.1347 | 0.0067 | 0.0051 | 0.0014 | 0.0001 | 0 | 0 | 0 | 0 | 0 | 0.1154 | 0.0186 |
| ST\_50 | 5.85 | 0.0577 | 0.1224 | 0.1485 | 0.0074 | 0.0057 | 0.0016 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0.1263 | 0.0321 |
| ST\_50 | 6.38 | 0.0628 | 0.1341 | 0.1619 | 0.008 | 0.0064 | 0.0019 | 0.0002 | 0 | 0 | 0 | 0 | 0 | 0.1368 | 0.0198 |
| ST\_50 | 6.91 | 0.0687 | 0.1454 | 0.1772 | 0.0088 | 0.007 | 0.0022 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0.1487 | 0.023 |
| ST\_50 | 7.44 | 0.0733 | 0.1549 | 0.1892 | 0.0094 | 0.0077 | 0.0025 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0.1577 | 0.0182 |
| ST\_50 | 7.97 | 0.079 | 0.1654 | 0.2041 | 0.0102 | 0.0083 | 0.0028 | 0.0003 | 0 | 0 | 0 | 0 | 0 | 0.1691 | 0.0224 |
| ST\_50 | 8.5 | 0.0842 | 0.1764 | 0.2175 | 0.0108 | 0.0089 | 0.0032 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0.1791 | 0.015 |
| ST\_50 | 9.04 | 0.0892 | 0.1852 | 0.2306 | 0.0115 | 0.0096 | 0.0035 | 0.0004 | 0 | 0 | 0 | 0 | 0 | 0.1887 | 0.0189 |
| ST\_50 | 9.57 | 0.0946 | 0.195 | 0.2448 | 0.0122 | 0.0102 | 0.0039 | 0.0005 | 0 | 0 | 0 | 0 | 0 | 0.1991 | 0.0208 |
| ST\_50 | 10.1 | 0.0998 | 0.2061 | 0.2585 | 0.0129 | 0.0109 | 0.0043 | 0.0005 | 0.0001 | 0 | 0 | 0 | 0 | 0.209 | 0.0142 |
| ST\_50 | 10.63 | 0.1051 | 0.2139 | 0.2725 | 0.0136 | 0.0115 | 0.0047 | 0.0006 | 0.0001 | 0 | 0 | 0 | 0 | 0.2191 | 0.024 |
| ST\_50 | 11.16 | 0.1104 | 0.2244 | 0.2866 | 0.0143 | 0.0121 | 0.0051 | 0.0006 | 0.0001 | 0 | 0 | 0 | 0 | 0.229 | 0.0209 |
| ST\_50 | 11.69 | 0.1157 | 0.2327 | 0.3007 | 0.015 | 0.0128 | 0.0055 | 0.0007 | 0.0001 | 0 | 0 | 0 | 0 | 0.2389 | 0.0266 |
| ST\_50 | 12.23 | 0.1213 | 0.2434 | 0.3154 | 0.0158 | 0.0135 | 0.0059 | 0.0008 | 0.0001 | 0 | 0 | 0 | 0 | 0.2492 | 0.0239 |
| ST\_50 | 12.76 | 0.1263 | 0.2534 | 0.3288 | 0.0165 | 0.0141 | 0.0064 | 0.0008 | 0.0001 | 0 | 0 | 0 | 0 | 0.2583 | 0.0193 |
| ST\_50 | 13.29 | 0.1314 | 0.2623 | 0.3426 | 0.0171 | 0.0148 | 0.0068 | 0.0009 | 0.0001 | 0 | 0 | 0 | 0 | 0.2677 | 0.0207 |
| ST\_50 | 13.82 | 0.1366 | 0.2716 | 0.3563 | 0.0178 | 0.0154 | 0.0073 | 0.001 | 0.0001 | 0 | 0 | 0 | 0 | 0.2769 | 0.0197 |
| ST\_50 | 14.35 | 0.1419 | 0.2809 | 0.3707 | 0.0186 | 0.0161 | 0.0077 | 0.0011 | 0.0001 | 0 | 0 | 0 | 0 | 0.2865 | 0.02 |
| ST\_50 | 14.88 | 0.1474 | 0.2885 | 0.3855 | 0.0193 | 0.0167 | 0.0082 | 0.0011 | 0.0001 | 0 | 0 | 0 | 0 | 0.2963 | 0.027 |
| ST\_50 | 15.42 | 0.1526 | 0.2976 | 0.3996 | 0.02 | 0.0174 | 0.0087 | 0.0012 | 0.0001 | 0 | 0 | 0 | 0 | 0.3055 | 0.0266 |
| ST\_50 | 15.95 | 0.1579 | 0.3094 | 0.4141 | 0.0207 | 0.0181 | 0.0092 | 0.0013 | 0.0001 | 0 | 0 | 0 | 0 | 0.3149 | 0.0179 |
| ST\_50 | 16.48 | 0.1629 | 0.3169 | 0.4278 | 0.0214 | 0.0187 | 0.0097 | 0.0014 | 0.0001 | 0 | 0 | 0 | 0 | 0.3237 | 0.0213 |
| ST\_50 | 17.01 | 0.1686 | 0.3236 | 0.4433 | 0.0222 | 0.0194 | 0.0102 | 0.0015 | 0.0001 | 0 | 0 | 0 | 0 | 0.3336 | 0.0312 |
| ST\_50 | 17.54 | 0.1735 | 0.334 | 0.4569 | 0.0229 | 0.0201 | 0.0107 | 0.0016 | 0.0002 | 0 | 0 | 0 | 0 | 0.3421 | 0.0244 |
| ST\_50 | 18.07 | 0.1786 | 0.3432 | 0.4709 | 0.0236 | 0.0207 | 0.0112 | 0.0017 | 0.0002 | 0 | 0 | 0 | 0 | 0.3508 | 0.0222 |
| ST\_50 | 18.6 | 0.1837 | 0.3524 | 0.4852 | 0.0243 | 0.0214 | 0.0117 | 0.0018 | 0.0002 | 0 | 0 | 0 | 0 | 0.3596 | 0.0206 |
| ST\_50 | 19.14 | 0.1895 | 0.3605 | 0.5013 | 0.0251 | 0.0221 | 0.0123 | 0.0019 | 0.0002 | 0 | 0 | 0 | 0 | 0.3696 | 0.0252 |
| ST\_50 | 19.67 | 0.1948 | 0.37 | 0.516 | 0.0259 | 0.0228 | 0.0128 | 0.002 | 0.0002 | 0 | 0 | 0 | 0 | 0.3786 | 0.023 |
| ST\_50 | 20.2 | 0.1998 | 0.3779 | 0.5302 | 0.0266 | 0.0235 | 0.0134 | 0.0021 | 0.0002 | 0 | 0 | 0 | 0 | 0.3871 | 0.0243 |
| ST\_50 | 20.73 | 0.2051 | 0.3845 | 0.5451 | 0.0273 | 0.0241 | 0.0139 | 0.0022 | 0.0002 | 0 | 0 | 0 | 0 | 0.396 | 0.0297 |
| ST\_50 | 21.26 | 0.2103 | 0.3935 | 0.5599 | 0.0281 | 0.0248 | 0.0145 | 0.0023 | 0.0002 | 0 | 0 | 0 | 0 | 0.4048 | 0.0285 |
| ST\_50 | 21.79 | 0.2155 | 0.4016 | 0.5746 | 0.0288 | 0.0255 | 0.015 | 0.0024 | 0.0002 | 0 | 0 | 0 | 0 | 0.4134 | 0.0293 |
| ST\_50 | 22.33 | 0.2209 | 0.4117 | 0.59 | 0.0296 | 0.0262 | 0.0156 | 0.0025 | 0.0003 | 0 | 0 | 0 | 0 | 0.4224 | 0.026 |
| ST\_50 | 22.86 | 0.2264 | 0.4193 | 0.6056 | 0.0304 | 0.0269 | 0.0162 | 0.0027 | 0.0003 | 0 | 0 | 0 | 0 | 0.4315 | 0.0291 |
| ST\_50 | 23.39 | 0.2311 | 0.4281 | 0.6193 | 0.0311 | 0.0276 | 0.0168 | 0.0028 | 0.0003 | 0 | 0 | 0 | 0 | 0.4392 | 0.026 |
| ST\_50 | 23.92 | 0.2368 | 0.4368 | 0.6359 | 0.0319 | 0.0283 | 0.0174 | 0.0029 | 0.0003 | 0 | 0 | 0 | 0 | 0.4488 | 0.0275 |
| ST\_50 | 24.45 | 0.2419 | 0.4446 | 0.6507 | 0.0327 | 0.029 | 0.018 | 0.003 | 0.0003 | 0 | 0 | 0 | 0 | 0.457 | 0.0279 |
| ST\_50 | 24.98 | 0.2473 | 0.4498 | 0.6665 | 0.0335 | 0.0297 | 0.0185 | 0.0032 | 0.0003 | 0 | 0 | 0 | 0 | 0.466 | 0.0358 |
| ST\_50 | 25.52 | 0.2526 | 0.4616 | 0.682 | 0.0343 | 0.0305 | 0.0192 | 0.0033 | 0.0003 | 0 | 0 | 0 | 0 | 0.4746 | 0.0282 |
| ST\_50 | 26.05 | 0.2577 | 0.4707 | 0.6971 | 0.035 | 0.0312 | 0.0198 | 0.0034 | 0.0004 | 0 | 0 | 0 | 0 | 0.4828 | 0.0259 |
| ST\_50 | 26.58 | 0.263 | 0.4776 | 0.7128 | 0.0358 | 0.0319 | 0.0204 | 0.0036 | 0.0004 | 0 | 0 | 0 | 0 | 0.4915 | 0.029 |
| ST\_50 | 27.11 | 0.2682 | 0.4883 | 0.7283 | 0.0366 | 0.0326 | 0.021 | 0.0037 | 0.0004 | 0 | 0 | 0 | 0 | 0.4999 | 0.0236 |
| ST\_50 | 27.64 | 0.2733 | 0.4955 | 0.7436 | 0.0374 | 0.0333 | 0.0216 | 0.0039 | 0.0004 | 0 | 0 | 0 | 0 | 0.5081 | 0.0254 |

… (197 more rows in the original file)

(3 charts on this sheet)

**Sheet: Playback\_DMA**

| Playback of the vibration blocks against raw DMA points |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G' and G'' rebuilt from each nominal block, divided by the batch factor, against the unsmoothed lab points: S13 at the case motion × S12 ratio to 5 Hz. Rows at 12, 40 and 60 Hz have no lab point and are left out. |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Case | Temp, °C | f, Hz | G' lab, MPa | G' .inp, MPa | G'' lab, MPa | G'' .inp, MPa | G' error | G'' error | Loss factor difference |   |   |
| RB5540\_A\_M10 | A | -10 | 0.5 | 0.7108 | 0.7104 | 0.1688 | 0.1672 | -0.0006 | -0.0093 | -0.0021 | Largest G' error | 0.0211 |
| RB5540\_A\_M10 | A | -10 | 1 | 0.7292 | 0.7306 | 0.1824 | 0.1861 | 0.0019 | 0.0199 | 0.0045 | Largest G'' error | 0.0301 |
| RB5540\_A\_M10 | A | -10 | 1.5 | 0.7332 | 0.7445 | 0.1999 | 0.1998 | 0.0154 | -0.0004 | -0.0043 | Largest loss factor difference | 0.0078 |
| RB5540\_A\_M10 | A | -10 | 2 | 0.763 | 0.7553 | 0.2085 | 0.211 | -0.0101 | 0.0119 | 0.0061 |   |   |
| RB5540\_A\_M10 | A | -10 | 3 | 0.756 | 0.7719 | 0.2242 | 0.2291 | 0.0211 | 0.0219 | 0.0002 |   |   |
| RB5540\_A\_M10 | A | -10 | 5 | 0.7954 | 0.7954 | 0.2565 | 0.2565 | -0 | -0 | -0 |   |   |
| RB5540\_A\_P23 | A | 23 | 0.5 | 0.6486 | 0.6537 | 0.0557 | 0.0557 | 0.0078 | -0.0007 | -0.0007 |   |   |
| RB5540\_A\_P23 | A | 23 | 1 | 0.6643 | 0.6587 | 0.0578 | 0.0574 | -0.0083 | -0.0074 | 0.0001 |   |   |
| RB5540\_A\_P23 | A | 23 | 1.5 | 0.6672 | 0.6621 | 0.0589 | 0.0584 | -0.0077 | -0.0079 | -0 |   |   |
| RB5540\_A\_P23 | A | 23 | 2 | 0.6649 | 0.6646 | 0.0594 | 0.0592 | -0.0004 | -0.0024 | -0.0002 |   |   |
| RB5540\_A\_P23 | A | 23 | 3 | 0.6689 | 0.6684 | 0.0623 | 0.0604 | -0.0008 | -0.0301 | -0.0027 |   |   |
| RB5540\_A\_P23 | A | 23 | 5 | 0.6736 | 0.6736 | 0.062 | 0.062 | -0 | 0 | 0 |   |   |
| RB5540\_A\_P40 | A | 40 | 0.5 | 0.6846 | 0.689 | 0.0425 | 0.0422 | 0.0064 | -0.0069 | -0.0008 |   |   |
| RB5540\_A\_P40 | A | 40 | 1 | 0.6932 | 0.6938 | 0.0435 | 0.0428 | 0.0008 | -0.0169 | -0.0011 |   |   |
| RB5540\_A\_P40 | A | 40 | 1.5 | 0.6986 | 0.6966 | 0.0431 | 0.0432 | -0.0028 | 0.0021 | 0.0003 |   |   |
| RB5540\_A\_P40 | A | 40 | 2 | 0.6972 | 0.6985 | 0.0431 | 0.0435 | 0.0019 | 0.0089 | 0.0004 |   |   |
| RB5540\_A\_P40 | A | 40 | 3 | 0.7012 | 0.7012 | 0.0441 | 0.044 | 0 | -0.002 | -0.0001 |   |   |
| RB5540\_A\_P40 | A | 40 | 5 | 0.7045 | 0.7045 | 0.0447 | 0.0447 | -0 | -0 | -0 |   |   |
| RB5540\_B\_M10 | B | -10 | 5 | 1.056 | 1.056 | 0.3477 | 0.3477 | -0 | 0 | 0 |   |   |
| RB5540\_B\_M10 | B | -10 | 7.5 | 1.0833 | 1.0836 | 0.3838 | 0.3832 | 0.0002 | -0.0017 | -0.0007 |   |   |
| RB5540\_B\_M10 | B | -10 | 10 | 1.1049 | 1.1047 | 0.4055 | 0.4121 | -0.0001 | 0.0164 | 0.0061 |   |   |
| RB5540\_B\_M10 | B | -10 | 15 | 1.1375 | 1.137 | 0.4683 | 0.4593 | -0.0004 | -0.0193 | -0.0078 |   |   |
| RB5540\_B\_M10 | B | -10 | 20 | 1.1625 | 1.1617 | 0.4929 | 0.4979 | -0.0007 | 0.0102 | 0.0046 |   |   |
| RB5540\_B\_M10 | B | -10 | 30 | 1.1951 | 1.1992 | 0.5585 | 0.5611 | 0.0034 | 0.0046 | 0.0006 |   |   |
| RB5540\_B\_P23 | B | 23 | 5 | 0.7979 | 0.7979 | 0.104 | 0.104 | -0 | 0 | 0 |   |   |
| RB5540\_B\_P23 | B | 23 | 7.5 | 0.8082 | 0.8031 | 0.1052 | 0.1062 | -0.0063 | 0.0094 | 0.0021 |   |   |
| RB5540\_B\_P23 | B | 23 | 10 | 0.8075 | 0.807 | 0.1088 | 0.1079 | -0.0006 | -0.0087 | -0.0011 |   |   |
| RB5540\_B\_P23 | B | 23 | 15 | 0.8075 | 0.8128 | 0.1124 | 0.1103 | 0.0066 | -0.0192 | -0.0036 |   |   |
| RB5540\_B\_P23 | B | 23 | 20 | 0.8095 | 0.8172 | 0.1119 | 0.1121 | 0.0094 | 0.0018 | -0.001 |   |   |
| RB5540\_B\_P23 | B | 23 | 30 | 0.8302 | 0.8236 | 0.1144 | 0.1148 | -0.0079 | 0.0032 | 0.0015 |   |   |
| RB5540\_B\_P40 | B | 40 | 5 | 0.7856 | 0.7856 | 0.0741 | 0.0741 | -0 | -0 | -0 |   |   |
| RB5540\_B\_P40 | B | 40 | 7.5 | 0.7915 | 0.7884 | 0.076 | 0.0752 | -0.0039 | -0.011 | -0.0007 |   |   |
| RB5540\_B\_P40 | B | 40 | 10 | 0.787 | 0.7904 | 0.0767 | 0.076 | 0.0043 | -0.0091 | -0.0013 |   |   |
| RB5540\_B\_P40 | B | 40 | 15 | 0.7929 | 0.7932 | 0.0785 | 0.0772 | 0.0003 | -0.0159 | -0.0016 |   |   |
| RB5540\_B\_P40 | B | 40 | 20 | 0.7981 | 0.7951 | 0.0774 | 0.0782 | -0.0038 | 0.0108 | 0.0014 |   |   |
| RB5540\_B\_P40 | B | 40 | 30 | 0.7966 | 0.7978 | 0.0797 | 0.0797 | 0.0014 | 0 | -0.0001 |   |   |
| RB5540\_C\_M10 | C | -10 | 20 | 1.9659 | 1.9645 | 0.3861 | 0.39 | -0.0007 | 0.0102 | 0.0021 |   |   |
| RB5540\_C\_M10 | C | -10 | 30 | 2.021 | 2.0279 | 0.4375 | 0.4395 | 0.0034 | 0.0046 | 0.0003 |   |   |
| RB5540\_C\_M10 | C | -10 | 50 | 2.0988 | 2.116 | 0.5072 | 0.5157 | 0.0082 | 0.0167 | 0.002 |   |   |
| RB5540\_C\_P23 | C | 23 | 20 | 1.1681 | 1.1791 | 0.0766 | 0.0767 | 0.0094 | 0.0018 | -0.0005 |   |   |
| RB5540\_C\_P23 | C | 23 | 30 | 1.1978 | 1.1883 | 0.0783 | 0.0786 | -0.0079 | 0.0032 | 0.0007 |   |   |
| RB5540\_C\_P23 | C | 23 | 50 | 1.2077 | 1.2007 | 0.0824 | 0.081 | -0.0058 | -0.0166 | -0.0007 |   |   |
| RB5540\_C\_P40 | C | 40 | 20 | 1.0653 | 1.0613 | 0.0533 | 0.0539 | -0.0038 | 0.0109 | 0.0007 |   |   |
| RB5540\_C\_P40 | C | 40 | 30 | 1.0633 | 1.0648 | 0.0549 | 0.0549 | 0.0014 | 0.0001 | -0.0001 |   |   |
| RB5540\_C\_P40 | C | 40 | 50 | 1.0712 | 1.0692 | 0.0566 | 0.0563 | -0.0019 | -0.0041 | -0.0001 |   |   |

**Sheet: Press\_check**

| Check against a real spring: serial 0003, batch 26-0361 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The press pull is a first loading of a new spring, so it is compared with the FIRST planar ramp, scaled to batch 26-0361. It tests the batch scaling and the geometry. It is not the stiffness of a run-in spring. |   |   |   |   |   |   |   |   |   |   |   |
| Travel, mm | Shear strain | Press, kN | Stretch | First-ramp shear stress, MPa | Predicted, kN | Press / predicted | Run-in spring, same pull, kN | Run-in / new | Travel, mm | Press, kN | Leg |
| 5 | 0.1316 | 5.87 | 1.068 | 0.1299 | 5.7496 | 1.0209 | 4.4332 | 0.7552 | 0 | 0 | down |
| 10 | 0.2632 | 11.63 | 1.1402 | 0.2577 | 11.4093 | 1.0193 | 8.8205 | 0.7584 | 0.25 | 0.3 | down |
| 12.5 | 0.3289 | 14.45 | 1.1779 | 0.3184 | 14.0978 | 1.025 | 11.0558 | 0.7651 | 0.5 | 0.57 | down |
| 15 | 0.3947 | 17.09 | 1.2167 | 0.3788 | 16.7689 | 1.0191 | 13.3384 | 0.7805 | 0.75 | 0.88 | down |
| 20 | 0.5263 | 22.2 | 1.2972 | 0.4932 | 21.8361 | 1.0167 | 18.0961 | 0.8151 | 1 | 1.18 | down |
| 25 | 0.6579 | 26.7 | 1.3817 | 0.5958 | 26.3796 | 1.0121 | 23.1891 | 0.8685 | 1.25 | 1.48 | down |
| 27 | 0.7105 | 28.81 | 1.4165 | 0.6355 | 28.1365 | 1.0239 | 25.3405 | 0.8796 | 1.5 | 1.78 | down |
|   |   |   |   |   |   |   |   |   | 1.75 | 2.07 | down |
| The shear formula with the M100 factor lands within about 3% of the press from 5 to 27 mm. Without the batch factor it would be about 18% high. |   |   |   |   |   |   |   |   | 2 | 2.34 | down |
| With the end loss of a solid mesh (Solid\_mesh sheet) the prediction drops about 4%. The shear formula is nearer the real spring, so it is the one quoted. |   |   |   |   |   |   |   |   | 2.25 | 2.65 | down |
|   |   |   |   |   |   |   |   |   | 2.5 | 2.93 | down |
|   |   |   |   |   |   |   |   |   | 2.75 | 3.22 | down |
|   |   |   |   |   |   |   |   |   | 3 | 3.51 | down |
|   |   |   |   |   |   |   |   |   | 3.25 | 3.85 | down |
|   |   |   |   |   |   |   |   |   | 3.5 | 4.11 | down |
|   |   |   |   |   |   |   |   |   | 3.75 | 4.41 | down |
|   |   |   |   |   |   |   |   |   | 4 | 4.69 | down |
|   |   |   |   |   |   |   |   |   | 4.25 | 4.97 | down |
|   |   |   |   |   |   |   |   |   | 4.5 | 5.28 | down |
|   |   |   |   |   |   |   |   |   | 4.75 | 5.59 | down |
|   |   |   |   |   |   |   |   |   | 5 | 5.87 | down |
|   |   |   |   |   |   |   |   |   | 5.25 | 6.18 | down |
|   |   |   |   |   |   |   |   |   | 5.5 | 6.46 | down |
|   |   |   |   |   |   |   |   |   | 5.75 | 6.71 | down |
|   |   |   |   |   |   |   |   |   | 6 | 7.05 | down |
|   |   |   |   |   |   |   |   |   | 6.25 | 7.34 | down |
|   |   |   |   |   |   |   |   |   | 6.5 | 7.59 | down |
|   |   |   |   |   |   |   |   |   | 6.75 | 7.89 | down |
|   |   |   |   |   |   |   |   |   | 7 | 8.24 | down |
|   |   |   |   |   |   |   |   |   | 7.25 | 8.48 | down |
|   |   |   |   |   |   |   |   |   | 7.5 | 8.7 | down |
|   |   |   |   |   |   |   |   |   | 7.75 | 9.03 | down |
|   |   |   |   |   |   |   |   |   | 8 | 9.37 | down |
|   |   |   |   |   |   |   |   |   | 8.25 | 9.57 | down |
|   |   |   |   |   |   |   |   |   | 8.5 | 9.89 | down |
|   |   |   |   |   |   |   |   |   | 8.75 | 10.1 | down |
|   |   |   |   |   |   |   |   |   | 9 | 10.43 | down |
|   |   |   |   |   |   |   |   |   | 9.25 | 10.75 | down |
|   |   |   |   |   |   |   |   |   | 9.5 | 11.07 | down |
|   |   |   |   |   |   |   |   |   | 9.75 | 11.32 | down |
|   |   |   |   |   |   |   |   |   | 10 | 11.63 | down |
|   |   |   |   |   |   |   |   |   | 10.25 | 11.95 | down |
|   |   |   |   |   |   |   |   |   | 10.5 | 12.13 | down |
|   |   |   |   |   |   |   |   |   | 10.75 | 12.45 | down |
|   |   |   |   |   |   |   |   |   | 11 | 12.75 | down |
|   |   |   |   |   |   |   |   |   | 11.25 | 13 | down |
|   |   |   |   |   |   |   |   |   | 11.5 | 13.29 | down |
|   |   |   |   |   |   |   |   |   | 11.75 | 13.48 | down |
|   |   |   |   |   |   |   |   |   | 12 | 13.81 | down |
|   |   |   |   |   |   |   |   |   | 12.25 | 14.07 | down |
|   |   |   |   |   |   |   |   |   | 12.5 | 14.45 | down |
|   |   |   |   |   |   |   |   |   | 12.75 | 14.72 | down |
|   |   |   |   |   |   |   |   |   | 13 | 14.99 | down |
|   |   |   |   |   |   |   |   |   | 13.25 | 15.17 | down |
|   |   |   |   |   |   |   |   |   | 13.5 | 15.49 | down |
|   |   |   |   |   |   |   |   |   | 13.75 | 15.79 | down |
|   |   |   |   |   |   |   |   |   | 14 | 16.02 | down |

… (158 more rows in the original file)

(1 chart on this sheet)

**Sheet: Batch**

| Batch log reduction: from test batches to nominal production rubber |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Nominal = mean M100 of batches with disposition Release. Rejects and lab-mill mixes are left out. Constants scale with M100; MH-ML is the cross-check. |   |   |   |   |   |   |   |   |   |   |
| Batch | Mixed | Mixer | Shore A | ML, dNm | MH, dNm | SG | M100, MPa | Disposition | Remarks | MH-ML, dNm |
| 25-0105 | 2025-01-14 | Banbury 1 | 57 | 1.4 | 13.33 | 1.378 | 1.36 | Release |   | 11.93 |
| 25-0116 | 2025-01-27 | Banbury 1 | 59 | 1.36 | 14.56 | 1.377 | 1.44 | Release |   | 13.2 |
| 25-0125 | 2025-02-09 | Banbury 1 | 56 | 1.45 | 13.43 | 1.379 | 1.33 | Release |   | 11.98 |
| 25-0134 | 2025-02-22 | Banbury 1 | 55 | 1.34 | 13.02 | 1.381 | 1.28 | Release |   | 11.68 |
| 25-0146 | 2025-03-07 | Banbury 1 | 57 | 1.44 | 13.58 | 1.381 | 1.35 | Release |   | 12.14 |
| 25-0156 | 2025-03-21 | Banbury 1 | 53 | 1.52 | 12.47 | 1.381 | 1.24 | Release | Rolls to RS-1120 | 10.95 |
| 25-0170 | 2025-04-03 | Banbury 1 | 57 | 1.41 | 13.73 | 1.377 | 1.38 | Release |   | 12.32 |
| 25-0181 | 2025-04-16 | Banbury 1 | 57 | 1.32 | 13.71 | 1.385 | 1.38 | Release |   | 12.39 |
| 25-0190 | 2025-04-29 | Banbury 1 | 59 | 1.45 | 14.48 | 1.378 | 1.43 | Release |   | 13.03 |
| 25-0200 | 2025-05-12 | Banbury 1 | 57 | 1.38 | 13.87 | 1.38 | 1.32 | Release |   | 12.49 |
| 25-0210 | 2025-05-26 | Banbury 1 | 56 | 1.42 | 13.33 | 1.388 | 1.32 | Release |   | 11.91 |
| 25-0217 | 2025-05-29 | Banbury 1 | 47 | 1.38 | 9.94 | 1.382 | 0.96 | REJECT | Short weigh on black, scrapped | 8.56 |
| 25-0224 | 2025-06-08 | Banbury 1 | 56 | 1.4 | 12.79 | 1.389 | 1.27 | Release |   | 11.39 |
| 25-0234 | 2025-06-21 | Banbury 1 | 57 | 1.37 | 13.85 | 1.379 | 1.36 | Release | Retest, first disc porous | 12.48 |
| 25-0247 | 2025-07-04 | Banbury 1 | 53 | 1.49 | 12.15 | 1.384 | 1.19 | Release |   | 10.66 |
| 25-0254 | 2025-07-17 | Banbury 1 | 56 | 1.33 | 12.8 | 1.375 | 1.28 | Release |   | 11.47 |
| 25-0269 | 2025-07-31 | Banbury 1 | 57 | 1.54 | 13.87 | 1.377 | 1.38 | Release |   | 12.33 |
| 25-0277 | 2025-08-13 | Banbury 1 | 57 | 1.39 | 13.44 | 1.377 | 1.33 | Release |   | 12.05 |
| 25-0290 | 2025-08-26 | Banbury 1 | 54 | 1.58 | 12.74 | 1.381 | 1.23 | Release |   | 11.16 |
| 25-0298 | 2025-09-08 | Banbury 1 | 54 | 1.51 | 12.79 | 1.384 | 1.26 | Release |   | 11.28 |
| L25-031 | 2025-09-17 | Lab mill | 58 | 1.45 | 14.28 | 1.382 | 1.43 | Lab use | Cure study | 12.83 |
| 25-0309 | 2025-09-21 | Banbury 1 | 55 | 1.42 | 12.79 | 1.381 | 1.28 | Release | New lot N774 | 11.37 |
| 25-0324 | 2025-10-05 | Banbury 1 | 55 | 1.49 | 12.99 | 1.372 | 1.28 | Release |   | 11.5 |
| 25-0334 | 2025-10-18 | Banbury 1 | 54 | 1.4 | 12.72 | 1.379 | 1.24 | Release |   | 11.32 |
| 25-0343 | 2025-10-31 | Banbury 1 | 54 | 1.45 | 12.69 | 1.375 | 1.23 | Release |   | 11.24 |
| 25-0356 | 2025-11-13 | Banbury 1 | 56 | 1.27 | 13.21 | 1.379 | 1.32 | Release |   | 11.94 |
| 25-0364 | 2025-11-26 | Banbury 1 | 56 | 1.43 | 13.13 | 1.374 | 1.35 | Release |   | 11.7 |
| 25-0380 | 2025-12-10 | Banbury 1 | 56 | 1.53 | 12.86 | 1.381 | 1.26 | Release |   | 11.33 |
| 26-0303 | 2026-01-08 | Banbury 1 | 55 | 1.46 | 13.07 | 1.385 | 1.28 | Release |   | 11.61 |
| 26-0307 | 2026-01-16 | Banbury 1 | 54 | 1.4 | 12.76 | 1.375 | 1.28 | Release | Remill 1 pass | 11.36 |
| 26-0312 | 2026-01-25 | Banbury 1 | 56 | 1.4 | 13.24 | 1.376 | 1.34 | Release |   | 11.84 |
| 26-0317 | 2026-02-03 | Banbury 1 | 56 | 1.44 | 13.08 | 1.381 | 1.31 | Release |   | 11.64 |
| 26-0321 | 2026-02-11 | Banbury 1 | 57 | 1.41 | 13.56 | 1.378 | 1.35 | Release |   | 12.15 |
| 26-0326 | 2026-02-20 | Banbury 1 | 56 | 1.43 | 13.43 | 1.377 | 1.33 | Release |   | 12 |
| 26-0329 | 2026-02-27 | Banbury 1 | 63 | 1.39 | 16.88 | 1.383 | 1.69 | REJECT | Cure double-dosed, scrapped | 15.49 |
| 26-0331 | 2026-03-01 | Banbury 1 | 57 | 1.45 | 13.53 | 1.377 | 1.35 | Release |   | 12.08 |
| 26-0335 | 2026-03-09 | Banbury 1 | 57 | 1.5 | 13.82 | 1.378 | 1.36 | Release | Pilot RS-1147 | 12.32 |
| 26-0340 | 2026-03-18 | Banbury 1 | 56 | 1.4 | 13.04 | 1.379 | 1.31 | Release |   | 11.64 |
| 26-0345 | 2026-03-27 | Banbury 1 | 58 | 1.49 | 14.22 | 1.384 | 1.37 | Release |   | 12.73 |
| 26-0347 | 2026-04-05 | Banbury 1 | 53 | 1.45 | 11.93 | 1.383 | 1.17 | Release | DMA pads to Bay Circuit 18 May | 10.48 |
| L26-014 | 2026-04-10 | Lab mill | 59 | 1.38 | 14.7 | 1.378 | 1.49 | Lab use | 1.2 kg. Moulded slabs and shear pads to Bay Circuit 14 Apr | 13.32 |
| 26-0350 | 2026-04-13 | Banbury 1 | 58 | 1.3 | 13.76 | 1.381 | 1.38 | Release |   | 12.46 |
| 26-0353 | 2026-04-22 | Banbury 1 | 55 | 1.33 | 12.35 | 1.382 | 1.23 | Release |   | 11.02 |
| 26-0356 | 2026-05-01 | Banbury 1 | 55 | 1.41 | 12.8 | 1.381 | 1.26 | Release |   | 11.39 |
| 26-0358 | 2026-05-09 | Banbury 1 | 55 | 1.37 | 12.69 | 1.374 | 1.2 | Release |   | 11.32 |
| 26-0361 | 2026-05-18 | Banbury 1 | 55 | 1.31 | 12.49 | 1.379 | 1.24 | Release | RS-1147 SN 0001 to 0006 | 11.18 |
| 26-0364 | 2026-05-27 | Banbury 1 | 56 | 1.4 | 13.46 | 1.382 | 1.36 | Release |   | 12.06 |
| 26-0369 | 2026-06-04 | Banbury 1 | 57 | 1.45 | 14 | 1.376 | 1.39 | Release |   | 12.55 |
| 26-0373 | 2026-06-13 | Banbury 1 | 57 | 1.45 | 13.91 | 1.379 | 1.38 | Release |   | 12.46 |
| Released batches, count | 45 |   |   |   |   |   |   |   |   |   |
| Mean M100, MPa | 1.3107 |   |   |   |   |   |   |   |   |   |
| Standard deviation, MPa | 0.0638 |   |   |   |   |   |   |   |   |   |
| Standard deviation, % of mean | 0.0487 |   |   |   |   |   |   |   |   |   |
| Factor, L26-014 to nominal (static data) | 0.8796 |   |   |   |   |   |   |   |   |   |
| Same, from MH-ML | 0.8868 |   |   |   |   |   |   |   |   |   |
| Factor, 26-0347 to nominal (DMA data) | 1.1202 |   |   |   |   |   |   |   |   |   |
| Same, from MH-ML | 1.1271 |   |   |   |   |   |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Conditioning**

| Which strain level to use |   |   |   |   |
|---|---|---|---|---|
| The springs go onto the stop early in service, so the rubber has been worked to the stop strain. Softening follows the highest strain energy seen, tracked here by peak I1 - 3. |   |   |   |   |
| Match the stop value, then use that level for each mode. Mixing in the 100% loops would make the rubber too soft; first loops would make it too stiff. |   |   |   |   |
| Peak reached | Peak strain | I1 - 3 | Ratio to stop | Use |
| Spring at the stop, shear | 0.7368 | 0.5429 | 1 | reference |
| Bay Circuit shear pieces (S10, S12, S13) | 0.75 | 0.5625 | 1.036 | Level of the relaxation and DMA data |
| Simple tension 25% | 0.25 | 0.1625 | 0.2993 |   |
| Simple tension 50% | 0.5 | 0.5833 | 1.0744 | Used |
| Simple tension 100% | 1 | 2 | 3.6837 | Not used, far past the stop |
| Planar tension 25% | 0.25 | 0.2025 | 0.373 | Used only for the level check below |
| Planar tension 50% | 0.5 | 0.6944 | 1.2791 | Used. Somewhat over-worked, see below |
| Planar tension 100% | 1 | 2.25 | 4.1441 | Not used, far past the stop |
| Equal biaxial 25% | 0.25 | 0.5346 | 0.9846 | Used |
| Equal biaxial 50% | 0.5 | 1.6975 | 3.1266 | Not used, over twice the stop level |
| Equal biaxial 100% | 1 | 5.0625 | 9.3243 | Not used, far past the stop |
| Level check: shear stress at 40% shear from planar tension, fifth ramp, MPa (batch L26-014) |   |   |   |   |
| Source | Peak shear strain | Stress at 40% shear |   |   |
| Stretch for 40% shear | 1.2198 |   |   |   |
| PT\_25 | 0.45 | 0.3568 |   |   |
| PT\_50 | 0.8333 | 0.2906 |   |   |
| Interpolated to the stop strain | 0.7368 | 0.3073 |   |   |
| Model at the same strain and ramp time |   | 0.309 |   |   |
| Difference |   | 0.0055 |   |   |
| This is why the planar playback reads about 5% high: the planar piece was worked to 83% equivalent shear, past the 74% of the stop. The spring level is held by the shear relaxation piece, which was worked to 75%. |   |   |   |   |

**Sheet: QS\_data**

| Quasi-static data used: fifth loading ramp, and first ramp for the press check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw columns are copied from BCP-26-0588\_quasistatic\_cycles.xlsx (laser or video strain). Corrected: gauge length reset to the run-in length, e = (e\_raw - e0)/(1 + e0), stress × (1 + e0). e0 is the strain at the start of cycle 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ST\_50 cycle 5 |   |   |   |   | PT\_50 cycle 5 |   |   |   |   | EB\_25 cycle 5 |   |   |   |   | PT\_50 cycle 1 |
| t, s | Strain raw, % | Stress raw, MPa | Strain, corr. | Stress corr., MPa | t, s | Strain raw, % | Stress raw, MPa | Strain, corr. | Stress corr., MPa | t, s | Strain raw, % | Stress raw, MPa | Strain, corr. | Stress corr., MPa | t, s |
| 0 | 2.165 | -0.0006 | 0 | -0.0006 | 0 | 2.357 | 0.0002 | 0 | 0.0002 | 0 | 1.175 | 0.0007 | 0 | 0.0007 | 0 |
| 0.53 | 2.71 | 0.0116 | 0.0053 | 0.0119 | 0.53 | 2.885 | 0.0145 | 0.0052 | 0.0148 | 0.34 | 1.521 | 0.0148 | 0.0034 | 0.015 | 0.56 |
| 1.06 | 3.201 | 0.0226 | 0.0101 | 0.0231 | 1.06 | 3.473 | 0.0289 | 0.0109 | 0.0296 | 0.68 | 1.914 | 0.0305 | 0.0073 | 0.0309 | 1.11 |
| 1.59 | 3.798 | 0.0339 | 0.016 | 0.0346 | 1.59 | 3.951 | 0.0439 | 0.0156 | 0.0449 | 1.03 | 2.236 | 0.0454 | 0.0105 | 0.0459 | 1.67 |
| 2.13 | 4.336 | 0.0457 | 0.0212 | 0.0467 | 2.12 | 4.507 | 0.0575 | 0.021 | 0.0589 | 1.37 | 2.578 | 0.0601 | 0.0139 | 0.0608 | 2.22 |
| 2.66 | 4.843 | 0.0566 | 0.0262 | 0.0578 | 2.65 | 5.043 | 0.072 | 0.0262 | 0.0737 | 1.71 | 2.897 | 0.0745 | 0.017 | 0.0754 | 2.78 |
| 3.19 | 5.356 | 0.0669 | 0.0312 | 0.0683 | 3.18 | 5.58 | 0.0847 | 0.0315 | 0.0867 | 2.05 | 3.24 | 0.0889 | 0.0204 | 0.0899 | 3.33 |
| 3.72 | 5.895 | 0.0788 | 0.0365 | 0.0805 | 3.71 | 6.092 | 0.0992 | 0.0365 | 0.1015 | 2.39 | 3.593 | 0.103 | 0.0239 | 0.1042 | 3.89 |
| 4.25 | 6.448 | 0.0893 | 0.0419 | 0.0912 | 4.24 | 6.61 | 0.1122 | 0.0416 | 0.1148 | 2.73 | 3.982 | 0.1172 | 0.0277 | 0.1186 | 4.44 |
| 4.78 | 6.994 | 0.1003 | 0.0473 | 0.1025 | 4.77 | 7.179 | 0.126 | 0.0471 | 0.129 | 3.07 | 4.248 | 0.1299 | 0.0304 | 0.1314 | 5 |
| 5.31 | 7.512 | 0.1109 | 0.0523 | 0.1133 | 5.3 | 7.701 | 0.1376 | 0.0522 | 0.1408 | 3.41 | 4.611 | 0.143 | 0.034 | 0.1447 | 5.56 |
| 5.85 | 8.056 | 0.1198 | 0.0577 | 0.1224 | 5.83 | 8.265 | 0.151 | 0.0577 | 0.1546 | 3.75 | 4.941 | 0.157 | 0.0372 | 0.1588 | 6.11 |
| 6.38 | 8.584 | 0.1313 | 0.0628 | 0.1341 | 6.36 | 8.791 | 0.1649 | 0.0629 | 0.1688 | 4.09 | 5.328 | 0.1705 | 0.041 | 0.1725 | 6.67 |
| 6.91 | 9.185 | 0.1423 | 0.0687 | 0.1454 | 6.89 | 9.286 | 0.177 | 0.0677 | 0.1812 | 4.43 | 5.699 | 0.1832 | 0.0447 | 0.1854 | 7.22 |
| 7.44 | 9.654 | 0.1516 | 0.0733 | 0.1549 | 7.42 | 9.824 | 0.1887 | 0.073 | 0.1931 | 4.77 | 6.017 | 0.1948 | 0.0479 | 0.1971 | 7.78 |
| 7.97 | 10.24 | 0.1619 | 0.079 | 0.1654 | 7.95 | 10.381 | 0.2005 | 0.0784 | 0.2052 | 5.11 | 6.368 | 0.2083 | 0.0513 | 0.2107 | 8.33 |
| 8.5 | 10.764 | 0.1727 | 0.0842 | 0.1764 | 8.48 | 10.911 | 0.2131 | 0.0836 | 0.2181 | 5.45 | 6.689 | 0.2194 | 0.0545 | 0.222 | 8.89 |
| 9.04 | 11.276 | 0.1813 | 0.0892 | 0.1852 | 9 | 11.437 | 0.2254 | 0.0887 | 0.2307 | 5.79 | 7.016 | 0.2326 | 0.0577 | 0.2353 | 9.44 |
| 9.57 | 11.825 | 0.1909 | 0.0946 | 0.195 | 9.53 | 12.031 | 0.2351 | 0.0945 | 0.2406 | 6.13 | 7.395 | 0.2429 | 0.0615 | 0.2458 | 10 |
| 10.1 | 12.358 | 0.2017 | 0.0998 | 0.2061 | 10.06 | 12.53 | 0.248 | 0.0994 | 0.2538 | 6.47 | 7.703 | 0.255 | 0.0645 | 0.258 | 10.56 |
| 10.63 | 12.902 | 0.2094 | 0.1051 | 0.2139 | 10.59 | 13.035 | 0.2579 | 0.1043 | 0.264 | 6.81 | 8.082 | 0.2663 | 0.0683 | 0.2694 | 11.11 |
| 11.16 | 13.445 | 0.2196 | 0.1104 | 0.2244 | 11.12 | 13.576 | 0.2707 | 0.1096 | 0.2771 | 7.15 | 8.429 | 0.2786 | 0.0717 | 0.2819 | 11.67 |
| 11.69 | 13.988 | 0.2278 | 0.1157 | 0.2327 | 11.65 | 14.129 | 0.2792 | 0.115 | 0.2858 | 7.49 | 8.773 | 0.2898 | 0.0751 | 0.2932 | 12.22 |
| 12.23 | 14.554 | 0.2382 | 0.1213 | 0.2434 | 12.18 | 14.646 | 0.2905 | 0.1201 | 0.2973 | 7.83 | 9.105 | 0.3013 | 0.0784 | 0.3048 | 12.78 |
| 12.76 | 15.065 | 0.248 | 0.1263 | 0.2534 | 12.71 | 15.195 | 0.3009 | 0.1254 | 0.308 | 8.17 | 9.456 | 0.3097 | 0.0818 | 0.3133 | 13.33 |
| 13.29 | 15.594 | 0.2567 | 0.1314 | 0.2623 | 13.24 | 15.712 | 0.3118 | 0.1305 | 0.3191 | 8.51 | 9.802 | 0.321 | 0.0853 | 0.3248 | 13.89 |
| 13.82 | 16.117 | 0.2658 | 0.1366 | 0.2716 | 13.77 | 16.269 | 0.3223 | 0.1359 | 0.3299 | 8.85 | 10.135 | 0.3305 | 0.0886 | 0.3344 | 14.44 |
| 14.35 | 16.66 | 0.2749 | 0.1419 | 0.2809 | 14.3 | 16.828 | 0.3299 | 0.1414 | 0.3377 | 9.19 | 10.518 | 0.3426 | 0.0923 | 0.3466 | 15 |
| 14.88 | 17.22 | 0.2824 | 0.1474 | 0.2885 | 14.83 | 17.366 | 0.3427 | 0.1466 | 0.3508 | 9.53 | 10.859 | 0.354 | 0.0957 | 0.3582 | 15.56 |
| 15.42 | 17.753 | 0.2913 | 0.1526 | 0.2976 | 15.36 | 17.824 | 0.354 | 0.1511 | 0.3623 | 9.87 | 11.223 | 0.3639 | 0.0993 | 0.3682 | 16.11 |
| 15.95 | 18.296 | 0.3028 | 0.1579 | 0.3094 | 15.89 | 18.389 | 0.3613 | 0.1566 | 0.3698 | 10.21 | 11.507 | 0.3765 | 0.1021 | 0.3809 | 16.67 |
| 16.48 | 18.81 | 0.3102 | 0.1629 | 0.3169 | 16.42 | 18.923 | 0.3732 | 0.1618 | 0.382 | 10.55 | 11.847 | 0.3829 | 0.1055 | 0.3874 | 17.22 |
| 17.01 | 19.389 | 0.3167 | 0.1686 | 0.3236 | 16.95 | 19.496 | 0.383 | 0.1674 | 0.392 | 10.9 | 12.227 | 0.3931 | 0.1092 | 0.3977 | 17.78 |
| 17.54 | 19.894 | 0.3269 | 0.1735 | 0.334 | 17.48 | 20.024 | 0.3907 | 0.1726 | 0.3999 | 11.24 | 12.586 | 0.4046 | 0.1128 | 0.4094 | 18.33 |
| 18.07 | 20.409 | 0.3359 | 0.1786 | 0.3432 | 18 | 20.566 | 0.4035 | 0.1779 | 0.413 | 11.58 | 12.86 | 0.4151 | 0.1155 | 0.42 | 18.89 |
| 18.6 | 20.936 | 0.3449 | 0.1837 | 0.3524 | 18.53 | 21.068 | 0.4107 | 0.1828 | 0.4204 | 11.92 | 13.287 | 0.4239 | 0.1197 | 0.4289 | 19.44 |
| 19.14 | 21.527 | 0.3529 | 0.1895 | 0.3605 | 19.06 | 21.615 | 0.4212 | 0.1881 | 0.4311 | 12.26 | 13.59 | 0.4341 | 0.1227 | 0.4392 | 20 |
| 19.67 | 22.065 | 0.3622 | 0.1948 | 0.37 | 19.59 | 22.119 | 0.429 | 0.1931 | 0.4391 | 12.6 | 13.904 | 0.4453 | 0.1258 | 0.4505 | 20.56 |
| 20.2 | 22.582 | 0.3699 | 0.1998 | 0.3779 | 20.12 | 22.718 | 0.4395 | 0.1989 | 0.4499 | 12.94 | 14.287 | 0.4544 | 0.1296 | 0.4597 | 21.11 |
| 20.73 | 23.121 | 0.3764 | 0.2051 | 0.3845 | 20.65 | 23.203 | 0.4474 | 0.2037 | 0.4579 | 13.28 | 14.636 | 0.4622 | 0.133 | 0.4676 | 21.67 |
| 21.26 | 23.655 | 0.3852 | 0.2103 | 0.3935 | 21.18 | 23.781 | 0.4558 | 0.2093 | 0.4665 | 13.62 | 14.969 | 0.4716 | 0.1363 | 0.4771 | 22.22 |
| 21.79 | 24.183 | 0.3931 | 0.2155 | 0.4016 | 21.71 | 24.315 | 0.4651 | 0.2145 | 0.4761 | 13.96 | 15.362 | 0.4819 | 0.1402 | 0.4876 | 22.78 |
| 22.33 | 24.736 | 0.403 | 0.2209 | 0.4117 | 22.24 | 24.828 | 0.4742 | 0.2195 | 0.4854 | 14.3 | 15.695 | 0.4919 | 0.1435 | 0.4977 | 23.33 |
| 22.86 | 25.291 | 0.4104 | 0.2264 | 0.4193 | 22.77 | 25.374 | 0.4841 | 0.2249 | 0.4955 | 14.64 | 16.024 | 0.4996 | 0.1468 | 0.5055 | 23.89 |
| 23.39 | 25.777 | 0.419 | 0.2311 | 0.4281 | 23.3 | 25.912 | 0.4935 | 0.2301 | 0.5051 | 14.98 | 16.388 | 0.5092 | 0.1504 | 0.5152 | 24.44 |
| 23.92 | 26.361 | 0.4275 | 0.2368 | 0.4368 | 23.83 | 26.455 | 0.5016 | 0.2354 | 0.5134 | 15.32 | 16.725 | 0.5207 | 0.1537 | 0.5268 | 25 |
| 24.45 | 26.879 | 0.4352 | 0.2419 | 0.4446 | 24.36 | 26.967 | 0.5116 | 0.2404 | 0.5237 | 15.66 | 17.033 | 0.5289 | 0.1567 | 0.5351 | 25.56 |
| 24.98 | 27.432 | 0.4403 | 0.2473 | 0.4498 | 24.89 | 27.515 | 0.5188 | 0.2458 | 0.531 | 16 | 17.412 | 0.5383 | 0.1605 | 0.5446 | 26.11 |
| 25.52 | 27.973 | 0.4518 | 0.2526 | 0.4616 | 25.42 | 28.072 | 0.5279 | 0.2512 | 0.5403 | 16.34 | 17.752 | 0.5463 | 0.1638 | 0.5527 | 26.67 |
| 26.05 | 28.493 | 0.4607 | 0.2577 | 0.4707 | 25.95 | 28.596 | 0.536 | 0.2563 | 0.5486 | 16.68 | 18.121 | 0.5573 | 0.1675 | 0.5638 | 27.22 |
| 26.58 | 29.033 | 0.4675 | 0.263 | 0.4776 | 26.48 | 29.151 | 0.5459 | 0.2618 | 0.5588 | 17.02 | 18.403 | 0.5707 | 0.1703 | 0.5774 | 27.78 |
| 27.11 | 29.565 | 0.478 | 0.2682 | 0.4883 | 27 | 29.637 | 0.5541 | 0.2665 | 0.5672 | 17.36 | 18.759 | 0.5773 | 0.1738 | 0.5841 | 28.33 |
| 27.64 | 30.085 | 0.485 | 0.2733 | 0.4955 | 27.53 | 30.185 | 0.5632 | 0.2719 | 0.5765 | 17.7 | 19.142 | 0.5875 | 0.1776 | 0.5944 | 28.89 |
| 28.17 | 30.672 | 0.4904 | 0.279 | 0.501 | 28.06 | 30.701 | 0.5697 | 0.2769 | 0.5831 | 18.04 | 19.456 | 0.5971 | 0.1807 | 0.6041 | 29.44 |
| 28.71 | 31.221 | 0.4991 | 0.2844 | 0.5099 | 28.59 | 31.267 | 0.5794 | 0.2824 | 0.5931 | 18.38 | 19.809 | 0.6067 | 0.1842 | 0.6138 | 30 |
| 29.24 | 31.715 | 0.5072 | 0.2892 | 0.5182 | 29.12 | 31.822 | 0.588 | 0.2879 | 0.6019 | 18.72 | 20.142 | 0.6171 | 0.1875 | 0.6244 | 30.56 |

… (34 more rows and more columns in the original file)

**Sheet: Fit**

| Choice of static model |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Candidates fitted to the same three run-in ramps plus the shear relaxation level. Fitted outside the workbook (least squares on relative stress error, with relaxation during the ramp); results pasted as values. |   |   |   |   |   |   |
| Errors are mean / largest over 5% strain. Constants are for the test batch L26-014, instantaneous. The chosen set is then × batch factor × (1 - sum g) to give the long-term constants in the file. |   |   |   |   |   |   |
| Model | Constants, MPa | Simple tension 50% | Planar 50% | Biaxial 25% | Shear level, S10 | Comment |
| Yeoh, two terms (used) | C10 0.4280, C20 0.0436 | +2.1% / 3.6% | +5.3% / 6.8% | -1.1% / 4.7% | -0.8% | Simplest set that holds all modes. Always stable. |
| Yeoh, three terms | C10 0.4167, C20 0.0998, C30 -0.0722 | +1.6% / 3.9% | +4.4% / 7.5% | -1.4% / 6.3% | -0.5% | No real gain, and a negative C30 bends the curve over at high strain. |
| Mooney-Rivlin | C10 0.4115, C01 0.0312 | +0.0% / 9.2% | +3.7% / 9.8% | +0.1% / 7.0% | -0.6% | Misses the upturn in the run-in curves. |
| Neo-Hookean | C10 0.4428 | +1.5% / 7.0% | +3.7% / 9.8% | -2.0% / 10.3% | -0.6% | Misses the shape. |
| Ogden, two terms | mu1 0.6843, a1 3.0252, mu2 0.1716, a2 -2.8509 | +0.9% / 3.1% | +5.1% / 6.7% | +0.6% / 1.7% | -0.8% | Similar or slightly better in biaxial, not in planar. More constants than the data need. |
| Chain from fit to file |   |   |   |   |   |   |
|   | C10, MPa | C20, MPa |   |   |   |   |
| Fit, batch L26-014, instantaneous | 0.428 | 0.0436 |   |   |   |   |
| × batch factor | 0.3765 | 0.0383 |   |   |   |   |
| × (1 - sum g), long term | 0.2359 | 0.024 |   |   |   |   |
| In the file | 0.2359 | 0.024 |   |   |   |   |
| Difference | 0 | -0.0001 |   |   |   |   |
| Both constants are positive, so the model is stable at every strain in every mode. |   |   |   |   |   |   |

… (5 more sheets in the original file: Relaxation, Volumetric, DMA, Creep, Solid\_mesh)
