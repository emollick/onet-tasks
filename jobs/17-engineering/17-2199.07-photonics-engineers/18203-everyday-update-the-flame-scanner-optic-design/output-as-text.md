# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DH-117\_Design\_History\_Issue4\_RevA-F.docx

[Open the file](output/DH-117_Design_History_Issue4_RevA-F.docx) · Word document, 271 KB

FS-117 flame scanner front optic, Revisions A to F

| **Product**          | FS-117 front optic: window, lens, barrel and fiber bundle that view a burner flame and feed a remote silicon detector head |
|----------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Customer**         | Guyandotte Burner & Controls, Huntington, WV (supply agreement SA-14)                                                      |
| **Current revision** | F, released 2026-05-22                                                                                                     |
| **This issue**       | Issue 4, 2026-07-14. Unit counts as of 2026-07-10                                                                          |
| **Prepared by**      |                                                                                                                            |
| **Checked by**       |                                                                                                                            |

#### 1. Issue record

| **Issue** | **Date**   | **Covers**                                             | **Prepared** | **Checked**  |
|-----------|------------|--------------------------------------------------------|--------------|--------------|
| 1         | 2018-10-12 | Rev A                                                  | D. Bowman    | L. Papadakis |
| 2         | 2020-03-27 | Rev B added. OI-1 raised                               | D. Bowman    | L. Papadakis |
| 3         | 2022-02-18 | Rev C added. OI-1 rewritten, OI-2 to OI-4 raised       | D. Bowman    | L. Papadakis |
| 4         | 2026-07-14 | Rev D, E and F added. OI-1 to OI-3 closed, OI-5 raised |              |              |

#### 2. Requirements in force

“Set at” is the revision where the present wording took effect. When an ECN changes a requirement, the new value goes here and the old one is kept in the last column.

| **No.** | **Requirement**                             | **Value**                                 | **Set at** | **Earlier values**                                  |
|---------|---------------------------------------------|-------------------------------------------|------------|-----------------------------------------------------|
| R1      | Working band                                | 0.600 to 1.100 µm                         | A          | —                                                   |
| R2      | Field of view, full angle at half signal    | 9.0° ± 0.5°                               | D          | 6.0° ± 0.5° (A to C)                                |
| R3      | Clear aperture                              | Ø11.0 mm min.                             | A          | —                                                   |
| R4      | Throughput of window and lenses at 0.850 µm | 0.80 min.                                 | E          | 0.85 min. (A and B, no window). 0.70 min. (C and D) |
| R5      | Front-end temperature, continuous           | 425 °C max. (data sheet rating, see OI-5) | F          | 315 °C max. (A to E)                                |
| R6      | First optical surface to bundle face        | 36 mm max.                                | A          | —                                                   |
| R7      | Cone at bundle                              | Image NA below bundle NA (0.22)           | F          | Bundle NA 0.55 (A to E)                             |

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

##### 4.4 Revision D: two lenses, wider view

| **Released**       | 2023-05-12, ECN-0038 |
|--------------------|----------------------|
| **Lens file**      | FS117_D3.zmx         |
| **Drawing set**    | 117-000 Rev D        |
| **Replaces**       | Rev C                |
| **Built as Rev D** | 117-059 to 117-082   |

###### Reason

Low-NOx burner retrofits lift the flame off the nozzle at low load and let it wander. The 6° view looks past it and the scanner drops out. Sandlick U3 was tripping about once a week below 40% load, and Belmead No. 4 was due a full set of the same burners. The customer asked for about 9° through the same burner-front opening and on the same bundle. Closes OI-1.

###### What changed

- Single front lens replaced by two identical fused silica plano-convex lenses, R 18.00, 3.5 thick, both convex toward the flame, uncoated (117-203 to two 117-204).

- Separating ring 117-261, 1.0 mm, added between the lenses.

- A wider view on the same bundle needs a shorter focus. Spacer tube shortened from 27.00 to 16.20 (117-313 to 117-314).

- R2 changed from 6.0° ± 0.5° to 9.0° ± 0.5° with customer agreement (email, 2022-12-20).

- Window, window seal, barrel, retaining ring and bundle not changed.

