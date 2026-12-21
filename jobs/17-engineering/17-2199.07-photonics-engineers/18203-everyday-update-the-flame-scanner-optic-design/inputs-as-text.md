# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DH-117\_Design\_History\_Issue3\_RevA-C.docx

[Open the file](inputs/DH-117_Design_History_Issue3_RevA-C.docx) · Word document, 147 KB

FS-117 flame scanner front optic, Revisions A to C

| **Product**          | FS-117 front optic: window, lens, barrel and fiber bundle that view a burner flame and feed a remote silicon detector head |
|----------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Customer**         | Guyandotte Burner & Controls, Huntington, WV (supply agreement SA-14)                                                      |
| **Current revision** | C, released 2021-11-12                                                                                                     |
| **This issue**       | Issue 3, 2022-02-18. Unit counts as of 2022-02-18                                                                          |
| **Prepared by**      | D. Bowman                                                                                                                  |
| **Checked by**       | L. Papadakis, 2022-02-18                                                                                                   |

#### 1. Issue record

| **Issue** | **Date**   | **Covers**                                       | **Prepared** | **Checked**  |
|-----------|------------|--------------------------------------------------|--------------|--------------|
| 1         | 2018-10-12 | Rev A                                            | D. Bowman    | L. Papadakis |
| 2         | 2020-03-27 | Rev B added. OI-1 raised                         | D. Bowman    | L. Papadakis |
| 3         | 2022-02-18 | Rev C added. OI-1 rewritten, OI-2 to OI-4 raised | D. Bowman    | L. Papadakis |

#### 2. Requirements in force

“Set at” is the revision where the present wording took effect. When an ECN changes a requirement, the new value goes here and the old one is kept in the last column.

| **No.** | **Requirement**                             | **Value**                       | **Set at** | **Earlier values**             |
|---------|---------------------------------------------|---------------------------------|------------|--------------------------------|
| R1      | Working band                                | 0.600 to 1.100 µm               | A          | —                              |
| R2      | Field of view, full angle at half signal    | 6.0° ± 0.5°                     | A          | —                              |
| R3      | Clear aperture                              | Ø11.0 mm min.                   | A          | —                              |
| R4      | Throughput of window and lenses at 0.850 µm | 0.70 min.                       | C          | 0.85 min. (A and B, no window) |
| R5      | Front-end temperature, continuous           | 315 °C max.                     | A          | —                              |
| R6      | First optical surface to bundle face        | 36 mm max.                      | A          | —                              |
| R7      | Cone at bundle                              | Image NA below bundle NA (0.55) | A          | —                              |

#### 3. How this record is kept

- One entry per released revision, in order. Entries are not rewritten once issued. Trial iterations that were not released are mentioned under “Alternatives looked at” in the entry they led to.

- Every entry has the same parts: release details, reason, what changed, alternatives, layout, prescription, calculated and measured results, interchangeability.

- Calculated values come from the release lens file. Lengths are in mm. Primary wavelength is 0.850 µm. Object at infinity, entrance pupil Ø11.0.

- EFL and back focal distance (BFD) are paraxial. BFD is from the rear vertex of the last lens. Bundle distance is the last thickness in the lens file, also from the rear vertex of the last lens, and is set for the smallest on-axis RMS spot, rounded to 0.05. It is shorter than the paraxial BFD because of spherical aberration.

- f/number = EFL / 11.0. Image NA = 5.5 / EFL. Field of view = 2·arctan(bundle active diameter / (2·EFL)). All at 0.850 µm.

- RMS spot radius is on axis at 0.850 µm, at the bundle distance, by real ray trace with the pupil evenly filled.

- Calculated throughput is the product of (1 − R) over all window and lens faces at 0.850 µm, at normal incidence, with no absorption and no multiple reflections. R is Fresnel for bare faces and the ECN value for coated faces.

- Measured throughput = (with optic − blocked) / (straight through − blocked), given as the mean and range of five first articles. Measured field of view is the full width at half of the peak signal after taking off the blocked reading, interpolated between steps, on one first article.

Table 3-1. Refractive index used

| **Glass**                         | **0.600 µm** | **0.850 µm** | **1.100 µm** | **Source**        |
|-----------------------------------|--------------|--------------|--------------|-------------------|
| N-BK7                             | 1.51629      | 1.50984      | 1.50617      | Schott data sheet |
| Fused silica (F_SILICA)           | 1.45804      | 1.45250      | 1.44920      | Malitson 1965     |
| Sapphire, ordinary ray (SAPPHIRE) | 1.76750      | 1.75887      | 1.75384      | Malitson 1962     |

#### 4. Revision entries

##### 4.1 Revision A: first release

| **Released**       | 2018-10-05 (first release, no ECN) |
|--------------------|------------------------------------|
| **Lens file**      | FS117_A4.zmx                       |
| **Drawing set**    | 117-000 Rev A                      |
| **Replaces**       | —                                  |
| **Built as Rev A** | 117-001 to 117-016                 |

###### Reason

Customer needed a fiber-coupled front end for pulverized-coal burner scanners so the electronics could sit away from the burner front. A 6° view was chosen to see one burner and not its neighbor.

###### What changed

- First release. One N-BK7 plano-convex lens, R 15.50, convex toward the flame, in barrel 117-101.

- Borosilicate bundle 117-401, Ø3.2 mm active, NA 0.55.

###### Alternatives looked at

Iterations A1 to A3 were biconvex and reversed plano-convex forms. Convex side toward the flame gave the smallest spot for a single spherical lens at an object at infinity, and left a flat rear face to seat the spacer tube.

(picture)

Figure 4-1. Rev A layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-1a. Rev A prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                 |
|-------------|------------|---------------|--------------|-------|--------------------------|
| 1           | 15.50      | 3.50          | N-BK7        | 12.70 | Lens 117-201, bare, stop |
| 2           | Plano      | 27.30         | Air          | 12.70 |                          |
| 3           | Plano      | —             | Bundle face  | 3.20  | Bundle 117-401, NA 0.55  |

Table 4-1b. Rev A results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 30.02 / 30.40 / 30.62 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 27.71 / 28.08 / 28.30 | —                             |
| Bundle distance                 | 27.30                 | 27.28 (best focus, mean of 5) |
| f/number, image NA              | f/2.76, 0.181         | —                             |
| Field of view, full angle       | 6.03°                 | 6.1°                          |
| RMS spot radius, on axis        | 36 µm                 | —                             |
| Throughput at 0.850 µm          | 0.919                 | 0.912 (0.908 to 0.916, n = 5) |
| First surface to bundle face    | 30.80                 | —                             |

