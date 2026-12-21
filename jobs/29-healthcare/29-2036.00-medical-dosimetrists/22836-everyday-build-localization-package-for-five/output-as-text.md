# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## reference\_images/317705\_BED\_6800\_AP\_REF.png

[Open the file](output/reference_images/317705_BED_6800_AP_REF.png) · picture, 96 KB

Picture, 664 x 500 pixels (96 KB).

## reference\_images/317705\_BED\_6800\_LLAT\_REF.png

[Open the file](output/reference_images/317705_BED_6800_LLAT_REF.png) · picture, 73 KB

Picture, 664 x 500 pixels (73 KB).

## reference\_images/318442\_PROS\_7000\_AP\_REF.png

[Open the file](output/reference_images/318442_PROS_7000_AP_REF.png) · picture, 89 KB

Picture, 664 x 500 pixels (89 KB).

## reference\_images/318442\_PROS\_7000\_LLAT\_REF.png

[Open the file](output/reference_images/318442_PROS_7000_LLAT_REF.png) · picture, 71 KB

Picture, 664 x 500 pixels (71 KB).

## reference\_images/319584\_FEMUR\_L\_2000\_AP\_REF.png

[Open the file](output/reference_images/319584_FEMUR_L_2000_AP_REF.png) · picture, 63 KB

Picture, 664 x 500 pixels (63 KB).

## reference\_images/319584\_FEMUR\_L\_2000\_LLAT\_REF.png

[Open the file](output/reference_images/319584_FEMUR_L_2000_LLAT_REF.png) · picture, 57 KB

Picture, 664 x 500 pixels (57 KB).

## reference\_images/320917\_PROS\_SBRT\_3625\_AP\_REF.png

[Open the file](output/reference_images/320917_PROS_SBRT_3625_AP_REF.png) · picture, 93 KB

Picture, 664 x 500 pixels (93 KB).

## reference\_images/320917\_PROS\_SBRT\_3625\_LLAT\_REF.png

[Open the file](output/reference_images/320917_PROS_SBRT_3625_LLAT_REF.png) · picture, 79 KB

Picture, 664 x 500 pixels (79 KB).

## reference\_images/321360\_PROSLN\_7000\_AP\_REF.png

[Open the file](output/reference_images/321360_PROSLN_7000_AP_REF.png) · picture, 122 KB

Picture, 664 x 500 pixels (122 KB).

## reference\_images/321360\_PROSLN\_7000\_LLAT\_REF.png

[Open the file](output/reference_images/321360_PROSLN_7000_LLAT_REF.png) · picture, 81 KB

Picture, 664 x 500 pixels (81 KB).

## RV\_IGRT\_import\_starts\_2026-09-21.xlsx

[Open the file](output/RV_IGRT_import_starts_2026-09-21.xlsx) · Excel workbook, 12 KB

**Sheet: Setup Fields**