###### Alternatives looked at

D1 was a single lens, R 9.25. It gave the angle (8.95°), but the surface is steep, the RMS spot was 115 µm at best focus against 46 µm on Rev C, and the edge of the field went soft. The shop also did not like the edge left on a 12.7 blank. D2 was two different lenses, R 22.0 then R 15.2. Its spot was 24 µm against 29 µm for D3, a difference that does not show on a 3.2 mm bundle, and two lenses that look alike but go in a set order would get swapped. D3 uses one part number and was released. A larger bundle would also have widened the view, but every site would have had to re-pull cable.

(picture: Rev D lens layout with on-axis and edge-of-field rays)

Figure 4-4. Rev D layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-4a. Rev D prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                   |
|-------------|------------|---------------|--------------|-------|----------------------------|
| 1           | Plano      | 1.50          | Sapphire     | 12.70 | Window 117-150, bare, stop |
| 2           | Plano      | 2.00          | Air          | 12.70 |                            |
| 3           | 18.00      | 3.50          | Fused silica | 12.70 | Lens 117-204, bare         |
| 4           | Plano      | 1.00          | Air          | 12.70 |                            |
| 5           | 18.00      | 3.50          | Fused silica | 12.70 | Lens 117-204, bare         |
| 6           | Plano      | 16.20         | Air          | 12.70 |                            |
| 7           | Plano      | —             | Bundle face  | 3.20  | Bundle 117-401, NA 0.55    |

Table 4-4b. Rev D results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 20.54 / 20.78 / 20.93 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 16.36 / 16.59 / 16.73 | —                             |
| Bundle distance                 | 16.20                 | 16.22 (best focus, mean of 5) |
| f/number, image NA              | f/1.89, 0.265         | —                             |
| Field of view, full angle       | 8.81°                 | 8.8°                          |
| RMS spot radius, on axis        | 29 µm                 | —                             |
| Throughput at 0.850 µm          | 0.744                 | 0.737 (0.734 to 0.739, n = 5) |
| First surface to bundle face    | 27.70                 | —                             |

###### Interchangeability

Complete Rev D assembly replaces a Rev A, B or C assembly on the same bundle and guide pipe. The view is wider, so check for pickup from the neighboring burner. Rev C can be converted to D on the bench with two 117-204, ring 117-261 and tube 117-314. Rev A and B cannot, because barrel 117-101 has no window seat. Lenses 117-203 and 117-204 are not interchangeable.

##### 4.5 Revision E: coated lenses, more signal

| **Released**       | 2024-08-30, ECN-0045 |
|--------------------|----------------------|
| **Lens file**      | FS117_E1.zmx         |
| **Drawing set**    | 117-000 Rev E        |
| **Replaces**       | Rev D                |
| **Built as Rev E** | 117-083 to 117-106   |

###### Reason

Poca Bend U2 went to a biomass blend. The flame is dim at low load and the customer wanted more signal. Rev D loses about a quarter of the light at bare surfaces. Separately, the 1.0 mm ring is thin and cocks in the bore, and two units of the first Rev D batch had to be pulled and redone. Closes OI-2.

###### What changed

- Broadband AR coating (BBAR), hard oxide, 600 to 1100 nm, on all four lens faces. Average reflectance is 0.5% per face and the coater rates it to 500 °C. The lens form is the same, with a new part number for the coating (117-204 to 117-205).

- Separating ring changed from 1.0 to 2.0 mm so that it seats square (117-261 to 117-262).

- The wider gap makes the EFL slightly longer but moves the focus closer to the last lens. Spacer tube changed from 16.20 to 15.90 (117-314 to 117-315).

- R4 raised from 0.70 to 0.80 with customer agreement (email, 2024-06-18).

- Window stays uncoated sapphire. Barrel, window seal, retaining ring and bundle not changed.

###### Alternatives looked at

Single-layer MgF2 leaves about 1.9% a face across the band on fused silica, against 0.5% for the BBAR, and was not worth doing. Coating the window would have gained the most, but no coater asked would warrant an AR coating on sapphire in fly ash. There were no other lens iterations. E1 was released.

(picture: Rev E lens layout with on-axis and edge-of-field rays)

