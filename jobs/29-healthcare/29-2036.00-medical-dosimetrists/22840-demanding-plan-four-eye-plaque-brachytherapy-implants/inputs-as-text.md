# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ASC\_held\_slots\_Feb2026.xlsx

[Open the file](inputs/ASC_held_slots_Feb2026.xlsx) · Excel workbook, 7 KB

**Sheet: Held slots**

| Casa Linda Surgery Center - slots held for White Rock Ocular Oncology, Feb 16 to 27 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Time shown is plaque on (implant) or plaque off (removal). One patient per slot. |   |   |   |   |   |
| Slot | Type | Date and time | Room | Anesthesia on site | Confirmed for |
| I1 | Implant | 2026-02-17 10:00 | OR 2 | MAC |   |
| I2 | Implant | 2026-02-17 11:15 | OR 2 | MAC |   |
| I3 | Implant | 2026-02-19 08:00 | OR 2 | MAC, general |   |
| I4 | Implant | 2026-02-19 09:15 | OR 2 | MAC, general |   |
| I5 | Implant | 2026-02-19 10:30 | OR 2 | MAC, general |   |
| R1 | Removal | 2026-02-20 07:30 | Proc 1 | MAC |   |
| R2 | Removal | 2026-02-23 07:30 | OR 2 | MAC |   |
| R3 | Removal | 2026-02-23 08:00 | Proc 1 | MAC |   |
| R4 | Removal | 2026-02-23 08:30 | OR 2 | MAC |   |
| R5 | Removal | 2026-02-24 07:30 | Proc 1 | MAC |   |
| R6 | Removal | 2026-02-25 07:30 | OR 2 | MAC |   |
| R7 | Removal | 2026-02-26 07:30 | Proc 1 | MAC |   |
| R8 | Removal | 2026-02-26 08:00 | OR 2 | MAC |   |
| Center closed Mon Feb 16 (Presidents' Day) and weekends. |   |   |   |   |   |

**Sheet: Karen pencil**

| PENCIL ONLY - nothing confirmed with patients. KH 2/6 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Patient | MRN | Eye | Base (mm) | Height (mm) | Plaque | On | Off | Notes |
| Garza, Ronald | WRO-2274 | OD | 11.4 x 10.2 | 5.0 | 16 | I1 Tue 2/17 | R2 Mon 2/23 | Reading vision!! |
| White, Rebecca | WRO-2279 | OS | 13.6 x 12.1 | 3.9 | 18 | I2 Tue 2/17 | R5 Tue 2/24 | Flexible, retired, daughter drives |
| Santiago, Jacqueline | WRO-2281 | OD | 10.2 x 9.4 | 3.4 | 16 | I4 Thu 2/19 | R3 Mon 2/23 | Eliquis hold, see my email |
| Choi, Thomas | WRO-2283 | OS | 15.4 x 13.8 | 10.3 | 20 | I3 Thu 2/19 | R6 Wed 2/25 | General for implant |

## EP-07\_Eye\_plaque\_planning\_rev6.docx

[Open the file](inputs/EP-07_Eye_plaque_planning_rev6.docx) · Word document, 39 KB

#### EP-07 Eye plaque planning

##### 1. Scope

Temporary I-125 episcleral plaques planned at WROO and placed at Casa Linda Surgery Center. The authorized user (Dr. Grant) prescribes. Dr. Williamson places and removes. The dosimetrist plans, the physicist does the second check.

##### 2. Prescription

The authorized user writes the dose and the point in the consult, normally 85 Gy to the tumor apex. The apex is used at its own depth. We stopped using the old 5 mm minimum depth in 2019. Any change to the prescription or the point comes back to the authorized user before the order goes in.

Insert size, margin and dose rate at the prescription point follow the American Brachytherapy Society recommendations for I-125 uveal melanoma plaques.

##### 3. Eye model

- Inner scleral surface: sphere, radius 11.3 mm. Sclera 1.0 mm thick. Fovea, disc and opposite retina are taken on the inner scleral surface.

- Depths and heights are measured from the inner scleral surface along the plaque axis.

- Distances along the retina are arcs on that sphere. Ultrasound basal diameters are chords.

- Fovea to center of disc is 4.5 mm of arc. The disc point is the center of the disc.

- The optical axis runs from the fovea through the eye center. The lens point is on it, 6.5 mm beyond the eye center.

- Opposite retina is the point straight across from the plaque center.

##### 4. Dose calculation

- TG-43 in homogeneous water with the data in the I-125 workbook and the carrier coordinates in the stock workbook. Seed by seed, three dimensional. Reproduce the commissioning check before using any new tool or spreadsheet, within 2 %.

- Include decay during the implant.

- Source strength is our own assay, lot mean, carried to the time of plaque on. For seeds not yet received, use the vendor nominal and redo the plan when they have been assayed.

- Report the apex dose with the heterogeneity ratio applied, next to the planned apex dose.

- Plaque center goes on the tumor center. The engraved line (+x) points to the fovea. For the notched insert it points to the center of the disc.

##### 5. Seeds

- One lot in a plaque. Lots and vendor bins are not mixed in one carrier.

- A position may be left empty. Show it on the loading map.

- Order two spares with each plaque loaded from a new lot.

- Seeds must be in hand by 12:00 noon the day before the implant, for assay, loading and sterilization.

- A seed on hold does not go in a patient. A seed that is in one plaque is not available for another until that plaque is out, counted and wiped, which takes a working day.

##### 6. The plan page

One page per patient, ready for the authorized user to sign before the implant. It carries:

- Patient, MRN, eye, site, isotope and seed model, prescribed dose and point.

- Insert, loading map by position number with any empty positions, lot, strength per seed (U) at plaque on, number of seeds and total strength.

- Plaque on and plaque off date and time, hours, initial dose rate at the prescription point.

- Planned dose at the prescription point, tumor apex, outer sclera at the plaque center, fovea, disc, lens and opposite retina.

- Anything the authorized user should know before signing.

- Lines for the authorized user, physicist and dosimetrist. The completion part (seeds implanted, total strength, actual time) is left blank for the authorized user to fill in after the plaque is on.

##### 7. Revision history

| Rev | Date      | Change                                                           |
|-----|-----------|------------------------------------------------------------------|
| 4   | Mar 2022  | WR inserts commissioned, coordinates moved to the stock workbook |
| 5   | Jan 2024  | Two spares per plaque for new lots                               |
| 6   | Sept 2025 | Plan page contents, heterogeneity reporting                      |

## I125\_6711\_TG43\_data.xlsx

[Open the file](inputs/I125_6711_TG43_data.xlsx) · Excel workbook, 8 KB

**Sheet: Constants**

| I-125 model 6711, AAPM TG-43U1 consensus data as entered at WROO |   |   |   |
|---|---|---|---|
| Quantity | Value | Unit | Note |
| Dose rate constant | 0.965 | cGy/h per U | 1 U = 1 cGy cm2/h |
| Active length L | 3 | mm | line-source geometry function |
| Half-life | 59.4 | days |   |
| Capsule length | 4.5 | mm | outside, for carrier fit only |
| Reference point | r = 1 cm, theta = 90 deg |   |   |

**Sheet: gL(r)**

| r (cm) | gL(r) |
|---|---|
| 0.1 | 1.055 |
| 0.15 | 1.078 |
| 0.25 | 1.082 |
| 0.5 | 1.071 |
| 0.75 | 1.042 |
| 1 | 1 |
| 1.5 | 0.908 |
| 2 | 0.814 |
| 3 | 0.632 |
| 4 | 0.496 |
| 5 | 0.364 |

**Sheet: F(r,theta)**

| theta (deg) | r = 0.5 cm | r = 1 cm | r = 2 cm | r = 3 cm | r = 4 cm | r = 5 cm |
|---|---|---|---|---|---|---|
| 0 | 0.333 | 0.37 | 0.442 | 0.488 | 0.52 | 0.55 |
| 5 | 0.4 | 0.429 | 0.497 | 0.535 | 0.561 | 0.587 |
| 10 | 0.519 | 0.537 | 0.58 | 0.609 | 0.63 | 0.645 |
| 20 | 0.716 | 0.705 | 0.727 | 0.743 | 0.752 | 0.76 |
| 30 | 0.846 | 0.834 | 0.842 | 0.846 | 0.848 | 0.852 |
| 40 | 0.926 | 0.925 | 0.926 | 0.926 | 0.928 | 0.928 |
| 50 | 0.972 | 0.972 | 0.97 | 0.969 | 0.969 | 0.969 |
| 60 | 0.991 | 0.991 | 0.987 | 0.987 | 0.987 | 0.987 |
| 70 | 0.996 | 0.996 | 0.996 | 0.995 | 0.995 | 0.995 |
| 80 | 1 | 1 | 1 | 0.999 | 0.999 | 0.999 |
| 90 | 1 | 1 | 1 | 1 | 1 | 1 |
| Below 0.5 cm use the 0.5 cm column. |   |   |   |   |   |   |

**Sheet: phi\_an(r)**

| r (cm) | 1D anisotropy function |
|---|---|
| 0.5 | 0.973 |
| 1 | 0.944 |
| 2 | 0.941 |
| 3 | 0.942 |
| 4 | 0.943 |
| 5 | 0.944 |

**Sheet: Plaque heterogeneity**

| Ratio of dose with gold backing and silicone carrier to dose in homogeneous water, on the plaque axis. Average of the five WR inserts, commissioning 2022. |   |
|---|---|
| z from inner sclera (mm) | Ratio |
| -1 | 0.93 |
| 0 | 0.915 |
| 1 | 0.91 |
| 2 | 0.905 |
| 3 | 0.9 |
| 4 | 0.893 |
| 5 | 0.885 |
| 6 | 0.88 |
| 7 | 0.875 |
| 8 | 0.87 |
| 9 | 0.865 |
| 10 | 0.86 |
| 12 | 0.85 |

## PDI\_seed\_availability\_2026-02-09.pdf

[Open the file](inputs/PDI_seed_availability_2026-02-09.pdf) · PDF, 3 KB

```
Palo Duro Isotopes
Amarillo, TX   |   Customer sheet for account 4471, White Rock Ocular Oncology
I-125 model 6711, loose, non-sterile. Available for delivery in the week of February 16, 2026
Strengths are apparent activity in mCi per seed at 12:00 noon CT, Friday February 13, 2026. Seeds in a bin are
within 2.5 % of the nominal value. Nothing above 3.3 mCi is available this production week.
Bin (mCi)
Seeds available
Bin (mCi)
Seeds available
1.5
60
2.5
24
1.6
60
2.6
30
1.7
48
2.7
26
1.8
52
2.8
18
1.9
36
2.9
22
2.0
40
3.0
34
2.1
44
3.1
30
2.2
30
3.2
16
2.3
30
3.3
27
2.4
38
Ordering
Orders by 12:00 noon CT Wednesday February 11 for this delivery. Each bin is one order line, 10 seeds minimum
per line, 30 maximum. Bins may not be split or blended.
Delivery Wednesday February 18 by 10:30 AM. No carrier pickup or delivery Monday February 16. No earlier
delivery can be offered this week.
Calibration certificate travels with each lot. Returns within 90 days in the original shield.
Per seed $46.00, line fee $185.00, Type A shipping $240.00 per delivery.
```

## Plaque\_stock\_and\_coordinates.xlsx

[Open the file](inputs/Plaque_stock_and_coordinates.xlsx) · Excel workbook, 13 KB

**Sheet: Stock**

| White Rock Ocular Oncology - eye plaque stock and seed carrier geometry |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| COMS-pattern gold alloy backings, silicone seed carriers cast in house. Positions measured on micro-CT, Aug 2022. One of each on the shelf. |   |   |   |   |   |   |
| Insert | Backing | Diameter (mm) | Seed positions | On shelf | Last inspected | Remarks |
| WR-14 | G-1407 | 14 | 13 | 1 | 2026-01-29 |   |
| WR-16 | G-1602 | 16 | 13 | 1 | 2026-01-29 | Used WRO-2260, back from sterile 01-28 |
| WR-16N | G-1611N | 16 | 12 | 1 | 2026-01-29 | Notched. Opening 5.0 mm wide on the +x side, floor of notch 4.0 mm from plaque center. |
| WR-18 | G-1803 | 18 | 21 | 1 | 2026-01-29 | Suture eyelet re-polished Nov 2025 |
| WR-20 | G-2001 | 20 | 24 | 1 | 2025-12-11 |   |
| Coordinates on the insert tabs, mm. Origin on the INNER scleral surface under the plaque center, +z toward the center of the eye (eye center is z = +11.3). |   |   |   |   |   |   |
| Outer sclera at the plaque center is z = -1.0. Seed centers lie on a 13.7 mm sphere about the eye center. |   |   |   |   |   |   |
| +x is the engraved line on the backing. ux, uy, uz is the unit vector along the seed axis. |   |   |   |   |   |   |
| Position numbers run clockwise from +y in each ring, outer ring first, looking at the carrier with +z toward you. |   |   |   |   |   |   |

**Sheet: WR-14**

| Position | Ring | x (mm) | y (mm) | z (mm) | ux | uy | uz |
|---|---|---|---|---|---|---|---|
| 1 | outer | 3.49 | 4.38 | -1.2 | -0.7818 | 0.6235 | 0 |
| 2 | outer | 5.6 | 0 | -1.2 | 0 | 1 | 0 |
| 3 | outer | 3.49 | -4.38 | -1.2 | 0.7818 | 0.6235 | 0 |
| 4 | outer | -1.25 | -5.46 | -1.2 | 0.9749 | -0.2225 | 0 |
| 5 | outer | -5.05 | -2.43 | -1.2 | 0.4339 | -0.901 | 0 |
| 6 | outer | -5.05 | 2.43 | -1.2 | -0.4339 | -0.901 | 0 |
| 7 | outer | -1.25 | 5.46 | -1.2 | -0.9749 | -0.2225 | 0 |
| 8 | middle | 2.4 | 2.4 | -1.97 | -0.7071 | 0.7071 | 0 |
| 9 | middle | 2.4 | -2.4 | -1.97 | 0.7071 | 0.7071 | 0 |
| 10 | middle | -2.4 | -2.4 | -1.97 | 0.7071 | -0.7071 | 0 |
| 11 | middle | -2.4 | 2.4 | -1.97 | -0.7071 | -0.7071 | 0 |
| 12 | inner | 0 | 1 | -2.36 | 1 | 0 | 0 |
| 13 | inner | 0 | -1 | -2.36 | 1 | 0 | 0 |

**Sheet: WR-16**

| Position | Ring | x (mm) | y (mm) | z (mm) | ux | uy | uz |
|---|---|---|---|---|---|---|---|
| 1 | outer | 0 | 6.3 | -0.87 | -1 | 0 | 0 |
| 2 | outer | 4.45 | 4.45 | -0.87 | -0.7071 | 0.7071 | 0 |
| 3 | outer | 6.3 | 0 | -0.87 | 0 | 1 | 0 |
| 4 | outer | 4.45 | -4.45 | -0.87 | 0.7071 | 0.7071 | 0 |
| 5 | outer | 0 | -6.3 | -0.87 | 1 | 0 | 0 |
| 6 | outer | -4.45 | -4.45 | -0.87 | 0.7071 | -0.7071 | 0 |
| 7 | outer | -6.3 | 0 | -0.87 | 0 | -1 | 0 |
| 8 | outer | -4.45 | 4.45 | -0.87 | -0.7071 | -0.7071 | 0 |
| 9 | middle | 2.4 | 2.4 | -1.97 | -0.7071 | 0.7071 | 0 |
| 10 | middle | 2.4 | -2.4 | -1.97 | 0.7071 | 0.7071 | 0 |
| 11 | middle | -2.4 | -2.4 | -1.97 | 0.7071 | -0.7071 | 0 |
| 12 | middle | -2.4 | 2.4 | -1.97 | -0.7071 | -0.7071 | 0 |
| 13 | center | 0 | 0 | -2.4 | 1 | 0 | 0 |

**Sheet: WR-16N**

| Position | Ring | x (mm) | y (mm) | z (mm) | ux | uy | uz |
|---|---|---|---|---|---|---|---|
| 1 | outer | 2.96 | 5.56 | -0.87 | -0.8829 | 0.4695 | 0 |
| 2 | outer | 2.96 | -5.56 | -0.87 | 0.8829 | 0.4695 | 0 |
| 3 | outer | -1.95 | -5.99 | -0.87 | 0.9511 | -0.309 | 0 |
| 4 | outer | -5.66 | -2.76 | -0.87 | 0.4384 | -0.8988 | 0 |
| 5 | outer | -5.66 | 2.76 | -0.87 | -0.4384 | -0.8988 | 0 |
| 6 | outer | -1.95 | 5.99 | -0.87 | -0.9511 | -0.309 | 0 |
| 7 | middle | 0.93 | 3.48 | -1.92 | -0.9659 | 0.2588 | 0 |
| 8 | middle | 0.93 | -3.48 | -1.92 | 0.9659 | 0.2588 | 0 |
| 9 | middle | -2.55 | -2.55 | -1.92 | 0.7071 | -0.7071 | 0 |
| 10 | middle | -2.55 | 2.55 | -1.92 | -0.7071 | -0.7071 | 0 |
| 11 | inner | 0 | 1 | -2.36 | 1 | 0 | 0 |
| 12 | inner | 0 | -1 | -2.36 | 1 | 0 | 0 |

**Sheet: WR-18**

| Position | Ring | x (mm) | y (mm) | z (mm) | ux | uy | uz |
|---|---|---|---|---|---|---|---|
| 1 | outer | 2.35 | 7.23 | -0.1 | -0.9511 | 0.309 | 0 |
| 2 | outer | 6.15 | 4.47 | -0.1 | -0.5878 | 0.809 | 0 |
| 3 | outer | 7.6 | 0 | -0.1 | 0 | 1 | 0 |
| 4 | outer | 6.15 | -4.47 | -0.1 | 0.5878 | 0.809 | 0 |
| 5 | outer | 2.35 | -7.23 | -0.1 | 0.9511 | 0.309 | 0 |
| 6 | outer | -2.35 | -7.23 | -0.1 | 0.9511 | -0.309 | 0 |
| 7 | outer | -6.15 | -4.47 | -0.1 | 0.5878 | -0.809 | 0 |
| 8 | outer | -7.6 | 0 | -0.1 | 0 | -1 | 0 |
| 9 | outer | -6.15 | 4.47 | -0.1 | -0.5878 | -0.809 | 0 |
| 10 | outer | -2.35 | 7.23 | -0.1 | -0.9511 | -0.309 | 0 |
| 11 | middle | 3.43 | 4.3 | -1.25 | -0.7818 | 0.6235 | 0 |
| 12 | middle | 5.5 | 0 | -1.25 | 0 | 1 | 0 |
| 13 | middle | 3.43 | -4.3 | -1.25 | 0.7818 | 0.6235 | 0 |
| 14 | middle | -1.22 | -5.36 | -1.25 | 0.9749 | -0.2225 | 0 |
| 15 | middle | -4.96 | -2.39 | -1.25 | 0.4339 | -0.901 | 0 |
| 16 | middle | -4.96 | 2.39 | -1.25 | -0.4339 | -0.901 | 0 |
| 17 | middle | -1.22 | 5.36 | -1.25 | -0.9749 | -0.2225 | 0 |
| 18 | inner | 2.4 | 2.4 | -1.97 | -0.7071 | 0.7071 | 0 |
| 19 | inner | 2.4 | -2.4 | -1.97 | 0.7071 | 0.7071 | 0 |
| 20 | inner | -2.4 | -2.4 | -1.97 | 0.7071 | -0.7071 | 0 |
| 21 | inner | -2.4 | 2.4 | -1.97 | -0.7071 | -0.7071 | 0 |

**Sheet: WR-20**

| Position | Ring | x (mm) | y (mm) | z (mm) | ux | uy | uz |
|---|---|---|---|---|---|---|---|
| 1 | outer | 3.57 | 7.82 | 0.64 | -0.9096 | 0.4154 | 0 |
| 2 | outer | 7.23 | 4.65 | 0.64 | -0.5406 | 0.8413 | 0 |
| 3 | outer | 8.6 | 0 | 0.64 | 0 | 1 | 0 |
| 4 | outer | 7.23 | -4.65 | 0.64 | 0.5406 | 0.8413 | 0 |
| 5 | outer | 3.57 | -7.82 | 0.64 | 0.9096 | 0.4154 | 0 |
| 6 | outer | -1.22 | -8.51 | 0.64 | 0.9898 | -0.1423 | 0 |
| 7 | outer | -5.63 | -6.5 | 0.64 | 0.7557 | -0.6549 | 0 |
| 8 | outer | -8.25 | -2.42 | 0.64 | 0.2817 | -0.9595 | 0 |
| 9 | outer | -8.25 | 2.42 | 0.64 | -0.2817 | -0.9595 | 0 |
| 10 | outer | -5.63 | 6.5 | 0.64 | -0.7557 | -0.6549 | 0 |
| 11 | outer | -1.22 | 8.51 | 0.64 | -0.9898 | -0.1423 | 0 |
| 12 | middle | 0 | 6.4 | -0.81 | -1 | 0 | 0 |
| 13 | middle | 4.53 | 4.53 | -0.81 | -0.7071 | 0.7071 | 0 |
| 14 | middle | 6.4 | 0 | -0.81 | 0 | 1 | 0 |
| 15 | middle | 4.53 | -4.53 | -0.81 | 0.7071 | 0.7071 | 0 |
| 16 | middle | 0 | -6.4 | -0.81 | 1 | 0 | 0 |
| 17 | middle | -4.53 | -4.53 | -0.81 | 0.7071 | -0.7071 | 0 |
| 18 | middle | -6.4 | 0 | -0.81 | 0 | -1 | 0 |
| 19 | middle | -4.53 | 4.53 | -0.81 | -0.7071 | -0.7071 | 0 |
| 20 | inner | 2.9 | 2.9 | -1.77 | -0.7071 | 0.7071 | 0 |
| 21 | inner | 2.9 | -2.9 | -1.77 | 0.7071 | 0.7071 | 0 |
| 22 | inner | -2.9 | -2.9 | -1.77 | 0.7071 | -0.7071 | 0 |
| 23 | inner | -2.9 | 2.9 | -1.77 | -0.7071 | -0.7071 | 0 |
| 24 | center | 0 | 0 | -2.4 | 1 | 0 | 0 |

**Sheet: Commissioning check**

| Planning system check, Aug 2022 (repeat Aug 2025, unchanged). Homogeneous water, model 6711, every position loaded at 1.000 U. |   |   |   |   |
|---|---|---|---|---|
| Insert | x (mm) | y (mm) | z (mm) | Dose rate (cGy/h) |
| WR-16 | 0 | 0 | 5 | 19.09 |
| WR-16 | 0 | 0 | 10 | 7.66 |
| WR-16 | 0 | 7.26 | 2.64 | 22.19 |

## Re\_plaque\_week\_holds.eml

[Open the file](inputs/Re_plaque_week_holds.eml) · email, 2 KB

```
From: Karen Harris <kharris@whiterockocular.com>
To: Ama Grant <agrant@whiterockocular.com>, Raymond Williamson <rwilliamson@whiterockocular.com>
Cc: Samuel Ramirez <sramirez@whiterockocular.com>, Tunde Aguilar <taguilar@whiterockocular.com>
Date: Fri, 06 Feb 2026 16:22:08 -0600
Subject: Re: plaque week holds

Hi all,

Where I got to before the weekend:

- Santiago: cardiology OK'd holding the Eliquis. Last dose is Monday night the 16th and they want two full days off before surgery, so Thursday the 19th is the earliest she can go. They want her back on it as soon as the plaque is out, so they'd rather we didn't drag it out, but they left the removal day to us.
- Choi: general for the implant. The center only has general on Thursday the 19th. Removal can be any day.
- Garza: either day works, his brother is driving him.
- White: totally flexible.

The center gave us two implant slots on Tuesday the 17th and three on Thursday the 19th, and the removal slots in the grid. I asked about Saturday and a second one on Tuesday the 24th. No to both. They want our final list by end of day Wednesday the 11th.

The pencil tab is me guessing so please don't treat it as a plan.

Karen

On Thu, Feb 5, 2026 at 5:40 PM, Raymond Williamson wrote:
> Whatever days work for the dose work for me. I'm in town both weeks.
> I can put a plaque within about half a millimeter of where you draw it
> if the nerve isn't in the way.
> RW
```

## Seed\_safe\_inventory.xlsx

[Open the file](inputs/Seed_safe_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Safe summary**

| Seed safe, hot lab - I-125 model 6711 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| T. Aguilar, count of Mon Feb 9 2026 |   |   |   |   |   |   |
| Lot | Seeds listed | Vendor certificate (mCi apparent, per seed) | Certificate reference | Our assay, lot mean (U per seed) | Our assay date and time | Previous use |
| A (PDI 25-4471) | 25 | 3.97 | 2025-10-31 12:00 | 4.712 | 2025-11-05 09:00 | WRO-2217 Nov 2025, WRO-2238 Dec 2025 |
| B (PDI 26-0093) | 28 | 4.67 | 2026-01-09 12:00 | 5.654 | 2026-01-14 14:00 | WRO-2260 Jan 2026 |
| Well chamber and electrometer calibrated at the ADCL 2025-03-18, due 2027-03. Lot mean is for seeds in service. Plans use our assay. |   |   |   |   |   |   |

**Sheet: Lot A**

| Seed | Assay (U) - assayed Nov 5 2025, 9:00 AM | Status |
|---|---|---|
| A-01 | 4.71 | In service |
| A-02 | 4.75 | In service |
| A-03 | 4.71 | In service |
| A-04 | 4.7 | In service |
| A-05 | 4.67 | In service |
| A-06 | 4.71 | In service |
| A-07 | 4.78 | In service |
| A-08 | 4.74 | In service |
| A-09 | 4.73 | HOLD - capsule scratched removing from carrier 12-09 |
| A-10 | 4.73 | In service |
| A-11 | 4.74 | In service |
| A-12 | 4.73 | In service |
| A-13 | 4.63 | In service |
| A-14 | 4.76 | In service |
| A-15 | 4.75 | In service |
| A-16 | 4.74 | In service |
| A-17 | 4.63 | In service |
| A-18 | 4.63 | In service |
| A-19 | 4.67 | In service |
| A-20 | 4.69 | In service |
| A-21 | 4.73 | In service |
| A-22 | 4.72 | HOLD - not found on 01-05 count, see log |
| A-23 | 4.75 | In service |
| A-24 | 4.69 | In service |
| A-25 | 4.74 | In service |

**Sheet: Lot B**

| Seed | Assay (U) - assayed Jan 14 2026, 2:00 PM | Status |
|---|---|---|
| B-01 | 5.68 | In service |
| B-02 | 5.61 | In service |
| B-03 | 5.76 | In service |
| B-04 | 5.69 | In service |
| B-05 | 5.73 | In service |
| B-06 | 5.62 | HOLD - bent end weld, do not use |
| B-07 | 5.61 | In service |
| B-08 | 5.63 | In service |
| B-09 | 5.65 | In service |
| B-10 | 5.69 | In service |
| B-11 | 5.67 | In service |
| B-12 | 5.63 | In service |
| B-13 | 5.04 | HOLD - low assay |
| B-14 | 5.62 | In service |
| B-15 | 5.73 | In service |
| B-16 | 5.6 | In service |
| B-17 | 5.67 | In service |
| B-18 | 5.68 | In service |
| B-19 | 5.56 | HOLD - dropped 01-26, awaiting leak test |
| B-20 | 5.66 | In service |
| B-21 | 5.74 | In service |
| B-22 | 5.53 | In service |
| B-23 | 5.63 | In service |
| B-24 | 5.65 | In service |
| B-25 | 5.6 | In service |
| B-26 | 5.69 | In service |
| B-27 | 5.65 | In service |
| B-28 | 5.56 | In service |

**Sheet: Log**

| Date | Entry | By |
|---|---|---|
| 2025-11-05 | Lot A received, 25 seeds, wipes clean. Assay done. | TA |
| 2025-11-18 | 13 seeds out to WR-16 for WRO-2217 | TA |
| 2025-11-25 | 13 back, counted, wiped | TA |
| 2025-12-02 | 13 seeds out to WR-16 for WRO-2238. A-09 scratched on the way back in 12-09, pulled. | TA |
| 2026-01-05 | Quarterly count 24 of 25. A-22 found in the hot lab sink trap 01-06, S. Ramirez notified, in the decay pig. Not for use. | TA |
| 2026-01-14 | Lot B received, 28 seeds. B-13 reads 10 % low, B-06 bent weld. Both held for return. | TA |
| 2026-01-20 | 13 seeds out to WR-16 for WRO-2260 | TA |
| 2026-01-26 | 13 back. B-19 dropped at the bench, held for leak test. | TA |
| 2026-02-09 | Count for plaque week. Both lots physically present less A-22. | TA |

## WRO-2274\_Garza\_planning\_packet.pdf

[Open the file](inputs/WRO-2274_Garza_planning_packet.pdf) · PDF, 122 KB

```
--- page 1 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2274   |   page 1
Confidential patient information
Radiation oncology consultation
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Ronald Garza
MRN
WRO-2274
DOB
03/14/1961
Eye
OD
Seen
01/29/2026, with R. Williamson, MD
History
64-year-old man referred by his optometrist after a routine exam. Enlarging pigmented choroidal lesion, right eye,
with orange pigment and a small cuff of fluid. Growth of 1.1 mm in height since an outside scan in August 2025.
Past history and vision
Dense amblyopia of the left eye since childhood (20/400, never patched). Right eye 20/25. Hypertension, on
lisinopril. No anticoagulants. Works as a bookkeeper.
Impression
Choroidal melanoma, right eye, superotemporal, 11.4 x 10.2 mm base, 5.0 mm thick on ultrasound. No extrascleral
extension. Liver ultrasound and chest CT negative 02/02. AJCC 8 T1a N0 M0.
Plan
I-125 plaque, 85 Gy to the tumor apex. The right is his only useful eye and reading vision is what he asks about. I
would like the center of the fovea under 45 Gy, as long as the apex and the base plus 1 mm all the way around still
get the full 85. If both cannot be had, coverage wins and I will talk to him about it. I do not mind empty seed
positions.
Anesthesia
MAC is fine.
Risks discussed: radiation retinopathy, optic neuropathy, cataract, scleral thinning, diplopia, local recurrence, loss of
the eye. Questions answered, consent on chart.
Electronically signed, Ama Grant, MD, Radiation Oncology

--- page 2 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2274   |   page 2
Confidential patient information
Ophthalmic ultrasound report
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Ronald Garza
MRN
WRO-2274
DOB
03/14/1961
Eye
OD
Study date 01/29/2026. Standardized A-scan and contact B-scan, OD. Sonographer: T. Aguilar, CDOS.
Pattern
Dome shaped, low to medium internal reflectivity, spontaneous vascularity
Base, longest diameter
11.4 mm, on the line toward the fovea
Base, perpendicular
10.2 mm
Height
5.0 mm
Gates
Tumor surface spike to inner scleral spike
Subretinal fluid
Trace at the inferior edge, none over the apex
Extrascleral extension
None seen
A-scan through the lesion apex, tissue sensitivity. Dashed lines are the measurement gates. Basal diameters are chords from the
transverse and longitudinal B-scans.

--- page 3 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2274   |   page 3
Confidential patient information
Fundus drawing and distances
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Ronald Garza
MRN
WRO-2274
DOB
03/14/1961
Eye
OD
Observer view, centered on the fovea (F). Drawn from widefield photography and indirect ophthalmoscopy by R. Williamson, MD.
Drawing is schematic, use the distances below.
Measurement
Value
Meridian of tumor center about the fovea
10:15 clock
Nearest tumor border to center of fovea
3.2 DD
Nearest tumor border to edge of optic disc
4.9 DD
Basal diameter on the line to the fovea
11.4 mm
Basal diameter on the line to the disc
11.3 mm
```

## WRO-2279\_White\_planning\_packet.pdf

[Open the file](inputs/WRO-2279_White_planning_packet.pdf) · PDF, 122 KB

```
--- page 1 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2279   |   page 1
Confidential patient information
Radiation oncology consultation
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Rebecca White
MRN
WRO-2279
DOB
11/02/1953
Eye
OS
Seen
01/30/2026, with R. Williamson, MD
History
72-year-old woman with photopsia, left eye, for two months. Broad, low pigmented lesion nasal to the disc with
surface lipofuscin.
Past history and vision
Pseudophakia both eyes 2019. Type 2 diabetes, A1c 6.9, no retinopathy. 20/30 OD, 20/30 OS. No anticoagulants.
Impression
Choroidal melanoma, left eye, nasal, 13.6 x 12.1 mm base, 3.9 mm thick on ultrasound. Broad and shallow. Staging
negative 02/03. AJCC 8 T2a N0 M0.
Plan
I-125 plaque, 85 Gy to the tumor apex. Schedule is flexible, any of the held days suits her.
Anesthesia
MAC.
Risks discussed: radiation retinopathy, optic neuropathy, cataract, scleral thinning, diplopia, local recurrence, loss of
the eye. Questions answered, consent on chart.
Electronically signed, Ama Grant, MD, Radiation Oncology

--- page 2 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2279   |   page 2
Confidential patient information
Ophthalmic ultrasound report
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Rebecca White
MRN
WRO-2279
DOB
11/02/1953
Eye
OS
Study date 01/30/2026. Standardized A-scan and contact B-scan, OS. Sonographer: T. Aguilar, CDOS.
Pattern
Low dome, low internal reflectivity
Base, longest diameter
13.6 mm, perpendicular to the line toward the fovea
Base, perpendicular
12.1 mm
Height
3.9 mm
Gates
Tumor surface spike to outer scleral spike (inner scleral spike merged with tumor
base at this gain, see trace)
Subretinal fluid
None
Extrascleral extension
None seen, orbital fat spike clean
A-scan through the lesion apex, tissue sensitivity. Dashed lines are the measurement gates. Basal diameters are chords from the
transverse and longitudinal B-scans.

--- page 3 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2279   |   page 3
Confidential patient information
Fundus drawing and distances
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Rebecca White
MRN
WRO-2279
DOB
11/02/1953
Eye
OS
Observer view, centered on the fovea (F). Drawn from widefield photography and indirect ophthalmoscopy by R. Williamson, MD.
Drawing is schematic, use the distances below.
Measurement
Value
Meridian of tumor center about the fovea
9:45 clock
Nearest tumor border to center of fovea
6.8 DD
Nearest tumor border to edge of optic disc
3.4 DD
Basal diameter on the line to the fovea
12.1 mm
Basal diameter on the line to the disc
12.1 mm
```

## WRO-2281\_Santiago\_planning\_packet.pdf

[Open the file](inputs/WRO-2281_Santiago_planning_packet.pdf) · PDF, 121 KB

```
--- page 1 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2281   |   page 1
Confidential patient information
Radiation oncology consultation
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Jacqueline Santiago
MRN
WRO-2281
DOB
07/22/1958
Eye
OD
Seen
02/02/2026, with R. Williamson, MD
History
67-year-old woman with an enlarging temporal field defect, right eye. Pigmented lesion just nasal to the disc,
documented growth over five months.
Past history and vision
Atrial fibrillation on apixaban. 20/20 OD, 20/25 OS. Mild dry eye.
Impression
Choroidal melanoma, right eye, nasal and close to the disc, 10.2 x 9.4 mm base, 3.4 mm thick on ultrasound. Nerve
head itself is clear on OCT. Staging negative 02/05. AJCC 8 T1a N0 M0.
Plan
I-125 plaque, 85 Gy to the tumor apex. She has been told the central vision may not survive. Her words: "get all of
it." Give me the disc number so I can have that conversation properly.
Anesthesia
MAC. Apixaban hold per cardiology.
Risks discussed: radiation retinopathy, optic neuropathy, cataract, scleral thinning, diplopia, local recurrence, loss of
the eye. Questions answered, consent on chart.
Electronically signed, Ama Grant, MD, Radiation Oncology

--- page 2 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2281   |   page 2
Confidential patient information
Ophthalmic ultrasound report
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Jacqueline Santiago
MRN
WRO-2281
DOB
07/22/1958
Eye
OD
Study date 02/02/2026. Standardized A-scan and contact B-scan, OD. Sonographer: T. Aguilar, CDOS.
Pattern
Dome shaped, low internal reflectivity
Base, longest diameter
10.2 mm, on the line toward the disc
Base, perpendicular
9.4 mm
Height
3.4 mm
Gates
Tumor surface spike to inner scleral spike
Subretinal fluid
Shallow, temporal edge only
Optic nerve
Sheath not widened, no nodule
Extrascleral extension
None seen
A-scan through the lesion apex, tissue sensitivity. Dashed lines are the measurement gates. Basal diameters are chords from the
transverse and longitudinal B-scans.

--- page 3 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2281   |   page 3
Confidential patient information
Fundus drawing and distances
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Jacqueline Santiago
MRN
WRO-2281
DOB
07/22/1958
Eye
OD
Observer view, centered on the fovea (F). Drawn from widefield photography and indirect ophthalmoscopy by R. Williamson, MD.
Drawing is schematic, use the distances below.
Measurement
Value
Meridian of tumor center about the fovea
2:30 clock
Nearest tumor border to center of fovea
3.8 DD
Nearest tumor border to edge of optic disc
0.3 DD
Basal diameter on the line to the fovea
10.2 mm
Basal diameter on the line to the disc
10.2 mm
```

## WRO-2283\_Choi\_planning\_packet.pdf

[Open the file](inputs/WRO-2283_Choi_planning_packet.pdf) · PDF, 129 KB

```
--- page 1 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2283   |   page 1
Confidential patient information
Radiation oncology consultation
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Thomas Choi
MRN
WRO-2283
DOB
09/09/1969
Eye
OS
Seen
02/04/2026, with R. Williamson, MD
History
56-year-old man with a shadow in the nasal field, left eye, for six weeks. Large temporal mass with overlying
exudative detachment.
Past history and vision
Severe claustrophobia, failed MAC for a 2021 procedure. 20/20 OD, 20/60 OS. Phakic, no cataract. No
anticoagulants.
Impression
Choroidal melanoma, left eye, temporal, 15.4 x 13.8 mm base, about 10 mm elevation on ultrasound. He was
offered enucleation and declined. Staging negative 02/06. AJCC 8 T3a N0 M0.
Plan
I-125 plaque, 85 Gy to the tumor apex. He understands this is a big one. Tell me what the sclera gets.
Anesthesia
General for the implant. MAC is acceptable for removal.
Risks discussed: radiation retinopathy, optic neuropathy, cataract, scleral thinning, diplopia, local recurrence, loss of
the eye. Questions answered, consent on chart.
Electronically signed, Ama Grant, MD, Radiation Oncology

--- page 2 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2283   |   page 2
Confidential patient information
Ophthalmic ultrasound report
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Thomas Choi
MRN
WRO-2283
DOB
09/09/1969
Eye
OS
Study date 02/04/2026. Standardized A-scan and contact B-scan, OS. Sonographer: T. Aguilar, CDOS.
Pattern
Collar-button contour, low internal reflectivity, retina draped over the dome
Base, longest diameter
15.4 mm, perpendicular to the line toward the fovea
Base, perpendicular
13.8 mm
Height (maximum elevation)
10.3 mm
Gates
Retinal spike to inner scleral spike
Subretinal fluid
Bullous detachment over the dome. Retinal spike to tumor surface spike 2.1 mm,
shifts with position
Extrascleral extension
None seen
A-scan through the lesion apex, tissue sensitivity. Dashed lines are the measurement gates. Basal diameters are chords from the
transverse and longitudinal B-scans.

--- page 3 of 3 ---
White Rock Ocular Oncology, PLLC   |   WRO-2283   |   page 3
Confidential patient information
Fundus drawing and distances
White Rock Ocular Oncology, PLLC   |   Garland Road, Dallas, TX
Patient
Thomas Choi
MRN
WRO-2283
DOB
09/09/1969
Eye
OS
Observer view, centered on the fovea (F). Drawn from widefield photography and indirect ophthalmoscopy by R. Williamson, MD.
Drawing is schematic, use the distances below.
Measurement
Value
Meridian of tumor center about the fovea
3:45 clock
Nearest tumor border to center of fovea
5.6 DD
Nearest tumor border to edge of optic disc
7.9 DD
Basal diameter on the line to the fovea
13.8 mm
Basal diameter on the line to the disc
13.8 mm
```
