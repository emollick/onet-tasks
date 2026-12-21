# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RO-IMM-004\_rev5\_Immobilization\_Standard.docx

[Open the file](inputs/RO-IMM-004_rev5_Immobilization_Standard.docx) · Word document, 40 KB

#### Immobilization and Positioning Standard

| **Document**     | **Owner**                    | **Approved**                 | **Next review** |
|------------------|------------------------------|------------------------------|-----------------|
| RO-IMM-004 rev 5 | Amber Peters, lead physicist | Dr. Kenneth Hall, 01/09/2026 | 01/2027         |

##### 1. What this covers

1.1 Every external beam patient at Blue Ash (BA), Anderson (AN) and Western Hills (WH). Brachytherapy and superficial treatments are out of scope.

1.2 An immobilization requirement sheet (form RO-IMM-F02) is written for each patient before simulation. The sim therapists build from the sheet. The treatment therapists set up from it every day. If it is not on the sheet, it does not happen.

##### 2. Who does what

2.1 The dosimetrist writes the sheet, after reading the chart. The starting point is the physician's order and the defaults in section 3. The dosimetrist checks that both suit this patient on this machine, changes what does not, and says on the sheet what was changed and why.

2.2 The physician signs the sheet. A change to position, motion management, machine or an ordered study goes to the physician before simulation, not after.

2.3 Physics signs any sheet that departs from section 3 on device, and any SBRT or SRS sheet.

##### 3. Default set-ups

Defaults are for a patient with nothing unusual about them.

| **Site / technique**                                 | **Position and arms**             | **Devices**                   | **Motion**                                 |
|------------------------------------------------------|-----------------------------------|-------------------------------|--------------------------------------------|
| Brain SRS                                            | Supine, head first, arms down     | SM on SB                      | Surface monitoring                         |
| Head and neck                                        | Supine, head first, arms down     | M5 on HN, HB size to suit, SS | None                                       |
| Lung, conventional                                   | Supine, head first, arms up       | WB with VT                    | 4DCT                                       |
| Lung SBRT                                            | Supine, head first, arms up       | VL                            | 4DCT. Lower lobe: CP                       |
| Thoracic or lumbar spine, conventional or palliative | Supine, head first, arms up       | WB with VT                    | None                                       |
| Spine SBRT                                           | Supine, head first, arms up       | VL, KF                        | Free breathing                             |
| Breast, left or right, supine                        | Supine, head first, arms up       | BB at 5 to 15 degrees, KB     | Left: DIBH where the patient can hold 20 s |
| Breast, large or pendulous                           | Prone, head first, arms up        | PB                            | Free breathing                             |
| Prostate                                             | Supine, head first, arms on chest | KF, HB                        | Daily CBCT to seeds                        |
| Rectum, anus                                         | Prone, head first, arms up        | BL                            | Full bladder                               |
| Extremity                                            | To suit the limb                  | VL                            | None                                       |

##### 4. PTV margin and the device

4.1 The margin on the order has to be one that the device can deliver here, shown by our own numbers. Physics keeps the CBCT shift log. Use the standard population margin recipe, with the systematic and random parts kept separate, on the patients in the log with that device, region and machine type. The worst axis governs.

4.2 If the default device does not support the margin on the order, change the device before anybody changes the margin. If no device supports it, go back to the physician.

4.3 A device other than the default may be used where the log shows that it supports the margin on the order.

##### 5. Vacuum cushions

5.1 A cushion belongs to one patient from simulation until the last fraction, boost included. It is not shared or re-formed in that time.

5.2 After the last fraction the cushion is cleaned, re-evacuated and left overnight. It can be reissued from 08:00 on the second working day after the last fraction.

5.3 Leak check before reissue: evacuate, close the valve, wait 10 minutes, press test. Enter the date in the ledger.

5.4 Cushions may move between sites. The courier leaves each site at 17:00, so a cushion can be at another site the next working morning.

5.5 The "last fraction expected" date in the ledger is set when the patient starts and is not maintained after that.

##### 6. Open-face masks

6.1 An open-face mask is used only where surface guidance runs from set-up to last beam on the treatment machine. Where it does not, the mask is closed. A closed mask may have openings cut for the eyes, nose, mouth or an airway, as long as the forehead, chin and shoulder points stay intact.

##### 7. Motion management

7.1 Deep inspiration breath hold (DIBH) and gating need surface guidance both at simulation and at treatment.

7.2 For DIBH the patient has to hold 20 seconds, repeatably.

##### 8. Indexing

8.1 Every device that can be indexed is indexed. The position goes on the sheet before simulation and is confirmed at the scanner.

8.2 Starting positions:

| **Device**                    | **BA-1**    | **AN-1** | **WH-1**    |
|-------------------------------|-------------|----------|-------------|
| SM, M5, OF5 (on SB, GB or HN) | H1          | H1       | W1          |
| WB, with or without VT        | H2          | H2       | W2          |
| BB                            | H3          | H3       | W3          |
| PB                            | Not stocked | H3       | Not stocked |
| BL                            | Not stocked | H4       | W4          |
| VL or DV, trunk, head first   | H2          | H2       | W2          |
| VL, leg, feet first           | H4          | H4       | W5          |
| KF                            | H5          | H5       | W5          |
| CP arch                       | H3          | H3       | Not used    |

8.3 Patients are simulated on the scanner that carries the overlay for their treatment couch. The BA scanner has overlays for BA-1 and AN-1. The WH scanner has the WH-1 overlay only. There is no scanner at Anderson.

##### 9. Clearance

9.1 Check clearance before simulation for any patient on the ring gantry whose arms are up, or who weighs over 120 kg, or whose target is more than 5 cm from midline. Use the machine data sheet. The check is made with the target where it will be during treatment.

9.2 The table limits on the data sheet include everything on the table, not only the patient.

##### 10. MR simulation

10.1 MR simulation is at Blue Ash, 1.5 T, in the treatment position with the treatment devices where possible. The MR desk screens the patient (RO-MR-002). The dosimetrist makes sure that what goes on the table with the patient can go in the room.

##### 11. The sheet

11.1 Keep each sheet to one page, two if you must. Write it so that a therapist who has never met the patient can build the set-up from it: which device, which size or serial, what index, what angle, what to mold and where, and what to leave free.

11.2 "Planning notes" is for what the treatment planner has to know about the devices and the position.

11.3 "Daily check" is what the treatment therapist looks at before the first beam each day, and what would make them stop and call.

##### Revision history

| **Rev** | **Date** | **Change**                                                                          |
|---------|----------|-------------------------------------------------------------------------------------|
| 3       | 02/2024  | Western Hills added                                                                 |
| 4       | 03/2025  | Surface guidance at Blue Ash. Section 6 added                                       |
| 5       | 01/2026  | Section 4 rewritten. Section 9 added after ring gantry contact, 11/2025 (no injury) |

## RO-IMM-F02\_requirement\_sheet\_blank.docx

[Open the file](inputs/RO-IMM-F02_requirement_sheet_blank.docx) · Word document, 37 KB

#### Immobilization requirement sheet

| **Ref / MRN**                       |     | **Physician**               |     |
|-------------------------------------|-----|-----------------------------|-----|
| **Diagnosis / site**                |     | **Dose**                    |     |
| **Simulation: scanner, date, time** |     | **Treatment machine, slot** |     |
| **PTV margin**                      |     | **First treatment**         |     |

| **Position and arms**                      |     |
|--------------------------------------------|-----|
| **Devices: code, size or serial**          |     |
| **Index positions**                        |     |
| **Molding and fit**                        |     |
| **Motion management**                      |     |
| **Clearance and table load**               |     |
| **Margin: does the device support it**     |     |
| **Comfort and safety**                     |     |
| **Scan instructions**                      |     |
| **Planning notes**                         |     |
| **Daily check. Stop and call if**          |     |
| **Changed from order or default, and why** |     |

| **Written by / date** |     | **Physician / date**     |     |
|-----------------------|-----|--------------------------|-----|
| **Physics / date**    |     | **Sim therapist / date** |     |

