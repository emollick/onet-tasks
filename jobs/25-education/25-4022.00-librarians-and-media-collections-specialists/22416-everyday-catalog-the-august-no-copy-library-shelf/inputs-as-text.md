# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## authority\_headings\_2026-08-14.csv

[Open the file](inputs/authority_headings_2026-08-14.csv) · CSV table, 13 KB

| auth\_tag | heading | source | see\_from | note |
|---|---|---|---|---|
| 100 | Abbott, Sharon | local |   |   |
| 100 | Aguirre, Marisol T. | local |   |   |
| 100 | Akers, Lou | local |   |   |
| 100 | Alston, Perry | local |   |   |
| 100 | Amsler, Gordon | local |   |   |
| 100 | Anguiano, Marta | local |   |   |
| 100 | Baca, Olivia | local |   |   |
| 100 | Ballard, Tessa | local |   |   |
| 100 | Bannister, Hope | local |   |   |
| 100 | Barnhill, Wesley | local |   |   |
| 100 | Barrera, Hector M. | local |   |   |
| 100 | Beasley, Norman K. | local |   |   |
| 100 | Birdwell, Harold G. | local |   |   |
| 100 | Blalock, Rory | local |   |   |
| 100 | Blankenship, Ora | local |   |   |
| 100 | Bledsoe, Warren T. | local |   |   |
| 100 | Boatwright, Sheila | local |   |   |
| 100 | Bolin, Thomas F. | local |   |   |
| 100 | Boyette, Lance | local |   |   |
| 100 | Bridwell, Cora | local |   |   |
| 100 | Broussard, Andre | local |   |   |
| 100 | Burdett, Simon | local |   |   |
| 100 | Calloway, Nora P. | local |   |   |
| 100 | Campbell, Iris | local |   |   |
| 100 | Cantu, Miriam | local |   |   |
| 100 | Carrico, Jan | local |   |   |
| 100 | Carter, Lamar | local |   |   |
| 100 | Cates, Iva | local |   |   |
| 100 | Cho, Daniel | local |   |   |
| 100 | Cobb, Janelle | local |   |   |
| 100 | Colquitt, James R. | local |   |   |
| 100 | Colvin, Rachel | local |   |   |
| 100 | Crisp, Deborah | local |   |   |
| 100 | Crowder, Van | local |   |   |
| 100 | Dalrymple, Owen | local |   |   |
| 100 | Delacroix, Simone | local |   |   |
| 100 | Dorsett, Wanda | local |   |   |
| 100 | Drummond, Celia | local |   |   |
| 100 | Dunnam, Kyle R. | local |   |   |
| 100 | Duplantis, Renee | local |   |   |
| 100 | Duvall, Ignatius P. | local |   |   |
| 100 | Easley, Ruth | local |   |   |
| 100 | Ellery, Graham | local |   |   |
| 100 | Engstrom, Maria | local |   |   |
| 100 | Esparza, Gloria | local |   |   |
| 100 | Espinoza, Alma L. | local |   |   |
| 100 | Fairchild, Nell | local |   |   |
| 100 | Farris, Cathleen | local |   |   |
| 100 | Farrow, Nathan | local |   |   |
| 100 | Feldkamp, Irene | local |   |   |
| 100 | Fenwick, Carl D. | local |   |   |
| 100 | Fontenot, Claire | local |   |   |
| 100 | Garrison, Lee | local |   |   |
| 100 | Garza, Adrian | local |   |   |
| 100 | Goodnight, Eula | local |   |   |
| 100 | Green, Joseph (Nurse) | local |   | RN, Step-Down Unit, Yellow House Health. Established 2023 for his poster on fall huddles. |
| 100 | Green, Joseph, 1931- | local | Green, J. (Joseph), 1931- | Cardiologist. "The failing heart," 1979. |
| 100 | Greer, Naomi | local |   |   |
| 100 | Guidry, Elaine | local |   |   |

… (291 more rows in the original file)

## local\_cataloging\_practices.docx

[Open the file](inputs/local_cataloging_practices.docx) · Word document, 39 KB

Yellow House Health Medical Library. Revised March 2026, F. Stephens. These are the points where we have had to choose. For everything else follow RDA and the MARC 21 formats.

#### 1. Records

**1.1** Original records are full level, RDA, ISBD punctuation, UTF-8. Cataloging language is English. Our MARC organization code is TxLYHH, in 040 \$a and \$c.

**1.2** Leave out 001, 003 and 005. Koha supplies them at load.

**1.3** One bibliographic record per title. Copies and volumes go in repeated 952 fields on that record.

**1.4** Staff DNP projects and theses are unpublished: code them as manuscript language material, with a production statement (264 second indicator 0) and a 502.

**1.5** Kits are cataloged as a unit from the container, with the parts listed in the record. Models are cataloged as three-dimensional objects.

#### 2. Call numbers

**2.1** Classify by the NLM scheme, using the numbers on our quick sheet. The call number goes in 060, second indicator 4: class in \$a, Cutter and date in \$b.

**2.2** Cutter for the main entry (the 1XX, or the title when there is no 1XX; skip the opening article). Use the LC table in section 7 and take two digits.

**2.3** Check the shelflist before you settle the number. If the Cutter already belongs to someone else in that class, add a third digit so that the two file in alphabetical order. Never change a number that is already on the shelf.

**2.4** A new edition, or a new meeting of a conference we already have, keeps the class and Cutter of the earlier one and takes its own date.

**2.5** Date is the publication date. For a set published over several years use the date of the first volume.

**2.6** Numbered series are classed separately by subject, and the series is traced (490 and 830).

**2.7** WX 28 has two Cutters. The first is for the hospital and the second for the main entry. Our own hospital is Y45 under every name it has had. Example: WX 28 Y45 L36 2014.

**2.8** The history of one disease goes with the disease, whatever shelf it lives on.

**2.9** Format prefix goes ahead of the class on the label and in 952 \$o, but not in 060: DVD, CD, KIT, MODEL, REF. Books in the circulating, local history and PFRC collections have no prefix.

#### 3. Description

**3.1** Give 336, 337 and 338 with term, code and \$2 in every record. Add 344, 346 and 347 as they apply for discs.

**3.2** Give access points for every named author, editor, translator and illustrator on the title page, and for the presenter, director, interviewer and people interviewed in our own productions. Use relationship designators (\$e).

**3.3** Our own departments, Foundation and Auxiliary always get an added entry when they produced or published the piece.

**3.4** Summary (520) for all audiovisual pieces, kits, models, PFRC titles, staff projects and local history. Contents (505) for sets, and for recordings with named tracks or chapters.

**3.5** Gifts: 541 with first indicator 0, method, donor and date received. Inscriptions and other facts about our copy go in a 590.

#### 4. Subjects

**4.1** Medical Subject Headings only, in 650 (geographic names in 651), second indicator 2. Two to five is usual. Add qualifiers in \$x where they help.

**4.2** Look in the authority headings file first. If a name is there, use that form. If a name or heading is not there, set it up in the form RDA or MeSH would give and carry on. Folake does the authority work after the load.