Figure 4-5. Rev E layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-5a. Rev E prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                   |
|-------------|------------|---------------|--------------|-------|----------------------------|
| 1           | Plano      | 1.50          | Sapphire     | 12.70 | Window 117-150, bare, stop |
| 2           | Plano      | 2.00          | Air          | 12.70 |                            |
| 3           | 18.00      | 3.50          | Fused silica | 12.70 | Lens 117-205, BBAR         |
| 4           | Plano      | 2.00          | Air          | 12.70 |                            |
| 5           | 18.00      | 3.50          | Fused silica | 12.70 | Lens 117-205, BBAR         |
| 6           | Plano      | 15.90         | Air          | 12.70 |                            |
| 7           | Plano      | —             | Bundle face  | 3.20  | Bundle 117-401, NA 0.55    |

Table 4-5b. Rev E results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 20.81 / 21.06 / 21.20 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 16.08 / 16.31 / 16.45 | —                             |
| Bundle distance                 | 15.90                 | 15.96 (best focus, mean of 5) |
| f/number, image NA              | f/1.91, 0.261         | —                             |
| Field of view, full angle       | 8.69°                 | 8.7°                          |
| RMS spot radius, on axis        | 28 µm                 | —                             |
| Throughput at 0.850 µm          | 0.837                 | 0.833 (0.832 to 0.834, n = 5) |
| First surface to bundle face    | 28.40                 | —                             |

###### Interchangeability

Complete Rev E assembly replaces Rev A to D on the same bundle and guide pipe. Going from A, B or C the view is wider, as for Rev D. Rev C or D can be converted to E on the bench with two 117-205, ring 117-262 and tube 117-315, all together. 117-205 may be used as a repair lens in a Rev D unit in place of 117-204. The unit stays Rev D unless the ring and tube are changed as well.

##### 4.6 Revision F: all-silica bundle, higher temperature

| **Released**       | 2026-05-22, ECN-0057                   |
|--------------------|----------------------------------------|
| **Lens file**      | FS117_F2.zmx                           |
| **Drawing set**    | 117-000 Rev F                          |
| **Replaces**       | Rev E                                  |
| **Built as Rev F** | 117-107 onward (117-116 at this issue) |

###### Reason

Two bundles from the top burner row at Belmead No. 4 came back in October 2025 brown at the front end and down about 40% on the light bench. A thermocouple there read 350 to 390 °C with the purge air throttled. Borosilicate bundle 117-401 is good to 315 °C. Closes OI-3.

###### What changed

- Bundle changed to all-silica 117-402, Ø4.0 mm active, NA 0.22, front ferrule Ø8.0 mm (117-401 is Ø3.2 mm, NA 0.55, ferrule Ø6.4 mm). The detector end is the same on both.

- Both lenses changed from R 18.00 to R 22.50 (117-205 to 117-206), so that the cone at full aperture fits inside NA 0.22. Thickness, diameter, material and BBAR coating as Rev E. The longer focus would narrow the view to 7° on the old bundle. The larger bundle brings it back to 8.8°.

- Spacer tube changed from 15.90 to 20.95 (117-315 to 117-316).

- Barrel 117-103 replaces 117-102. The ferrule bore is opened to Ø8.0 mm. Thread and outside size are unchanged.

- R5 raised from 315 to 425 °C. The limit is now the graphite window seal, not the bundle. R7 now reads against bundle NA 0.22. Customer agreement by email, 2025-12-11.

- Window, window seal, 2.0 mm ring and retaining ring not changed.

###### Alternatives looked at

F1 kept the Rev E lenses and stopped the aperture down to 9.3 mm to bring the image NA to 0.22. It cost 29% of the light, more than the coating had gained. F2 keeps the full 11 mm aperture and the same light collected, at the price of a new barrel and no fit to the old bundle. F2 was released.

(picture: Rev F lens layout with on-axis and edge-of-field rays)

Figure 4-6. Rev F layout, traced at 0.850 µm on axis (blue) and at the edge of the field (red).

Table 4-6a. Rev F prescription (release lens file)