###### Interchangeability

First release. Thread and outside size set here are held for all later revisions.

##### 4.2 Revision B: fused silica lens

| **Released**       | 2020-03-13, ECN-0019 |
|--------------------|----------------------|
| **Lens file**      | FS117_B1.zmx         |
| **Drawing set**    | 117-000 Rev B        |
| **Replaces**       | Rev A                |
| **Built as Rev B** | 117-017 to 117-034   |

###### Reason

Nine of sixteen Rev A lenses at Poca Bend U1 cracked over the 2019-20 winter (RMA-009). The cracks started at the edge after purge-air trips, when the hot lens was hit by cold air. N-BK7 expands at about 7 ppm/K, fused silica at about 0.5 ppm/K.

###### What changed

- Lens material changed from N-BK7 to fused silica. Same R 15.50 and thickness, so the existing polishing tools could be used (117-201 to 117-202).

- Focus is longer because of the lower index. Spacer tube lengthened from 27.30 to 31.00 (117-311 to 117-312).

###### Alternatives looked at

A new radius to hold the 6° view was costed and put off, because replacements were needed before the spring run. N-BK7 in a softer mount was rejected because it did not address the thermal shock.

(picture)

Figure 4-2. Rev B layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-2a. Rev B prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                 |
|-------------|------------|---------------|--------------|-------|--------------------------|
| 1           | 15.50      | 3.50          | Fused silica | 12.70 | Lens 117-202, bare, stop |
| 2           | Plano      | 31.00         | Air          | 12.70 |                          |
| 3           | Plano      | —             | Bundle face  | 3.20  | Bundle 117-401, NA 0.55  |

Table 4-2b. Rev B results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 33.84 / 34.25 / 34.51 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 31.44 / 31.84 / 32.09 | —                             |
| Bundle distance                 | 31.00                 | 31.04 (best focus, mean of 5) |
| f/number, image NA              | f/3.11, 0.161         | —                             |
| Field of view, full angle       | 5.35°                 | 5.4°                          |
| RMS spot radius, on axis        | 36 µm                 | —                             |
| Throughput at 0.850 µm          | 0.933                 | 0.926 (0.922 to 0.929, n = 5) |
| First surface to bundle face    | 34.50                 | —                             |

The field of view is narrower than R2 allows (5.5° minimum). The customer accepted this for Rev B by email on 2020-03-11. Carried as OI-1.

###### Interchangeability

Complete Rev B assembly replaces Rev A. Lens and spacer tube must be changed as a pair. 117-201 is withdrawn and must not be used as a spare.

##### 4.3 Revision C: sapphire window, view restored

| **Released**       | 2021-11-12, ECN-0027                   |
|--------------------|----------------------------------------|
| **Lens file**      | FS117_C2.zmx                           |
| **Drawing set**    | 117-000 Rev C                          |
| **Replaces**       | Rev B                                  |
| **Built as Rev C** | 117-035 onward (117-048 at this issue) |

###### Reason

Fly ash was pitting the front lens face at Sandlick U3. The change was also used to bring the view back to 6°.

###### What changed

- Uncoated sapphire window 117-150, 1.5 mm thick, added 2.0 mm ahead of the lens, with graphite seal 117-160. It sits in collimated light, so it does not move the focus.

- Lens radius changed from 15.50 to 13.75 to restore the 6° view (117-202 to 117-203). Spacer tube changed from 31.00 to 27.00 (117-312 to 117-313).

- Barrel 117-102 replaces 117-101. It has a window seat at the nose.

- R4 lowered from 0.85 to 0.70 with customer agreement, to allow for the loss at the two sapphire faces.

###### Alternatives looked at

C1 used a fused silica window. It passes more light but is softer than the quartz in the ash, so it would have pitted like the lens. AR coating on the sapphire was ruled out because no coater would stand behind it in ash.

(picture)

Figure 4-3. Rev C layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-3a. Rev C prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                   |
|-------------|------------|---------------|--------------|-------|----------------------------|
| 1           | Plano      | 1.50          | Sapphire     | 12.70 | Window 117-150, bare, stop |
| 2           | Plano      | 2.00          | Air          | 12.70 |                            |
| 3           | 13.75      | 3.50          | Fused silica | 12.70 | Lens 117-203, bare         |
| 4           | Plano      | 27.00         | Air          | 12.70 |                            |
| 5           | Plano      | —             | Bundle face  | 3.20  | Bundle 117-401, NA 0.55    |

Table 4-3b. Rev C results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 30.02 / 30.39 / 30.61 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 27.62 / 27.98 / 28.19 | —                             |
| Bundle distance                 | 27.00                 | 27.03 (best focus, mean of 5) |
| f/number, image NA              | f/2.76, 0.181         | —                             |
| Field of view, full angle       | 6.03°                 | 6.0°                          |
| RMS spot radius, on axis        | 46 µm                 | —                             |
| Throughput at 0.850 µm          | 0.797                 | 0.790 (0.786 to 0.795, n = 5) |
| First surface to bundle face    | 34.00                 | —                             |

###### Interchangeability

Complete Rev C assembly replaces Rev A or B on the same bundle. Lenses 117-202 and 117-203 are not interchangeable. Rev A and B units cannot be converted to C because barrel 117-101 has no window seat.

#### 5. Side-by-side comparison

Table 5-1. Design values by revision (calculated, 0.850 µm unless stated)

