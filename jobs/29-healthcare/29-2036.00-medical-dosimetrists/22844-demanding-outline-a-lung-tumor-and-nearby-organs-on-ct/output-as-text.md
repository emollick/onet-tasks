# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CB-26-0417\_review\_packet.pdf

[Open the file](output/CB-26-0417_review_packet.pdf) · PDF, 15.8 MB

```
--- page 1 of 20 ---
Note to Dr. Garrett: contours for CB-26-0417, right lower lobe SBRT
July 16, 2026  |  From Iron Mound Physics & Dosimetry
The structure set is finished: all 15 template structures, plus one I added. Two findings need your decision before Lars starts on
Monday. He has a pacemaker that the simulation record says he does not have, and the tumor touches the heart when he breathes
in, which makes this a central case rather than a peripheral one.
For your decision
1. Pacemaker (page 7). The CT shows a generator in the left upper chest with a
lead to the right ventricle. The sim record is marked "No" for a cardiac device, but
that answer was carried over from the April 29 intake. He was admitted June 8 to
12 for syncope, so it was probably placed then; the discharge summary has not
arrived. The generator is 19 cm from the PTV. The lead passes within 3 cm of it.
I suggest: correct the record now and ask cardiology for the device make and
model, whether he depends on pacing, and a device check before and after
treatment. Please hold the first fraction, not the planning, until that is in. We
would plan at 10 MV or below, keep beams off the generator, and report its
dose.
2. Central, not peripheral (page 6). On your T50 phase the tumor is 4 mm clear
of the heart. By end-inhale it has moved down and inward against it, and 2.5 cc of
the PTV overlaps the heart. RTOG 0813 calls a PTV that touches the pericardium
central. At 54 Gy in 3, that overlap would far exceed the usual 3-fraction heart limit
(30 Gy maximum).
I suggest: change the directive to Central and prescribe 50 Gy in 5 fractions,
where RTOG 0813 accepts full dose to a small part of the heart. Lars needs this
by Monday because the number of fractions sets his dose limits.
3. Large motion (page 3). The tumor moves 15 mm head to foot. Compression
was already tried and he could not tolerate it.
I suggest: go ahead in free breathing with this IGTV, as you directed. If you
would rather gate, tell me and I will rebuild the targets for the gated phases.
4. Staging scan. The PET/CT is from April 21. It will be 14 weeks old by the week
of July 27.
I suggest: repeat it before the first fraction, if that can be done without another
delay.
How I built the targets
• GTV: yours, unchanged. I have no questions about it.
• IGTV: I carried your GTV to the other nine phases, matched it
to the tumor on each one, and joined all ten positions. I did not
use the MIP, because the liver dome hides the lowest four
slices of tumor travel on it.
• PTV: IGTV plus 5 mm in all directions. I did not trim it off the
heart or liver.
Tumor motion
Range
Head to foot
15 mm
Left to right
8 mm
Front to back
5 mm
Straight-line, combined
18 mm
Volume
cc
Your GTV (T50)
5.4
IGTV
12.6
PTV
35.1
Worth a look as you flip through
• Stomach includes his hiatal hernia, which sits behind the
heart. The auto-contours had put it in the heart and
esophagus.
• Lung_L includes the collapsed left lower lobe described on
the PET/CT.
• Heart, GreatVes, SpinalCord follow RTOG 0813 as your
template asks: heart from just below the aortic arch, SVC and
IVC (not aorta) for a right-sided tumor, and the cord drawn as
the bony canal.
• Pacemaker is the structure I added. It covers the generator
only.
Page 2 lists every structure and where to find it.
CB-26-0417  |  Contours for physician review, not yet approved
Page 1 of 20

--- page 2 of 20 ---
Structure list and where to look
All contours are on the 4D average CT. z is in mm from the sim marks, + is toward the head. Axial images are shown from the feet: patient right is on
the left of the picture.
Name
cc
Top z
Bottom z
Status
What was done
Pages
Body
21302.2
228
-132
Edited
Draft kept on 110 of 121 slices. Skin redrawn at the back of the neck on 11 slices (z 198 to 228), where the
draft cut across it. Couch and cushion are outside. Upper arms are clipped by the scan field of view.
7-9, 14-20
IGTV
12.6
15
-18
New
Physician GTV (T50) carried unchanged to the other nine phases, matched to the tumor on each, and all
ten positions joined. Drawn on the average CT. The MIP was not used: the liver dome hides the tumor on it
from z -9 down.
3-9, 12, 18
PTV
35.1
21
-24
New
IGTV + 5 mm in every direction. Not trimmed off the heart or liver. Slices are 3 mm, so the top and bottom
margins come out at 6 mm.
4-9, 12, 17, 18
Lung_L
2312.7
189
-129
Edited
Added the collapsed left lower lobe (z -3 to -54), which the draft left out. Removed colon gas (z -96 to -129)
and hernia gas (z 0 to -27) that the draft counted as lung. Small vessels filled in, edges redrawn.
8, 10-20
Lung_R
2450.8
189
-120
Edited
Tumor region added; the draft stopped around it. Hilum cleaned up, small vessels filled in, edges redrawn.
This is the whole lung, so it includes the IGTV.
8-20
Lungs-IGTV
4750.9
189
-129
New
Lung_L and Lung_R joined, less IGTV. This is the RTOG 0813 lung for dose limits.
9
Heart
703.6
108
-33
Edited
Top raised from z 57 to z 108, just below the aortic arch (RTOG 0813). Hiatal hernia taken out (z 3 to -24).
Low right atrium added (z -12 to -24). SVC taken out (z 39 to 57). Outer edge moved out about 3 mm
against the lung so the whole pericardium is included.
6-13, 16-18
GreatVes
76.6
147
-132
New
Vena cava, because the tumor is right-sided (RTOG 0813). SVC z 147 to 39, IVC z -27 to -132. Nothing
from z 36 to -24 by design: that stretch is right atrium, in Heart.
8-13, 15-20
Trachea
43.7
228
111
Edited
Draft kept on z 228 to 111. Cut off at z 111, 2 cm above the carina (z 87). The draft ran on into the right
main bronchus.
8-10, 14-16
Bronchus_Prox
44.6
108
36
New
Last 2 cm of trachea, carina, both main bronchi, and the lobar bronchi including intermedius, middle lobe
and lingula, ending at the first segmental branch (RTOG 0813).
8-11, 16, 17
Esophagus
29.4
228
9
Edited
Now ends at z 9, where it enters the hiatal hernia. Below that the draft was drawn inside the stomach.
Trimmed slightly where it touched the trachea or bronchi.
8-12, 14-18
SpinalCord
109.5
228
-132
Edited
Redrawn to the bony canal (RTOG 0813); the draft followed the cord itself. Missing slices z 12 to -9 filled,
and extended from z -63 to the bottom of the scan.
9, 12-20
Stomach
354.8
6
-132
Edited
Hiatal hernia behind the heart added (z 6 to -36). Trimmed off the aorta (z -39 to -75). Draft kept on 19
slices.
8, 9, 12, 13, 18-20
Liver
1357.1
-18
-132
Edited
Right kidney (z -90 down) and IVC taken out. Dome redrawn to its average position (z -18 to -42); it is
blurred by breathing, so that edge is a judgment. Overlap with the right atrium removed. On z -18 the IGTV
area is left to the lung.
5, 8, 9, 12, 13, 18-20
Chestwall_R
734.8
51
-54
New
2 cm shell outside the right lung, sternal edge to vertebral body, z 51 to -54 (3 cm above and below the
PTV). Treated side only, so there is no Chestwall_L.
8, 9, 12, 13, 17-19
Pacemaker
14.1
168
126
New
(added)
Not on the template. Pulse generator and connector block in the left upper chest. The lead is not
contoured.
7, 8, 15
CB-26-0417  |  Contours for physician review, not yet approved
Page 2 of 20

--- page 3 of 20 ---
Tumor motion through the breathing cycle
Green is your GTV carried to that phase. Red is the IGTV, which covers all ten. Top row is coronal, bottom row axial through the center of the tumor.
Lung window.
T00 end inhale
R
L
T00 end inhale, z -9
R
L
T20
R
L
T20, z -3
R
L
T50 end exhale (your GTV)
R
L
T50 end exhale, z 6
R
L
T80
R
L
T80, z -3
R
L
IGTV
Heart
GTV at that phase
CB-26-0417  |  Contours for physician review, not yet approved
Page 3 of 20

--- page 4 of 20 ---
Targets, every slice: z 21 to 0
Average CT, lung window. On the average the tumor is blurred by motion, so it looks smaller and fainter than the IGTV.
z 21
R
L
z 18
R
L
z 15
R
L
z 12
R
L
z 9
R
L
z 6
R
L
z 3
R
L
z 0
R
L
IGTV
PTV
Heart
CB-26-0417  |  Contours for physician review, not yet approved
Page 4 of 20

--- page 5 of 20 ---
Targets, every slice: z -3 to -24
Average CT, lung window. The large gray shape on the left is the liver dome, blurred by breathing. The IGTV here is where the tumor sits near
end-inhale.
z -3
R
L
z -6
R
L
z -9
R
L
z -12
R
L
z -15
R
L
z -18
R
L
z -21
R
L
z -24
R
L
IGTV
PTV
Heart
Liver
CB-26-0417  |  Contours for physician review, not yet approved
Page 5 of 20

--- page 6 of 20 ---
Why this is central: the tumor reaches the heart
Left: end exhale, 4 mm between tumor and heart. Middle: end inhale, the tumor rests against the heart. Right: on the average CT (z -6), the PTV
crosses the heart contour. Overlap is 2.5 cc in total. The IGTV is 2.5 cm from the bronchial tree, so the heart is what makes the case central.
T50 end exhale, z 6
R
L
T00 end inhale, z -9
R
L
Average CT, z -6, soft tissue
R
L
Why the MIP was not used for the IGTV. On the MIP the IGTV matches the tumor down to z -6. From z -9 to -18 the liver dome covers it, and the MIP
alone would have missed the bottom of the tumor's travel.
MIP, z 6
R
L
MIP, z -6
R
L
MIP, z -12
R
L
MIP, z -18
R
L
IGTV
PTV
Heart
GTV at that phase
CB-26-0417  |  Contours for physician review, not yet approved
Page 6 of 20

--- page 7 of 20 ---
Pacemaker found on the planning CT
Left: front view built from the CT. Generator in the left upper chest, 19 cm from the PTV; the thin bright line is the lead. Right: generator on axial slices,
and the lead in the right ventricle (z -12). The lead's closest point to the PTV is 2.8 cm.
Front view from CT
R
L
z 153
R
L
z 141
R
L
z -12, lead in right ventricle
R
L
Pacemaker
PTV
IGTV
Heart
Body
CB-26-0417  |  Contours for physician review, not yet approved
Page 7 of 20

--- page 8 of 20 ---
Coronal views
Average CT, soft tissue window. Edges look stepped because slices are 3 mm thick.
y -1, through the tumor
R
L
y 6, airway and hernia
R
L
y -24, SVC and heart
R
L
y -84, pacemaker
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 8 of 20

--- page 9 of 20 ---
Sagittal views, and Lungs-IGTV
Average CT, soft tissue window. Edges look stepped because slices are 3 mm thick. Front of the patient is on the left.
x -64, through the tumor
A
P
x 4, spinal canal, esophagus, hernia
A
P
x -27, IVC
A
P
Lungs-IGTV (average CT, lung window). Both lungs as one structure, with the IGTV cut out.
z 60
R
L
z 6
R
L
z -6
R
L
z -12
R
L
z -18
R
L
z -36
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
Lungs-IGTV
CB-26-0417  |  Contours for physician review, not yet approved
Page 9 of 20

--- page 10 of 20 ---
Airway, great vessels and heart base: every slice, z 111 to 69
Average CT, lung window. Carina at z 87. Trachea changes to Bronchus_Prox at z 108. Heart starts at z 108, just below the aortic arch.
z 111
R
L
z 108
R
L
z 105
R
L
z 102
R
L
z 99
R
L
z 96
R
L
z 93
R
L
z 90
R
L
z 87
R
L
z 84
R
L
z 81
R
L
z 78
R
L
z 75
R
L
z 72
R
L
z 69
R
L
Trachea
Bronchus_Prox
Heart
GreatVes
Esophagus
Lung_R
Lung_L
CB-26-0417  |  Contours for physician review, not yet approved
Page 10 of 20

--- page 11 of 20 ---
Airway, great vessels and heart base: every slice, z 66 to 36
Average CT, lung window. Carina at z 87. Trachea changes to Bronchus_Prox at z 108. Heart starts at z 108, just below the aortic arch.
z 66
R
L
z 63
R
L
z 60
R
L
z 57
R
L
z 54
R
L
z 51
R
L
z 48
R
L
z 45
R
L
z 42
R
L
z 39
R
L
z 36
R
L
Trachea
Bronchus_Prox
Heart
GreatVes
Esophagus
Lung_R
Lung_L
CB-26-0417  |  Contours for physician review, not yet approved
Page 11 of 20

--- page 12 of 20 ---
Heart, hernia, liver dome and collapsed left lower lobe: every slice, z 15 to -27
Average CT, soft tissue window. The hernia (Stomach) lies between heart and spine from z 6 to -36. The collapsed left lower lobe is the bright area
beside the aorta.
z 15
R
L
z 12
R
L
z 9
R
L
z 6
R
L
z 3
R
L
z 0
R
L
z -3
R
L
z -6
R
L
z -9
R
L
z -12
R
L
z -15
R
L
z -18
R
L
z -21
R
L
z -24
R
L
z -27
R
L
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
CB-26-0417  |  Contours for physician review, not yet approved
Page 12 of 20

--- page 13 of 20 ---
Heart, hernia, liver dome and collapsed left lower lobe: every slice, z -30 to -57
Average CT, soft tissue window. The hernia (Stomach) lies between heart and spine from z 6 to -36. The collapsed left lower lobe is the bright area
beside the aorta.
z -30
R
L
z -33
R
L
z -36
R
L
z -39
R
L
z -42
R
L
z -45
R
L
z -48
R
L
z -51
R
L
z -54
R
L
z -57
R
L
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
CB-26-0417  |  Contours for physician review, not yet approved
Page 13 of 20

--- page 14 of 20 ---
All structures, whole scan: z 228 to 180
Average CT, soft tissue window, every second slice (6 mm).
z 228
R
L
z 222
R
L
z 216
R
L
z 210
R
L
z 204
R
L
z 198
R
L
z 192
R
L
z 186
R
L
z 180
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 14 of 20

--- page 15 of 20 ---
All structures, whole scan: z 174 to 126
Average CT, soft tissue window, every second slice (6 mm).
z 174
R
L
z 168
R
L
z 162
R
L
z 156
R
L
z 150
R
L
z 144
R
L
z 138
R
L
z 132
R
L
z 126
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 15 of 20

--- page 16 of 20 ---
All structures, whole scan: z 120 to 72
Average CT, soft tissue window, every second slice (6 mm).
z 120
R
L
z 114
R
L
z 108
R
L
z 102
R
L
z 96
R
L
z 90
R
L
z 84
R
L
z 78
R
L
z 72
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 16 of 20

--- page 17 of 20 ---
All structures, whole scan: z 66 to 18
Average CT, soft tissue window, every second slice (6 mm).
z 66
R
L
z 60
R
L
z 54
R
L
z 48
R
L
z 42
R
L
z 36
R
L
z 30
R
L
z 24
R
L
z 18
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 17 of 20

--- page 18 of 20 ---
All structures, whole scan: z 12 to -36
Average CT, soft tissue window, every second slice (6 mm).
z 12
R
L
z 6
R
L
z 0
R
L
z -6
R
L
z -12
R
L
z -18
R
L
z -24
R
L
z -30
R
L
z -36
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 18 of 20

--- page 19 of 20 ---
All structures, whole scan: z -42 to -90
Average CT, soft tissue window, every second slice (6 mm).
z -42
R
L
z -48
R
L
z -54
R
L
z -60
R
L
z -66
R
L
z -72
R
L
z -78
R
L
z -84
R
L
z -90
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 19 of 20

--- page 20 of 20 ---
All structures, whole scan: z -96 to -132
Average CT, soft tissue window, every second slice (6 mm).
z -96
R
L
z -102
R
L
z -108
R
L
z -114
R
L
z -120
R
L
z -126
R
L
z -132
R
L
Body
IGTV
PTV
Lung_L
Lung_R
Heart
GreatVes
Trachea
Bronchus_Prox
Esophagus
SpinalCord
Stomach
Liver
Chestwall_R
Pacemaker
CB-26-0417  |  Contours for physician review, not yet approved
Page 20 of 20
```