| MRN | Plan ID | Field ID | Type | Gantry (kV source), deg | Coll, deg | Couch, deg | Field X, cm | Field Y, cm | SID, cm | CBCT technique | Reference image | Structures to send | Match to | Frequency | Call MD if |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 318442 | PROS\_7000 | kV AP | kV | 0 | 0 | 0 | 15 | 15 | 150 |   | 318442\_PROS\_7000\_AP\_REF.png | PTV\_7000, Fiducials | Seeds 1-3 | Daily | &gt; 10 mm any axis, &gt; 3° |
| 318442 | PROS\_7000 | kV LLAT | kV | 90 | 0 | 0 | 15 | 15 | 150 |   | 318442\_PROS\_7000\_LLAT\_REF.png | PTV\_7000, Fiducials | Seeds 1-3 | Daily | &gt; 10 mm any axis, &gt; 3° |
| 318442 | PROS\_7000 | CBCT | CBCT |   | 0 | 0 |   |   |   | Pelvis | CT\_20260908 | PTV\_7000, CTV\_7000, Fiducials, Bladder, Rectum | Seeds 1-3, then check bladder and rectum | Fx 1-5, then weekly | &gt; 10 mm any axis, &gt; 3° |
| 320917 | PROS\_SBRT\_3625 | kV AP | kV | 0 | 0 | 0 | 15 | 15 | 150 |   | 320917\_PROS\_SBRT\_3625\_AP\_REF.png | PTV\_3625, Fiducials | Seeds 1-3 only, not seed 4 | Every fx; repeat between arcs | &gt; 5 mm any axis, &gt; 2° |
| 320917 | PROS\_SBRT\_3625 | kV LLAT | kV | 90 | 0 | 0 | 15 | 15 | 150 |   | 320917\_PROS\_SBRT\_3625\_LLAT\_REF.png | PTV\_3625, Fiducials | Seeds 1-3 only, not seed 4 | Every fx; repeat between arcs | &gt; 5 mm any axis, &gt; 2° |
| 320917 | PROS\_SBRT\_3625 | CBCT | CBCT |   | 0 | 0 |   |   |   | Pelvis | CT\_20260910 | PTV\_3625, CTV\_3625, Fiducials, Spacer, Bladder, Rectum | Seeds 1-3 only, then check rectal wall, spacer and bladder | Every fx, before first arc | &gt; 5 mm any axis, &gt; 2° |
| 317705 | BED\_6800 | kV AP | kV | 0 | 0 | 0 | 20 | 20 | 150 |   | 317705\_BED\_6800\_AP\_REF.png | PTV\_6800, Bone\_Pelvis | Bone | Fx 1 only | &gt; 10 mm any axis, &gt; 3° |
| 317705 | BED\_6800 | kV LLAT | kV | 90 | 0 | 0 | 20 | 20 | 150 |   | 317705\_BED\_6800\_LLAT\_REF.png | PTV\_6800, Bone\_Pelvis | Bone | Fx 1 only | &gt; 10 mm any axis, &gt; 3° |
| 317705 | BED\_6800 | CBCT | CBCT |   | 0 | 0 |   |   |   | Pelvis | CT\_20260909 | PTV\_6800, CTV\_6800, Clips, Bladder, Rectum | Clips and bladder / anterior rectal wall interface | Daily | &gt; 10 mm any axis, &gt; 3° |
| 321360 | PROSLN\_7000 | kV AP | kV | 0 | 0 | 0 | 26 | 20 | 150 |   | 321360\_PROSLN\_7000\_AP\_REF.png | PTV\_7000, PTV\_5040, Bone\_Pelvis | Bone | Daily | &gt; 10 mm any axis, &gt; 3°; or seeds &gt; 5 mm from plan |
| 321360 | PROSLN\_7000 | kV LLAT | kV | 90 | 0 | 0 | 26 | 20 | 150 |   | 321360\_PROSLN\_7000\_LLAT\_REF.png | PTV\_7000, PTV\_5040, Bone\_Pelvis | Bone | Daily | &gt; 10 mm any axis, &gt; 3°; or seeds &gt; 5 mm from plan |
| 321360 | PROSLN\_7000 | CBCT | CBCT |   | 0 | 0 |   |   |   | Pelvis Large | CT\_20260909 | PTV\_7000, PTV\_5040, CTV\_7000, CTV\_5040, Fiducials, Bladder, Rectum, Bone\_Pelvis | Bone, then check seeds 1-3 are inside PTV\_7000. Do not shift to seeds | Daily | &gt; 10 mm any axis, &gt; 3°; or seeds &gt; 5 mm from plan |
| 319584 | FEMUR\_L\_2000 | kV AP | kV | 0 | 0 | 0 | 20 | 20 | 150 |   | 319584\_FEMUR\_L\_2000\_AP\_REF.png | PTV\_2000, Femur\_L | Bone: L femur, not pelvis | Daily | &gt; 10 mm any axis, &gt; 3° |
| 319584 | FEMUR\_L\_2000 | kV LLAT | kV | 270 | 0 | 0 | 20 | 20 | 150 |   | 319584\_FEMUR\_L\_2000\_LLAT\_REF.png | PTV\_2000, Femur\_L | Bone: L femur, not pelvis | Daily | &gt; 10 mm any axis, &gt; 3° |

**Sheet: Shifts**

