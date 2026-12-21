# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 20418\_cover\_note.docx

[Open the file](output/20418_cover_note.docx) · Word document, 38 KB

**To:** Dr. Patel and Kathryn Luna, Sandhills Cancer Center  
**From:** Hannah Bradley, Platte Bend Dosimetry & Physics  
**Re:** MRN 20418, image guidance package, first treatment Monday 9/21/2026

The package for both phases is ready to load. Therapists match daily on **three** gold seeds, not four, using kV source angles **20 and 315** instead of AP and lateral. The plans were not changed. Two things matter most: the tattoo shifts (Kathryn) and the fourth seed (Dr. Patel).

##### Kathryn: before you load

- **Do not use the setup shifts printed on the plan report.** They start from the CT user origin. The tattoos are at the sim BBs, which are 1.9 cm inferior, 1.2 cm posterior and 0.6 cm left of it. The sim SSD backs this up: the CT gives 91.0 cm at the BBs, as recorded at sim, and 91.9 cm at the user origin. The plan isocenters are fine. Please fix any shift carried into record and verify, and confirm ours in your second check.

| **Couch shift from tattoos (VRT / LNG / LAT, cm)** | **Setup sheet: use this** | **Plan report shift: do not use** |
|----------------------------------------------------|---------------------------|-----------------------------------|
| **Phase 1**                                        | **+1.8 / +3.9 / -0.1**    | +3.0 / +2.0 / +0.5                |
| **Phase 2**                                        | **+0.8 / -3.1 / -0.1**    | +2.0 / -5.0 / +0.5                |

- Phase 1 CBCT reaches 8 cm from isocenter, so it misses the apex seed (FM3, 8.5 cm) and the prostate apex. The daily kV pair covers FM3, but it sits only 1.4 cm inside the image edge.

- The sim BBs were erased from the reference images so nobody takes one for a seed. Seeds in the images land within half a millimeter of markers.csv. We could not test the import on your workstation.

- Please fill in the two phone numbers on page 2 of the sheet.

##### Dr. Patel: please decide before you sign

1.  **The fourth seed is not in the prostate.** On the CT it lies beside the left seminal vesicle, about 2.5 cm from the gland. The contour named FM4 is on a calcification instead. We left both out of the match. Three is the software minimum, so **there is no spare**: if one cannot be seen, the sheet has the therapists stop and call you. Is that what you want? You may also want to tell Dr. Turner. We did not edit your approved structure set; we suggest having FM4 corrected. It does not affect dose.

2.  **Phase 1 nodes.** Matching to seeds can move the nodes off target, since they follow bone and have a 7 mm margin. The sheet has therapists read a bone match after the seed shift and call you if it is off by more than **0.5 cm** on any axis. Change the number if you prefer another.

3.  **A second kV pair every day, after the shift,** with each seed within **0.3 cm** of plan. This is more than RT-IG-07 asks. In Phase 1 the seeds are 5.5 to 8.5 cm from isocenter, so 3 degrees of uncorrected pitch moves them 3 to 4 mm. The other limits are the department routine (1.0 cm, 3 degrees).

4.  **CBCT** on fractions 1 to 3, then weekly, plus fraction 26 for the new isocenter. It is a check only, with no shifts from it. You are at Ord for fractions 2 and 3, so please plan to review those from there.

##### Why not AP and lateral

The left hip replacement covers the seeds on a lateral. At 45 degrees, FM1 and FM2 land within 3 mm of each other, closer than the 5 mm the software needs. At 20 and 315 (65 degrees apart), every seed is clear of the metal and at least 14 mm from the next one.

## 20418\_P1\_kV020.png

[Open the file](output/20418_P1_kV020.png) · picture, 127 KB

Picture, 1024 x 768 pixels (127 KB).

## 20418\_P1\_kV315.png

[Open the file](output/20418_P1_kV315.png) · picture, 125 KB

Picture, 1024 x 768 pixels (125 KB).

## 20418\_P2\_kV020.png

[Open the file](output/20418_P2_kV020.png) · picture, 110 KB

Picture, 1024 x 768 pixels (110 KB).

## 20418\_P2\_kV315.png

[Open the file](output/20418_P2_kV315.png) · picture, 112 KB

Picture, 1024 x 768 pixels (112 KB).

## 20418\_setup\_sheet.pdf

[Open the file](output/20418_setup_sheet.pdf) · PDF, 1.0 MB