## CB-26-0417\_RS\_final.json

[Open the file](output/CB-26-0417_RS_final.json) · JSON data, 1.9 MB

```
{"format":"contour-exchange/1.2","case":"CB-26-0417","frame_of_reference":"1.2.826.0.1.3680043.9.7717.26.417.20260714","image":"CB-26-0417_AVG.nrrd","label":"FINAL FOR PHYSICIAN REVIEW - NOT APPROVED","units":"mm","coordinate_system":"LPS","slice_spacing":3,"rois":[
{"number":1,"name":"Body","color":[160,160,160],"type":"EXTERNAL","contours":[
 {"z":-132,"points":[[-47.9,-108.9],[-6.8,-111.1],[26.4,-110.6],[47.9,-108.9],[79.1,-103.1],[96.7,-97.2],[116.2,-87.5],[129.9,-77.4],[139.8,-67.4],[150.1,-51.8],[153.6,-43.9],[157.6,-30.3],[159.8,-12.7],[159.7,14.6],[156.1,36.1],[150.1,51.8],[141.6,65.1],[127.9,79.1],[116.2,87.5],[100.6,95.6],[85.0,101.3],[71.3,105.0],[47.9,108.9],[26.4,110.6],[-22.5,110.8],[-45.9,109.1],[-61.5,106.9],[-79.1,103.1],[-90.8,99.4],[-106.4,92.8],[-120.1,85.0],[-129.9,77.4],[-139.8,67.4],[-148.0,55.7],[-153.6,43.9],[-157.6,30.3],[-159.7,14.6],[-159.9,-10.7],[-158.0,-28.3],[-153.6,-43.9],[-148.0,-55.7],[-139.8,-67.4],[-127.9,-79.1],[-116.2,-87.5],[-100.6,-95.6],[-85.0,-101.3],[-71.3,-105.0]]},
 {"z":-129,"points":[[-47.9,-109.0],[-4.9,-111.1],[28.3,-110.5],[49.8,-108.7],[79.1,-103.1],[96.7,-97.3],[116.2,-87.6],[127.9,-79.2],[139.9,-67.4],[145.7,-59.6],[152.1,-47.9],[157.7,-30.3],[160.0,-12.7],[159.7,16.6],[155.7,38.1],[150.2,51.8],[141.6,65.3],[127.9,79.2],[116.2,87.6],[102.5,94.8],[86.9,100.8],[71.3,105.1],[47.9,109.0],[26.4,110.7],[-24.4,110.8],[-61.5,107.0],[-79.1,103.1],[-96.7,97.3],[-110.4,90.9],[-122.1,83.7],[-131.8,75.8],[-139.9,67.4],[-148.1,55.7],[-153.7,43.9],[-157.7,30.3],[-159.9,14.6],[-160.0,-12.7],[-157.7,-30.3],[-153.7,-43.9],[-147.5,-56.7],[-139.9,-67.4],[-127.9,-79.2],[-116.2,-87.6],[-102.5,-94.8],[-86.9,-100.8],[-71.3,-105.1]]},
 {"z":-126,"points":[[-49.8,-108.8],[-6.8,-111.2],[28.3,-110.6],[49.8,-108.8],[79.1,-103.2],[96.7,-97.4],[114.2,-88.9],[127.9,-79.4],[140.1,-67.4],[150.4,-51.8],[153.9,-43.9],[157.4,-32.2],[160.0,-14.6],[159.9,16.6],[155.9,38.1],[150.4,51.8],[141.7,65.4],[127.9,79.4],[116.2,87.7],[102.5,94.9],[86.9,100.9],[71.3,105.2],[49.8,108.8],[26.4,110.8],[-24.4,110.9],[-61.5,107.1],[-79.1,103.2],[-92.8,98.9],[-106.4,93.1],[-120.1,85.2],[-131.8,76.0],[-140.1,67.4],[-147.5,57.0],[-153.9,43.9],[-157.9,30.3],[-160.0,14.6],[-160.0,-14.6],[-157.9,-30.3],[-153.9,-43.9],[-147.5,-57.0],[-140.1,-67.4],[-127.9,-79.4],[-116.2,-87.7],[-102.5,-94.9],[-86.9,-100.9],[-71.3,-105.2]]},
 {"z":-123,"points":[[-49.8,-108.9],[-10.7,-111.2],[26.4,-110.8],[49.8,-108.9],[71.3,-105.2],[92.8,-99.0],[110.4,-91.2],[126.0,-81.1],[137.7,-70.3],[143.6,-63.2],[149.6,-53.7],[154.0,-43.9],[157.6,-32.2],[160.0,-16.6],[160.2,12.7],[157.6,32.2],[151.5,49.8],[143.6,63.2],[131.8,76.2],[120.1,85.3],[106.4,93.2],[86.9,101.0],[71.3,105.2],[49.8,108.9],[28.3,110.7],[-18.6,111.1],[-49.8,108.9],[-71.3,105.2],[-86.9,101.0],[-102.5,95.0],[-114.3,89.0],[-126.0,81.1],[-137.7,70.3],[-146.1,59.6],[-152.4,47.9],[-157.6,32.2],[-159.9,18.6],[-160.4,-4.9],[-159.4,-22.5],[-155.4,-40.0],[-148.4,-55.7],[-141.8,-65.4],[-131.8,-76.2],[-120.1,-85.3],[-106.4,-93.2],[-86.9,-101.0],[-71.3,-105.2]]},
 {"z":-120,"points":[[-49.8,-109.0],[-12.7,-111.2],[26.4,-110.9],[49.8,-109.0],[73.2,-104.9],[92.8,-99.1],[110.4,-91.3],[123.7,-83.0],[137.7,-70.6],[143.6,-63.4],[149.8,-53.7],[154.2,-43.9],[157.8,-32.2],[160.1,-16.6],[160.3,12.7],[157.8,32.2],[151.7,49.8],[143.6,63.4],[131.8,76.4],[120.1,85.5],[106.4,93.3],[92.8,99.1],[73.2,104.9],[49.8,109.0],[30.3,110.7],[-18.6,111.2],[-51.8,108.7],[-71.3,105.3],[-86.9,101.1],[-102.5,95.1],[-114.3,89.1],[-126.0,81.3],[-137.7,70.6],[-145.5,60.6],[-151.7,49.8],[-157.8,32.2],[-159.8,20.5],[-160.5,-2.9],[-159.6,-22.5],[-155.6,-40.0],[-149.8,-53.7],[-142.0,-65.4],[-133.1,-75.2],[-120.1,-85.5],[-106.4,-93.3],[-92.8,-99.1],[-73.2,-104.9]]},
 {"z":-117,"points":[[-51.8,-108.8],[-12.7,-111.3],[28.3,-110.9],[49.8,-109.1],[73.2,-105.0],[92.8,-99.2],[110.4,-91.4],[126.0,-81.4],[139.0,-69.3],[149.9,-53.7],[153.6,-45.9],[157.5,-34.2],[160.2,-16.6],[160.3,14.6],[158.0,32.2],[151.9,49.8],[143.7,63.5],[131.2,77.1],[120.1,85.6],[106.4,93.4],[92.8,99.2],[73.2,105.0],[51.8,108.8],[30.3,110.8],[-22.5,111.1],[-49.8,109.1],[-63.5,107.0],[-81.1,103.0],[-92.8,99.2],[-106.4,93.4],[-120.1,85.6],[-131.2,77.1],[-139.0,69.3],[-147.6,57.6],[-153.6,45.9],[-157.5,34.2],[-160.0,20.5],[-160.7,-2.9],[-159.7,-22.5],[-155.8,-40.0],[-149.9,-53.7],[-142.2,-65.4],[-131.8,-76.6],[-120.1,-85.6],[-106.4,-93.4],[-92.8,-99.2],[-73.2,-105.0]]},
 {"z":-114,"points":[[-51.8,-108.9],[-12.7,-111.3],[28.3,-111.0],[51.8,-108.9],[73.2,-105.0],[92.8,-99.3],[110.4,-91.5],[126.0,-81.5],[139.6,-68.8],[150.1,-53.7],[153.8,-45.9],[157.7,-34.2],[160.5,-14.6],[160.6,12.7],[159.6,24.4],[157.7,34.2],[152.0,49.8],[143.9,63.5],[131.4,77.1],[120.1,85.7],[106.4,93.5],[92.8,99.3],[73.2,105.0],[51.8,108.9],[30.3,110.9],[-24.4,111.1],[-49.8,109.1],[-63.5,107.1],[-81.1,103.1],[-92.8,99.3],[-106.4,93.5],[-120.1,85.7],[-131.4,77.1],[-139.6,68.8],[-147.8,57.6],[-153.8,45.9],[-157.7,34.2],[-160.3,16.6],[-160.9,-4.9],[-159.6,-24.4],[-155.9,-40.0],[-147.8,-57.6],[-139.6,-68.8],[-131.4,-77.1],[-120.1,-85.7],[-106.4,-93.5],[-92.8,-99.3],[-73.2,-105.0]]},
 {"z":-111,"points":[[-51.8,-109.0],[-12.7,-111.4],[28.3,-111.0],[51.8,-109.0],[73.2,-105.1],[92.8,-99.4],[110.4,-91.6],[127.9,-80.2],[139.6,-69.0],[150.2,-53.7],[154.0,-45.9],[157.8,-34.2],[159.8,-24.4],[160.8,-12.7],[160.9,10.7],[159.5,26.4],[154.0,45.9],[144.0,63.5],[131.5,77.1],[118.2,87.1],[106.4,93.6],[92.8,99.4],[73.2,105.1],[51.8,109.0],[30.3,110.9],[-24.4,111.2],[-49.8,109.2],[-63.5,107.1],[-81.1,103.1],[-92.8,99.4],[-106.4,93.6],[-118.2,87.1],[-129.3,79.1],[-139.6,69.0],[-148.0,57.6],[-155.4,42.0],[-159.5,26.4],[-160.8,12.7],[-161.1,-6.8],[-159.5,-26.4],[-155.4,-42.0],[-148.0,-57.6],[-139.6,-69.0],[-129.3,-79.1],[-118.2,-87.1],[-106.4,-93.6],[-92.8,-99.4],[-73.2,-105.1]]},
 {"z":-108,"points":[[-53.7,-108.8],[-12.7,-111.4],[28.3,-111.1],[51.8,-109.0],[73.2,-105.2],[92.8,-99.5],[112.0,-90.8],[127.9,-80.3],[139.6,-69.2],[150.4,-53.7],[157.4,-36.1],[159.6,-26.4],[160.8,-14.6],[161.2,8.8],[159.6,26.4],[154.1,45.9],[145.6,61.5],[139.6,69.2],[131.7,77.1],[118.2,87.3],[106.4,93.7],[92.8,99.5],[73.2,105.2],[51.8,109.0],[32.2,110.9],[-24.4,111.2],[-51.8,109.0],[-63.5,107.2],[-81.1,103.2],[-92.8,99.5],[-106.4,93.7],[-118.2,87.3],[-129.5,79.1],[-139.6,69.2],[-148.2,57.6],[-155.6,42.0],[-159.6,26.4],[-161.0,12.7],[-161.3,-6.8],[-159.6,-26.4],[-155.6,-42.0],[-149.4,-55.5],[-141.6,-66.9],[-131.7,-77.1],[-118.2,-87.3],[-106.4,-93.7],[-92.8,-99.5],[-73.2,-105.2]]},
 {"z":-105,"points":[[-53.7,-108.8],[-10.7,-111.5],[30.3,-111.1],[53.7,-108.8],[73.2,-105.3],[88.9,-100.9],[108.4,-92.9],[124.0,-83.4],[137.9,-71.3],[149.5,-55.7],[153.4,-47.9],[157.6,-36.1],[159.8,-26.4],[161.2,-12.7],[161.5,6.8],[159.8,26.4],[157.6,36.1],[154.2,45.9],[145.8,61.5],[133.8,75.4],[121.9,85.0],[108.4,92.9],[94.7,98.8],[75.2,104.8],[53.7,108.8],[34.2,110.8],[-14.6,111.5],[-32.2,111.0],[-53.7,108.8],[-73.2,105.3],[-88.9,100.9],[-102.5,95.6],[-118.2,87.4],[-129.6,79.1],[-137.9,71.3],[-145.8,61.5],[-151.6,51.8],[-157.6,36.1],[-160.1,24.4],[-161.6,1.0],[-160.1,-24.4],[-157.6,-36.1],[-151.6,-51.8],[-143.6,-64.6],[-133.8,-75.4],[-121.9,-85.0],[-108.4,-92.9],[-94.7,-98.8],[-75.2,-104.8]]},
 {"z":-102,"points":[[-53.7,-108.9],[-10.7,-111.6],[30.3,-111.1],[53.7,-108.9],[75.2,-104.9],[94.7,-99.0],[112.3,-90.9],[127.4,-81.1],[138.1,-71.3],[149.7,-55.7],[153.6,-47.9],[157.8,-36.1],[161.3,-14.6],[161.6,8.8],[159.6,28.3],[153.6,47.9],[146.0,61.5],[133.8,75.6],[122.1,85.0],[108.4,93.0],[94.7,99.0],[75.2,104.9],[53.7,108.9],[34.2,110.9],[-14.6,111.5],[-34.2,110.9],[-53.7,108.9],[-75.2,104.9],[-88.9,101.0],[-104.5,94.9],[-118.2,87.5],[-127.4,81.1],[-138.1,71.3],[-146.0,61.5],[-153.6,47.9],[-159.6,28.3],[-161.3,14.6],[-161.6,-8.8],[-159.9,-26.4],[-155.9,-42.0],[-151.8,-51.8],[-143.6,-64.9],[-133.8,-75.6],[-122.1,-85.0],[-108.4,-93.0],[-94.7,-99.0],[-75.2,-104.9]]},
 {"z":-99,"points":[[-53.7,-109.0],[-10.7,-111.6],[30.3,-111.2],[53.7,-109.0],[75.2,-105.0],[94.7,-99.1],[112.3,-91.1],[127.6,-81.1],[138.2,-71.3],[149.9,-55.7],[153.8,-47.9],[158.0,-36.1],[161.5,-14.6],[161.8,8.8],[159.8,28.3],[153.8,47.9],[144.8,63.5],[133.8,75.7],[122.1,85.1],[108.4,93.1],[94.7,99.1],[75.2,105.0],[53.7,109.0],[36.1,110.8],[-14.6,111.6],[-34.2,111.0],[-53.7,109.0],[-75.2,105.0],[-88.9,101.1],[-104.5,95.0],[-118.2,87.6],[-127.6,81.1],[-138.2,71.3],[-147.5,59.5],[-153.8,47.9],[-159.4,30.3],[-161.5,14.6],[-161.7,-10.7],[-159.8,-28.3],[-156.1,-42.0],[-149.9,-55.7],[-141.7,-67.4],[-131.8,-77.5],[-122.1,-85.1],[-108.4,-93.1],[-94.7,-99.1],[-75.2,-105.0]]},
 {"z":-96,"points":[[-41.4,-110.4],[-12.7,-111.7],[28.3,-111.3],[53.7,-109.1],[67.4,-106.8],[88.9,-101.2],[108.4,-93.3],[125.2,-83.0],[137.7,-72.0],[143.6,-65.3],[150.0,-55.7],[157.6,-38.1],[161.5,-16.6],[161.9,8.8],[159.6,30.3],[154.0,47.9],[145.5,62.7],[134.5,75.2],[122.1,85.2],[108.4,93.3],[94.7,99.2],[75.2,105.1],[55.7,108.8],[36.1,110.9],[-10.7,111.7],[-34.2,111.0],[-53.7,109.1],[-75.2,105.1],[-88.9,101.2],[-104.5,95.1],[-116.2,88.9],[-127.8,81.1],[-137.7,72.0],[-147.6,59.6],[-154.0,47.9],[-159.6,30.3],[-161.5,16.6],[-162.0,-2.9],[-161.3,-18.6],[-157.6,-38.1],[-152.1,-51.8],[-144.9,-63.5],[-135.7,-74.0],[-125.2,-83.0],[-112.3,-91.2],[-94.7,-99.2],[-83.0,-103.0],[-65.4,-107.2]]},
 {"z":-93,"points":[[-42.2,-110.4],[-10.7,-111.7],[30.3,-111.3],[53.7,-109.1],[67.4,-106.9],[88.9,-101.3],[108.4,-93.4],[125.4,-83.0],[137.7,-72.3],[145.5,-62.9],[150.2,-55.7],[157.8,-38.1],[161.7,-16.6],[162.1,6.8],[159.7,30.3],[155.8,43.9],[147.8,59.6],[135.7,74.3],[125.4,83.0],[112.3,91.3],[100.6,96.9],[83.0,103.1],[65.4,107.2],[38.1,110.8],[-6.8,111.8],[-34.2,111.1],[-53.7,109.1],[-83.0,103.1],[-100.6,96.9],[-112.3,91.3],[-125.4,83.0],[-137.7,72.3],[-147.8,59.6],[-154.1,47.9],[-159.7,30.3],[-161.5,18.6],[-162.1,1.0],[-161.5,-18.6],[-157.8,-38.1],[-151.4,-53.4],[-145.5,-62.9],[-135.7,-74.3],[-125.4,-83.0],[-112.3,-91.3],[-100.6,-96.9],[-83.0,-103.1],[-65.4,-107.2]]},
 {"z":-90,"points":[[-42.9,-110.4],[-14.6,-111.8],[22.5,-111.6],[40.0,-110.7],[67.4,-107.0],[88.9,-101.4],[108.4,-93.5],[125.6,-83.0],[137.7,-72.5],[149.4,-57.2],[153.4,-49.8],[157.9,-38.1],[161.7,-18.6],[162.2,6.8],[161.7,18.6],[159.9,30.3],[155.9,43.9],[148.0,59.6],[135.7,74.5],[122.1,85.5],[108.4,93.5],[94.7,99.3],[77.1,104.7],[55.7,109.0],[38.1,110.9],[-6.8,111.9],[-34.2,111.2],[-53.7,109.2],[-83.0,103.2],[-100.6,97.0],[-112.3,91.4],[-125.6,83.0],[-137.7,72.5],[-146.7,61.5],[-153.4,49.8],[-157.9,38.1],[-161.7,18.6],[-162.2,-2.9],[-161.4,-20.5],[-157.9,-38.1],[-151.4,-53.7],[-145.5,-63.2],[-135.7,-74.5],[-125.6,-83.0],[-112.3,-91.4],[-100.6,-97.0],[-83.0,-103.2],[-67.4,-107.0]]},
 {"z":-87,"points":[[-43.7,-110.4],[-14.6,-111.8],[20.5,-111.7],[40.0,-110.8],[67.4,-107.0],[90.8,-100.8],[108.4,-93.6],[125.8,-83.0],[137.7,-72.7],[149.4,-57.5],[157.4,-40.0],[161.6,-20.5],[162.3,6.8],[161.3,22.5],[159.6,32.2],[156.0,43.9],[147.5,60.6],[135.2,75.2],[122.1,85.6],[108.4,93.6],[94.7,99.4],[77.1,104.8],[55.7,109.0],[38.1,111.0],[-8.8,111.9],[-36.1,111.1],[-55.7,109.0],[-83.0,103.3],[-100.6,97.2],[-112.3,91.5],[-125.8,83.0],[-137.7,72.7],[-146.8,61.5],[-153.6,49.8],[-158.0,38.1],[-161.6,20.5],[-162.4,1.0],[-161.6,-20.5],[-158.0,-38.1],[-151.6,-53.7],[-144.0,-65.4],[-135.2,-75.2],[-125.8,-83.0],[-112.3,-91.5],[-100.6,-97.2],[-83.0,-103.3],[-67.4,-107.0]]},
 {"z":-84,"points":[[-44.4,-110.4],[-14.6,-111.9],[18.6,-111.8],[40.0,-110.9],[67.4,-107.1],[90.8,-100.9],[108.4,-93.6],[123.3,-85.0],[137.7,-72.9],[149.5,-57.6],[157.6,-40.0],[161.8,-20.5],[162.5,4.9],[161.5,22.5],[159.8,32.2],[155.5,45.9],[147.5,60.9],[135.4,75.2],[123.3,85.0],[108.4,93.6],[90.8,100.9],[77.1,104.9],[57.6,108.8],[40.0,110.9],[-6.8,112.0],[-36.1,111.2],[-55.7,109.1],[-85.0,102.8],[-100.6,97.3],[-116.2,89.5],[-127.9,81.5],[-137.7,72.9],[-147.5,60.9],[-153.8,49.8],[-159.8,32.2],[-161.8,20.5],[-162.5,-2.9],[-161.5,-22.5],[-157.6,-40.0],[-151.8,-53.7],[-144.1,-65.4],[-135.4,-75.2],[-123.3,-85.0],[-112.3,-91.6],[-100.6,-97.3],[-83.0,-103.3],[-67.4,-107.1]]},

… (the rest is in the original file)
```