| MRN | Plan ID | Planning CT | Orientation | LOC\_REF X, mm | LOC\_REF Y, mm | LOC\_REF Z, mm | ISO X, mm | ISO Y, mm | ISO Z, mm | Iso from tattoos: Lt/Rt, cm | Iso from tattoos: Ant/Post, cm | Iso from tattoos: Sup/Inf, cm | Couch move Lat, cm | Couch move Vrt, cm | Couch move Lng, cm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 318442 | PROS\_7000 | CT\_20260908 | HFS | -0.4 | -186.7 | -607.1 | 2.6 | -172.7 | -628.1 | Lt 0.3 | Post 1.4 | Inf 2.1 | -0.3 | 1.4 | 2.1 |
| 320917 | PROS\_SBRT\_3625 | CT\_20260910 | HFS | -3.3 | -154.8 | -581.6 | -3.3 | -162.8 | -615.6 | none | Ant 0.8 | Inf 3.4 | 0 | -0.8 | 3.4 |
| 317705 | BED\_6800 | CT\_20260909 | HFS | 5 | -171.4 | -637 | 3 | -165.4 | -626 | Rt 0.2 | Post 0.6 | Sup 1.1 | 0.2 | 0.6 | -1.1 |
| 321360 | PROSLN\_7000 | CT\_20260909 | HFS | -3.9 | -123.7 | -608.2 | 0.1 | -142.7 | -551.2 | Lt 0.4 | Ant 1.9 | Sup 5.7 | -0.4 | -1.9 | -5.7 |
| 319584 | FEMUR\_L\_2000 | CT\_20260911 | FFS | 59.4 | -175.1 | -424.7 | 90.4 | -153.1 | -472.7 | Lt 3.1 | Post 2.2 | Inf 4.8 | 3.1 | 2.2 | -4.8 |

… (more columns in the original file)

**Sheet: Markers**

| MRN | Plan ID | Marker | Type | Lt/Rt from iso, mm | Ant/Post from iso, mm | Sup/Inf from iso, mm | Used for match | Comment |
|---|---|---|---|---|---|---|---|---|
| 318442 | PROS\_7000 | SEED\_1 | Gold seed | Lt 8.2 | Ant 6.4 | Sup 14.1 | Yes |   |
| 318442 | PROS\_7000 | SEED\_2 | Gold seed | Rt 11.3 | Post 5.2 | Sup 1.8 | Yes |   |
| 318442 | PROS\_7000 | SEED\_3 | Gold seed | Lt 6.5 | Post 7.9 | Inf 13.6 | Yes |   |
| 320917 | PROS\_SBRT\_3625 | SEED\_1 | Gold seed | Rt 9.7 | Ant 4.1 | Sup 15.3 | Yes |   |
| 320917 | PROS\_SBRT\_3625 | SEED\_2 | Gold seed | Lt 10.4 | Post 6.6 | Sup 3.2 | Yes |   |
| 320917 | PROS\_SBRT\_3625 | SEED\_3 | Gold seed | Rt 7.1 | Post 8.3 | Inf 14.8 | Yes |   |
| 320917 | PROS\_SBRT\_3625 | SEED\_4 | Gold seed | Lt 16.9 | Post 17.4 | Sup 33.6 | No | In L SV. Not a match point. |
| 317705 | BED\_6800 | CLIP\_1 | Clip | Lt 17.8 | Ant 9.2 | Inf 6.3 | Yes | Match on CBCT. kV match is bone. |
| 317705 | BED\_6800 | CLIP\_2 | Clip | Rt 19.4 | Ant 4.7 | Sup 2.9 | Yes | Match on CBCT. kV match is bone. |
| 317705 | BED\_6800 | CLIP\_3 | Clip | Rt 23.1 | Post 6.8 | Sup 21.5 | Yes | Match on CBCT. kV match is bone. |
| 317705 | BED\_6800 | CLIP\_4 | Clip | Lt 25.6 | Post 3.3 | Sup 17.2 | Yes | Match on CBCT. kV match is bone. |
| 321360 | PROSLN\_7000 | SEED\_1 | Gold seed | Rt 10.8 | Ant 10.3 | Inf 57.9 | No | Check only: inside PTV\_7000. Do not shift to seeds. |
| 321360 | PROSLN\_7000 | SEED\_2 | Gold seed | Lt 9.1 | Ant 2.2 | Inf 69.4 | No | Check only: inside PTV\_7000. Do not shift to seeds. |
| 321360 | PROSLN\_7000 | SEED\_3 | Gold seed | Rt 5.6 | Post 1.7 | Inf 82.7 | No | Check only: inside PTV\_7000. Do not shift to seeds. |