|                                          | **Rev A**    | **Rev B**           | **Rev C**           |
|------------------------------------------|--------------|---------------------|---------------------|
| **Released**                             | 2018-10-05   | 2020-03-13          | 2021-11-12          |
| **Change notice**                        | —            | ECN-0019            | ECN-0027            |
| **Lens form**                            | 1 PCX, N-BK7 | 1 PCX, fused silica | 1 PCX, fused silica |
| **Lens radius**                          | 15.50        | 15.50               | 13.75               |
| **Window**                               | None         | None                | Sapphire, 1.5       |
| **Lens coating**                         | None         | None                | None                |
| **Bundle Ø / NA**                        | 3.2 / 0.55   | 3.2 / 0.55          | 3.2 / 0.55          |
| **EFL**                                  | 30.40        | 34.25               | 30.39               |
| **BFD**                                  | 28.08        | 31.84               | 27.98               |
| **Bundle distance**                      | 27.30        | 31.00               | 27.00               |
| **Focal shift, 0.600 to 1.100 µm (BFD)** | 0.59         | 0.65                | 0.58                |
| **f/number**                             | 2.76         | 3.11                | 2.76                |
| **Image NA**                             | 0.181        | 0.161               | 0.181               |
| **Field of view, calculated**            | 6.03°        | 5.35°               | 6.03°               |
| **Field of view, measured**              | 6.1°         | 5.4°                | 6.0°                |
| **RMS spot radius**                      | 36 µm        | 36 µm               | 46 µm               |
| **Throughput, calculated**               | 0.919        | 0.933               | 0.797               |
| **Throughput, measured**                 | 0.912        | 0.926               | 0.790               |
| **Temperature limit**                    | 315 °C       | 315 °C              | 315 °C              |

#### 6. Parts by revision

Table 6-1. Part numbers

| **Part**                  | **Rev A**       | **Rev B**       | **Rev C**       |
|---------------------------|-----------------|-----------------|-----------------|
| **Barrel**                | 117-101         | 117-101         | 117-102         |
| **Window**                | —               | —               | 117-150         |
| **Window seal, graphite** | —               | —               | 117-160         |
| **Front lens**            | 117-201         | 117-202         | 117-203         |
| **Spacer tube (length)**  | 117-311 (27.30) | 117-312 (31.00) | 117-313 (27.00) |
| **Retaining ring**        | 117-251         | 117-251         | 117-251         |
| **Fiber bundle**          | 117-401         | 117-401         | 117-401         |

Table 6-2. What replaces what

| **Installed unit** | **Complete unit that can go in its place** | **Bench conversion** |
|--------------------|--------------------------------------------|----------------------|
| Rev A              | B, C                                       | None                 |
| Rev B              | C                                          | None                 |
| Rev C              | —                                          | —                    |

#### 7. Units built and where they are

From the build log and RMA sheet, as of 2022-02-18. Serial numbers stay with a unit for life.

Table 7-1. Count by revision

| **Revision** | **Built** | **Converted in** | **Converted out** | **Scrapped** | **Now at this revision** |
|--------------|-----------|------------------|-------------------|--------------|--------------------------|
| A            | 16        | 0                | 0                 | 9            | 7                        |
| B            | 18        | 0                | 0                 | 0            | 18                       |
| C            | 14        | 0                | 0                 | 0            | 14                       |
| Total        | 48        | 0                | 0                 | 9            | 39                       |

Table 7-2. Where they are

| **Location**           | **Revision** | **Qty** | **Serials (117-)**              |
|------------------------|--------------|---------|---------------------------------|
| Poca Bend U1           | A            | 7       | 001–002, 005–006, 010, 013, 016 |
| Poca Bend U1           | B            | 9       | 017–025                         |
| Sandlick U3            | B            | 9       | 026–034                         |
| Coalbrook Blr 2        | C            | 12      | 035–046                         |
| GBC spares, Huntington | C            | 2       | 047–048                         |
| Total                  |              | 39      |                                 |

#### 8. Open items

| **No.** | **Raised at** | **Item**                                                                                                                                  | **Status**                             |
|---------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|

… (the rest is in the original file)

## FS117\_D3.zmx

[Open the file](inputs/FS117_D3.zmx) · ZMX file, 2 KB

```
VERS 131028 42 34002
MODE SEQ
NAME FS-117 Front Optic Rev D3
NOTE 0 Rev D release file (iteration 3). ECN-0038.
NOTE 0 Two identical PCX, both convex to the flame. Uncoated.
UNIT MM X W X CM MR CPMM
ENPD 1.1E+1
ENVD 2.0E+1 1 0
GFAC 0 0
GCAT SCHOTT MISC
RAIM 0 0 1 1 0 0 0 0 0
PUSH 0 0 0 0 0 0
SDMA 0 1 0
FTYP 0 0 2 3 0 0 0
ROPD 2
PICB 1
XFLN 0 0 0 0 0 0 0 0 0 0 0 0
YFLN 0 4.403 0 0 0 0 0 0 0 0 0 0
FWGN 1 1 1 1 1 1 1 1 1 1 1 1
WAVM 1 0.6 1
WAVM 2 0.85 1
WAVM 3 1.1 1
PWAV 2
POLS 1 0 1 0 0 1 0
GLRS 1 0
SURF 0
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ INFINITY
  DIAM 0 0 0 0 1 ""
SURF 1
  STOP
  COMM Window 117-150
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 1.5
  GLAS SAPPHIRE 0 0 1.768170 72.2400 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 2
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 2.0
  DIAM 6.35 1 0 0 1 ""
SURF 3
  COMM L1 117-204
  TYPE STANDARD
  CURV 5.5555555555555552E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 4
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 1.0
  DIAM 6.35 1 0 0 1 ""
SURF 5
  COMM L2 117-204
  TYPE STANDARD
  CURV 5.5555555555555552E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 6
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 16.2
  DIAM 6.35 1 0 0 1 ""
SURF 7
  COMM Bundle face 117-401
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ 0
  DIAM 1.6 1 0 0 1 ""
TOL TOFF   0   0              0              0   0 0 0 0
```

## FS117\_E1.zmx

[Open the file](inputs/FS117_E1.zmx) · ZMX file, 2 KB