## CB-26-0417\_structure\_log.xlsx

[Open the file](output/CB-26-0417_structure_log.xlsx) · Excel workbook, 9 KB

**Sheet: Structure log**

| CB-26-0417 - Structure log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Right lower lobe lung SBRT. Structure set CB-26-0417\_RS\_final.json, drawn on the 4D average CT (3 mm slices). Template LS-03 rev. 6. For physician review, not yet approved. |   |   |   |   |   |   |   |   |
| Volume = contour area x 3 mm, added over all slices. z is in mm from the sim marks, + is toward the head. |   |   |   |   |   |   |   |   |
| No. | Name | Type | Volume (cc) | Top slice (z, mm) | Bottom slice (z, mm) | Kept / edited / new | What was done | Auto-draft volume (cc) |
| 1 | Body | EXTERNAL | 21302.2 | 228 | -132 | Edited | Draft kept on 110 of 121 slices. Skin redrawn at the back of the neck on 11 slices (z 198 to 228), where the draft cut across it. Couch and cushion are outside. Upper arms are clipped by the scan field of view. | 21297.6 |
| 2 | IGTV | ITV | 12.6 | 15 | -18 | New | Physician GTV (T50) carried unchanged to the other nine phases, matched to the tumor on each, and all ten positions joined. Drawn on the average CT. The MIP was not used: the liver dome hides the tumor on it from z -9 down. | not in draft |
| 3 | PTV | PTV | 35.1 | 21 | -24 | New | IGTV + 5 mm in every direction. Not trimmed off the heart or liver. Slices are 3 mm, so the top and bottom margins come out at 6 mm. | not in draft |
| 4 | Lung\_L | ORGAN | 2312.7 | 189 | -129 | Edited | Added the collapsed left lower lobe (z -3 to -54), which the draft left out. Removed colon gas (z -96 to -129) and hernia gas (z 0 to -27) that the draft counted as lung. Small vessels filled in, edges redrawn. | 2232.9 |
| 5 | Lung\_R | ORGAN | 2450.8 | 189 | -120 | Edited | Tumor region added; the draft stopped around it. Hilum cleaned up, small vessels filled in, edges redrawn. This is the whole lung, so it includes the IGTV. | 2422.3 |
| 6 | Lungs-IGTV | ORGAN | 4750.9 | 189 | -129 | New | Lung\_L and Lung\_R joined, less IGTV. This is the RTOG 0813 lung for dose limits. | not in draft |
| 7 | Heart | ORGAN | 703.6 | 108 | -33 | Edited | Top raised from z 57 to z 108, just below the aortic arch (RTOG 0813). Hiatal hernia taken out (z 3 to -24). Low right atrium added (z -12 to -24). SVC taken out (z 39 to 57). Outer edge moved out about 3 mm against the lung so the whole pericardium is included. | 596.1 |
| 8 | GreatVes | ORGAN | 76.6 | 147 | -132 | New | Vena cava, because the tumor is right-sided (RTOG 0813). SVC z 147 to 39, IVC z -27 to -132. Nothing from z 36 to -24 by design: that stretch is right atrium, in Heart. | not in draft |
| 9 | Trachea | ORGAN | 43.7 | 228 | 111 | Edited | Draft kept on z 228 to 111. Cut off at z 111, 2 cm above the carina (z 87). The draft ran on into the right main bronchus. | 58.1 |
| 10 | Bronchus\_Prox | ORGAN | 44.6 | 108 | 36 | New | Last 2 cm of trachea, carina, both main bronchi, and the lobar bronchi including intermedius, middle lobe and lingula, ending at the first segmental branch (RTOG 0813). | not in draft |
| 11 | Esophagus | ORGAN | 29.4 | 228 | 9 | Edited | Now ends at z 9, where it enters the hiatal hernia. Below that the draft was drawn inside the stomach. Trimmed slightly where it touched the trachea or bronchi. | 36.2 |
| 12 | SpinalCord | ORGAN | 109.5 | 228 | -132 | Edited | Redrawn to the bony canal (RTOG 0813); the draft followed the cord itself. Missing slices z 12 to -9 filled, and extended from z -63 to the bottom of the scan. | 32.4 |
| 13 | Stomach | ORGAN | 354.8 | 6 | -132 | Edited | Hiatal hernia behind the heart added (z 6 to -36). Trimmed off the aorta (z -39 to -75). Draft kept on 19 slices. | 304.2 |
| 14 | Liver | ORGAN | 1357.1 | -18 | -132 | Edited | Right kidney (z -90 down) and IVC taken out. Dome redrawn to its average position (z -18 to -42); it is blurred by breathing, so that edge is a judgment. Overlap with the right atrium removed. On z -18 the IGTV area is left to the lung. | 1443.3 |
| 15 | Chestwall\_R | ORGAN | 734.8 | 51 | -54 | New | 2 cm shell outside the right lung, sternal edge to vertebral body, z 51 to -54 (3 cm above and below the PTV). Treated side only, so there is no Chestwall\_L. | not in draft |
| 16 | Pacemaker | OTHER | 14.1 | 168 | 126 | New (added) | Not on the template. Pulse generator and connector block in the left upper chest. The lead is not contoured. | not in draft |

**Sheet: Tumor motion**

| Tumor position by breathing phase, relative to the GTV on T50 |   |   |   |   |
|---|---|---|---|---|
| Millimeters. Found by matching the T50 tumor to each phase. Expect about 1 mm uncertainty. T00 = end inhale, T50 = end exhale. |   |   |   |   |
| Phase | Head-foot (+ = toward head) | Left-right (+ = toward patient left) | Front-back (+ = toward back) | Gap from GTV to heart contour (average CT) |
| T00 | -15.4 | 8.4 | -4.9 | 0 |
| T10 | -13.2 | 7.8 | -3.8 | 0 |
| T20 | -8.8 | 5.5 | -1.8 | 0.4 |
| T30 | -3.7 | 2.8 | -0.2 | 1.5 |
| T40 | -0.8 | 0.9 | 0 | 3.5 |
| T50 | 0 | 0 | 0 | 4.3 |
| T60 | -0.5 | 0 | -0.7 | 4 |
| T70 | -3.2 | 1.2 | -2 | 2.1 |
| T80 | -8.2 | 3.9 | -3.8 | 0.8 |
| T90 | -12.7 | 6.6 | -4.7 | 0 |
| Full range | 15.4 | 8.4 | 4.9 |   |