**4.3** Genre terms in 655 from LCGFT with \$2 lcgft where one fits. Everything shelved PFRC also gets "Consumer health materials" with \$2 local.

**4.4** A hospital that is the subject of a work goes in 610 under the name it had in the period covered.

#### 5. Koha fields

One 942 per record: \$2 nlm, \$c item type. One 952 per barcoded piece:

| **Subfield** | **What goes in it**                                    |
|--------------|--------------------------------------------------------|
| \$a and \$b  | Branch: MAIN, SOUTH or PFRC (same in both)             |
| \$c          | Shelving location: STACKS, REF, MEDIA, PFRC or LOCHIST |
| \$d          | Date received, YYYY-MM-DD                              |
| \$e          | Source, as on the receiving sheet                      |
| \$h          | Volume, for sets only (v.1)                            |
| \$o          | Full call number with prefix, without the volume       |
| \$p          | Barcode                                                |
| \$t          | Copy number                                            |
| \$v          | Value, no dollar sign                                  |
| \$y          | Item type: BK, AV, KIT, MODEL, REF or LH               |
| \$2          | nlm                                                    |
| \$7          | 1 (not for loan) for LOCHIST only; otherwise leave out |

A DVD already in the catalog looks like this:

> =942 \\\$2nlm\$cAV  
> =952 \\\$2nlm\$aMAIN\$bMAIN\$cMEDIA\$d2021-10-04\$eIn-house - Clinical Education  
> \$oDVD WB 290 T35 2021\$pBARCODE\$t1\$v15.00\$yAV

#### 6. Spine labels

**6.1** One label for each barcoded piece, in shelf order (prefix ignored), then branch and copy.

**6.2** Break the call number one part to a line: prefix, class letters, class number, Cutter (each Cutter on its own line), date, volume. Example: DVD / WB / 290 / T35 / 2021.

**6.3** Labels are 1 inch wide and 1½ inches high, bold sans serif, left aligned. We print on plain full-sheet label stock, letter size, and cut by hand, so put a light cutting line around each one. Print the barcode number and branch in small type just outside each label so it can be matched to the piece.

#### 7. Cutter table

| **When the name or title begins with** | **Second letter and the digit to use**    |
|----------------------------------------|-------------------------------------------|
| a vowel                                | b 2 d 3 l-m 4 n 5 p 6 r 7 s-t 8 u-y 9     |
| S                                      | a 2 ch 3 e 4 h-i 5 m-p 6 t 7 u 8 w-z 9    |
| Qu (third letter)                      | a 3 e 4 i 5 o 6 r 7 t 8 y 9               |
| any other consonant                    | a 3 e 4 i 5 o 6 r 7 u 8 y 9               |
| For the next digit, all names          | a-d 3 e-h 4 i-l 5 m-o 6 p-s 7 t-v 8 w-z 9 |

A letter that is not in the table takes the digit of the nearest letter before it, or the first digit if there is none. Ignore accents.

## nlm\_quick\_sheet.pdf