```
VERS 131028 42 34002
MODE SEQ
NAME FS-117 Front Optic Rev E1
NOTE 0 Rev E release file (iteration 1). ECN-0045.
NOTE 0 Same form as D. BBAR on all four lens surfaces, ring 2.0.
NOTE 0 Coating not modelled here, see ECN.
UNIT MM X W X CM MR CPMM
ENPD 1.1E+1
ENVD 2.0E+1 1 0
GFAC 0 0
GCAT SCHOTT MISC
RAIM 0 0 1 1 0 0 0 0 0
PUSH 0 0 0 0 0 0
SDMA 0 1 0
FTYP 0 0 2 3 0 0 0
ROPD 2
PICB 1
XFLN 0 0 0 0 0 0 0 0 0 0 0 0
YFLN 0 4.345 0 0 0 0 0 0 0 0 0 0
FWGN 1 1 1 1 1 1 1 1 1 1 1 1
WAVM 1 0.6 1
WAVM 2 0.85 1
WAVM 3 1.1 1
PWAV 2
POLS 1 0 1 0 0 1 0
GLRS 1 0
SURF 0
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ INFINITY
  DIAM 0 0 0 0 1 ""
SURF 1
  STOP
  COMM Window 117-150
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 1.5
  GLAS SAPPHIRE 0 0 1.768170 72.2400 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 2
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 2.0
  DIAM 6.35 1 0 0 1 ""
SURF 3
  COMM L1 117-205 BBAR
  TYPE STANDARD
  CURV 5.5555555555555552E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 4
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 2.0
  DIAM 6.35 1 0 0 1 ""
SURF 5
  COMM L2 117-205 BBAR
  TYPE STANDARD
  CURV 5.5555555555555552E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 6
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 15.9
  DIAM 6.35 1 0 0 1 ""
SURF 7
  COMM Bundle face 117-401
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ 0
  DIAM 1.6 1 0 0 1 ""
TOL TOFF   0   0              0              0   0 0 0 0
```

## FS117\_ECNs\_0038\_0045\_0057.pdf