## chart\_extracts\_sim\_week\_2026-08-17.pdf

[Open the file](inputs/chart_extracts_sim_week_2026-08-17.pdf) · PDF, 34 KB

```
--- page 1 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 1
SW-01   MRN Q-20418
Age / sex
71 M
Physician
Dr. Kenneth Hall
Diagnosis
Right lower lobe NSCLC, cT1b N0 M0, SBRT
Consult date
08/05/2026
Consultation (extract)
71-year-old retired pressman, 52 pack-years, quit 2019. Right lower lobe nodule followed since November, now 1.9
cm. CT-guided biopsy 07/14 showed squamous cell carcinoma. Thoracic surgery (07/24) judged him a poor candidate
for lobectomy or wedge on lung function alone: FEV1 0.94 L (38% predicted), DLCO 41%. He has come to talk about
SBRT and would like to get on with it.
PET/CT 07/21 (outside read). The 1.9 cm nodule in the posterior basal segment of the right lower lobe is FDG avid,
SUV max 8.1. It lies 1.1 cm above the dome of the right hemidiaphragm. No hilar, mediastinal or distant uptake.
Moderate centrilobular emphysema. Small hiatal hernia. Coronary calcification. Fusiform infrarenal abdominal aortic
aneurysm, 5.6 cm in maximum transverse diameter with mural thrombus, 4.9 cm on the 2024 study. Sigmoid
diverticulosis. Degenerative change in the lower lumbar spine. Simple cyst, left kidney.
PMH: COPD on triple inhaler, hypertension, hyperlipidemia, GERD. Home oxygen 2 L by nasal cannula at night and
on exertion. Meds: tiotropium/olodaterol, budesonide, amlodipine, atorvastatin, omeprazole, aspirin 81. He has a
new-patient visit with vascular surgery on 09/22.
Plan: SBRT 50 Gy in 5 fractions, every other day. Risks discussed including pneumonitis, rib fracture and chest wall
pain. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
175 cm / 74 kg
Lies flat
Yes, with 2 L O2 running. 35 min on the exam table without trouble
Shoulders
Full range both sides, held arms overhead 25 min
Arms-up elbow span
56 cm
Breath hold
Best of three: 9 s. Coughs afterwards
Implants
None
Anxiety / claustrophobia
Denies
Skin / allergies
Intact. Sulfa
Transport
Drives himself
Simulation order as entered
Dose
50 Gy / 5 fx, every other day
Machine
BA-1, SBRT block A
Position
Supine, head first, arms up
Devices
VL long cushion, compression plate (lower lobe, per standard)
PTV margin
5 mm on the ITV
Motion
4DCT with compression on

--- page 2 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 2
SW-02   MRN Q-20533
Age / sex
58 F
Physician
Dr. Yasmin Fernandez
Diagnosis
T7 metastasis, renal cell carcinoma, spine SBRT
Consult date
08/10/2026
Consultation (extract)
58-year-old schools administrator with clear cell renal carcinoma, left nephrectomy 2022, on nivolumab since March
after a lung recurrence that has responded. Six weeks of mid-back pain, worse at night. No leg weakness, no sensory
level, bowel and bladder normal.
MRI thoracic spine 08/06: T7 vertebral body metastasis extending into the left pedicle, with epidural disease that
indents the thecal sac but does not reach the cord (Bilsky 1b). No collapse. SINS 6. No other spinal disease.
Neurosurgery reviewed the films and does not recommend separation surgery at this point.
PMH: hypothyroidism, hypertension, single kidney (creatinine 1.1). Meds: levothyroxine, losartan, dexamethasone 4
mg daily, oxycodone 5 mg as needed, usually twice a day.
Plan: spine SBRT 27 Gy in 3 fractions. With epidural disease and the cord this close I need a tight margin, so 2 mm,
and I do not want to open it up. I would not want this simulation to slip; she starts 08/25. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
166 cm / 88 kg
Lies flat
45 min on the exam table after oxycodone. About 15 min without it
Shoulders
Full range, arms overhead 40 min with support
Arms-up elbow span
58 cm
Breath hold
Not tested
Implants
Surgical clips, left renal bed
Anxiety / claustrophobia
None. Has had four MRIs
Pain
4/10 at rest, 7/10 if she lies flat unmedicated
Skin / allergies
Intact. Penicillin
Transport
Husband drives
Simulation order as entered
Dose
27 Gy / 3 fx
Machine
BA-1, SBRT block B
Position
Supine, head first, arms up
Devices
VL long cushion, knee support
PTV margin
2 mm
Motion
Free breathing

--- page 3 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 3
SW-03   MRN Q-20377
Age / sex
52 F
Physician
Dr. Rosemary Welch
Diagnosis
Left breast carcinoma, after lumpectomy
Consult date
08/04/2026
Consultation (extract)
52-year-old accountant with left breast invasive ductal carcinoma, upper outer quadrant, cT2 N1, ER+/PR+/HER2-.
Neoadjuvant chemotherapy finished 05/29. Lumpectomy with targeted axillary dissection 07/10. The pathology report
we have today shows a 1.1 cm residual tumor with clear margins and 0 of 9 nodes involved, treatment effect in two.
Deeper levels have been requested on five of the nodes and the laboratory will issue an addendum.
She has large, pendulous breasts (bra size 40F) with the cavity well lateral. On exam the incisions are healed. No
seroma. Contralateral breast normal.
PMH: anxiety, well controlled on sertraline. Echo in May: LVEF 61%. Never smoked.
Plan: whole breast only, 40.05 Gy in 15 fractions. With this anatomy prone will get the breast away from the lung and
heart and spare her the fold reaction. She lay prone on the demonstration board in clinic and was comfortable.
Anderson has the prone board. Consent signed for whole breast.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
164 cm / 97 kg
Lies flat
Yes, supine and prone
Shoulders
Left abduction 120 degrees and improving with PT, right full. Both arms held on the arm
rests of the breast board for 20 min
Arms-up elbow span
60 cm
Breath hold
Best of three: 26 s, 25 s, 26 s. Follows coaching well
Implants
Clips in cavity x4
Anxiety / claustrophobia
Mild, managed
Skin / allergies
Healed. Adhesive tape gives her a rash
Transport
Drives. Works in Blue Ash
Simulation order as entered
Dose
40.05 Gy / 15 fx
Machine
AN-1, 10:00 slot
Position
Prone, head first, arms up
Devices
PB prone breast board
PTV margin
7 mm
Motion
Free breathing

--- page 4 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 4
SW-04   MRN Q-20561
Age / sex
63 F
Physician
Dr. Yasmin Fernandez
Diagnosis
Three brain metastases, NSCLC, radiosurgery
Consult date
08/11/2026
Consultation (extract)
63-year-old with EGFR-mutated lung adenocarcinoma on osimertinib. Surveillance MRI 08/07 found three new
enhancing lesions: right frontal 9 mm, left parietal 12 mm, left cerebellar 7 mm. No edema to speak of and no
symptoms. Extracranial disease is controlled. KPS 90.
PMH: osteopenia, migraine. Meds: osimertinib, vitamin D, sumatriptan as needed. Not on steroids.
Plan: single-fraction radiosurgery to all three lesions, one isocenter, 22 Gy. I want the contrast MRI done in the mask
on the same day as the CT so the fusion is clean. Consent signed. MRI safety questionnaire reviewed by the MRI desk
08/11, cleared.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
160 cm / 61 kg
Lies flat
Yes
Shoulders
Full range
Arms-up elbow span
Not needed
Breath hold
Not tested
Implants
None
Anxiety / claustrophobia
Mild. Prefers to have her eyes uncovered
Dental
Own teeth, upper and lower
Skin / allergies
Shoulder-length hair, will wear it down. No allergies
Transport
Daughter drives
Simulation order as entered
Dose
22 Gy / 1 fx
Machine
BA-1, SRS block
Position
Supine, head first, arms down
Devices
SM open-face SRS mask on SB board
PTV margin
1 mm
MR sim
Yes. 3D T1 with contrast, in the mask on the SB board
Motion
Surface monitoring during beam

--- page 5 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 5
SW-05   MRN Q-20490
Age / sex
66 M
Physician
Dr. Kenneth Hall
Diagnosis
Base of tongue SCC, p16+, cT2 N2 M0, definitive
chemoradiation
Consult date
08/06/2026
Consultation (extract)
66-year-old roofer, retired on disability, with a right base of tongue primary (3.2 cm) and bilateral level II nodes, the
largest 3.4 cm on the right. Weekly cisplatin to run with radiation. Down 5 kg since June. PEG placed prophylactically
08/03.
He has ankylosing spondylitis with a fixed thoracic kyphosis. On the exam table his occiput sits 9 cm above the surface
with his gaze level. Nothing about his neck is tender but there is little extension to be had. He was told years ago not to
let anyone push his head back.
PMH: ankylosing spondylitis (adalimumab on hold), hypertension, former smoker 20 pack-years. Dental clearance
08/04, no extractions. Upper partial denture. Full beard.
Plan: 70 Gy in 35 fractions to the primary and involved nodes, elective bilateral neck, with weekly cisplatin. I have
asked for 3 mm because of the parotids and the larynx. He lives in Delhi and wants Western Hills. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
170 cm / 83 kg
Lies flat
Torso yes. Head needs support. 30 min with two folded towels
Shoulders
Reach to 130 degrees, can pull shoulders down with straps
Arms-up elbow span
Not needed. Arms-at-side width 52 cm
Head support trial
On the B headrest there is a gap of about 4 cm behind the neck. On C he slides down in
under 5 min
Implants
PEG, left upper quadrant
Anxiety / claustrophobia
Says he will be fine
Skin / allergies
Intact. No allergies
Transport
Son drives
Simulation order as entered
Dose
70 Gy / 35 fx
Machine
WH-1, 09:20 slot
Position
Supine, head first, arms down
Devices
M5 mask, standard headrest B, shoulder straps
PTV margin
3 mm
Motion
None

--- page 6 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 6
SW-06   MRN Q-20502
Age / sex
69 M
Physician
Dr. Kenneth Hall
Diagnosis
Glottic larynx SCC, pT4a N1, after total
laryngectomy
Consult date
08/06/2026
Consultation (extract)
69-year-old former machinist. Total laryngectomy, bilateral neck dissection and stoma creation 06/30 for a transglottic
cancer through the thyroid cartilage. Margins clear, 1 of 44 nodes, no extranodal extension. Healing was slow but the
neck is now closed. Stoma is mature, no tube, wears a heat and moisture exchanger. Speaks with an electrolarynx.
He had a panic attack in the MRI scanner in May and the study was abandoned. The repeat was done with lorazepam
1 mg by mouth an hour before, which worked well. He is frightened of the mask and has been reading about open
ones. I told him we would try to get him an open-face mask.
PMH: type 2 diabetes, coronary stent 2017, peripheral neuropathy. Meds: metformin, clopidogrel, metoprolol,
gabapentin.
Plan: 60 Gy in 30 fractions to the operative bed, stoma and bilateral neck. Stoma is in the target. Margin 5 mm. Lives in
Batavia, so Anderson. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
178 cm / 80 kg
Lies flat
Yes, 30 min. Wants the HME off while he is flat
Shoulders
Left weak after neck dissection, hangs low. Right full
Arms-up elbow span
Not needed
Suction
Needs it about every 20 min
Implants
Coronary stent. MRI-cleared in May
Anxiety / claustrophobia
Severe. Breaks out in a sweat when his face is covered with a towel. Cannot call out: no
voice without the electrolarynx
Skin / allergies
Neck scar healed. No allergies
Transport
Drives himself
Simulation order as entered
Dose
60 Gy / 30 fx
Machine
AN-1, 09:20 slot
Position
Supine, head first, arms down
Devices
OF5 open-face 5-point mask, standard headrest C, shoulder straps
PTV margin
5 mm
Motion
None

--- page 7 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 7
SW-07   MRN Q-20455
Age / sex
61 F
Physician
Dr. Rosemary Welch
Diagnosis
Right breast carcinoma, after lumpectomy, whole
breast
Consult date
08/03/2026
Consultation (extract)
61-year-old bus dispatcher. Right breast invasive ductal carcinoma, pT1c N0 (0/2), grade 2, ER+. Lumpectomy 07/01,
margins clear. Oncotype 14, no chemotherapy.
Exam: class III obesity. Large right breast with a deep inframammary fold, skin intact, some old intertrigo. Incision
healed. She is mobile and gets on and off the table with a step.
Her chest CT from 06/18 (done supine, arms up) is useful for set-up. At nipple level the right breast runs from 1 cm
right of midline to 25 cm right of midline. Measured up from the table, breast and chest wall run from 9 cm to 35 cm.
PMH: sleep apnea on CPAP, type 2 diabetes, knee osteoarthritis. Meds: semaglutide, metformin, anastrozole to start
after radiation.
Plan: whole breast 40.05 Gy in 15 fractions, no boost. She lives in Covedale, ten minutes from Western Hills, and
asked to be treated there. Prone was tried in clinic and she could not breathe comfortably. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
168 cm / 171 kg
Lies flat
On a 10 degree incline, 30 min. Short of breath fully flat after 10 min
Shoulders
Full range both sides
Demo fit, breast board at 10
degrees
Elbow span 68 cm. Elbow tips 40 cm above the couch top
Demo fit, flat wingboard
Elbow span 70 cm. Elbow tips 36 cm above the couch top
Width with arms at sides
74 cm
Breath hold
Not tested
Implants
None
Anxiety / claustrophobia
None
Skin / allergies
Fold dry today. Latex
Transport
Metro bus or sister
Simulation order as entered
Dose
40.05 Gy / 15 fx
Machine
WH-1, 10:40 slot
Position
Supine, head first, arms up, 10 degree incline
Devices
BB breast board, knee support
PTV margin
7 mm
Motion
Free breathing

--- page 8 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 8
SW-08   MRN Q-20519
Age / sex
74 M
Physician
Dr. Yasmin Fernandez
Diagnosis
Prostate adenocarcinoma, unfavorable
intermediate risk
Consult date
07/30/2026
Consultation (extract)
74-year-old retired teacher. PSA 11.4, Gleason 4+3 in five cores, cT2b. Multiparametric MRI was never done; urology
went straight to a systematic biopsy. Bone scan and CT negative. Six months of androgen deprivation started 06/15.
Gold seeds x3 placed 08/07.
Plan: 70 Gy in 28 fractions, prostate and proximal seminal vesicles. Because there has been no MRI I would like an
MR simulation in the treatment position so that we can see the apex. IPSS 9. Consent signed.
PMH: complete heart block with permanent pacing, hypertension, right total hip replacement 2018. Meds: apixaban,
lisinopril, leuprolide, tamsulosin.
Letter on file from the device clinic, 02/18/2026 (scanned, retyped here): "Dual-chamber pacemaker, generator
changed 2019. Pacing dependent, underlying rhythm ventricular escape at 28. Right ventricular lead replaced at the
2019 change; the original 2004 right ventricular lead was capped and left in place. Battery 4.5 years. Thresholds
stable. Next check August."
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
180 cm / 92 kg
Lies flat
Yes, 40 min
Shoulders
Full. Arms on chest is fine
Arms-up elbow span
Not needed. Arms-on-chest width 50 cm
Breath hold
Not tested
Implants
"Heart device", hip, gold seeds. MR screening form: sent home with patient, not back yet
Anxiety / claustrophobia
None
Bladder / bowel
Holds 300 mL comfortably. Regular
Skin / allergies
Intact. No allergies
Transport
Drives himself
Simulation order as entered
Dose
70 Gy / 28 fx
Machine
AN-1, 13:40 slot
Position
Supine, head first, arms on chest
Devices
KF knee and foot support, headrest B
PTV margin
7 mm, 5 mm posterior
MR sim
Yes. T2 in treatment position, straight after CT
Motion
Daily CBCT to seeds

--- page 9 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 9
SW-09   MRN Q-20546
Age / sex
57 M
Physician
Dr. Kenneth Hall
Diagnosis
Mid rectal adenocarcinoma, cT3 N1 M0, total
neoadjuvant therapy
Consult date
08/07/2026
Consultation (extract)
57-year-old warehouse supervisor. Mid rectal adenocarcinoma 8 cm from the verge, near-circumferential. He came in
almost obstructed in early July and the surgeons brought up a loop ileostomy on 07/09, right lower quadrant, before
anything else. Chemotherapy will follow the radiation.
Staging MRI pelvis 07/06: cT3c N1, mesorectal fascia clear by 3 mm, EMVI negative. CT chest and abdomen: no
metastases.
PMH: none of note. Meds: loperamide. Will take capecitabine with radiation.
Plan: long course, 50.4 Gy in 28 fractions with capecitabine. Use our usual prone set-up to drop the small bowel
forward. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
183 cm / 96 kg
Lies flat
Yes, on his back, 40 min. Not tried on his front
Shoulders
Full range
Arms-up elbow span
60 cm. Arms-on-chest width 52 cm
Breath hold
Not tested
Implants
None
Stoma care
Right lower quadrant, two-piece appliance, changes every 3 days. Output 900 mL/day,
loose
Anxiety / claustrophobia
None
Skin / allergies
Peristomal skin a little red. No allergies
Transport
Drives himself
Simulation order as entered
Dose
50.4 Gy / 28 fx
Machine
WH-1, 11:20 slot
Position
Prone, head first, arms up
Devices
BL belly board
PTV margin
7 mm
Motion
Full bladder

--- page 10 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 10
SW-10   MRN Q-20528
Age / sex
47 M
Physician
Dr. Rosemary Welch
Diagnosis
Right thigh undifferentiated pleomorphic sarcoma,
preoperative
Consult date
08/07/2026
Consultation (extract)
47-year-old high-school coach with an 11 cm (craniocaudal) deep mass in the anterior compartment of the right
mid-thigh, 8 cm across. Core biopsy 07/23: undifferentiated pleomorphic sarcoma, grade 3. CT chest negative.
Orthopedic oncology plans resection four to six weeks after radiation.
MRI 07/17: mass is 4 cm from the femoral neurovascular bundle, edema 2 cm above and below. With usual
expansions I expect a PTV about 23 cm long and 15 cm across, centerd 14 cm right of midline when his legs are apart.
PMH: none. Meds: ibuprofen.
Plan: 50 Gy in 25 fractions, then surgery. I like Blue Ash for these because of the six-degree couch, but I am not
wedded to it. Margin 10 mm. He lives in Norwood. Consent signed.
Nursing and positioning assessment (M. Salazar, RN)
Height / weight
188 cm / 94 kg
Lies flat
Yes
Shoulders
Full range. Prefers arms on chest
Width with arms on chest
50 cm
Legs apart as for set-up, outer
span
56 cm at knee level, outer thigh about 10 cm above the couch
Right knee
Full extension, flexes to 90 degrees then pulls
Breath hold
Not tested
Implants
None
Anxiety / claustrophobia
None
Skin / allergies
Biopsy scar anterior thigh, healed. No allergies
Transport
Drives himself
Simulation order as entered
Dose
50 Gy / 25 fx
Machine
BA-1, 08:40 slot
Position
Supine, feet first, arms on chest
Devices
VL long cushion, both legs
PTV margin
10 mm
Motion
None

--- page 11 of 12 ---
Queensgate Oncology Partners, Radiation Oncology. Sim week 08/17/2026. Names removed. Printed 08/12/2026.
Page 11
SW-11   MRN Q-20577
Age / sex
79 F
Physician
Dr. Kenneth Hall
Diagnosis
Painful L1 metastasis, breast cancer, palliative
Consult date
08/12/2026
Consultation (extract)
79-year-old woman with long-standing metastatic breast cancer, now on supportive care only. Two weeks of severe
pain at the thoracolumbar junction that has put her to bed. MRI 08/10: L1 metastasis with 20% loss of height, no
epidural disease, no retropulsion. Surgeons reviewed her: stable, no brace needed. Neurologically intact.
She and her daughter have one aim, which is to be able to sit at the table for a family birthday on 08/29. I offered a
single treatment and they were glad of it.
PMH: heart failure (EF 40%), atrial fibrillation, osteoporosis. Meds: morphine ER 15 mg twice daily, morphine IR 7.5
mg as needed (works in about 40 minutes, lasts three hours), bisoprolol, furosemide, apixaban, senna.

… (the rest is in the original file)
```