[Open the file](inputs/nlm_quick_sheet.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
NLM class numbers we use: quick sheet
Yellow House Health Medical Library. Rev. January 2026, F. Stephens.
Our short form of the NLM Classification, with captions in our words. Where a number has moved in the current NLM schedule, stay with ours.
1
QS  Human Anatomy
QS 4
General works
QS 17
Atlases
QT  Physiology
QT 104
General works
QU  Biochemistry. Nutrition
QU 145
Nutrition. Nutritional requirements
QV  Pharmacology
QV 55
Drug therapy (general)
QV 748
Dosage. Dosage calculation
QW  Microbiology. Immunology
QW 700
Infection
QY  Clinical Pathology
QY 4
Laboratory tests, general
QY 450
Blood gases. Blood chemistry
QZ  Pathology. Neoplasms
QZ 4
Pathology, general
QZ 200
Neoplasms, general
QZ 201
Neoplasms, popular works
QZ 266
Neoplasms, therapy
W  General Medicine. Health Professions
W 13
Dictionaries
W 20.5
Research
W 50
Ethics
W 62
Professional-patient relations
W 84
Health services. Delivery of health care
W 85
Patients. Patient attitudes
WA  Public Health
WA 100
General works
WA 110
Prevention and control of communicable diseases
WA 309
Women's health
WA 390
Rural health. Rural health services
WA 400
Occupational medicine. Occupational diseases.
Agricultural workers' diseases
WA 485
Occupational accidents. Safety measures in the
workplace
WA 590
Health education. Patient education programs
WA 950
Biostatistics
WB  Practice of Medicine
WB 100
General works
WB 105
Emergency medicine. Medical emergencies
WB 110
Family practice
WB 115
Internal medicine. Hospital medicine
WB 120
Popular medicine
WB 141
Diagnosis, general
WB 200
Physical examination
WB 290
Medical history taking
WB 310
Palliative care. Terminal care
WB 320
Rehabilitation
WB 400
Diet therapy
WB 460
Physical therapy
WB 541
Exercise
WC  Communicable Diseases
WC 503
HIV infections
WC 555
Poliomyelitis
WD  Nutritional and Metabolic Disorders
WD 200
Metabolic diseases
WE  Musculoskeletal System
WE 168
Orthopedics
WE 344
Arthritis
WE 870
Knee. Knee joint
WF  Respiratory System
WF 140
Respiratory tract diseases
WF 200
Tuberculosis
WF 553
Asthma
WF 600
Chronic obstructive pulmonary disease
WF 980
Thoracic surgery. Chest tubes
WG  Cardiovascular System
WG 100
General works
WG 120
Cardiovascular diseases
WG 140
Electrocardiography
WG 166
Cardiovascular drug therapy
WG 205
Cardiac arrest. Resuscitation
WG 300
Coronary disease. Myocardial infarction
WG 340
Hypertension
WG 370
Heart failure
WI  Digestive System
WI 100
General works
WJ  Urogenital System
WJ 151
Urinary tract infections (hospital- or
device-acquired, see WX 167)
WJ 300
Kidney diseases
WJ 378
Dialysis
WK  Endocrine System
WK 810
Diabetes mellitus, for clinicians
WK 819
Diabetic diet. Cookery
WK 835
Diabetes complications
WK 850
Diabetes, for patients and families
WL  Nervous System
WL 140
Nervous system diseases
WL 141
Neurologic examination
WL 354
Brain injuries
WL 356
Stroke (nursing, see WY 160.5)
WL 359
Parkinson disease
WL 385
Epilepsy
WL 704
Pain
WM  Psychiatry
WM 100
General works

--- page 2 of 2 ---
NLM class numbers we use: quick sheet
Yellow House Health Medical Library. Rev. January 2026, F. Stephens.
Our short form of the NLM Classification, with captions in our words. Where a number has moved in the current NLM schedule, stay with ours.
2
WM 171
Depression
WM 172
Anxiety
WM 270
Substance-related disorders
WM 420
Psychotherapy
WN  Radiology. Diagnostic Imaging
WN 180
Diagnostic imaging, general
WO  Surgery
WO 100
General works
WO 185
Wound healing. Wound care
WO 200
Anesthesia
WO 700
Wounds and injuries. Trauma
WO 704
Burns
WP  Gynecology
WP 100
General works
WP 870
Breast neoplasms
WQ  Obstetrics
WQ 100
General works
WQ 175
Prenatal care
WQ 240
Pregnancy complications
WR  Dermatology
WR 140
Skin diseases
WS  Pediatrics
WS 100
General works
WS 113
Infant and child care by parents. Teaching materials
for parents
WS 125
Breast feeding. Infant feeding
WS 141
Pediatric diagnosis
WS 205
Pediatric emergencies
WS 420
Newborn infant, for clinicians
WS 430
Sudden infant death
WT  Geriatrics. Chronic Disease
WT 100
Geriatrics, general
WT 120
Long-term care. Nursing homes
WT 155
Alzheimer disease. Dementia
WX  Hospitals and Other Health Facilities
WX 28
Individual hospitals. History (see local practices, 2.7)
WX 150
Hospital administration
WX 153
Hospital quality
WX 167
Infection control in hospitals. Cross infection,
including device-related
WX 185
Hospital safety. Disaster planning
WX 215
Emergency service, administration
WX 218
Intensive care units
WY  Nursing
WY 11
History of nursing
WY 18
Nursing education
WY 18.2
Examination questions
WY 20.5
Nursing research
WY 100
Nursing care, general
WY 105
Supervision. Nursing administration
WY 106
Community health nursing
WY 107
Transcultural nursing
WY 115
Home care nursing
WY 128
Advanced practice nursing
WY 150
Medical-surgical nursing
WY 152
Geriatric nursing
WY 152.5
Cardiovascular nursing
WY 154
Critical care nursing
WY 154.2
Emergency nursing
WY 156
Oncologic nursing
WY 157
Maternal and neonatal nursing
WY 159
Pediatric nursing
WY 160
Psychiatric nursing
WY 160.5
Neurologic nursing. Stroke nursing
WY 161
Surgical nursing
WY 162
Operating room nursing
WY 164
Urologic and nephrologic nursing
WY 195
Practical nursing
WZ  History of Medicine
WZ 70
History of medicine, United States and regional
WZ 100
Biography, individual
```

## nocopy\_shelf\_scans\_aug2026.pdf

[Open the file](inputs/nocopy_shelf_scans_aug2026.pdf) · PDF, 2.2 MB

```
--- page 1 of 24 ---
TRAY 1   sheet 1 of 2   title page / verso
RURAL STROKE NURSING
From First Call to Transfer
SECOND EDITION
Marisol T. Aguirre, MSN, RN, SCRN
Llano Press
Amarillo, Texas
Copyright © 2026 by Marisol T. Aguirre. All rights reserved.
First edition published 2019. Second edition 2026.
Published by Llano Press, P.O. Box 2214, Amarillo, Texas
No part of this book may be reproduced without written permission of the
publisher, except for brief quotation in reviews.
Drug doses and time windows were checked against guidance current at press
time. Follow the protocols of your own facility.
Library of Congress Control Number: 2026931184
ISBN 978-1-967402-13-7 (paperback)
ISBN 978-1-967402-14-4 (e-book)
Drawings by Teresa Vick
Printed in the United States of America

--- page 2 of 24 ---
TRAY 1   sheet 2 of 2   contents / back cover
CONTENTS
Preface to the Second Edition
ix
Preface to the First Edition
xiii
1 Stroke in the Rural Hospital
1
2 The First Call: Working with EMS
19
3 Door to Assessment: The Nursing Neurological Exam
41
4 Imaging, Lab, and the Telestroke Cart
73
5 Thrombolysis: Nursing Care Before, During, and After
101
6 Hemorrhagic Stroke
137
7 Swallow Screening, Positioning, and Early Complications
161
8 Packaging the Patient: Transfer by Ground and Air
189
9 When the Patient Stays: Stroke Unit Care in Twenty-Five Beds
217
10 Talking with Families
243
Appendix: Sample Order Sets and Transfer Checklists
259
References
267
Index
281
RURAL STROKE NURSING
When a stroke patient comes through the doors of a small hospital at
two in the morning, the nurse is often the first clinician at the bedside
and the last one to let go of the stretcher.
This fully revised edition follows that nurse from the ambulance radio
call through assessment, telestroke consultation, thrombolysis, and
transfer. New to this edition: a chapter on caring for patients who stay,
updated drug information, and transfer checklists ready to copy.
Marisol T. Aguirre has been a nurse in emergency and stroke care on
the South Plains for twenty-two years.
Nursing / Neurology
$54.95
ISBN 978-1-967402-13-7

--- page 3 of 24 ---
TRAY 2   sheet 1 of 2   title page / verso
Dust, Heat, and Machinery
Proceedings of the Fourteenth South Plains
Symposium on Agricultural Injury and Illness
Lubbock, Texas
February 12–13, 2026
Edited by
Dana M. Ostrowski and Reggie Tillotson
High Plains Center for Farm Safety
Lubbock, Texas
2026
© 2026 High Plains Center for Farm Safety
The South Plains Symposium on Agricultural Injury and Illness meets every
second year in Lubbock. Proceedings of the Twelfth (2022) and Thirteenth
(2024) Symposia are available from the Center.
Papers were reviewed by the program committee and lightly edited.
Opinions are those of the authors.
ISBN 979-8-893150-06-3
Suggested citation: Ostrowski DM, Tillotson R, eds. Dust, Heat, and
Machinery: Proceedings of the Fourteenth South Plains Symposium on
Agricultural Injury and Illness. Lubbock, TX: High Plains Center for Farm
Safety; 2026.

--- page 4 of 24 ---
TRAY 2   sheet 2 of 2   contents (2 pages)
Contents
Foreword
v
Program Committee
vii
Session 1. Dust
Gin dust exposure and lung function in seasonal workers
3
Silica in caliche road maintenance crews
17
Respirator use among cotton producers: a three-county survey
29
Session 2. Heat
Heat illness presenting to six rural emergency departments,
2021–2025
45
Water, rest, shade: what crew leaders actually do
59
Kidney function across one irrigation season
71
Session 3. Machinery
Tractor overturns on the Llano Estacado: thirty years of reports
91
Module builder and stripper injuries
109
Grain bin entrapment: the volunteer fire department view
123
Children on farm equipment
139
Session 4. Practice
Taking a farm work history in the clinic
155
Hand injuries: what to do before the surgeon calls back
167
Registered Attendees
179
Each paper has its own reference list. Maps on pages 48,
92 and 94.

--- page 5 of 24 ---
TRAY 3   sheet 1 of 2   disc label / case front
The First Five Minutes
Responding to In-Hospital Cardiac Arrest
DVD · 24 min. · Closed captioned
English | subtítulos en español
Yellow House Health
© 2026
The First Five Minutes
Responding to In-Hospital Cardiac Arrest
A training video for nursing, respiratory, and support staff
Yellow House Health
Clinical Education and Simulation
Lubbock, Texas

--- page 6 of 24 ---
TRAY 3   sheet 2 of 2   case back / opening and closing screens, typed by N.M.
What happens between “I can’t feel a pulse” and the arrival of the
code team decides most of what follows. Filmed in our own
simulation center with our own staff, this program walks through
the first five minutes of an adult cardiac arrest on a medical-surgical
floor: recognition, calling the code, compressions, bag-mask
ventilation, first shock, and handoff to the team.
Chapters: 1. Recognize (3:10) 2. Call (2:25) 3. Compress (6:40) 4.
Breathe (4:15) 5. Shock (4:20) 6. Hand off (3:10)
Presenter: William Gutierrez, MD
Director: Gabriel Patterson
DVD-Video · NTSC · All regions · Color · Stereo · 16:9
In English. Closed captions in English; optional subtitles in Spanish.
© 2026 Yellow House Health. For staff education. Not for public performance
or sale.
Played copy 1 on the workroom player 8/12. NM
OPENING SCREENS
Yellow House Health presents
THE FIRST FIVE MINUTES
Responding to In-Hospital Cardiac Arrest
with William Gutierrez, MD, Medical Director,
Resuscitation Committee
CLOSING SCREENS
Directed and edited by Gabriel Patterson
Script: Clinical Education and Simulation staff
Filmed March 2026, Yellow House Simulation Center,
Lubbock, Texas
Produced by Clinical Education and Simulation,
Yellow House Health
© 2026 Yellow House Health
Runs 24:00 by the player counter.

--- page 7 of 24 ---
TRAY 4   sheet 1 of 2   title page / verso
Vivir con diabetes
Una guía para la familia
Living with Diabetes
A Family Guide
Rosalinda Cárdenas, RD, CDCES
Ilustraciones de / Illustrated by Mateo Luján
English translation by Beatriz Holguín
Editorial Paso del Norte
El Paso, Texas
© 2025 Rosalinda Cárdenas
Ilustraciones © 2025 Mateo Luján
Primera edición, septiembre de 2025
Editorial Paso del Norte, El Paso, Texas
ISBN 978-1-944661-27-4
Texto en español e inglés en páginas opuestas. / Spanish and English on
facing pages.
Esta guía no sustituye la consulta con su médico. / This guide does not take
the place of a visit with your doctor.
Impreso en los Estados Unidos de América

--- page 8 of 24 ---
TRAY 4   sheet 2 of 2   contents / back cover
Índice / Contents
¿Qué es la diabetes tipo 2? / What is type 2 diabetes?
4
Medir el azúcar en casa / Checking blood sugar at home
12
La mesa de la familia / The family table
20
Mover el cuerpo / Moving your body
30
Las medicinas y la insulina / Medicines and insulin
36
Los pies, los ojos, los riñones / Feet, eyes, kidneys
44
Cuándo llamar al médico / When to call the doctor
52
Cómo puede ayudar la familia / How the family can help
56
Hojas para anotar / Pages to write on
60
Vivir con diabetes / Living with Diabetes
Cuando una persona en la casa tiene diabetes, toda la familia
aprende. Con dibujos claros y palabras sencillas, esta guía explica la
diabetes tipo 2, la comida de todos los días, las medicinas y las
señales de peligro.
When one person at home has diabetes, the whole family learns.
With clear drawings and simple words, this guide explains type 2
diabetes, everyday food, medicines, and danger signs.
$12.00

--- page 9 of 24 ---
TRAY 5   sheet 1 of 2   box lid / box end panel
BRINGING BABY HOME
Newborn Care Teaching Kit
For use with parents before discharge
Mesquite Lane Health Education
San Angelo, Texas
BRINGING BABY HOME: Newborn Care Teaching Kit
This kit contains:
• 1 infant doll (vinyl and cloth, 51 cm)
• 1 tabletop flip chart (22 pages, color)
• 36 teaching cards (color, 13 x 18 cm)
• 2 swaddle blankets
• 1 doll-size infant tub
• 1 Leader’s Guide (40 pages)
Item MLH-310
© 2025 Mesquite Lane Health Education
Doll made in China. Printed pieces made in U.S.A.
Teaching cards in English and Spanish. All other printed pieces in
English.

--- page 10 of 24 ---
TRAY 5   sheet 2 of 2   leader's guide title page / contents
Bringing Baby Home
Leader’s Guide
Prepared by the staff of Mesquite Lane Health Education
Mesquite Lane Health Education
San Angelo, Texas
© 2025
Contents
How to use this kit
2
Lesson 1 Holding, dressing, and swaddling
5
Lesson 2 Feeding: breast and bottle
10
Lesson 3 Bath time and cord care
16
Lesson 4 Safe sleep
21
Lesson 5 Crying and comforting
26
Lesson 6 Car seats and going out
30
Lesson 7 When to call
34
Parent teach-back checklist (may be copied)
38
Each lesson takes 10 to 15 minutes and can be taught at the
bedside or in a small class. No nursing background is needed for
the parent.

--- page 11 of 24 ---
TRAY 6   sheet 1 of 2   title page / verso
FIFTY YEARS ON NINETEENTH
STREET
The Story of Yellow House Memorial Hospital
1924–1974
by
ELEANOR PRUITT HODGE
Published by the Hospital Auxiliary
Lubbock, Texas
Printed by Caprock Printing Company
Lubbock, Texas
All proceeds from the sale of this book go to the Auxiliary’s nursing
scholarship fund.

--- page 12 of 24 ---
TRAY 6   sheet 2 of 2   front flyleaf / preface, last page
For Dr. Baker,
who was there for most of it
with affection,
Eleanor P. Hodge
Christmas 1974
[inscription in ink. NM]
The minutes of the Board for 1931 through 1934 could not be
found, and for those years I have relied on the memories of Miss
Ada Crain, superintendent of nurses, and on the newspaper. The
nursing school has a chapter of its own because it deserves one.
The photographs are from the hospital’s own files and from the
albums of families who were kind enough to lend them. The
chapters run in order: the founding and the first building; the
Depression; the war; polio and the new wing; the school of
nursing; Medicare and the tower; and a last chapter on the
Auxiliary itself.
I thank the Auxiliary for paying the printer and for never once
asking when I would be finished.
E. P. H.
October 1974
viii

--- page 13 of 24 ---
TRAY 7   sheet 1 of 2   title page / approval page
REDUCING CATHETER-ASSOCIATED URINARY
TRACT INFECTION ON A RURAL STEP-DOWN
UNIT: A NURSE-DRIVEN REMOVAL PROTOCOL
by
Joseph Green, BSN, RN
A DNP Project submitted to the Faculty of the School of Nursing
in partial fulfillment of the requirements for the degree of
DOCTOR OF NURSING PRACTICE
Llano Vista University
Lubbock, Texas
May 2026
APPROVED
______________________________
Margaret Sayles, PhD, RN, Project Chair
______________________________
Orlando Pruett, DNP, APRN, Committee Member
______________________________
Folake Stephens, MLS, Practice Site Member
Practice site: Step-Down Unit, Yellow House Health, Lubbock, Texas
© 2026 Joseph Green

--- page 14 of 24 ---
TRAY 7   sheet 2 of 2   abstract / contents
ABSTRACT
Catheter-associated urinary tract infection (CAUTI) is among the
most common hospital-acquired infections and is largely preventable.
On a 24-bed step-down unit, catheters were often left in place
because no one had asked for the order to remove them.
A nurse-driven protocol allowed registered nurses to remove an
indwelling urinary catheter when listed criteria were no longer met.
Charge nurses reviewed each catheter at the start of every shift. The
protocol ran from September 2025 through February 2026.
Catheter days fell from 412 to 287 over comparable six-month
periods, and CAUTI events fell from 5 to 1. Staff reported that the
protocol was easy to follow. Use of external collection devices rose.
Recommendations are given for other small units.
TABLE OF CONTENTS
Abstract
iii
Acknowledgments
iv
List of Tables and Figures
vii
I. Introduction and Problem Statement
1
II. Review of the Literature
9
III. Methods
31
IV. Results
47
V. Discussion and Recommendations
62
References
76
Appendix A. Removal Protocol
86
Appendix B. Charge Nurse Shift Checklist
89
Appendix C. Staff Survey
91

--- page 15 of 24 ---
TRAY 8   sheet 1 of 3   v. 1 title page / verso
RURAL EMERGENCY MEDICINE
A Practical Reference
VOLUME 1
The Adult Patient
Edited by
Jonah R. Whitlock, MD
Priya Venkataraman, MD, MPH
Luis A. Montemayor, DO
Cap Rock & Plains Medical Publishers
Fort Worth, Texas
Copyright © 2025 Cap Rock & Plains Medical Publishers
Volume 1 published 2025. Volume 2 published 2026.
ISBN 979-8-987203-30-9 (two-volume set)
ISBN 979-8-987203-31-6 (volume 1)
ISBN 979-8-987203-32-3 (volume 2)
Medicine changes. Readers should confirm doses and indications before
acting on anything in these volumes.
Printed in the United States of America

--- page 16 of 24 ---
TRAY 8   sheet 2 of 3   v. 2 title page / verso
RURAL EMERGENCY MEDICINE
A Practical Reference
VOLUME 2
Children, Pregnancy, and Childbirth
Edited by
Jonah R. Whitlock, MD
Priya Venkataraman, MD, MPH
Luis A. Montemayor, DO
Cap Rock & Plains Medical Publishers
Fort Worth, Texas
Copyright © 2026 Cap Rock & Plains Medical Publishers
Volume 1 published 2025. Volume 2 published 2026.
ISBN 979-8-987203-30-9 (two-volume set)
ISBN 979-8-987203-31-6 (volume 1)
ISBN 979-8-987203-32-3 (volume 2)
Printed in the United States of America

--- page 17 of 24 ---
TRAY 8   sheet 3 of 3   v. 1 contents / v. 2 contents
CONTENTS OF VOLUME 1
Preface
xi
Part I. Working Alone: Staffing, Telehealth, and Transfer
1
Part II. Resuscitation
67
Part III. Chest Pain, Breathlessness, and Shock
151
Part IV. Neurologic and Psychiatric Emergencies
249
Part V. The Abdomen
327
Part VI. Trauma, Burns, and Farm Injuries
391
Part VII. Poisoning, Envenomation, and Weather
503
Index to Volume 1
571
CONTENTS OF VOLUME 2
Preface
ix
Part I. The Sick Child
1
Part II. The Injured Child
113
Part III. Emergencies in Pregnancy
197
Part IV. Delivery Without an Obstetric Unit
279
Part V. The Newborn in the First Hour
341
Index to Volumes 1 and 2
389
References are at the end of each chapter in both
volumes. Vol. 2 says on the back cover that the set
is complete. NM

--- page 18 of 24 ---
TRAY 9   sheet 1 of 2   title page / verso
CAPROCK CLINICAL POCKET GUIDES · No. 7
Reading the 12-Lead
A Pocket Guide to the ECG
Naomi Feld Abernathy, MD
CAPROCK CLINICAL PRESS
Plainview, Texas
© 2026 Caprock Clinical Press
ISBN 978-1-963318-07-4 (spiral bound)
Pages wipe clean.
Caprock Clinical Pocket Guides
1 Dosage Math at the Bedside
2 Blood Gases Step by Step
3 Lab Values in Your Pocket
4 Neuro Checks
5 Pediatric Early Warning Signs
6 Chest Tubes: Insertion, Care, Removal
7 Reading the 12-Lead: A Pocket Guide to the ECG

--- page 19 of 24 ---
TRAY 9   sheet 2 of 2   contents / back cover
Contents
Ten steps, every time
1
Rate and rhythm
6
Axis
18
Intervals
24
Bundle branch blocks
32
Chambers
42
ST segments and STEMI look-alikes
50
Ischemia and infarction by territory
66
Tachycardias: narrow and wide
84
Electrolytes, drugs, and pacemakers
98
Forty practice tracings with answers
108
Index
130
A ten-step method for reading the adult 12-lead
electrocardiogram, small enough for a scrub pocket. For
nurses, residents, paramedics, and anyone else who is handed
the tracing first.
$24.95
ISBN 978-1-963318-07-4

--- page 20 of 24 ---
TRAY 10   sheet 1 of 2   title page / verso
When Mom Forgets
A West Texas Family’s Guide to Alzheimer’s Disease
Carla Jean Witherspoon
Foreword by Deepa Raman, MD
Windmill Row Books
Levelland, Texas
© 2026 Carla Jean Witherspoon. All rights reserved.
Windmill Row Books, Levelland, Texas
ISBN 979-8-988551-42-3
This book is for information and encouragement. It is not medical advice.
First printing, April 2026

--- page 21 of 24 ---
TRAY 10   sheet 2 of 2   contents / back cover
Contents
Foreword
ix
The Casserole in the Dryer: How We Knew
1
Getting a Diagnosis When the Specialist Is Two Hours Away
15
What the Stages Look Like at Home
33
Driving, Guns, and the Stock Tank
55
Bathing, Dressing, and Supper
71
Siblings
93
Money, Medicaid, and the Land
109
Taking Care of Yourself Too
131
When Home Isn’t Enough
147
Saying Goodbye Twice
165
Where to Find Help
181
Index
189
Carla Jean Witherspoon cared for her mother through eleven
years of Alzheimer’s disease on a farm outside Levelland. This
is the book she needed: plain answers about diagnosis, safety,
daily care, money, and family quarrels, from someone who has
done the laundry.
Family & Caregiving / Alzheimer’s Disease
$18.99

--- page 22 of 24 ---
TRAY 11   sheet 1 of 2   case front / disc labels
IRON LUNG SUMMER
Nurses Remember the 1952 Polio Ward
Interviews by George Rice
Yellow House Health Foundation
Oral History Project
IRON LUNG SUMMER
Nurses Remember the 1952 Polio Ward
Disc 1 · 62 min.
Yellow House Health Foundation
© 2026 · Compact Disc Digital Audio
IRON LUNG SUMMER
Nurses Remember the 1952 Polio Ward
Disc 2 · 66 min.
Yellow House Health Foundation
© 2026 · Compact Disc Digital Audio

--- page 23 of 24 ---
TRAY 11   sheet 2 of 2   case back / insert (one folded sheet)
Disc 1
1. Wilma Jean Stokes (31:20)
2. Ruby Castañeda (30:40)
Disc 2
1. Lavonne Teeter (33:05)
2. Dorothy Ann Mims (32:55)
In the summer of 1952 the polio ward at Yellow House Memorial
Hospital held as many as forty-one patients, nine of them in iron
lungs. Four nurses who worked that ward tell what they saw.
© 2026 Yellow House Health Foundation, Lubbock, Texas
About these recordings
George Rice, then of the hospital’s public relations office,
recorded these interviews on cassette in the nurses’ own homes in
Lubbock and Slaton between April and September 2009. The
cassettes were transferred to digital files in 2025. Light editing
removed pauses and telephone calls. Nothing else was changed.
Wilma Jean Stokes, Ruby Castañeda, Lavonne Teeter, and
Dorothy Ann Mims were all graduates of the Yellow House school
of nursing and were between 21 and 26 years old in the summer of
1952.
Released on compact disc in 2026 by the Yellow House Health
Foundation as part of its Oral History Project. Transcripts have not
been made.

--- page 24 of 24 ---
TRAY 12   sheet 1 of 1   box panel / key card (both sides)
FUNCTIONAL KNEE JOINT
with Ligaments
Right knee, life size, on stand
Model KJ-220
Burr Oak Anatomicals
Abilene, Texas
Flexes, extends, and rotates. Hand-painted PVC. Removable base.
Made in Taiwan
KJ-220 Functional Knee Joint with Ligaments: Key
1 Femur
2 Tibia
3 Fibula
4 Patella
5 Anterior cruciate ligament
6 Posterior cruciate ligament
7 Medial (tibial) collateral ligament
8 Lateral (fibular) collateral ligament
9 Medial meniscus
10 Lateral meniscus
11 Patellar ligament
12 Quadriceps tendon
Clean with a damp cloth and mild soap. Do not use alcohol.
© 2025 Burr Oak Anatomicals
[one laminated card, printed both sides, 14 x 22 cm. NM]
```

## receiving\_sheet\_aug2026.xlsx

[Open the file](inputs/receiving_sheet_aug2026.xlsx) · Excel workbook, 9 KB

**Sheet: Pieces**

| No-copy shelf, August 2026 - receiving sheet (N. Murray, 8/13/2026) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tray | Barcode | Title on piece | Form | Copy | Vol | Branch | Shelving loc | Item type | Source | Date received | Value \$ |
| 1 | 30417000094136 | Rural Stroke Nursing, 2nd ed. | Book, pbk | 1 |   | MAIN | STACKS | BK | Purchase - Llano Press direct | 2026-07-21 | 54.95 |
| 2 | 30417000094144 | Dust, Heat, and Machinery (14th symposium) | Book, pbk | 1 |   | MAIN | STACKS | BK | Purchase - High Plains Center | 2026-07-23 | 40 |
| 3 | 30417000094151 | The First Five Minutes | DVD | 1 |   | MAIN | MEDIA | AV | In-house - Clinical Education | 2026-08-05 | 15 |
| 3 | 30417000094169 | The First Five Minutes | DVD | 2 |   | SOUTH | MEDIA | AV | In-house - Clinical Education | 2026-08-05 | 15 |
| 4 | 30417000094177 | Vivir con diabetes / Living with Diabetes | Book, pbk | 1 |   | PFRC | PFRC | BK | Purchase - Editorial Paso del Norte | 2026-07-28 | 12 |
| 4 | 30417000094185 | Vivir con diabetes / Living with Diabetes | Book, pbk | 2 |   | PFRC | PFRC | BK | Purchase - Editorial Paso del Norte | 2026-07-28 | 12 |
| 4 | 30417000094193 | Vivir con diabetes / Living with Diabetes | Book, pbk | 3 |   | SOUTH | PFRC | BK | Purchase - Editorial Paso del Norte | 2026-07-28 | 12 |
| 5 | 30417000094201 | Bringing Baby Home (kit) | Kit in box | 1 |   | MAIN | MEDIA | KIT | Purchase - Mesquite Lane | 2026-07-30 | 389 |
| 6 | 30417000094219 | Fifty Years on Nineteenth Street | Book, cloth | 1 |   | MAIN | LOCHIST | LH | Gift - Tyrone Baker | 2026-08-03 | 75 |
| 7 | 30417000094227 | Reducing CAUTI ... (J. Green DNP project) | Bound printout | 1 |   | MAIN | STACKS | BK | Gift - author | 2026-06-15 | 45 |
| 8 | 30417000094235 | Rural Emergency Medicine | Book, cloth | 1 | v.1 | MAIN | STACKS | BK | Purchase - Cap Rock &amp; Plains | 2026-08-06 | 165 |
| 8 | 30417000094243 | Rural Emergency Medicine | Book, cloth | 1 | v.2 | MAIN | STACKS | BK | Purchase - Cap Rock &amp; Plains | 2026-08-06 | 165 |
| 9 | 30417000094250 | Reading the 12-Lead (Caprock no. 7) | Book, spiral | 1 |   | MAIN | STACKS | BK | Purchase - Caprock Clinical Press | 2026-08-06 | 24.95 |
| 9 | 30417000094268 | Reading the 12-Lead (Caprock no. 7) | Book, spiral | 2 |   | SOUTH | STACKS | BK | Purchase - Caprock Clinical Press | 2026-08-06 | 24.95 |
| 10 | 30417000094276 | When Mom Forgets | Book, pbk | 1 |   | PFRC | PFRC | BK | Purchase - Windmill Row Books | 2026-07-28 | 18.99 |
| 11 | 30417000094284 | Iron Lung Summer | 2 CDs in one case | 1 |   | MAIN | LOCHIST | LH | Gift - YHH Foundation | 2026-08-10 | 20 |
| 12 | 30417000094292 | Functional Knee Joint with Ligaments | Model | 1 |   | MAIN | MEDIA | MODEL | Purchase - Burr Oak | 2026-07-30 | 142.5 |

**Sheet: Description**

| As measured and counted with the piece in hand. One line per tray. |   |   |   |   |   |
|---|---|---|---|---|---|
| Tray | Paging / extent | Size | Illustrations | Refs / index | Notes (NM) |
| 1 | xvi, 288 | 23 cm | Line drawings and tables, no color | Refs p. 267-280. Index. |   |
| 2 | viii, 182 | 28 cm | Charts, photos, maps. Black &amp; white. | Refs after each paper. No index. |   |
| 3 | 1 disc, 24 min. | 4 3/4 in. disc | Color, sound |   | Both copies in standard DVD cases, no inserts. Copy 2 checked, plays fine. |
| 4 | 64 | 22 cm | Color drawings nearly every page | No refs, no index. | Stapled. All 3 copies the same. |
| 5 | see box panel | Box 58 x 40 x 26 cm | Color cards and flip chart |   | Everything on the box list is in the box, I counted. Cards are 36. Flip chart 30 x 42 cm. Guide 28 cm. |
| 6 | viii, 142 + 16 unnumbered pages of photos in the middle | 24 cm | Black &amp; white photos and portraits. Floor plan p. 31. | No refs. Index p. 137-142. | No date that I can find except the preface and the inscription. No ISBN. No jacket. Good condition. |
| 7 | ix, 93 leaves | 28 cm | Color charts, forms | Refs leaves 76-85. | Printed one side only. Bound by the university, blue buckram. |
| 8 | v.1 xiv, 590   v.2 xii, 418 | 26 cm | Photos, some color; x-rays; drawings | Refs each chapter. Index in each vol., v.2 index covers both. | Came together, one invoice, \$330.00 for the set. |
| 9 | vi, 134 | 16 cm | ECG tracings throughout, 2-color | No refs. Index. | Spiral, plastic pages. |
| 10 | xii, 194 | 22 cm | Family photos, black &amp; white | "Where to Find Help" list p. 181-188. Index. |   |
| 11 | 2 discs, 62 + 66 min. | 4 3/4 in. discs | Sound only, mono as far as I can hear |   | One double jewel case. Insert is one folded sheet. Played the first minute of each track. |
| 12 | 1 model on removable base, 1 key card | Model with base 34 cm high; box 38 x 22 x 22 cm | Color (painted) |   | Fits in its own box. Put barcode on the box. |

## shelflist\_export\_2026-08-14.csv

[Open the file](inputs/shelflist_export_2026-08-14.csv) · CSV table, 24 KB

| full\_call\_no | prefix | nlm\_class | cutter | call\_date | main\_entry | title | edition | series | branch | shelving\_loc | itype | copy | barcode |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QS 4 L36 2018 |   | QS 4 | L36 | 2018 | Landry, Beth M. | Anatomy for the bedside nurse |   |   | MAIN | STACKS | BK | 1 | 30417000021238 |
| QS 4 O88 2021 |   | QS 4 | O88 | 2021 | Ostrander, Philip J. | Core anatomy : a clinical review |   |   | MAIN | STACKS | BK | 1 | 30417000021352 |
| QS 17 F45 2016 |   | QS 17 | F45 | 2016 | Feldkamp, Irene | Atlas of surface anatomy |   |   | MAIN | REF | REF | 1 | 30417000021634 |
| QT 104 M33 2019 |   | QT 104 | M33 | 2019 | Mabry, Lionel T. | Physiology at a glance for allied health |   |   | MAIN | STACKS | BK | 1 | 30417000022079 |
| QU 145 K46 2020 |   | QU 145 | K46 | 2020 | Keough, Anna R. | Clinical nutrition support |   |   | MAIN | STACKS | BK | 1 | 30417000022137 |
| QU 145 K46 2020 |   | QU 145 | K46 | 2020 | Keough, Anna R. | Clinical nutrition support |   |   | SOUTH | STACKS | BK | 2 | 30417000074351 |
| QV 55 D78 2023 |   | QV 55 | D78 | 2023 | Drummond, Celia | Pharmacotherapy in primary care |   |   | MAIN | STACKS | BK | 1 | 30417000022202 |
| QV 55 S26 2022 |   | QV 55 | S26 | 2022 | Sandifer, Roy E. | Pharmacology for nurses |   |   | MAIN | STACKS | BK | 1 | 30417000022756 |
| QV 748 M66 2017 |   | QV 748 | M66 | 2017 | Moorhead, Alan | Dosage calculations made plain |   |   | MAIN | STACKS | BK | 1 | 30417000023218 |
| QV 748 M66 2017 |   | QV 748 | M66 | 2017 | Moorhead, Alan | Dosage calculations made plain |   |   | SOUTH | STACKS | BK | 2 | 30417000074427 |
| QV 748 P53 2019 |   | QV 748 | P53 | 2019 | Pickett, Lorna J. | Dosage math at the bedside |   | Caprock clinical pocket guides ; no. 1 | MAIN | STACKS | BK | 1 | 30417000023127 |
| QW 700 T73 2018 |   | QW 700 | T73 | 2018 | Tran, Kim-Ly | Infection and immunity : a short course |   |   | MAIN | STACKS | BK | 1 | 30417000023473 |
| QY 4 B57 2020 |   | QY 4 | B57 | 2020 | Birdwell, Harold G. | Clinical laboratory tests : what they mean |   |   | MAIN | REF | REF | 1 | 30417000023937 |
| QY 4 N36 2021 |   | QY 4 | N36 | 2021 | Nance, Teresa D. | Lab values in your pocket |   | Caprock clinical pocket guides ; no. 3 | MAIN | STACKS | BK | 1 | 30417000023879 |
| QY 450 P53 2020 |   | QY 450 | P53 | 2020 | Pickett, Lorna J. | Blood gases step by step |   | Caprock clinical pocket guides ; no. 2 | MAIN | STACKS | BK | 1 | 30417000024281 |
| QZ 4 L37 2019 |   | QZ 4 | L37 | 2019 | Lassiter, Dean W. | Pathology review for residents |   |   | MAIN | STACKS | BK | 1 | 30417000024448 |
| QZ 200 E54 2022 |   | QZ 200 | E54 | 2022 | Engstrom, Maria | Oncology : principles for the generalist |   |   | MAIN | STACKS | BK | 1 | 30417000024497 |
| QZ 201 H38 2021 |   | QZ 201 | H38 | 2021 | Hatley, Joyce | Cancer : the first hundred days |   |   | PFRC | PFRC | BK | 1 | 30417000024570 |
| QZ 266 V37 2020 |   | QZ 266 | V37 | 2020 | Vasquez, Noel A. | Outpatient chemotherapy handbook |   |   | MAIN | STACKS | BK | 1 | 30417000024877 |
| W 13 D53 2022 |   | W 13 | D53 | 2022 |   | Dictionary of medical and nursing terms | 9th ed. |   | MAIN | REF | REF | 1 | 30417000025163 |
| W 20.5 B35 2019 |   | W 20.5 | B35 | 2019 | Ballard, Tessa | Getting a small clinical study done |   |   | MAIN | STACKS | BK | 1 | 30417000025239 |
| W 20.5 R83 2016 |   | W 20.5 | R83 | 2016 | Ruckman, Everett L. | Research design for busy clinicians |   |   | MAIN | STACKS | BK | 1 | 30417000025411 |
| W 50 D45 2018 |   | W 50 | D45 | 2018 | Delacroix, Simone | Everyday ethics in the community hospital |   |   | MAIN | STACKS | BK | 1 | 30417000025494 |
| W 62 P73 2017 |   | W 62 | P73 | 2017 | Prather, Lynn | Talking with patients |   |   | MAIN | STACKS | BK | 1 | 30417000025874 |
| W 84 A47 2021 |   | W 84 | A47 | 2021 | Amsler, Gordon | How American health care is organized |   |   | MAIN | STACKS | BK | 1 | 30417000026179 |
| W 84 Y38 2020 |   | W 84 | Y38 | 2020 | Yates, Corinne B. | Population health for hospital leaders |   |   | MAIN | STACKS | BK | 1 | 30417000026237 |
| W 85 K47 2015 |   | W 85 | K47 | 2015 | Kessinger, Mae | The patient's side of the bed |   |   | MAIN | STACKS | BK | 1 | 30417000026781 |
| WA 100 N48 2014 |   | WA 100 | N48 | 2014 | Nettles, Rhonda P. | Public health on the plains |   |   | MAIN | STACKS | BK | 1 | 30417000027177 |
| WA 110 O23 2021 |   | WA 110 | O23 | 2021 | Ocampo, Rey | Outbreak response for local health departments |   |   | MAIN | STACKS | BK | 1 | 30417000027276 |
| WA 309 S73 2019 |   | WA 309 | S73 | 2019 | Stallings, Vera | Women's health across the lifespan |   |   | MAIN | STACKS | BK | 1 | 30417000027441 |
| WA 390 D86 2020 |   | WA 390 | D86 | 2020 | Dunnam, Kyle R. | Keeping the doors open : rural hospitals and their towns |   |   | MAIN | STACKS | BK | 1 | 30417000027870 |
| WA 390 E87 2022 |   | WA 390 | E87 | 2022 | Espinoza, Alma L. | Telehealth for rural clinics |   |   | MAIN | STACKS | BK | 1 | 30417000028308 |
| WA 390 H37 2017 |   | WA 390 | H37 | 2017 | Harbaugh, Susan | Rural health in the Southwest |   |   | MAIN | STACKS | BK | 1 | 30417000028704 |
| WA 400 B37 2019 |   | WA 400 | B37 | 2019 | Barrera, Hector M. | Occupational medicine in practice |   |   | MAIN | STACKS | BK | 1 | 30417000028761 |
| WA 400 R33 2016 |   | WA 400 | R33 | 2016 | Rademacher, Lois | Pesticide exposure : a clinician's guide |   |   | MAIN | STACKS | BK | 1 | 30417000029157 |
| WA 400 R33 2016 |   | WA 400 | R33 | 2016 | Rademacher, Lois | Pesticide exposure : a clinician's guide |   |   | SOUTH | STACKS | BK | 2 | 30417000074492 |
| WA 400 S68 2022 |   | WA 400 | S68 | 2022 | South Plains Symposium on Agricultural Injury and Illness (12th : 2022 : Lubbock, Tex.) | Harvest and hazard : proceedings of the Twelfth South Plains Symposium on Agricultural Injury and Illness |   |   | MAIN | STACKS | BK | 1 | 30417000029553 |
| WA 400 S68 2024 |   | WA 400 | S68 | 2024 | South Plains Symposium on Agricultural Injury and Illness (13th : 2024 : Lubbock, Tex.) | Young workers, old equipment : proceedings of the Thirteenth South Plains Symposium on Agricultural Injury and Illness |   |   | MAIN | STACKS | BK | 1 | 30417000029835 |
| WA 400 S68 2024 |   | WA 400 | S68 | 2024 | South Plains Symposium on Agricultural Injury and Illness (13th : 2024 : Lubbock, Tex.) | Young workers, old equipment : proceedings of the Thirteenth South Plains Symposium on Agricultural Injury and Illness |   |   | SOUTH | STACKS | BK | 2 | 30417000074567 |
| WA 485 F46 2018 |   | WA 485 | F46 | 2018 | Fenwick, Carl D. | Preventing injuries in the hospital workplace |   |   | MAIN | STACKS | BK | 1 | 30417000029892 |
| DVD WA 485 S53 2019 | DVD | WA 485 | S53 | 2019 |   | Sharps safety : what every employee should know |   |   | MAIN | MEDIA | AV | 1 | 30417000030064 |
| WA 590 G85 2020 |   | WA 590 | G85 | 2020 | Guidry, Elaine | Patient education that works |   |   | MAIN | STACKS | BK | 1 | 30417000030114 |
| WA 590 O84 2018 |   | WA 590 | O84 | 2018 | Osgood, Peter N. | Plain language for health educators |   |   | MAIN | STACKS | BK | 1 | 30417000030494 |
| WA 950 L56 2017 |   | WA 950 | L56 | 2017 | Lindqvist, Bo | Biostatistics without fear |   |   | MAIN | STACKS | BK | 1 | 30417000031062 |
| WA 950 L56 2017 |   | WA 950 | L56 | 2017 | Lindqvist, Bo | Biostatistics without fear |   |   | SOUTH | STACKS | BK | 2 | 30417000074633 |
| WB 100 H37 2013 |   | WB 100 | H37 | 2013 | Harlan, J. T. | A manual of general practice |   |   | MAIN | STACKS | BK | 1 | 30417000031179 |
| WB 105 B43 2021 |   | WB 105 | B43 | 2021 | Beasley, Norman K. | Emergency medicine : an oral board review |   |   | MAIN | STACKS | BK | 1 | 30417000031385 |
| WB 105 C65 2019 |   | WB 105 | C65 | 2019 | Colvin, Rachel | Minor emergencies |   |   | MAIN | STACKS | BK | 1 | 30417000031674 |
| WB 105 S25 2022 |   | WB 105 | S25 | 2022 | Salazar, Ruben O. | The emergency physician's pocket formulary |   |   | MAIN | REF | REF | 1 | 30417000031799 |
| WB 105 T53 2020 |   | WB 105 | T53 | 2020 | Tidwell, Marcus | Ultrasound in the emergency department |   |   | MAIN | STACKS | BK | 1 | 30417000032169 |
| WB 110 P87 2018 |   | WB 110 | P87 | 2018 | Purcell, Diane | Family medicine : ambulatory care and prevention |   |   | MAIN | STACKS | BK | 1 | 30417000032268 |
| WB 115 E45 2023 |   | WB 115 | E45 | 2023 | Ellery, Graham | Inpatient medicine : a resident's companion |   |   | MAIN | STACKS | BK | 1 | 30417000032656 |
| WB 115 E45 2023 |   | WB 115 | E45 | 2023 | Ellery, Graham | Inpatient medicine : a resident's companion |   |   | SOUTH | STACKS | BK | 2 | 30417000074708 |
| WB 120 H34 2019 |   | WB 120 | H34 | 2019 | Haggard, Nell | The family medical guide |   |   | PFRC | PFRC | BK | 1 | 30417000032870 |
| WB 141 J87 2020 |   | WB 141 | J87 | 2020 | Jurado, Elena | Diagnostic reasoning in practice |   |   | MAIN | STACKS | BK | 1 | 30417000033258 |
| WB 200 B65 2019 |   | WB 200 | B65 | 2019 | Bolin, Thomas F. | Physical diagnosis |   |   | MAIN | STACKS | BK | 1 | 30417000033803 |
| DVD WB 200 H43 2020 | DVD | WB 200 | H43 | 2020 |   | Head-to-toe assessment of the adult |   |   | MAIN | MEDIA | AV | 1 | 30417000034264 |
| DVD WB 290 T35 2021 | DVD | WB 290 | T35 | 2021 |   | Taking the history : interviewing adults with limited English |   |   | MAIN | MEDIA | AV | 1 | 30417000034405 |
| WB 310 M47 2021 |   | WB 310 | M47 | 2021 | Merriweather, June | Palliative care in the community hospital |   |   | MAIN | STACKS | BK | 1 | 30417000034496 |

… (141 more rows in the original file)