[Open the file](inputs/FS117_ECNs_0038_0045_0057.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Form TO-07
ECN file, FS-117, sheet 1 of 3
Twomile Optical, LLC  ·  Charleston, WV
Engineering Change Notice   ECN-0038
Product
FS-117 flame scanner front optic
Change
Rev C to Rev D
Raised
2022-12-16, D. Bowman
OK for first articles
2023-03-10
Released
2023-05-12
Customer agreement
S. Munoz by email, 2022-12-20
Lens file
FS117_D3.zmx
Drawing set
117-000 Rev D (S. Kelley)
Reason
Low-NOx burner retrofits lift the flame off the nozzle at low load. The 6° view misses it and the scanner drops out. Customer
wants about 9° through the same burner-front opening and on the same bundle.
Change
1. Single front lens replaced by two identical fused silica plano-convex lenses, R 18.0, center thickness 3.5, Ø12.7, both
convex toward the flame.
2. Lens separating ring 117-261, 1.0 mm, added between them.
3. Spacer tube shortened to suit the new focus. Tube length is the lens-to-bundle distance in the lens file.
4. Window, seal, barrel, retaining ring and bundle not changed. Lenses uncoated.
Parts
Item
Old
New
Qty per unit
Old stock
Front lens
117-203
117-204
2
Keep stock for Rev C repairs
Separating ring 1.0 mm
(none)
117-261
1
New
Spacer tube
117-313, 27.00 mm
117-314, 16.20 mm
1
Keep stock for Rev C repairs
Requirements changed
Requirement
Was
Now
R2 field of view
6.0° ± 0.5°
9.0° ± 0.5°
Interchangeability
Complete Rev D assembly replaces a Rev A, B or C assembly on the same bundle and guide pipe. View is wider, so check
burner-to-burner pickup. Rev C can be converted to D on the bench with two 117-204, ring 117-261 and tube 117-314. Rev A
and B cannot (no window seat in barrel 117-101). 117-203 and 117-204 are not interchangeable.
Verification
Five first articles: throughput and best focus on all, angle sweep on one.
Approvals
Name
For
Date
D. Bowman
Design
2023-05-12
S. Kelley
Drawings
2023-05-11
L. Papadakis
Document control
2023-05-12

--- page 2 of 3 ---
Form TO-07
ECN file, FS-117, sheet 2 of 3
Twomile Optical, LLC  ·  Charleston, WV
Engineering Change Notice   ECN-0045
Product
FS-117 flame scanner front optic
Change
Rev D to Rev E
Raised
2024-06-14, A. Harris
OK for first articles
2024-06-28
Released
2024-08-30
Customer agreement
S. Munoz by email, 2024-06-18
Lens file
FS117_E1.zmx
Drawing set
117-000 Rev E (S. Kelley)
Reason
Customer wants more signal on dim, biomass-blend flames at low load (Poca Bend U2). About a quarter of the light is lost at
bare surfaces. Separately, the 1.0 mm ring cocks in the bore at assembly and has caused rework.
Change
1. Broadband AR coating, hard oxide, 600–1100 nm, on all four lens faces. Average reflectance 0.5% per face; use 0.5% per
face for calculated throughput. Coater rates it to 500 °C.
2. Lens form not changed (R 18.0, 3.5 thick, fused silica). New part number because of the coating.
3. Separating ring 1.0 mm replaced by 2.0 mm.
4. Spacer tube changed to suit.
5. Window stays uncoated sapphire. Barrel, seal, retaining ring and bundle not changed.
Parts
Item
Old
New
Qty per unit
Old stock
Front lens
117-204
117-205
2
Use up 117-204 on Rev D repairs
Separating ring
117-261, 1.0 mm
117-262, 2.0 mm
1
Scrap 117-261 except 6 for Rev D
repairs
Spacer tube
117-314, 16.20 mm
117-315, 15.90 mm
1
Keep stock for Rev D repairs
Requirements changed
Requirement
Was
Now
R4 throughput at 0.850 µm
0.70 min.
0.80 min.
Interchangeability
Complete Rev E assembly replaces Rev A to D on the same bundle and guide pipe. Rev C or D can be converted to E on the
bench with two 117-205, ring 117-262 and tube 117-315, all together. 117-205 may be used as a repair lens in a Rev D unit in
place of 117-204. The unit stays Rev D unless the ring and tube are changed as well.
Verification
Five first articles: throughput and best focus on all, angle sweep on one. Coater certificate with each lens lot.
Approvals
Name
For
Date
A. Harris
Design
2024-08-30
D. Bowman
Design check
2024-08-30
S. Kelley
Drawings
2024-08-29
L. Papadakis
Document control
2024-08-30

--- page 3 of 3 ---
Form TO-07
ECN file, FS-117, sheet 3 of 3
Twomile Optical, LLC  ·  Charleston, WV
Engineering Change Notice   ECN-0057
Product
FS-117 flame scanner front optic
Change
Rev E to Rev F
Raised
2025-12-05, A. Harris
OK for first articles
2026-02-13
Released
2026-05-22
Customer agreement
S. Munoz by email, 2025-12-11
Lens file
FS117_F2.zmx
Drawing set
117-000 Rev F (S. Kelley)
Reason
Borosilicate bundles are browning on the top burner row at Belmead No. 4, where the front end runs 350 to 390 °C. The
117-401 bundle is good to 315 °C. Closes open item OI-3.
Change
1. Bundle changed to all-silica 117-402: active Ø4.0 mm, NA 0.22, front ferrule Ø8.0 mm. (117-401 was Ø3.2 mm, NA 0.55,
ferrule Ø6.4 mm.)
2. Both lenses changed to R 22.5 so the cone at full aperture fits inside NA 0.22. Center thickness, diameter, material and
BBAR coating as Rev E. The larger bundle holds the field of view.
3. Spacer tube changed to suit.
4. Barrel 117-103 with the ferrule bore opened to Ø8.0 mm. Thread and outside size unchanged.
5. Window, window seal, 2.0 mm ring and retaining ring not changed.
Parts
Item
Old
New
Qty per unit
Old stock
Front lens
117-205
117-206
2
Keep stock for Rev D and E repairs
Spacer tube
117-315, 15.90 mm
117-316, 20.95 mm
1
Keep stock for Rev E repairs
Barrel
117-102
117-103
1
Keep stock for Rev C to E repairs
Fiber bundle
117-401
117-402
1
Keep stock for Rev A to E
Requirements changed
Requirement
Was
Now
R5 front-end temperature, continuous
315 °C max.
425 °C max. (limit is now the graphite window
seal)
R7 cone at bundle
Image NA below bundle NA (0.55)
Image NA below bundle NA (0.22)
Interchangeability
Rev F goes in as a set with its own bundle. It fits the same guide pipe and the same detector head. A Rev F front optic does
not fit bundle 117-401 and a Rev A to E front optic does not fit bundle 117-402. Not a bench conversion: replace the unit.
117-205 and 117-206 look alike and are not interchangeable, so keep them bagged and marked.
Verification
Five first articles: throughput and best focus on all, angle sweep on one. Hot soak, 48 h at 425 °C, one unit, throughput before
and after: not done at release, carried as an open item.
Approvals
Name
For
Date
A. Harris
Design
2026-05-22
D. Bowman
Design check
2026-05-21
S. Kelley
Drawings
2026-05-20
L. Papadakis
Document control
2026-05-22
```

## FS117\_F2.zmx

[Open the file](inputs/FS117_F2.zmx) · ZMX file, 2 KB

```
VERS 131028 42 34002
MODE SEQ
NAME FS-117 Front Optic Rev F2
NOTE 0 Rev F release file (iteration 2). ECN-0057.
NOTE 0 Longer focus for NA 0.22 silica bundle. BBAR lenses, ring 2.0.
NOTE 0 Coating not modelled here, see ECN.
UNIT MM X W X CM MR CPMM
ENPD 1.1E+1
ENVD 2.0E+1 1 0
GFAC 0 0
GCAT SCHOTT MISC
RAIM 0 0 1 1 0 0 0 0 0
PUSH 0 0 0 0 0 0
SDMA 0 1 0
FTYP 0 0 2 3 0 0 0
ROPD 2
PICB 1
XFLN 0 0 0 0 0 0 0 0 0 0 0 0
YFLN 0 4.396 0 0 0 0 0 0 0 0 0 0
FWGN 1 1 1 1 1 1 1 1 1 1 1 1
WAVM 1 0.6 1
WAVM 2 0.85 1
WAVM 3 1.1 1
PWAV 2
POLS 1 0 1 0 0 1 0
GLRS 1 0
SURF 0
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ INFINITY
  DIAM 0 0 0 0 1 ""
SURF 1
  STOP
  COMM Window 117-150
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 1.5
  GLAS SAPPHIRE 0 0 1.768170 72.2400 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 2
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 2.0
  DIAM 6.35 1 0 0 1 ""
SURF 3
  COMM L1 117-206 BBAR
  TYPE STANDARD
  CURV 4.4444444444444446E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 4
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 2.0
  DIAM 6.35 1 0 0 1 ""
SURF 5
  COMM L2 117-206 BBAR
  TYPE STANDARD
  CURV 4.4444444444444446E-02 0 0 0 0 ""
  DISZ 3.5
  GLAS F_SILICA 0 0 1.458462 67.8200 0 0 0 0 0 0
  DIAM 6.35 1 0 0 1 ""
SURF 6
  TYPE STANDARD
  CURV 0.0000000000000000E+00 0 0 0 0 ""
  DISZ 20.95
  DIAM 6.35 1 0 0 1 ""
SURF 7
  COMM Bundle face 117-402
  TYPE STANDARD
  CURV 0.0 0 0 0 0 ""
  DISZ 0
  DIAM 2.0 1 0 0 1 ""
TOL TOFF   0   0              0              0   0 0 0 0
```

## FS117\_build\_and\_RMA\_log.xlsx

[Open the file](inputs/FS117_build_and_RMA_log.xlsx) · Excel workbook, 13 KB

**Sheet: Build log**

| FS-117 front optic: build and ship log |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev = revision as built. Later conversions and scrap are on the RMA sheet, not changed here. Last updated 2026-07-10 LP |   |   |   |   |   |   |   |   |   |
| Serial | Built | Rev | Lens lot | Window lot | Bundle batch | Shipped | GBC PO | Went to | Remarks |
| 117-001 | 2018-10-08 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-002 | 2018-10-08 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-003 | 2018-10-08 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-004 | 2018-10-08 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-005 | 2018-10-09 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-006 | 2018-10-09 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-007 | 2018-10-09 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-008 | 2018-10-09 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-009 | 2018-10-10 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-010 | 2018-10-10 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-011 | 2018-10-10 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-012 | 2018-10-10 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-013 | 2018-10-11 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-014 | 2018-10-11 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-015 | 2018-10-11 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-016 | 2018-10-11 | A | NB-1807 | — | BG-18-31 | 2018-10-19 | GB-4471 | Poca Bend U1 |   |
| 117-017 | 2020-03-16 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-018 | 2020-03-16 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-019 | 2020-03-16 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-020 | 2020-03-16 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-021 | 2020-03-16 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-022 | 2020-03-17 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-023 | 2020-03-17 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-024 | 2020-03-17 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-025 | 2020-03-17 | B | FS-2002 | — | BG-18-31 | 2020-03-20 | GB-5120 | Poca Bend U1 | replaces cracked Rev A (RMA-009) |
| 117-026 | 2020-06-08 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-027 | 2020-06-08 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-028 | 2020-06-08 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-029 | 2020-06-08 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-030 | 2020-06-08 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-031 | 2020-06-09 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-032 | 2020-06-09 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-033 | 2020-06-09 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-034 | 2020-06-09 | B | FS-2002 | — | BG-20-08 | 2020-06-12 | GB-5188 | Sandlick U3 |   |
| 117-035 | 2021-11-15 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-036 | 2021-11-15 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-037 | 2021-11-15 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-038 | 2021-11-15 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-039 | 2021-11-16 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-040 | 2021-11-16 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-041 | 2021-11-16 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-042 | 2021-11-16 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-043 | 2021-11-17 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-044 | 2021-11-17 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-045 | 2021-11-17 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-046 | 2021-11-17 | C | FS-2109 | SW-2110 | BG-20-08 | 2021-11-24 | GB-5733 | Coalbrook Blr 2 |   |
| 117-047 | 2022-01-24 | C | FS-2109 | SW-2110 | BG-20-08 | 2022-01-28 | GB-5733 | GBC spares, Huntington |   |
| 117-048 | 2022-01-24 | C | FS-2109 | SW-2110 | BG-20-08 | 2022-01-28 | GB-5733 | GBC spares, Huntington |   |
| 117-049 | 2022-09-12 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-050 | 2022-09-12 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-051 | 2022-09-12 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-052 | 2022-09-12 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-053 | 2022-09-13 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-054 | 2022-09-13 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-055 | 2022-09-13 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-056 | 2022-09-13 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | Sandlick U3 |   |
| 117-057 | 2022-09-14 | C | FS-2206 | SW-2110 | BG-22-15 | 2022-09-16 | GB-6014 | GBC spares, Huntington |   |

… (61 more rows in the original file)

**Sheet: RMA and rework**

| FS-117 returns, conversions and scrap |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| RMA | Received | Serials | Qty | Rev in | What was found / done | Rev out | Closed | Went to |
| RMA-009 | 2020-03-09 | 117-003 to -004, -007 to -009, -011 to -012, -014 to -015 | 9 | A | Lens cracked (thermal shock on purge-air trip). Not repairable. | scrapped | 2020-03-16 | — |
| RMA-023 | 2023-08-28 | 117-001 to -002, -005 to -006, -010, -013, -016 | 7 | A | Pulled when 117-071 to -077 went in. Customer asked us to dispose. | scrapped | 2023-08-30 | — |
| RMA-024 | 2023-10-02 | 117-049 to -052 | 4 | C | Converted C to D for the retrofitted burners: 2x 117-204, ring 117-261, tube 117-314. Same serials. | D | 2023-10-13 | Sandlick U3 |
| RMA-027 | 2024-03-18 | 117-028, -031 | 2 | B | Front lens pitted through by fly ash (no window on Rev B). Customer took two Rev C from spares (117-057, -058) for Sandlick U3. | scrapped | 2024-03-20 | — |
| RMA-029 | 2024-12-09 | 117-061, -066 | 2 | D | L1 chipped in handling. Both lenses replaced with coated 117-205. Ring and tube NOT changed. | D | 2024-12-13 | Belmead No. 4 |
| RMA-031 | 2025-03-10 | 117-071 to -077 | 7 | D | Converted D to E: 2x 117-205, ring 117-262, tube 117-315. | E | 2025-03-21 | Poca Bend U1 |
| RMA-034 | 2025-11-17 | 117-091 | 1 | E | Barrel crushed by a dropped guide pipe. 117-105 from GBC spares put in its place at Poca Bend U2. | scrapped | 2025-11-18 | — |
| RMA-036 | 2026-04-06 | 117-035 to -038 | 4 | C | Converted C to E: 2x 117-205, ring 117-262, tube 117-315. Same serials. | E | 2026-04-17 | Coalbrook Blr 2 |

## FS117\_design\_notes\_2022-2026.txt

[Open the file](inputs/FS117_design_notes_2022-2026.txt) · text, 4 KB

```
FS-117 FRONT OPTIC - running design notes
(carry on from the paper notebook, which stops at Rev C)

2022-11-08  Dylan
Scott called about burner retrofits. Sandlick U3 has some low-NOx burners in now
and Belmead No. 4 gets a full set next spring. Flame lifts off the nozzle and
wanders at low load. With 6 deg we look past it and the scanner drops out.
Sandlick trips about once a week below 40% load.
Wants "half again as wide" and keep the same hole in the burner front. Settled
on 9 deg full angle. Band, aperture and bundle stay put.

2022-11-21  Dylan
Wider = shorter focus, about 20 mm on the 3.2 bundle. Or a fatter bundle, but
then everyone has to re-pull cable. Shorter focus it is.

2022-12-06  Dylan
D1: one PCX, R 9.25, silica. Gets the angle (8.95 deg) but the surface is
steep and the axis blur is 115 um rms at best focus, against 46 on
Rev C today. Edge of field goes soft. Shop also didn't like the edge
on a 12.7 blank. Dropped.

2022-12-14  Dylan
D2: two PCX, R 22.0 then R 15.2, 1.0 ring. Blur 24 um. Works, but two lenses
that look alike and go in a set order. Albert will get one backwards some day.
D3: same thing with two identical lenses, R 18.0 both. Blur 29 um. On a 3.2 mm
bundle nobody will ever see 5 um. One part number. Going with D3.

2023-04-13  Albert
First five D's done. Window and lens stack drops straight into the 117-102
barrel, shorter tube. Readings in the workbook.
The 1.0 ring (117-261) is a pain. Thin, it cocks in the bore and I had to pull
two and redo them.

2023-05-12  Lorraine
ECN-0038 closed, D released. Lens file D3 is the release file.

2023-10-13  Albert
Four C's from Sandlick turned into D's (RMA-024). Only needs lenses, ring, tube.

2024-05-20  Aisha
Looking at Poca Bend U2 for Scott. They've gone to a biomass blend, dim at low
load, want more signal. We lose a quarter of the light on bare surfaces. Window
is the worst of it but nobody we asked will warrant an AR on sapphire in fly ash,
so the window stays bare. Coat the four silica faces instead.

2024-06-11  Aisha
Looked at single-layer MgF2 (about 1.9% a face across the band on silica,
hardly worth doing) and broadband hard oxide BBAR, 600-1100, 0.5% average a
face. BBAR good to 500 C per the coater, so it isn't the limit. Going BBAR.
While we're in there, ring goes from 1.0 to 2.0 so Albert can seat it square.
Focus gets a hair longer. No other iterations, E1 is it. Tube changes to suit.
Scott is OK moving the throughput floor from 0.70 to 0.80.

2024-08-08  Albert
E first articles done, rings went in square first time, all five.

2024-09-20  Dylan
Went through the four oldest Rev C's at Coalbrook with their tech during the
outage. Graphite window seals look fine after nearly three years. Want to see
some at Poca Bend before we call it closed, they run hotter. Next chance is the U2
outage, October 2026.

2024-12-13  Albert
RMA-029, put coated 205 lenses in two D's because we're out of 204. Left the 1.0 ring
and D tube. They go back as D.

2025-10-27  Aisha
Belmead sent two bundles back from the top burner row. Brown at the front end
and down about 40% on the light bench. Thermocouple they taped on says 350-390 C
with purge air throttled. Borosilicate bundle is only good to 315. This is the
thing we've had on the open list since Rev C.

2025-11-12  Aisha
All-silica bundle 117-402 is the answer: good past 500 C, doesn't brown. Catch is NA
0.22 instead of 0.55. E lenses at full aperture put out NA 0.26, so the outer part
of the cone doesn't get carried.
F1: keep the E lenses, stop down to 9.3 mm to make 0.22. Costs 29% of the light.
No good, that gives away more than the coating bought.

2025-12-03  Aisha
F2: both lenses to R 22.5, focus goes to 26, NA 0.21 at the full 11 mm. Angle would
drop to 7, so order the bundle at 4.0 mm active. Angle comes back to 8.8.
Same light collected. Going F2. Downside: new barrel (bigger ferrule) and you can't
hang an F on an old bundle. Other end of the 402 has the same ferrule
as the 401 and fits the detector head as is.

2026-05-07  Albert
F first articles done, 107 to 111.

2026-05-22  Lorraine
ECN-0057 closed, F released, with the hot soak carried as an open item.

2026-07-08  Dylan
Hot soak for F: 117-113 off the shelf, 48 h at 425 C, throughput before and after.
Oven is booked the week of August 17. Until that's done the 425 rating rests
on the component data sheets. With F running hotter the graphite seal question
(open since Rev C) matters more, not less.
```

## FS117\_first\_article\_readings\_D-F.xlsx

[Open the file](inputs/FS117_first_article_readings_D-F.xlsx) · Excel workbook, 10 KB

**Sheet: Rev D**

| FS-117 Rev D first article: bench readings |   |   |   |   |
|---|---|---|---|---|
| Date | 2023-04-12 |   |   |   |
| Bench | A. Hughes |   |   |   |
| Source | 850 nm LED, 2 in. collimator, Ø10 mm iris |   |   |   |
| Meter | Si head, µW; amplifier in mV for the sweep |   |   |   |
| Serials | 117-059 to 117-063 |   |   |   |
| 1. Throughput of window and lenses (no bundle), and best focus |   |   |   |   |
| Serial | Straight through, µW | With optic in, µW | Source blocked, µW | Best focus, from rear face of last lens, mm |
| 117-059 | 213.1 | 156.6 | 0.4 | 16.3 |
| 117-060 | 211.7 | 156.1 | 0.6 | 16.25 |
| 117-061 | 211.1 | 156.1 | 0.4 | 16.17 |
| 117-062 | 213.1 | 157.4 | 0.5 | 16.22 |
| 117-063 | 212.9 | 157 | 0.4 | 16.15 |
| 2. Angle sweep, 117-059, bundle fitted. Rotary stage, 0.25 deg steps |   |   |   |   |
| Amplifier with source blocked, mV |   | 2.1 |   |   |
| Stage angle, deg | Amplifier, mV |   |   |   |
| -7 | 2.1 |   |   |   |
| -6.75 | 2.1 |   |   |   |
| -6.5 | 2 |   |   |   |
| -6.25 | 2.1 |   |   |   |
| -6 | 2.2 |   |   |   |
| -5.75 | 2.1 |   |   |   |
| -5.5 | 2.2 |   |   |   |
| -5.25 | 2 |   |   |   |
| -5 | 2.3 |   |   |   |
| -4.75 | 3 |   |   |   |
| -4.5 | 15 |   |   |   |
| -4.25 | 52.2 |   |   |   |
| -4 | 81 |   |   |   |
| -3.75 | 86.7 |   |   |   |
| -3.5 | 87.6 |   |   |   |
| -3.25 | 87.6 |   |   |   |
| -3 | 87.6 |   |   |   |
| -2.75 | 87.8 |   |   |   |
| -2.5 | 87.6 |   |   |   |
| -2.25 | 87.9 |   |   |   |
| -2 | 87.9 |   |   |   |
| -1.75 | 87.9 |   |   |   |
| -1.5 | 88.1 |   |   |   |
| -1.25 | 88 |   |   |   |
| -1 | 88.2 |   |   |   |
| -0.75 | 87.8 |   |   |   |
| -0.5 | 88.4 |   |   |   |
| -0.25 | 88.4 |   |   |   |
| 0 | 87.8 |   |   |   |
| 0.25 | 88.1 |   |   |   |
| 0.5 | 88.2 |   |   |   |
| 0.75 | 88 |   |   |   |
| 1 | 88 |   |   |   |
| 1.25 | 88.3 |   |   |   |
| 1.5 | 88.3 |   |   |   |
| 1.75 | 87.9 |   |   |   |
| 2 | 88.1 |   |   |   |
| 2.25 | 87.8 |   |   |   |
| 2.5 | 87.6 |   |   |   |
| 2.75 | 87.7 |   |   |   |
| 3 | 87.6 |   |   |   |
| 3.25 | 87.7 |   |   |   |
| 3.5 | 86.9 |   |   |   |
| 3.75 | 87.4 |   |   |   |

… (13 more rows in the original file)

**Sheet: Rev E**

| FS-117 Rev E first article: bench readings |   |   |   |   |
|---|---|---|---|---|
| Date | 2024-08-07 |   |   |   |
| Bench | A. Hughes |   |   |   |
| Source | 850 nm LED, 2 in. collimator, Ø10 mm iris |   |   |   |
| Meter | Si head, µW; amplifier in mV for the sweep |   |   |   |
| Serials | 117-083 to 117-087 |   |   |   |
| 1. Throughput of window and lenses (no bundle), and best focus |   |   |   |   |
| Serial | Straight through, µW | With optic in, µW | Source blocked, µW | Best focus, from rear face of last lens, mm |
| 117-083 | 212.9 | 177.4 | 0.6 | 15.99 |
| 117-084 | 211.2 | 175.9 | 0.4 | 15.87 |
| 117-085 | 210.7 | 175.4 | 0.6 | 15.96 |
| 117-086 | 212.6 | 177.4 | 0.6 | 15.99 |
| 117-087 | 212.6 | 177.2 | 0.4 | 15.97 |
| 2. Angle sweep, 117-083, bundle fitted. Rotary stage, 0.25 deg steps |   |   |   |   |
| Amplifier with source blocked, mV |   | 2.1 |   |   |
| Stage angle, deg | Amplifier, mV |   |   |   |
| -7 | 2 |   |   |   |
| -6.75 | 2.2 |   |   |   |
| -6.5 | 2.2 |   |   |   |
| -6.25 | 2.1 |   |   |   |
| -6 | 2.2 |   |   |   |
| -5.75 | 2 |   |   |   |
| -5.5 | 2.1 |   |   |   |
| -5.25 | 2.1 |   |   |   |
| -5 | 2.2 |   |   |   |
| -4.75 | 5.7 |   |   |   |
| -4.5 | 31.1 |   |   |   |
| -4.25 | 75.9 |   |   |   |
| -4 | 95.3 |   |   |   |
| -3.75 | 98.1 |   |   |   |
| -3.5 | 98.3 |   |   |   |
| -3.25 | 98.3 |   |   |   |
| -3 | 98.1 |   |   |   |
| -2.75 | 98.7 |   |   |   |
| -2.5 | 98.5 |   |   |   |
| -2.25 | 98.9 |   |   |   |
| -2 | 99 |   |   |   |
| -1.75 | 98.8 |   |   |   |
| -1.5 | 99.5 |   |   |   |
| -1.25 | 98.8 |   |   |   |
| -1 | 98.8 |   |   |   |
| -0.75 | 99.1 |   |   |   |
| -0.5 | 98.8 |   |   |   |
| -0.25 | 98.7 |   |   |   |
| 0 | 98.7 |   |   |   |
| 0.25 | 99.5 |   |   |   |
| 0.5 | 98.8 |   |   |   |
| 0.75 | 99.2 |   |   |   |
| 1 | 99 |   |   |   |
| 1.25 | 99.4 |   |   |   |
| 1.5 | 98.9 |   |   |   |
| 1.75 | 98.6 |   |   |   |
| 2 | 98.9 |   |   |   |
| 2.25 | 99.2 |   |   |   |
| 2.5 | 98.6 |   |   |   |
| 2.75 | 99.1 |   |   |   |
| 3 | 99.1 |   |   |   |
| 3.25 | 98.1 |   |   |   |
| 3.5 | 98.3 |   |   |   |
| 3.75 | 97.1 |   |   |   |

… (13 more rows in the original file)

**Sheet: Rev F**

| FS-117 Rev F first article: bench readings |   |   |   |   |
|---|---|---|---|---|
| Date | 2026-05-06 |   |   |   |
| Bench | A. Hughes |   |   |   |
| Source | 850 nm LED, 2 in. collimator, Ø10 mm iris |   |   |   |
| Meter | Si head, µW; amplifier in mV for the sweep |   |   |   |
| Serials | 117-107 to 117-111 |   |   |   |
| 1. Throughput of window and lenses (no bundle), and best focus |   |   |   |   |
| Serial | Straight through, µW | With optic in, µW | Source blocked, µW | Best focus, from rear face of last lens, mm |
| 117-107 | 211.5 | 176.1 | 0.5 | 21.09 |
| 117-108 | 212.9 | 177.5 | 0.6 | 20.98 |
| 117-109 | 213.6 | 177.1 | 0.6 | 20.99 |
| 117-110 | 210.9 | 176 | 0.6 | 20.99 |
| 117-111 | 213 | 177.1 | 0.6 | 20.92 |
| 2. Angle sweep, 117-107, bundle fitted. Rotary stage, 0.25 deg steps |   |   |   |   |
| Amplifier with source blocked, mV |   | 2.3 |   |   |
| Stage angle, deg | Amplifier, mV |   |   |   |
| -7 | 2.4 |   |   |   |
| -6.75 | 2.2 |   |   |   |
| -6.5 | 2.2 |   |   |   |
| -6.25 | 2.3 |   |   |   |
| -6 | 2.3 |   |   |   |
| -5.75 | 2.4 |   |   |   |
| -5.5 | 2.3 |   |   |   |
| -5.25 | 2.2 |   |   |   |
| -5 | 2.2 |   |   |   |
| -4.75 | 4.4 |   |   |   |
| -4.5 | 24.4 |   |   |   |
| -4.25 | 70.6 |   |   |   |
| -4 | 97.7 |   |   |   |
| -3.75 | 101.6 |   |   |   |
| -3.5 | 102.3 |   |   |   |
| -3.25 | 102.9 |   |   |   |
| -3 | 102.3 |   |   |   |
| -2.75 | 102.9 |   |   |   |
| -2.5 | 102.7 |   |   |   |
| -2.25 | 102.6 |   |   |   |
| -2 | 103.5 |   |   |   |
| -1.75 | 102.8 |   |   |   |
| -1.5 | 103.4 |   |   |   |
| -1.25 | 102.9 |   |   |   |
| -1 | 104 |   |   |   |
| -0.75 | 104 |   |   |   |
| -0.5 | 103 |   |   |   |
| -0.25 | 103.7 |   |   |   |
| 0 | 103.1 |   |   |   |
| 0.25 | 103.6 |   |   |   |
| 0.5 | 103.1 |   |   |   |
| 0.75 | 103.5 |   |   |   |
| 1 | 103.4 |   |   |   |
| 1.25 | 102.3 |   |   |   |
| 1.5 | 103.4 |   |   |   |
| 1.75 | 103.7 |   |   |   |
| 2 | 102.4 |   |   |   |
| 2.25 | 103.2 |   |   |   |
| 2.5 | 103 |   |   |   |
| 2.75 | 102.5 |   |   |   |
| 3 | 103.1 |   |   |   |
| 3.25 | 102.8 |   |   |   |
| 3.5 | 102.7 |   |   |   |
| 3.75 | 102.6 |   |   |   |

… (13 more rows in the original file)