## cushion\_ledger\_2026-08-12.csv

[Open the file](inputs/cushion_ledger_2026-08-12.csv) · CSV table, 1 KB

| serial | size | site\_now | status | patient\_mrn | site\_treated | fx\_total\_at\_start | fx\_delivered\_through\_08/12 | last\_fx\_expected | last\_leak\_check | note |
|---|---|---|---|---|---|---|---|---|---|---|
| VL-01 | VL | WH | In use | Q-20288 | Thigh | 25 | 9 | 09/03/2026 | 07/24/2026 |   |
| VL-02 | VL | BA | Available |   |   |   |   |   | 08/06/2026 |   |
| VL-03 | VL | AN | In use | Q-20197 | Chest wall | 28 | 26 | 08/14/2026 | 06/30/2026 |   |
| VL-04 | VL | WH | In use | Q-20214 | Thorax | 25 | 21 | 08/18/2026 | 07/09/2026 |   |
| VL-05 | VL | AN | Retired |   |   |   |   |   | 03/12/2026 | Seam split 03/12. Not replaced |
| VL-06 | VL | BA | Available |   |   |   |   |   | 08/03/2026 |   |
| VL-07 | VL | BA | In use | Q-20301 | Thorax | 30 | 6 | 09/16/2026 | 07/29/2026 |   |
| VT-01 | VT | WH | In use | Q-20271 | Lung | 30 | 12 | 09/08/2026 | 07/21/2026 |   |
| VT-02 | VT | BA | In use | Q-20240 | Lung | 30 | 20 | 08/26/2026 | 07/08/2026 |   |
| VT-03 | VT | BA | Available |   |   |   |   |   | 08/10/2026 |   |
| VT-04 | VT | AN | In use | Q-20312 | Esophagus | 25 | 3 | 09/14/2026 | 08/04/2026 |   |
| VT-05 | VT | AN | In use | Q-20229 | Lung | 33 | 24 | 08/25/2026 | 07/02/2026 | Small scuff on cover |
| VT-06 | VT | WH | In use | Q-20251 | Lymphoma | 17 | 10 | 08/21/2026 | 07/27/2026 |   |
| VT-07 | VT | BA | In use | Q-20309 | Lung | 30 | 5 | 09/17/2026 | 08/03/2026 |   |
| VT-08 | VT | WH | Available |   |   |   |   |   | 08/11/2026 |   |
| VT-09 | VT | AN | Out for repair |   |   |   |   |   | 07/16/2026 | Valve leaking. With vendor, no return date |
| VT-10 | VT | WH | In use | Q-20283 | Esophagus | 28 | 11 | 09/04/2026 | 07/22/2026 |   |
| VT-11 | VT | BA | In use | Q-20295 | Lung | 30 | 8 | 09/14/2026 | 07/28/2026 |   |