```
--- page 1 of 4 ---
IMAGE GUIDANCE SETUP SHEET
MRN 20418   |   FEET FIRST, SUPINE
Sandhills Cancer Center, TRILOGY1  |  Per RT-IG-07 rev 5  |  Not for use until signed by Dr. Patel (page 1)
Page 1 of 4
Site
Prostate + pelvic nodes
Physician
C. Patel, MD
Phase 1
P1_PelvNodes, fractions 1 to 25
First day
Mon 9/21/2026, 1:30 PM (40 min)
Phase 2
P2_ProstBoost, fractions 26 to 44
Every day
Seed match before beam, both phases
Four things that are different about this patient
1. He is feet first. Images come up with his feet at the top and his left on your left.
2. Match on three seeds only: FM1, FM2, FM3. The 4th seed is outside the prostate. Never use it.
3. No AP/lateral pair. Use kV source 20 and 315. On a lateral, the left hip metal covers the seeds.
4. Use the shifts on this sheet. The plan report shifts start from the CT user origin, not from his tattoos.
Position
Patient
Supine, feet toward the gantry. He is claustrophobic: keep him feet first.
Devices
Flat carbon overlay, lock bar F2. Medium knee sponge F4. Foot rest F6, feet banded (the band holds
his left leg from turning out).
Head, arms
Thin pillow, not indexed. Hands on chest, holding ring.
Tattoos
Set up to the three tattoos in one plane: anterior, right side, left side. The other anterior tattoo, 11.5
cm toward his head, is only for getting him straight.
Shifts (cm, couch readout change)
From / to
Isocenter moves, patient
direction
VRT
LNG
LAT
Couch goes
Tattoos to Phase 1
Fractions 1 to 25
Posterior 1.8
Superior (head) 3.9
Right 0.1
+1.8
+3.9
-0.1
Up 1.8, in 3.9,
0.1 to your left
Tattoos to Phase 2
Fractions 26 to 44
Posterior 0.8
Inferior (feet) 3.1
Right 0.1
+0.8
-3.1
-0.1
Up 0.8, out 3.1,
0.1 to your left
Phase 1 iso to Phase
2 iso
For reference
Anterior 1.0
Inferior (feet) 7.0
Right/left 0.0
-1.0
-7.0
0.0
Down 1.0, out 7.0.
Go in the room: over the 5
cm remote limit
VRT + is up. LNG + is in, toward the gantry. LAT + is to your right, standing at the end of the couch facing the gantry.
AP SSD, gantry 0, and the kV pair
AP SSD at
Plan
Day 1 reading
kV image
kV source
Gantry
Start technique
Tattoos
91.0 cm
1st
20
290
AP: 75 kV / 200 mA / 50 ms
Phase 1 iso
88.6 cm
2nd
315
225
Oblique: 95 kV / 200 mA / 160 ms
Phase 2 iso
90.8 cm
(fraction 26)
Both
Imager (kVD) at -50 cm
Not clear? Use oblique technique
for both
Couch after match, day 1 of
each phase
Phase 1: VRT ________ LNG ________ LAT ________
Phase 2: VRT ________ LNG ________ LAT ________
Physician approval, C. Patel, MD
Physics check of iso and shifts
Prepared by (planning)
____________________________
Date ______________
____________________________
Date ______________
____________________________
Date ______________

--- page 2 of 4 ---
IMAGE GUIDANCE SETUP SHEET
MRN 20418   |   FEET FIRST, SUPINE
Sandhills Cancer Center, TRILOGY1  |  Per RT-IG-07 rev 5  |  Not for use until signed by Dr. Patel (page 1)
Page 2 of 4
Every fraction, in this order
1
Bladder and
rectum
Empties his bladder, then drinks 16 oz of water 50 minutes before treatment (12:40 for a 1:30
slot). Rectum empty.
2
Set up
Tattoos, then the shift for the phase you are in. Check AP SSD. Off by more than 1.0 cm: recheck
tattoos and shift before imaging.
3
kV pair
kV source 20 (gantry 290), then 315 (gantry 225). Imager at -50 cm.
4
Seed match
Marker match on FM1, FM2, FM3. Check by eye that each circle is on the right seed in both
images. Compare with page 3 or 4.
5
Shift
Within limits: apply VRT, LNG and LAT. Do not apply RTN.
6
Second kV pair
Every day, after the shift. Each seed within 0.3 cm of its planned spot (about one seed length, the
size of the green circles on pages 3 and 4) in both images. Go by the picture, not just the
numbers: if he is rotated, the shift can read zero with the seeds still off.
7
Bone check
(Phase 1 only)
The nodes move with bone, not with the seeds. Run bone match on the second pair. Use sacrum
and pelvic bones, not the thigh bones or left hip. Read it, do not apply it. 0.5 cm or less on every
axis: go on.
8
CBCT, if due
See below.
9
Treat and record
Shifts, "marker match, 3 seeds", rotations, and the bone numbers in Phase 1.
CBCT: a check, not a match. Do not shift from it.
When
Fractions 1, 2, 3, then once a week. Always on fraction 26 (first day of Phase 2). Pelvis mode, after the
second kV pair, before beam.
Look at
Seeds on their planned spots. Prostate and seminal vesicles inside PTV_7920 (upper part only in
Phase 1). Rectum: no gas or stool pushing the prostate forward. Bladder: close to its contour, not clearly
smaller. Phase 1: pelvic bones and nodes lined up.
Do not worry
about
Phase 1 scans stop 8 cm from iso, so FM3 and the prostate apex are not on them. That is expected;
the kV pair covers FM3. The 4th seed shows beside the left seminal vesicle. The contour named FM4 is
on a calcification, not a seed.
Stop. No beam until it is fixed.
If you see this
Do this first
Still not right
Cannot clearly find all three seeds in both
images
Repeat once with the oblique technique. Do
not use the 4th seed or a calcification
instead
Call Dr. Patel. Do not treat on two
seeds, bone or CBCT without his
OK
Shift over 1.0 cm on any axis, or rotation
over 3 degrees
Go in, set up again from the tattoos,
re-image
Call Kathryn, then Dr. Patel
After the shift, a seed is over 0.3 cm off its
spot
Set up again once, re-image
Call Dr. Patel
Phase 1: bone reads over 0.5 cm on any
axis
Check bladder and rectum, set up again
once, re-image
Call Dr. Patel
CBCT: gas or stool pushing the prostate,
small bladder, or prostate outside
PTV_7920
Get him up, fix the bladder or rectum, set up
and image again
Call Dr. Patel
SSD still over 1.0 cm off, or images do not
look like this sheet
Check patient, plan, phase and couch shift
Call Kathryn
Dr. Patel: here Mon 9/21; Ord clinic Tue and Wed, by phone
Phone: ____________________
Kathryn Luna, physics: here Mon 9/21 until about 3 PM
Phone: ____________________

--- page 3 of 4 ---
IMAGE GUIDANCE SETUP SHEET
MRN 20418   |   FEET FIRST, SUPINE
Sandhills Cancer Center, TRILOGY1  |  Per RT-IG-07 rev 5  |  Not for use until signed by Dr. Patel (page 1)
Page 3 of 4
PHASE 1 P1_PelvNodes Fractions 1 to 25
kV source 20
Gantry 290
Source above him, 20 degrees
toward his right. Nearly an AP.
FM1 right base
FM2 left base
FM3 apex
FM3 is near the top edge, only
1.4 cm inside. If it is off the
picture, he is too far in. Set up
again.
4th seed sits toward his head
and left from FM2. Do not use it.
kV source 315
Gantry 225
Source above him, 45 degrees
toward his left.
FM1 and FM2 are well apart here.
FM3 is near the top edge again.
4th seed is at the edge of the hip
metal and may not show.
A small calcification may show
faintly below FM3. It is not a
seed.
Bone check: sacrum, pelvic rim and pubic bones. Leave out both thigh bones and the left hip. The seeds sit 5.5 to 8.5
cm toward his feet from iso, so a small rotation moves them. That is why there is a second pair. Green circles are 0.3 cm
in radius.

--- page 4 of 4 ---
IMAGE GUIDANCE SETUP SHEET
MRN 20418   |   FEET FIRST, SUPINE
Sandhills Cancer Center, TRILOGY1  |  Per RT-IG-07 rev 5  |  Not for use until signed by Dr. Patel (page 1)
Page 4 of 4
PHASE 2 P2_ProstBoost Fractions 26 to 44
kV source 20
Gantry 290
Source above him, 20 degrees
toward his right. Nearly an AP.
FM1 right base
FM2 left base
FM3 apex
The seeds are close around iso in
this phase.
4th seed sits toward his head
and left from FM2. Do not use it.
kV source 315
Gantry 225
Source above him, 45 degrees
toward his left.
FM1 and FM2 are well apart here.
4th seed is at the edge of the hip
metal and may not show.
A small calcification may show
faintly below FM3. It is not a
seed.
No bone check in Phase 2. The nodes are finished. Fraction 26: new isocenter and new shift from the tattoos (VRT
+0.8, LNG -3.1, LAT -0.1), and a CBCT that day. Green circles are 0.3 cm in radius.
```