**Sheet: Seed Distances**

| MRN | Plan ID | Pair | Distance, mm |
|---|---|---|---|
| 318442 | PROS\_7000 | Seed 1 to 2 | 25.8 |
| 318442 | PROS\_7000 | Seed 1 to 3 | 31.2 |
| 318442 | PROS\_7000 | Seed 2 to 3 | 23.7 |
| 320917 | PROS\_SBRT\_3625 | Seed 1 to 2 | 25.8 |
| 320917 | PROS\_SBRT\_3625 | Seed 1 to 3 | 32.7 |
| 320917 | PROS\_SBRT\_3625 | Seed 2 to 3 | 25.2 |

**Sheet: Notes**

- R&amp;V IGRT import, template rev 6 (03/02/2026). Keep tab names, column order and headings: the import reads them.
- Start on row 2. Grey rows show a finished patient. Delete them before import.
- One row per setup field, one row per patient on Shifts, one row per seed or clip on Markers, one row per pair on Seed Distances.
- Couch columns are numbers with sign. Direction columns are text, for example "Lt 0.5".

## Setup\_sheets\_IGRT-07A\_starts\_2026-09-21.pdf

[Open the file](output/Setup_sheets_IGRT-07A_starts_2026-09-21.pdf) · PDF, 1.1 MB