| **Surface** | **Radius** | **Thickness** | **Material** | **Ø** | **Note**                   |
|-------------|------------|---------------|--------------|-------|----------------------------|
| 1           | Plano      | 1.50          | Sapphire     | 12.70 | Window 117-150, bare, stop |
| 2           | Plano      | 2.00          | Air          | 12.70 |                            |
| 3           | 22.50      | 3.50          | Fused silica | 12.70 | Lens 117-206, BBAR         |
| 4           | Plano      | 2.00          | Air          | 12.70 |                            |
| 5           | 22.50      | 3.50          | Fused silica | 12.70 | Lens 117-206, BBAR         |
| 6           | Plano      | 20.95         | Air          | 12.70 |                            |
| 7           | Plano      | —             | Bundle face  | 4.00  | Bundle 117-402, NA 0.22    |

Table 4-6b. Rev F results

| **Quantity**                    | **Calculated**        | **Measured, first articles**  |
|---------------------------------|-----------------------|-------------------------------|
| EFL at 0.600 / 0.850 / 1.100 µm | 25.71 / 26.02 / 26.20 | —                             |
| BFD at 0.600 / 0.850 / 1.100 µm | 21.01 / 21.30 / 21.47 | —                             |
| Bundle distance                 | 20.95                 | 20.99 (best focus, mean of 5) |
| f/number, image NA              | f/2.37, 0.211         | —                             |
| Field of view, full angle       | 8.79°                 | 8.8°                          |
| RMS spot radius, on axis        | 18 µm                 | —                             |
| Throughput at 0.850 µm          | 0.837                 | 0.832 (0.829 to 0.834, n = 5) |
| First surface to bundle face    | 33.45                 | —                             |

The 425 °C limit has not been tested on a complete unit. It rests on the component data sheets until the hot soak is done (48 h at 425 °C, throughput before and after). The soak was not done at release and is carried as OI-5.

###### Interchangeability

Rev F goes in as a set with its own bundle. It fits the same guide pipe and the same detector head. A Rev F front optic does not fit bundle 117-401, and a Rev A to E front optic does not fit bundle 117-402. There is no bench conversion to Rev F: replace the unit. Lenses 117-205 and 117-206 look alike and are not interchangeable, so keep them bagged and marked.

#### 5. Side-by-side comparison

Table 5-1. Design values by revision (calculated, 0.850 µm unless stated)

|                                          | **Rev A**    | **Rev B**           | **Rev C**           | **Rev D**           | **Rev E**           | **Rev F**           |
|------------------------------------------|--------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| **Released**                             | 2018-10-05   | 2020-03-13          | 2021-11-12          | 2023-05-12          | 2024-08-30          | 2026-05-22          |
| **Change notice**                        | —            | ECN-0019            | ECN-0027            | ECN-0038            | ECN-0045            | ECN-0057            |
| **Lens form**                            | 1 PCX, N-BK7 | 1 PCX, fused silica | 1 PCX, fused silica | 2 PCX, fused silica | 2 PCX, fused silica | 2 PCX, fused silica |
| **Lens radius**                          | 15.50        | 15.50               | 13.75               | 18.00, both         | 18.00, both         | 22.50, both         |
| **Window**                               | None         | None                | Sapphire, 1.5       | Sapphire, 1.5       | Sapphire, 1.5       | Sapphire, 1.5       |
| **Lens coating**                         | None         | None                | None                | None                | BBAR, 0.5% a face   | BBAR, 0.5% a face   |
| **Bundle Ø / NA**                        | 3.2 / 0.55   | 3.2 / 0.55          | 3.2 / 0.55          | 3.2 / 0.55          | 3.2 / 0.55          | 4.0 / 0.22          |
| **EFL**                                  | 30.40        | 34.25               | 30.39               | 20.78               | 21.06               | 26.02               |
| **BFD**                                  | 28.08        | 31.84               | 27.98               | 16.59               | 16.31               | 21.30               |
| **Bundle distance**                      | 27.30        | 31.00               | 27.00               | 16.20               | 15.90               | 20.95               |
| **Focal shift, 0.600 to 1.100 µm (BFD)** | 0.59         | 0.65                | 0.58                | 0.37                | 0.37                | 0.47                |
| **f/number**                             | 2.76         | 3.11                | 2.76                | 1.89                | 1.91                | 2.37                |
| **Image NA**                             | 0.181        | 0.161               | 0.181               | 0.265               | 0.261               | 0.211               |
| **Field of view, calculated**            | 6.03°        | 5.35°               | 6.03°               | 8.81°               | 8.69°               | 8.79°               |
| **Field of view, measured**              | 6.1°         | 5.4°                | 6.0°                | 8.8°                | 8.7°                | 8.8°                |
| **RMS spot radius**                      | 36 µm        | 36 µm               | 46 µm               | 29 µm               | 28 µm               | 18 µm               |
| **Throughput, calculated**               | 0.919        | 0.933               | 0.797               | 0.744               | 0.837               | 0.837               |
| **Throughput, measured**                 | 0.912        | 0.926               | 0.790               | 0.737               | 0.833               | 0.832               |
| **Temperature limit**                    | 315 °C       | 315 °C              | 315 °C              | 315 °C              | 315 °C              | 425 °C (OI‑5)       |