## device\_catalogue\_2026.xlsx

[Open the file](inputs/device_catalogue_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Devices**

| Immobilization device catalogue |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted 07/31/2026. Stock of shared items is per site and they stay at that site. Vacuum cushions are in the cushion ledger. |   |   |   |   |   |   |   |   |   |
| Code | Device | Material | Use | Stock BA | Stock AN | Stock WH | Weight (kg) | MR labeling on file | Notes |
| M5 | 5-point mask, head to shoulders | Thermoplastic 2.4 mm | Single patient | 24 | 30 | 22 | 0.4 | MR Conditional, 1.5 T and 3 T | Closed over the face. Can be cut before or after forming |
| OF5 | 5-point mask, open face | Thermoplastic 3.2 mm, reinforced | Single patient | 8 | 4 | 0 | 0.5 | MR Conditional, 1.5 T and 3 T | Face free from brow to chin |
| SM | Open-face SRS mask, 3-point, with back shell | Thermoplastic 3.2 mm | Single patient | 6 | 0 | 0 | 0.6 | MR Conditional, 1.5 T and 3 T | Clips to SB or GB |
| HB | Standard headrest, sizes A to F | Closed-cell foam | Shared | 2 | 2 | 2 | 0.3 | MR Safe | A lowest, F highest and most extended |
| MH | Molded head and neck cushion | Water-cured bead pillow | Single patient | 1 | 0 | 1 | 0.5 | MR Safe | Sets in 8 min. Fits the cradle of every head board |
| SS | Shoulder pull straps | Nylon webbing with rubber grips (natural rubber latex) | Shared | 2 | 1 | 2 | 0.2 | MR Safe |   |
| SB | SRS head board | Carbon-fiber skins, foam core | Shared | 1 | 0 | 0 | 3.1 |   | Overhangs couch end. For non-coplanar beams |
| GB | Head board, glass-fiber | Glass-epoxy skins, foam core | Shared | 1 | 0 | 0 | 3.4 | MR Conditional, 1.5 T and 3 T | Same lugs and index as SB and HN |
| HN | Head and neck board | Carbon-fiber skins, foam core | Shared | 1 | 1 | 1 | 4 |   |   |
| WB | Wingboard with adjustable arm poles | Carbon-fiber base, foam arm wings | Shared | 2 | 2 | 2 | 5.2 |   | Each arm wing lifts off separately. Use with VT |
| BB | Breast board, 0 to 15 degrees | Carbon-fiber, arm rests each side | Shared | 2 | 1 | 1 | 8.2 |   | Wrist strap is natural rubber latex. Silicone strap in drawer |
| PB | Prone breast board | Carbon-fiber and foam | Shared | 0 | 1 | 0 | 9.6 |   | Left or right insert |
| BL | Belly board | Polycarbonate frame, foam | Shared | 0 | 1 | 1 | 6 | MR Safe | Abdominal opening 30 x 35 cm |
| VT | Short vacuum cushion, 75 x 100 cm | Polystyrene bead, nylon cover | Shared, one patient at a time | ledger | ledger | ledger | 3 | MR Safe | WET about 4 mm at 5 cm thick |
| VL | Long vacuum cushion, 100 x 200 cm | Polystyrene bead, nylon cover | Shared, one patient at a time | ledger | ledger | ledger | 6.5 | MR Safe | WET about 4 mm at 5 cm thick |
| DV | Dual vacuum system: VL underneath, vacuum cover sheet over the patient from sternum to knees | Pump, hoses. Cover sheet is single patient | Shared pump | 1 | 0 | 0 | 11 | Pump stays outside the MR room | Uses one VL cushion and one cover sheet (DVS) |
| DVS | Cover sheet for DV | Clear film | Single patient | 1 | 0 | 0 | 0.3 | MR Safe |   |
| CP | Abdominal compression plate with arch | Carbon-fiber arch, polycarbonate plate | Shared | 1 | 1 | 0 | 2.9 |   | Screw plate, scale 0 to 60 mm |
| KF | Knee and foot support, locking | Closed-cell foam | Shared | 2 | 2 | 2 | 2.2 | MR Safe |   |
| KB | Knee bolster, loose | Foam | Shared | 3 | 3 | 3 | 0.8 | MR Safe |   |
| TP | Thin table pad, 25 mm | Visco foam | Shared | 2 | 2 | 1 | 1.5 | MR Safe |   |
| FC | Foaming cast kit, torso size | Two-part foam in bag | Single patient | 0 | 2 | 0 | 2.5 | MR Safe | Needs extraction hood. See label for expiry |

## email\_AN-1\_couch\_top.eml

[Open the file](inputs/email_AN-1_couch_top.eml) · email, 1 KB

```
From: Amber Peters <amber.peters@queensgateoncology.org>
To: Brittany Day <brittany.day@queensgateoncology.org>, Samir Meyer <samir.meyer@queensgateoncology.org>, Kelly Sims <kelly.sims@queensgateoncology.org>, Billy Gonzalez <billy.gonzalez@queensgateoncology.org>
Date: Mon, 10 Aug 2026 09:20:00 -0400
Subject: AN-1 couch top: index numbers

All,

The new couch top went on AN-1 on Saturday and passed commissioning on Sunday. Attenuation is within 0.3% of the old one through the treat-through section, so no change for planning beyond picking the new couch structure (AN1_TOP_2026) in the planning system.

What has changed is the numbering. Same 14 cm pitch, but the new top is numbered from the foot end, N1 to N8. The old H1 is now N8, old H2 is N7, and so on down. The AN overlay on the Blue Ash scanner has been relabeled to match.

The index table in RO-IMM-004 still has the old numbers for AN-1. I'll fix it at rev 6. Until then please convert. Patients already on treatment have had theirs converted.

Two things that haven't changed: the side rails on AN-1 and BA-1 are movable and dense, and the shift log is now up to date through the July starts if anybody wants it.

Amber
```

## email\_Q-20377\_path\_addendum.eml

[Open the file](inputs/email_Q-20377_path_addendum.eml) · email, 1 KB

```
From: Rosemary Welch <rosemary.welch@queensgateoncology.org>
To: Samir Meyer <samir.meyer@queensgateoncology.org>
Cc: Marisol Salazar <marisol.salazar@queensgateoncology.org>, Kelly Sims <kelly.sims@queensgateoncology.org>
Date: Wed, 12 Aug 2026 12:48:00 -0400
Subject: Q-20377 pathology addendum

Samir,

The addendum on Q-20377 came in last night. On the deeper levels 3 of the 9 nodes have macrometastatic disease, largest 6 mm, no extranodal extension. So she is ypN1 and we are no longer treating the breast alone.

I spoke to her this morning. New prescription is 50 Gy in 25 fractions to the left breast, undissected axilla, supraclavicular fossa and the upper internal mammary nodes. Boost to be decided later. I've changed the dose in the system. I have not touched the rest of the order, so carry on with that.

She is expecting to be simulated on Friday as planned and is keen not to lose the date.

R. Welch
```

## email\_sims\_odds\_and\_ends.eml

[Open the file](inputs/email_sims_odds_and_ends.eml) · email, 1 KB

```
From: Kelly Sims <kelly.sims@queensgateoncology.org>
To: Brittany Day <brittany.day@queensgateoncology.org>
Cc: Samir Meyer <samir.meyer@queensgateoncology.org>, Billy Gonzalez <billy.gonzalez@queensgateoncology.org>
Date: Wed, 12 Aug 2026 17:05:00 -0400
Subject: Odds and ends before next week

Brittany,

A few things from the sim side before next week.

- Worklist is exported. Both scanners and the MR are full. If two people need to trade times I can do that, but there isn't a spare hour anywhere.
- BA scanner door was fixed Monday. Still sticks, push hard.
- Custom head cushions: one left at Blue Ash, one at Western Hills. The box of film cover sheets for the dual vac has one left in it.
- Q-20197, the chest wall gentleman at Anderson: Dr. Hall looked at him on Tuesday and is giving him a boost. Five more after the 28, same set-up, straight on with no gap.
- Q-20240 at Blue Ash is doing fine, finishing on time.
- The two foaming kits in the cupboard at Anderson have a May date on them. I haven't thrown them out yet.
- Can we please get more silicone wrist straps. I keep finding the rubber ones back on the boards.
- Billy says the Anderson lot will do a same-day for Dr. Hall's lady on Monday as long as she is on their table by 15:30.

I'm in from 6:30 on Monday.

Kelly
```

## machine\_and\_scanner\_data\_sheet.pdf

[Open the file](inputs/machine_and_scanner_data_sheet.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
RO-PHY-011, 06/2026
Page 1
Treatment machine and scanner data sheet
RO-PHY-011, issued 06/2026, A. Peters. For set-up and clearance checks. Dimensions in cm. Loads in kg.
1. Treatment machines
BA-1 (Blue Ash)
AN-1 (Anderson)
WH-1 (Western Hills)
Type
C-arm linac, 6 MV and 10 MV,
electrons
C-arm linac, 6 MV and 15 MV,
electrons
Enclosed ring gantry linac, 6
MV only
Isocenter to nearest
surface
41 to collimator face
41 to collimator face
50 to bore cover, all round.
Bore is 150 deep
Largest field at
isocenter
40 x 40
40 x 40
28 x 28
Couch
Six degrees of freedom.
Rotates for non-coplanar
beams
Four degrees of freedom
Three translations only. No
couch rotation of any kind
Table limit, everything
on it
200
200
227
Imaging
CBCT and kV pair
CBCT and kV pair
CBCT
Surface guidance
Yes, set-up to last beam
No
No
Breath hold or gating
Yes
No
No
Commissioned for
Conventional, SBRT, SRS
Conventional, lung SBRT
Conventional
Couch structures
Carbon-fiber top. Movable side
rails
Carbon-fiber top, replaced
08/2026. Movable side rails
Carbon-fiber top, no rails
2. Scanners (all at Blue Ash except as noted)
BA CT
WH CT (Western Hills)
BA MR
Bore
85
80
70, 1.5 T
Scan field / extended field
60 / 85
50 / 70
50
Table limit, everything on it
227
204
200
Overlays
BA-1, AN-1
WH-1
Flat top, fits GB and KF
4DCT
Yes
Yes
No
Surface guidance
Yes
No
No
CT numbers are good for dose calculation in the scan field. In the extended field the outline is good to about 1 cm.

--- page 2 of 2 ---
RO-PHY-011, 06/2026
Page 2
3. Ring gantry clearance
On WH-1 the isocenter is the center of the bore, always. The couch carries the patient until the isocenter in the plan is
at that point. Nothing on or belonging to the patient may come within 3 cm of the cover, so everything has to stay inside
a circle of radius 47 about the isocenter. The arms and the legs are inside the bore with the patient for any trunk or
thigh target.
Isocenter
Couch top
Bore cover, 50
Clearance, 47
View from the foot of the couch. Couch height varies.
Distances from the isocenter are straight-line: sideways and up or down together. Measure heights from the couch top.
With the 28 x 28 field the isocenter has to be near the middle of the target in both directions. Couch travel sideways is
20 each way.
4. C-arm clearance
Depends on the beam angles. Tangents and partial arcs on the target side clear an incline board up to 15 degrees on
both C-arm machines, and have done for every breast patient since 2021, including patients over 160 kg. Full arcs with
the target more than 10 off midline usually need a dry run. Couch kicks are for BA-1 only.
```

## quote\_26-08817\_immobilization\_supplies.pdf

[Open the file](inputs/quote_26-08817_immobilization_supplies.pdf) · PDF, 3 KB

```
Quotation 26-08817
Page 1
Ohio Valley Radiotherapy Supply, LLC
2210 Crescent Springs Pike, Erlanger, KY 41018
Quotation 26-08817
To
Billy Gonzalez, Queensgate Oncology Partners, Blue Ash, OH
Date
08/06/2026. Good through 09/30/2026
Terms
Net 30. For orders in by 14:00, lead time counts from the next working day
Item
Description
Unit
Price
Lead time,
working days
VC-100200
Long vacuum cushion, 100 x 200 cm, nylon, with
valve
each
$685.00
10
VC-75100
Short vacuum cushion, 75 x 100 cm, nylon, with
valve
each
$420.00
10
DVS-5
Cover sheet for dual vacuum system
box of 5
$540.00
5
MHC-5
Molded head and neck cushion, water cured
box of 5
$295.00
5
TM5-10
5-point mask, 2.4 mm
box of 10
$610.00
5
TMO5-5
5-point mask, open face, 3.2 mm
box of 5
$645.00
15
FK-T
Foaming cast kit, torso
each
$118.00
3
WSS-4
Wrist strap, silicone, latex free
pack of 4
$38.00
3
Freight $85.00 per order, any size. Prices are for members of the purchasing group. Cushions carry a 24-month seam
and valve warranty from delivery.
```

## setup\_shift\_log\_2026.xlsx

[Open the file](inputs/setup_shift_log_2026.xlsx) · Excel workbook, 105 KB

**Sheet: Log**

| Study ID | Machine | Region | Device code | Cushion serial | Fx | Date | Pre vrt (mm) | Pre lng (mm) | Pre lat (mm) | Max rotation (deg) | Post vrt (mm) | Post lng (mm) | Post lat (mm) | Minutes on table | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S001 | WH-1 | Pelvis | KF |   | 1 | 2026-06-23 | -2.4 | -4.7 | 3.3 | 2.6 |   |   |   | 11 |   |
| S001 | WH-1 | Pelvis | KF |   | 2 | 2026-06-24 | -1.7 | -0.6 | 0.7 | 1.4 |   |   |   | 8 |   |
| S001 | WH-1 | Pelvis | KF |   | 3 | 2026-06-25 | -0.7 | -2.2 | 3.3 | 0 | 1.7 | 2.2 | 0.9 | 10 |   |
| S001 | WH-1 | Pelvis | KF |   | 4 | 2026-06-26 | 5.1 | -2.5 | 3.3 | 1.2 |   |   |   | 9 |   |
| S001 | WH-1 | Pelvis | KF |   | 5 | 2026-06-29 | -1.9 | -1.6 | 1.3 | 1.4 |   |   |   | 12 |   |
| S001 | WH-1 | Pelvis | KF |   | 6 | 2026-06-30 | 1.4 | -0.4 | -1.9 | 0.7 |   |   |   | 12 |   |
| S001 | WH-1 | Pelvis | KF |   | 7 | 2026-07-01 | -0.3 | -2.3 | 3.3 | 0.5 |   |   |   | 11 |   |
| S001 | WH-1 | Pelvis | KF |   | 8 | 2026-07-02 | 4.7 | -1.8 | -1.4 | 0.9 | -1.2 | 1.1 | 0.1 | 10 |   |
| S001 | WH-1 | Pelvis | KF |   | 9 | 2026-07-06 | -1.1 | -7.4 | -1.7 | 0.8 |   |   |   | 11 |   |
| S001 | WH-1 | Pelvis | KF |   | 10 | 2026-07-07 | -1.7 | -0.3 | 4.6 | 0.4 |   |   |   | 10 |   |
| S001 | WH-1 | Pelvis | KF |   | 11 | 2026-07-08 | 1.6 | -2.7 | 2.3 | 0 |   |   |   | 9 |   |
| S001 | WH-1 | Pelvis | KF |   | 12 | 2026-07-09 | 2.3 | -3.1 | 3.1 | 2.1 |   |   |   | 11 |   |
| S001 | WH-1 | Pelvis | KF |   | 13 | 2026-07-10 | -0.3 | -2.3 | 1.9 | 0.2 | 1.1 | 3.1 | -0.1 | 8 |   |
| S001 | WH-1 | Pelvis | KF |   | 14 | 2026-07-13 | -0.2 | -2.7 | 0.2 | 1.6 |   |   |   | 9 | New therapist on machine |
| S001 | WH-1 | Pelvis | KF |   | 15 | 2026-07-14 | 0 | -2.6 | 1.3 | 1.6 |   |   |   | 11 | Repeat CBCT, gas |
| S001 | WH-1 | Pelvis | KF |   | 16 | 2026-07-15 | 3 | -4.1 | 2.2 | 0.7 |   |   |   | 12 |   |
| S001 | WH-1 | Pelvis | KF |   | 17 | 2026-07-16 | -5.9 | -2.2 | -0.4 | 0.1 |   |   |   | 10 |   |
| S001 | WH-1 | Pelvis | KF |   | 18 | 2026-07-17 | 0.8 | -6.1 | 1.8 | 0 | 1.3 | -1.5 | -1.7 | 9 |   |
| S001 | WH-1 | Pelvis | KF |   | 19 | 2026-07-20 | 3.3 | -5.1 | 0.6 | 0.7 |   |   |   | 12 |   |
| S001 | WH-1 | Pelvis | KF |   | 20 | 2026-07-21 | 1.7 | -1 | 1.5 | 1.4 |   |   |   | 8 |   |
| S002 | AN-1 | Lung SBRT | VL | VL-07 | 1 | 2026-04-27 | -2.9 | -2 | 2 | 0 | 1.4 | -0.9 | 0.9 | 21 |   |
| S002 | AN-1 | Lung SBRT | VL | VL-07 | 2 | 2026-04-29 | -2.9 | -0.2 | 0.1 | 0.1 | -0.1 | 0.8 | -1.2 | 25 |   |
| S002 | AN-1 | Lung SBRT | VL | VL-07 | 3 | 2026-05-01 | -2.1 | 0.6 | 1.8 | 0.5 | 1.7 | -0.3 | -1 | 22 |   |
| S002 | AN-1 | Lung SBRT | VL | VL-07 | 4 | 2026-05-04 | 0.7 | 0.8 | -0.3 | 0.8 | -0.5 | 1.7 | -0.6 | 25 |   |
| S002 | AN-1 | Lung SBRT | VL | VL-07 | 5 | 2026-05-06 | -2.3 | -3.6 | -0.7 | 0.4 | -0.9 | -0.4 | -1.5 | 22 |   |
| S003 | AN-1 | Lung SBRT | WB+VT | VT-08 | 1 | 2026-04-24 | 4.7 | -2.2 | -2.7 | 0.3 | -0.9 | -3.4 | 2 | 23 |   |
| S003 | AN-1 | Lung SBRT | WB+VT | VT-08 | 2 | 2026-04-27 | 5 | 1 | 0.1 | 0.1 | -2.6 | -0.4 | 2.6 | 19 |   |
| S003 | AN-1 | Lung SBRT | WB+VT | VT-08 | 3 | 2026-04-29 | 0.2 | 1.8 | 1 | 1 | 0.5 | 2 | -0.1 | 24 |   |
| S003 | AN-1 | Lung SBRT | WB+VT | VT-08 | 4 | 2026-05-01 | 5.4 | -3.7 | 2.3 | 0.5 | -2.9 | -3.2 | 0 | 20 |   |
| S003 | AN-1 | Lung SBRT | WB+VT | VT-08 | 5 | 2026-05-04 | 2.7 | -3 | 0.5 | 0.4 | 0.7 | -0.6 | 0.6 | 26 |   |
| S004 | BA-1 | Spine SBRT | DV | VL-02 | 1 | 2026-05-26 | -0.2 | 0.2 | 1.5 | 0.6 | -0.7 | -0.1 | -0.6 | 33 |   |
| S004 | BA-1 | Spine SBRT | DV | VL-02 | 2 | 2026-05-28 | 2.3 | 3.6 | 0.9 | 0.2 | 0.8 | -1.5 | -0.3 | 32 |   |
| S004 | BA-1 | Spine SBRT | DV | VL-02 | 3 | 2026-06-02 | -4.1 | 5.4 | -4.2 | 1.6 | 1.1 | -1.4 | 0.6 | 28 |   |
| S004 | BA-1 | Spine SBRT | DV | VL-02 | 4 | 2026-06-04 | -2.3 | 4.9 | -0.8 | 1.9 | 0.4 | 0.1 | -0.7 | 32 | Repeat CBCT, gas |
| S004 | BA-1 | Spine SBRT | DV | VL-02 | 5 | 2026-06-09 | -0.4 | 2.6 | -2.6 | 1.7 | -0.3 | -0.1 | 0.2 | 34 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 1 | 2026-05-29 | 0.2 | 2.6 | -1.3 | 0.2 |   |   |   | 11 | Table cover changed |
| S005 | WH-1 | Head and neck | M5+HB |   | 2 | 2026-06-01 | 0.8 | 3.2 | 0.8 | 0.1 |   |   |   | 9 | Repeat CBCT, gas |
| S005 | WH-1 | Head and neck | M5+HB |   | 3 | 2026-06-02 | -0.9 | 1 | -0.6 | 0.5 | 0.6 | 0.3 | -2.4 | 10 | New therapist on machine |
| S005 | WH-1 | Head and neck | M5+HB |   | 4 | 2026-06-03 | 1 | -1.8 | -0.8 | 0.2 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 5 | 2026-06-04 | -0.2 | 3 | 0.7 | 0.8 |   |   |   | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 6 | 2026-06-05 | -0.3 | -0.4 | 3 | 0.2 |   |   |   | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 7 | 2026-06-08 | -0.1 | 1.1 | 2 | 0.8 |   |   |   | 11 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 8 | 2026-06-09 | 1.2 | 1.6 | -0.8 | 0.4 | 0.3 | -0.4 | 0.5 | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 9 | 2026-06-10 | -1.4 | -1.8 | -0.6 | 1.5 |   |   |   | 11 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 10 | 2026-06-11 | 1.4 | -1.2 | 0.7 | 0.9 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 11 | 2026-06-12 | -0.7 | 1.7 | 0.2 | 0 |   |   |   | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 12 | 2026-06-15 | 1.1 | -0.8 | 0.3 | 0.1 |   |   |   | 9 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 13 | 2026-06-16 | 0.9 | 0.4 | -1.8 | 0.6 | 2.5 | -2.2 | 0.9 | 9 | Table cover changed |
| S005 | WH-1 | Head and neck | M5+HB |   | 14 | 2026-06-17 | 0.4 | 2 | 1.2 | 0.2 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 15 | 2026-06-18 | 0.6 | -0.8 | -0.4 | 0.4 |   |   |   | 9 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 16 | 2026-06-19 | 0.2 | 1.1 | 0.6 | 0.6 |   |   |   | 11 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 17 | 2026-06-22 | -0.6 | -1.4 | 2 | 0.8 |   |   |   | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 18 | 2026-06-23 | 1 | 0.6 | -0.4 | 1 | 1.2 | 0.6 | -0.2 | 9 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 19 | 2026-06-24 | 2.3 | 0.4 | -1.2 | 0.4 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 20 | 2026-06-25 | -0.6 | -0.2 | -0.8 | 1.3 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 21 | 2026-06-26 | 1 | -2.4 | 0.5 | 0.7 |   |   |   | 9 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 22 | 2026-06-29 | -0.7 | -0.3 | 0.8 | 1.2 |   |   |   | 10 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 23 | 2026-06-30 | 1.7 | -1.2 | 0.4 | 0 | -1.6 | -1.4 | -0.8 | 8 |   |
| S005 | WH-1 | Head and neck | M5+HB |   | 24 | 2026-07-01 | 2.2 | 1.2 | 1 | 0.2 |   |   |   | 10 |   |

… (1,441 more rows in the original file)

**Sheet: About this log**

- CBCT shift log, new starts 04/06/2026 to 07/2026. Kept by physics (A. Peters). De-identified.
- One row per fraction. Every patient at every site has a CBCT before every fraction and the couch is moved to match, so each fraction starts corrected.
- Pre vrt / lng / lat: the couch move made after the pre-treatment CBCT, measured from the tattoo or index set-up.  + is up, toward the head, toward the patient's left.
- Max rotation: largest of pitch, roll and yaw on the pre-treatment CBCT. BA-1 corrects rotation. AN-1 and WH-1 do not.
- Post vrt / lng / lat: what was still off on a CBCT taken at the end of beam, before the patient got down. SBRT and SRS every fraction. Conventional courses about once a week, so most rows are blank.
- Minutes on table: set-up image to last beam.
- Device codes are those in the device catalogue. A plus sign means used together. HB = standard headrest. MH = molded head cushion.
- Raw numbers only. No statistics have been run on this log yet.

## sim\_worklist\_wk\_2026-08-17.xlsx

[Open the file](inputs/sim_worklist_wk_2026-08-17.xlsx) · Excel workbook, 10 KB

**Sheet: Worklist**

| Simulation worklist, week of 08/17/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 08/12/2026 16:40. Orders as entered by the physician. Detail is in the chart extracts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | MRN | Age | Sex | Diagnosis / site | Physician | Dose | Sim scanner | Sim date | Sim time | Machine and slot asked for | First treatment | Position on order | Devices on order | PTV margin on order | MR sim on order |
| SW-01 | Q-20418 | 71 | M | Right lower lobe NSCLC, cT1b N0 M0, SBRT | Kenneth Hall | 50 Gy / 5 fx, every other day | BA CT | 2026-08-18 | 09:00 | BA-1, SBRT block A | 2026-08-31 | Supine, head first, arms up | VL long cushion, compression plate (lower lobe, per standard) | 5 mm on the ITV | No |
| SW-02 | Q-20533 | 58 | F | T7 metastasis, renal cell carcinoma, spine SBRT | Yasmin Fernandez | 27 Gy / 3 fx | BA CT | 2026-08-19 | 09:00 | BA-1, SBRT block B | 2026-08-25 | Supine, head first, arms up | VL long cushion, knee support | 2 mm | No |
| SW-03 | Q-20377 | 52 | F | Left breast carcinoma, after lumpectomy | Rosemary Welch | 50 Gy / 25 fx | BA CT | 2026-08-21 | 09:00 | AN-1, 10:00 slot | 2026-08-31 | Prone, head first, arms up | PB prone breast board | 7 mm | No |
| SW-04 | Q-20561 | 63 | F | Three brain metastases, NSCLC, radiosurgery | Yasmin Fernandez | 22 Gy / 1 fx | BA CT | 2026-08-17 | 08:00 | BA-1, SRS block | 2026-08-24 | Supine, head first, arms down | SM open-face SRS mask on SB board | 1 mm | Yes. 3D T1 with contrast, in the mask on the SB board |
| SW-05 | Q-20490 | 66 | M | Base of tongue SCC, p16+, cT2 N2 M0, definitive chemoradiation | Kenneth Hall | 70 Gy / 35 fx | WH CT | 2026-08-17 | 10:00 | WH-1, 09:20 slot | 2026-08-25 | Supine, head first, arms down | M5 mask, standard headrest B, shoulder straps | 3 mm | No |
| SW-06 | Q-20502 | 69 | M | Glottic larynx SCC, pT4a N1, after total laryngectomy | Kenneth Hall | 60 Gy / 30 fx | BA CT | 2026-08-19 | 14:00 | AN-1, 09:20 slot | 2026-08-27 | Supine, head first, arms down | OF5 open-face 5-point mask, standard headrest C, shoulder straps | 5 mm | No |
| SW-07 | Q-20455 | 61 | F | Right breast carcinoma, after lumpectomy, whole breast | Rosemary Welch | 40.05 Gy / 15 fx | WH CT | 2026-08-20 | 10:00 | WH-1, 10:40 slot | 2026-08-31 | Supine, head first, arms up, 10 degree incline | BB breast board, knee support | 7 mm | No |
| SW-08 | Q-20519 | 74 | M | Prostate adenocarcinoma, unfavorable intermediate risk | Yasmin Fernandez | 70 Gy / 28 fx | BA CT | 2026-08-21 | 13:00 | AN-1, 13:40 slot | 2026-09-02 | Supine, head first, arms on chest | KF knee and foot support, headrest B | 7 mm, 5 mm posterior | Yes. T2 in treatment position, straight after CT |
| SW-09 | Q-20546 | 57 | M | Mid rectal adenocarcinoma, cT3 N1 M0, total neoadjuvant therapy | Kenneth Hall | 50.4 Gy / 28 fx | WH CT | 2026-08-18 | 09:00 | WH-1, 11:20 slot | 2026-08-26 | Prone, head first, arms up | BL belly board | 7 mm | No |
| SW-10 | Q-20528 | 47 | M | Right thigh undifferentiated pleomorphic sarcoma, preoperative | Rosemary Welch | 50 Gy / 25 fx | BA CT | 2026-08-20 | 10:00 | BA-1, 08:40 slot | 2026-08-31 | Supine, feet first, arms on chest | VL long cushion, both legs | 10 mm | No |
| SW-11 | Q-20577 | 79 | F | Painful L1 metastasis, breast cancer, palliative | Kenneth Hall | 8 Gy / 1 fx | BA CT | 2026-08-17 | 11:00 | AN-1, add-on 15:30 Mon 08/17 | 2026-08-17 | Supine, head first, arms up | VT short cushion and wingboard, per standard | Field edge 20 mm beyond vertebrae | No |
| SW-12 | Q-20483 | 68 | M | Right upper lobe NSCLC, cT3 N2 M0 (stage IIIB), chemoradiation | Yasmin Fernandez | 60 Gy / 30 fx | WH CT | 2026-08-19 | 13:00 | WH-1, 13:00 slot | 2026-08-27 | Supine, head first, arms up | VT short cushion and wingboard, both arms on the wingboard | 6 mm on the ITV | No |

… (more columns in the original file)

**Sheet: Sim slots**

| Booked simulation slots |   |   |   |   |   |
|---|---|---|---|---|---|
| Every other sim slot that week is taken by follow-up and re-plan scans. Two patients can trade slots; there is no spare to add. |   |   |   |   |   |
| Date | Scanner | Start | Minutes | Booked for | Note |
| 2026-08-17 | BA CT | 08:00 | 90 | SW-04 |   |
| 2026-08-17 | BA CT | 11:00 | 60 | SW-11 |   |
| 2026-08-17 | BA MR | 10:15 | 60 | SW-04 | Contrast booked |
| 2026-08-17 | WH CT | 10:00 | 60 | SW-05 |   |
| 2026-08-18 | BA CT | 09:00 | 90 | SW-01 |   |
| 2026-08-18 | WH CT | 09:00 | 60 | SW-09 |   |
| 2026-08-19 | BA CT | 09:00 | 90 | SW-02 |   |
| 2026-08-19 | BA CT | 14:00 | 60 | SW-06 |   |
| 2026-08-19 | WH CT | 13:00 | 60 | SW-12 |   |
| 2026-08-20 | BA CT | 10:00 | 60 | SW-10 |   |
| 2026-08-20 | WH CT | 10:00 | 60 | SW-07 |   |
| 2026-08-21 | BA CT | 09:00 | 60 | SW-03 |   |
| 2026-08-21 | BA CT | 13:00 | 60 | SW-08 |   |
| 2026-08-21 | BA MR | 14:30 | 60 | SW-08 | Screening form outstanding |

**Sheet: Machine openings**

| Openings for new starts, through 09/30/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| These are all the openings there are. SRS and SBRT blocks cannot be used for daily courses. All sites closed Mon 09/07 (Labor Day). No weekend treatment. |   |   |   |   |   |
| Machine | Slot | Pattern | Minutes | Opens | Pencilled for |
| BA-1 | SRS block | Mon, single visit | 60 | 2026-08-24 | SW-04 |
| BA-1 | SBRT block A | Mon / Wed / Fri | 45 | 2026-08-31 | SW-01 |
| BA-1 | SBRT block B | Tue / Thu | 45 | 2026-08-25 | SW-02 |
| BA-1 | 08:40 | Daily | 30 | 2026-08-31 | SW-10 |
| AN-1 | Add-on 15:30 | One visit | 30 | 2026-08-17 | SW-11 |
| AN-1 | 09:20 | Daily | 30 | 2026-08-27 | SW-06 |
| AN-1 | 10:00 | Daily | 30 | 2026-08-31 | SW-03 |
| AN-1 | 13:40 | Daily | 30 | 2026-09-02 | SW-08 |
| WH-1 | 09:20 | Daily | 30 | 2026-08-25 | SW-05 |
| WH-1 | 10:40 | Daily | 30 | 2026-08-31 | SW-07 |
| WH-1 | 11:20 | Daily | 30 | 2026-08-26 | SW-09 |
| WH-1 | 13:00 | Daily | 30 | 2026-08-27 | SW-12 |