```
--- page 1 of 5 ---
Cuyamaca Urology Medical Group – Kearny Mesa Radiation Center
Patient setup and localization sheet
Patient / MRN
R.K. / 318442
DOB
03/14/1954
First tx
Mon 09/21/2026 08:20
Site
Prostate, intact (PROS-C)
Plan ID
PROS_7000
Physician
Jin Harvey, MD
Dose / fx
70.00 Gy / 28 fx, daily
Planning CT
CT_20260908
Orientation
HFS (head first supine)
Positioning
Position
Head first, supine. Arms on chest holding ring.
Immobilization / index
Head pad B. Knee cushion F3; foot lock F6.
Tattoos
3: anterior midline, R lateral, L lateral.
Prep
Enema 1 h before. Empty bladder, then 16 oz water, 45 min hold. Full bladder, empty rectum (sim bladder approx 
240 cc).
Shift from tattoos to treatment isocenter
Lateral
Vertical
Longitudinal
Isocenter from tattoos (patient)
Lt 0.3 cm
Post 1.4 cm
Inf 2.1 cm
Couch move, cm (TB1, IEC 61217)
-0.3
+1.4
+2.1
Expected couch at isocenter, cm
-0.1
-12.5
Acquire day 1
AP SSD at isocenter: 89.3 cm        Clearance check:  
 Required   
 Not required
☐
☒
Imaging
Field
Angle
Technique / field size
Match to
Frequency
Call MD if
kV AP
0°
kV, 15 x 15 cm
Seeds 1-3
Daily
> 10 mm any axis, > 3°
kV LLAT
90°
kV, 15 x 15 cm
Seeds 1-3
Daily
> 10 mm any axis, > 3°
CBCT
–
Pelvis
Seeds 1-3, then check bladder 
and rectum
Fx 1-5, then weekly
> 10 mm any axis, > 3°
Markers, offset from isocenter, mm
Marker
Lt/Rt
Ant/Post
Sup/Inf
Match?
Seed pair
Distance, mm
Seed 1
Lt 8.2
Ant 6.4
Sup 14.1
Yes
Seed 1 to 2
25.8
Seed 2
Rt 11.3
Post 5.2
Sup 1.8
Yes
Seed 1 to 3
31.2
Seed 3
Lt 6.5
Post 7.9
Inf 13.6
Yes
Seed 2 to 3
23.7
Any pair off > 2 mm
Call MD
Reference images
kV AP
kV LLAT
Notes for therapists
• Hearing aid, L ear: speak to him before leaving the room.
• Monday, for 08:20: enema 07:20, empty bladder and finish water by 07:35.
• CBCT runs fx 1-5, not the usual 1-3. Rectum was 3.7 cm AP at sim. If it is over 4.0 cm on CBCT: off the table and re-prep.
Prepared (dosimetry) / date
Physics check / date
Lead therapist / date
Physician / date
IGRT-07A rev 6  03/02/2026

--- page 2 of 5 ---
Cuyamaca Urology Medical Group – Kearny Mesa Radiation Center
Patient setup and localization sheet
Patient / MRN
M.O. / 320917
DOB
11/02/1961
First tx
Mon 09/21/2026 10:40
Site
Prostate, intact, SBRT 
(PROS-S)
Plan ID
PROS_SBRT_3625
Physician
Jin Harvey, MD
Dose / fx
36.25 Gy / 5 fx, every other day
Planning CT
CT_20260910
Orientation
HFS (head first supine)
Positioning
Position
Head first, supine. Arms on chest holding ring.
Immobilization / index
Head pad B. Long vacuum cushion, pelvis to feet (bag #14), H2 and F4.
Tattoos
3: anterior midline, R lateral, L lateral.
Prep
Enema night before and 2 h before. Empty bladder, then 16 oz water, 45 min hold (sim bladder approx 210 cc).
Shift from tattoos to treatment isocenter
Lateral
Vertical
Longitudinal
Isocenter from tattoos (patient)
none
Ant 0.8 cm
Inf 3.4 cm
Couch move, cm (TB1, IEC 61217)
0.0
-0.8
+3.4
Expected couch at isocenter, cm
+0.3
-13.1
Acquire day 1
AP SSD at isocenter: 88.9 cm        Clearance check:  
 Required   
 Not required
☐
☒
Imaging
Field
Angle
Technique / field size
Match to
Frequency
Call MD if
kV AP
0°
kV, 15 x 15 cm
Seeds 1-3 only, not seed 4
Every fx; repeat between
arcs
> 5 mm any axis, > 2°
kV LLAT
90°
kV, 15 x 15 cm
Seeds 1-3 only, not seed 4
Every fx; repeat between
arcs
> 5 mm any axis, > 2°
CBCT
–
Pelvis
Seeds 1-3 only, then check rectal
wall, spacer and bladder
Every fx, before first arc
> 5 mm any axis, > 2°
Markers, offset from isocenter, mm
Marker
Lt/Rt
Ant/Post
Sup/Inf
Match?
Seed pair
Distance, mm
Seed 1
Rt 9.7
Ant 4.1
Sup 15.3
Yes
Seed 1 to 2
25.8
Seed 2
Lt 10.4
Post 6.6
Sup 3.2
Yes
Seed 1 to 3
32.7
Seed 3
Rt 7.1
Post 8.3
Inf 14.8
Yes
Seed 2 to 3
25.2
Seed 4
Lt 16.9
Post 17.4
Sup 33.6
No
Any pair off > 2 mm
Call MD
Reference images
kV AP
kV LLAT
Notes for therapists
• Dr. Harvey will be at the console for all five. Confirm spacer and rectal wall on CBCT before beam on.
• Seed 4 (dashed ring) has moved up to the L seminal vesicle. Expect to see it; do not match to it.
• Repeat the kV pair between arcs. Re-shift if over 2 mm.
• Monday, for 10:40: enema Sunday night and 08:40, empty bladder and finish water by 09:55.
Prepared (dosimetry) / date
Physics check / date
Lead therapist / date
Physician / date
IGRT-07A rev 6  03/02/2026

--- page 3 of 5 ---
Cuyamaca Urology Medical Group – Kearny Mesa Radiation Center
Patient setup and localization sheet
Patient / MRN
T.V. / 317705
DOB
07/29/1957
First tx
Mon 09/21/2026 11:20
Site
Prostate bed (BED)
Plan ID
BED_6800
Physician
Jin Harvey, MD
Dose / fx
68.00 Gy / 34 fx, daily
Planning CT
CT_20260909
Orientation
HFS (head first supine)
Positioning
Position
Head first, supine. Arms on chest holding ring.
Immobilization / index
Head pad C. Knee cushion F3; foot lock F6.
Tattoos
3: anterior midline, R lateral, L lateral.
Prep
Empty bladder, then 12 oz water, 30 min hold. Comfortably full bladder, empty rectum (sim bladder approx 150 cc).
Shift from tattoos to treatment isocenter
Lateral
Vertical
Longitudinal
Isocenter from tattoos (patient)
Rt 0.2 cm
Post 0.6 cm
Sup 1.1 cm
Couch move, cm (TB1, IEC 61217)
+0.2
+0.6
-1.1
Expected couch at isocenter, cm
-0.2
-11.6
Acquire day 1
AP SSD at isocenter: 89.8 cm        Clearance check:  
 Required   
 Not required
☐
☒
Imaging
Field
Angle
Technique / field size
Match to
Frequency
Call MD if
kV AP
0°
kV, 20 x 20 cm
Bone
Fx 1 only
> 10 mm any axis, > 3°
kV LLAT
90°
kV, 20 x 20 cm
Bone
Fx 1 only
> 10 mm any axis, > 3°
CBCT
–
Pelvis
Clips and bladder / anterior rectal
wall interface
Daily
> 10 mm any axis, > 3°
Markers, offset from isocenter, mm
Marker
Lt/Rt
Ant/Post
Sup/Inf
Match?
Seed pair
Distance, mm
Clip 1
Lt 17.8
Ant 9.2
Inf 6.3
CBCT
No seeds
n/a
Clip 2
Rt 19.4
Ant 4.7
Sup 2.9
CBCT
Clip 3
Rt 23.1
Post 6.8
Sup 21.5
CBCT
Clip 4
Lt 25.6
Post 3.3
Sup 17.2
CBCT
Reference images
kV AP
kV LLAT
Notes for therapists
• 30 min hold, not 45: mild stress incontinence, wears a pad. Call him back in time for it.
• Monday, for 11:20: empty bladder and finish 12 oz water by 10:50.
• Dr. Harvey wants an empty rectum. The sim record lists no enema, so ask him about his bowels before he drinks.
• No seeds. Match the 4 clips and soft tissue on the daily CBCT. The kV pair is fx 1 only, to bone.
Prepared (dosimetry) / date
Physics check / date
Lead therapist / date
Physician / date
IGRT-07A rev 6  03/02/2026

--- page 4 of 5 ---
Cuyamaca Urology Medical Group – Kearny Mesa Radiation Center
Patient setup and localization sheet
Patient / MRN
L.S. / 321360
DOB
01/18/1950
First tx
Mon 09/21/2026 13:00
Site
Prostate + pelvic nodes 
(PROS-N)
Plan ID
PROSLN_7000
Physician
Jin Harvey, MD
Dose / fx
PTV_7000 70.00 Gy, PTV_5040
50.40 Gy / 28 fx, daily
Planning CT
CT_20260909
Orientation
HFS (head first supine)
Positioning
Position
Head first, supine. Arms on chest holding ring.
Immobilization / index
Head pad B. Knee cushion F2; foot lock F5.
Tattoos
3: anterior midline, R lateral, L lateral (placed 09/01).
Prep
Enema 1 h before. Empty bladder, then 16 oz water, 40 min hold (sim bladder approx 260 cc).
Shift from tattoos to treatment isocenter
Lateral
Vertical
Longitudinal
Isocenter from tattoos (patient)
Lt 0.4 cm
Ant 1.9 cm
Sup 5.7 cm
Couch move, cm (TB1, IEC 61217)
-0.4
-1.9
-5.7
Expected couch at isocenter, cm
-0.3
-13.6
Acquire day 1
AP SSD at isocenter: 86.6 cm        Clearance check:  
 Required   
 Not required
☐
☒
Imaging
Field
Angle
Technique / field size
Match to
Frequency
Call MD if
kV AP
0°
kV, 26 x 20 cm
Bone
Daily
> 10 mm any axis, 
> 3°; or seeds > 5 mm 
from plan
kV LLAT
90°
kV, 26 x 20 cm
Bone
Daily
> 10 mm any axis, 
> 3°; or seeds > 5 mm 
from plan
CBCT
–
Pelvis Large
Bone, then check seeds 1-3 are 
inside PTV_7000. Do not shift to 
seeds
Daily
> 10 mm any axis, 
> 3°; or seeds > 5 mm 
from plan
Markers, offset from isocenter, mm
Marker
Lt/Rt
Ant/Post
Sup/Inf
Match?
Seed pair
Distance, mm
Seed 1
Rt 10.8
Ant 10.3
Inf 57.9
No
Seeds not matched
n/a
Seed 2
Lt 9.1
Ant 2.2
Inf 69.4
No
Seed 3
Rt 5.6
Post 1.7
Inf 82.7
No
Reference images
kV AP
kV LLAT
Notes for therapists
• Match to bone. Seeds 1-3 (dashed rings) are only a check that they sit inside PTV_7000. Do not shift to them.
• Long shift: isocenter is 5.7 cm superior to the tattoos. Seed 3 is 8.3 cm inferior to isocenter: check that the CBCT reaches it.
• Use CT_20260909 only. The 09/01 scan had rectal gas and is superseded. Watch for gas on CBCT.
• Monday, for 13:00: enema 12:00, empty bladder and finish water by 12:20.
• On the images, "S1 (sacrum)" is the bone; "S1 no match" is seed 1.
Prepared (dosimetry) / date
Physics check / date
Lead therapist / date
Physician / date
IGRT-07A rev 6  03/02/2026

--- page 5 of 5 ---
Cuyamaca Urology Medical Group – Kearny Mesa Radiation Center
Patient setup and localization sheet
Patient / MRN
D.B. / 319584
DOB
09/06/1948
First tx
Mon 09/21/2026 14:20
Site
L proximal femur, bone met 
(BONE-P)
Plan ID
FEMUR_L_2000
Physician
Jin Harvey, MD
Dose / fx
20.00 Gy / 5 fx, daily
Planning CT
CT_20260911
Orientation
FFS (FEET first supine)
Positioning
Position
FEET first, supine. Arms on chest. Moved to his R on the table to bring the L hip nearer the center.
Immobilization / index
Head pad B. Knee cushion H4; feet banded, toes up.
Tattoos
3 at the L hip: anterior over the L groin, L lateral, R lateral.
Prep
No bladder or bowel prep. Pain med 45 min before.
Shift from tattoos to treatment isocenter
Lateral
Vertical
Longitudinal
Isocenter from tattoos (patient)
Lt 3.1 cm
Post 2.2 cm
Inf 4.8 cm
Couch move, cm (TB1, IEC 61217)
+3.1
+2.2
-4.8
Expected couch at isocenter, cm
+9.0
-10.6
Acquire day 1
AP SSD at isocenter: 92.4 cm        Clearance check:  
 Required   
 Not required
☒
☐
Imaging
Field
Angle
Technique / field size
Match to
Frequency
Call MD if
kV AP
0°
kV, 20 x 20 cm
Bone: L femur, not pelvis
Daily
> 10 mm any axis, > 3°
kV LLAT
270°
kV, 20 x 20 cm
Bone: L femur, not pelvis
Daily
> 10 mm any axis, > 3°
CBCT
–
None
–
None (directive)
–
Markers, offset from isocenter, mm
Marker
Lt/Rt
Ant/Post
Sup/Inf
Match?
Seed pair
Distance, mm
None
No seeds
n/a
Reference images
kV AP
kV LLAT
Notes for therapists
• FEET FIRST. Couch moves above are for how he is lying: Lat + goes toward his right, Lng - goes away from the gantry. kV LLAT 
source is at 270.
• Dry run with the imaging arms out before the first beam: isocenter is 9.0 cm left of the table centerline.
• Pain med 45 min before (Monday 13:35). Painful L femur: slide board, two people.
• Move him to his R on the table, as at sim. Match the L femur, not the pelvis; the hip will not repeat exactly. No CBCT.
Prepared (dosimetry) / date
Physics check / date
Lead therapist / date
Physician / date
IGRT-07A rev 6  03/02/2026
```