Belmead No. 4 has both Rev D and Rev F. The view is the same for practical purposes, 8.8° measured on each. Rev F exists for temperature: its all-silica bundle replaces the borosilicate one that browned on the top burner row, where Rev D is over its 315 °C limit. Rev F also passes about 13% more light through the window and lenses (0.832 against 0.737, measured), because its lenses are coated. The lenses, separating ring, spacer tube, barrel and bundle all differ, so only the window, window seal and retaining ring are common to the two.

Two of the Rev D units at Belmead, 117-061 and 117-066, were repaired with coated 117-205 lenses (RMA-029). They are still Rev D. Their calculated throughput is 0.837, not 0.744.

#### 6. Parts by revision

Table 6-1. Part numbers

| **Part**                        | **Rev A**       | **Rev B**       | **Rev C**       | **Rev D**       | **Rev E**       | **Rev F**       |
|---------------------------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| **Barrel**                      | 117-101         | 117-101         | 117-102         | 117-102         | 117-102         | 117-103         |
| **Window**                      | —               | —               | 117-150         | 117-150         | 117-150         | 117-150         |
| **Window seal, graphite**       | —               | —               | 117-160         | 117-160         | 117-160         | 117-160         |
| **Front lens**                  | 117-201         | 117-202         | 117-203         | 117-204, two    | 117-205, two    | 117-206, two    |
| **Separating ring (thickness)** | —               | —               | —               | 117-261 (1.0)   | 117-262 (2.0)   | 117-262 (2.0)   |
| **Spacer tube (length)**        | 117-311 (27.30) | 117-312 (31.00) | 117-313 (27.00) | 117-314 (16.20) | 117-315 (15.90) | 117-316 (20.95) |
| **Retaining ring**              | 117-251         | 117-251         | 117-251         | 117-251         | 117-251         | 117-251         |
| **Fiber bundle**                | 117-401         | 117-401         | 117-401         | 117-401         | 117-401         | 117-402         |

Table 6-2. What replaces what

| **Installed unit**           | **Complete unit that can go in its place** | **Bench conversion**                                                                         |
|------------------------------|--------------------------------------------|----------------------------------------------------------------------------------------------|
| Rev A (none left in service) | B, C, D, E. F as a set with bundle 117-402 | None                                                                                         |
| Rev B                        | C, D, E. F as a set with bundle 117-402    | None                                                                                         |
| Rev C                        | D, E. F as a set with bundle 117-402       | To D: two 117-204, ring 117-261, tube 117-314. To E: two 117-205, ring 117-262, tube 117-315 |
| Rev D                        | E. F as a set with bundle 117-402          | To E: two 117-205, ring 117-262, tube 117-315                                                |
| Rev E                        | F as a set with bundle 117-402             | None                                                                                         |
| Rev F                        | None but another Rev F                     | None                                                                                         |

For spares:

- Temperature. Any Rev A to E unit is limited to 315 °C by its bundle. Do not use one as a spare where the front end runs hotter, such as the top burner row at Belmead No. 4.