## images.csv

[Open the file](output/images.csv) · CSV table, 1 KB

| file | plan\_id | kv\_source\_deg | gantry\_deg | sad\_mm | sid\_mm | pixel\_mm\_at\_iso | iso\_col | iso\_row |
|---|---|---|---|---|---|---|---|---|
| 20418\_P1\_kV020.png | P1\_PelvNodes | 20 | 290 | 1000 | 1500 | 0.258667 | 512 | 384 |
| 20418\_P1\_kV315.png | P1\_PelvNodes | 315 | 225 | 1000 | 1500 | 0.258667 | 512 | 384 |
| 20418\_P2\_kV020.png | P2\_ProstBoost | 20 | 290 | 1000 | 1500 | 0.258667 | 512 | 384 |
| 20418\_P2\_kV315.png | P2\_ProstBoost | 315 | 225 | 1000 | 1500 | 0.258667 | 512 | 384 |

## markers.csv

[Open the file](output/markers.csv) · CSV table, 1 KB

| plan\_id | marker\_id | x\_mm | y\_mm | z\_mm |
|---|---|---|---|---|
| P1\_PelvNodes | FM1 | 9.5 | 55.8 | 19.5 |
| P1\_PelvNodes | FM2 | -13.0 | 57.7 | -1.0 |
| P1\_PelvNodes | FM3 | -4.5 | 84.7 | 9.0 |
| P2\_ProstBoost | FM1 | 9.5 | -14.2 | 9.5 |
| P2\_ProstBoost | FM2 | -13.0 | -12.3 | -11.0 |
| P2\_ProstBoost | FM3 | -4.5 | 14.7 | -1.0 |