- View. Rev D, E and F see about 9°, Rev A and C about 6°, Rev B 5.35°. Check for pickup from the neighboring burner when a 9° unit replaces an A, B or C.

- Rev D lenses. 117-204 was out of stock in December 2024. Use 117-205, and leave the 1.0 ring and 16.20 tube in place.

- Rev D ring. 117-261 was scrapped at Rev E except for six kept for Rev D repairs. For a Rev C unit, plan on conversion to E, not D.

- Rev F lenses. 117-206 fits Rev F only and looks the same as 117-205. 117-203 fits Rev C only.

- Each spacer tube fits one revision only. Barrel 117-102 fits C to E, 117-103 fits F only. Window 117-150, seal 117-160 and retaining ring 117-251 are the same for C to F.

- Serials 117-101 to 117-103 are Rev E units at Coalbrook Blr 3. The barrel part numbers are the same digits, so say “part” or “serial” on an order.

#### 7. Units built and where they are

From the build log and RMA sheet, as of 2026-07-10. Serial numbers stay with a unit for life. Table 7-1 and Table 7-2 give the revision each unit is at now, after conversions, which is not always the revision it was built as.

Table 7-1. Count by revision

| **Revision** | **Built** | **Converted in** | **Converted out** | **Scrapped** | **Now at this revision** |
|--------------|-----------|------------------|-------------------|--------------|--------------------------|
| A            | 16        | 0                | 0                 | 16           | 0                        |
| B            | 18        | 0                | 0                 | 2            | 16                       |
| C            | 24        | 0                | 8                 | 0            | 16                       |
| D            | 24        | 4                | 7                 | 0            | 21                       |
| E            | 24        | 11               | 0                 | 1            | 34                       |
| F            | 10        | 0                | 0                 | 0            | 10                       |
| Total        | 116       | 15               | 15                | 19           | 97                       |

Table 7-2. Where they are

| **Location**           | **Revision** | **Qty** | **Serials (117-)**        |
|------------------------|--------------|---------|---------------------------|
| Poca Bend U1           | B            | 9       | 017–025                   |
| Poca Bend U1           | E            | 7       | 071–077                   |
| Poca Bend U2           | E            | 16      | 083–090, 092–098, 105     |
| Sandlick U3            | B            | 7       | 026–027, 029–030, 032–034 |
| Sandlick U3            | C            | 6       | 053–058                   |
| Sandlick U3            | D            | 4       | 049–052                   |
| Coalbrook Blr 2        | C            | 8       | 039–046                   |
| Coalbrook Blr 2        | E            | 4       | 035–038                   |
| Coalbrook Blr 3        | E            | 6       | 099–104                   |
| Belmead No. 4          | D            | 12      | 059–070                   |
| Belmead No. 4          | F            | 6       | 107–112                   |
| GBC spares, Huntington | C            | 2       | 047–048                   |
| GBC spares, Huntington | D            | 5       | 078–082                   |
| GBC spares, Huntington | E            | 1       | 106                       |
| Twomile stock          | F            | 4       | 113–116                   |
| Total                  |              | 97      |                           |

Changes since Issue 3:

- Built: Rev C ran on to 117-058. The range in entry 4.3 is as it stood at Issue 3.

- Converted: 049–052 from C to D (RMA-024), 071–077 from D to E (RMA-031), 035–038 from C to E (RMA-036).

- Scrapped: the last seven Rev A, 001–002, 005–006, 010, 013 and 016 (RMA-023). Rev B 028 and 031 (RMA-027). Rev E 091 (RMA-034).

- Moved out of GBC spares: 057–058 to Sandlick U3 (RMA-027) and 105 to Poca Bend U2 (RMA-034).

- Belmead No. 4: six Rev F were shipped on 2026-06-05. The log has no return or scrap entry for any Rev D there, so all twelve are still counted. It does not say which are still on a burner. The two browned bundles returned in October 2025 are not on the RMA sheet either, so the units they came from are not identified.

- Twomile stock: 117-113 is set aside for the hot soak (OI-5), which leaves 114–116 free. 117-117 and 117-118 are in assembly waiting on bundles and are not counted as built.

#### 8. Open items


… (the rest is in the original file)
