# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CEL-CNV-031\_Artifact\_Annotation\_Convention\_v2.3.docx

[Open the file](inputs/CEL-CNV-031_Artifact_Annotation_Convention_v2.3.docx) · Word document, 40 KB

**EEG Artifact Annotation Convention**

Study NX-214 (adjunctive treatment of focal seizures, Phase 3). Applies to all scalp EEG received by the Central EEG Laboratory for Visits 1, 3 and 5. Owner: Judith Sanders, Manager.

#### 1. Purpose

The blinded readers count interictal discharges per evaluable minute and score background activity. They see the recording with the laboratory's annotations already on it, and anything masked is blanked on their screen. An artifact left unmasked may be counted as a discharge. Cerebral activity that has been masked is never seen by a reader and is lost to the analysis.

#### 2. What is supplied

- One five-minute resting segment per participant and visit, as EDF (19 scalp electrodes, A1, A2, two infraorbital leads and ECG, each scalp and auxiliary electrode against the system reference).

- The site's recording worksheet.

- Output of the pre-screen software (one CSV per transfer). The software proposes an event, a class and an action. It has no standing until a technologist has reviewed it.

#### 3. Reading montages

Readers use two montages only: the longitudinal bipolar (LB) montage and the common average of the scalp electrodes. The default display is ten seconds per page, 7 µV/mm, 0.5 to 70 Hz, negative up. Readers do not see the EDF in its original reference.

#### 4. Time and electrode names

- Time is in seconds from the first sample of the EDF, to one decimal place.

- Name electrodes, not derivations. Use the EDF channel label as received, in every column except "True position".

- If an electrode was not where its label says, give the actual site under "True position".

#### 5. Codes

| **Code** | **Source**                                                | **Action**                         |
|----------|-----------------------------------------------------------|------------------------------------|
| EYE      | Blink, vertical or lateral eye movement, flutter, roving  | MARK                               |
| ECG      | Electrical activity of the heart                          | MARK                               |
| PULSE    | Pulsation under an electrode                              | See section 6                      |
| EMG      | Muscle, including chewing and talking                     | See section 6                      |
| GLOSS    | Tongue movement                                           | See section 6                      |
| MOVE     | Head, body or lead movement, tremor, cough, handling      | See section 6                      |
| SWEAT    | Sweat or skin potential                                   | See section 6                      |
| POP      | Sudden change at one electrode contact                    | See section 6                      |
| CONTACT  | Sustained poor contact                                    | See section 6                      |
| MAINS    | 60 Hz from the environment                                | See section 6                      |
| DEVICE   | Recording equipment, cable, amplifier or implanted device | See section 6                      |
| REF      | Artifact entering through the system reference            | See section 6                      |
| BRIDGE   | Electrodes joined by gel or paste                         | MASK every electrode in the bridge |
| LABEL    | Electrode recorded under another electrode's label        | RELABEL                            |
| CEREBRAL | Activity of the brain, normal or abnormal                 | KEEP                               |

#### 6. Actions

- MASK: the artifact prevents a reader from reading cerebral activity at that electrode in the reading montages. Mask only the electrodes and the time affected.

- MARK: artifact is present but does not prevent reading. It is annotated and stays visible.

- KEEP: cerebral. Not masked. A short description is enough. Technologists describe and do not diagnose.

- RELABEL: Data Management will correct the channel label from the time given. A relabelled electrode is not masked on that account.

#### 7. Reviewing the pre-screen

- Every pre-screen event receives a decision and keeps its event_id. Correct onset or end if either is wrong by more than one second.

- If one pre-screen event covers two things, split it and add a letter to the event_id (PS-000a, PS-000b).

- Events the software did not propose are entered on the sheet "Added events".

- State the basis for each decision in a few words that another technologist could check on the tracing.

#### 8. Evaluable time

A scalp electrode is out for every whole second that a MASK touches (round the onset down and the end up). A second is evaluable when no more than two of the 19 scalp electrodes are out. A1, A2, the infraorbital leads and ECG do not count.

A recording is accepted when at least 225 of its 300 seconds are evaluable. A recording that is not accepted may be repeated once inside the visit window.

#### 9. Annotated tracings

- One PDF for the transfer, recordings in order, all pages, ten seconds per page, with a page heading giving recording, time, montage and sensitivity.

- LB montage with both infraorbital leads and ECG at the foot of the page. Add a page in another montage wherever LB does not show the reason for a decision.

- Annotations are drawn on the channels and times they apply to, with the code and event_id. MASK, MARK and KEEP must be distinguishable in black and white.

#### 10. Version history

| **Version** | **Date**    | **Change**                                      |
|-------------|-------------|-------------------------------------------------|
| 2.1         | 03 Mar 2025 | Average montage added                           |
| 2.2         | 16 Jun 2025 | Acceptance limit raised from 210 to 225 seconds |
| 2.3         | 15 Sep 2025 | RELABEL action added; split events              |

## CEL-FRM-031A\_artifact\_log\_template.xlsx

[Open the file](inputs/CEL-FRM-031A_artifact_log_template.xlsx) · Excel workbook, 7 KB

**Sheet: Pre-screen review**

| event\_id | recording | onset\_s | end\_s | electrodes (EDF label) | code | action | True position | basis |
|---|---|---|---|---|---|---|---|---|

**Sheet: Added events**

| event\_id | recording | onset\_s | end\_s | electrodes (EDF label) | code | action | True position | basis |
|---|---|---|---|---|---|---|---|---|

**Sheet: Evaluable time**

| recording | seconds recorded | seconds not evaluable | seconds evaluable | accepted (Y/N) | intervals not evaluable |
|---|---|---|---|---|---|
| NX214\_1407-006\_V3 | 300 |   |   |   |   |
| NX214\_1407-011\_V3 | 300 |   |   |   |   |
| NX214\_1407-019\_V3 | 300 |   |   |   |   |

## NX214\_1407-006\_V3.zip

[Open the file](inputs/NX214_1407-006_V3.zip) · ZIP archive, 1.4 MB

```
NX214_1407-006_V3.edf  (2,886,400 bytes)
```

## NX214\_1407-011\_V3.zip

[Open the file](inputs/NX214_1407-011_V3.zip) · ZIP archive, 1.4 MB

```
NX214_1407-011_V3.edf  (2,886,400 bytes)
```

## NX214\_1407-019\_V3.zip

[Open the file](inputs/NX214_1407-019_V3.zip) · ZIP archive, 1.4 MB

```
NX214_1407-019_V3.edf  (2,886,400 bytes)
```

## NX214\_site1407\_V3\_prescreen.csv

[Open the file](inputs/NX214_site1407_V3_prescreen.csv) · CSV table, 9 KB

| event\_id | recording | onset\_s | duration\_s | channels | auto\_class | confidence | auto\_action |
|---|---|---|---|---|---|---|---|
| PS-001 | NX214\_1407-006\_V3 | 2.1 | 6.0 | O1;O2 | Rhythmic activity | 0.75 | KEEP |
| PS-002 | NX214\_1407-006\_V3 | 10.1 | 0.4 | T8 | Spike/sharp | 0.69 | KEEP |
| PS-003 | NX214\_1407-006\_V3 | 13.6 | 0.4 | T8 | Spike/sharp | 0.54 | KEEP |
| PS-004 | NX214\_1407-006\_V3 | 19.5 | 0.5 | Fp1;Fp2 | Eye movement | 0.63 | MARK |
| PS-005 | NX214\_1407-006\_V3 | 22.9 | 0.8 | Fp1;Fp2 | Eye movement | 0.92 | MARK |
| PS-006 | NX214\_1407-006\_V3 | 26.3 | 0.4 | Fp1;Fp2 | Eye movement | 0.74 | MARK |
| PS-007 | NX214\_1407-006\_V3 | 28.9 | 0.4 | Fp1;Fp2 | Eye movement | 0.77 | MARK |
| PS-008 | NX214\_1407-006\_V3 | 29.9 | 8.2 | P3 | Electrode artifact | 0.55 | MASK |
| PS-009 | NX214\_1407-006\_V3 | 32.4 | 0.6 | T8 | Electrode artifact | 0.62 | MASK |
| PS-010 | NX214\_1407-006\_V3 | 34.5 | 0.6 | Fp1;Fp2 | Eye movement | 0.53 | MARK |
| PS-011 | NX214\_1407-006\_V3 | 37.2 | 0.3 | T8 | Electrode artifact | 0.75 | MASK |
| PS-012 | NX214\_1407-006\_V3 | 40.3 | 5.4 | F7;T7;F8;T8;Fp1;Fp2 | EMG | 0.67 | MASK |
| PS-013 | NX214\_1407-006\_V3 | 47.6 | 3.8 | O1;O2 | Rhythmic activity | 0.59 | KEEP |
| PS-014 | NX214\_1407-006\_V3 | 52.4 | 3.7 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.88 | MARK |
| PS-015 | NX214\_1407-006\_V3 | 59.2 | 0.5 | T8 | Spike/sharp | 0.88 | KEEP |
| PS-016 | NX214\_1407-006\_V3 | 61.9 | 0.5 | T8 | Spike/sharp | 0.63 | KEEP |
| PS-017 | NX214\_1407-006\_V3 | 65.2 | 4.6 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.56 | MARK |
| PS-018 | NX214\_1407-006\_V3 | 73.1 | 39.8 | P7 | Focal slow | 0.95 | KEEP |
| PS-019 | NX214\_1407-006\_V3 | 78.2 | 0.7 | T8 | Electrode artifact | 0.77 | MASK |
| PS-020 | NX214\_1407-006\_V3 | 82.9 | 0.7 | T8 | Electrode artifact | 0.82 | MASK |
| PS-021 | NX214\_1407-006\_V3 | 87.1 | 3.4 | O1;O2 | Rhythmic activity | 0.62 | KEEP |
| PS-022 | NX214\_1407-006\_V3 | 91.5 | 0.3 | T8 | Spike/sharp | 0.83 | KEEP |
| PS-023 | NX214\_1407-006\_V3 | 95.9 | 4.3 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.88 | MARK |
| PS-024 | NX214\_1407-006\_V3 | 103.0 | 0.6 | T8 | Spike/sharp | 0.88 | KEEP |
| PS-025 | NX214\_1407-006\_V3 | 104.5 | 0.6 | T8 | Electrode artifact | 0.80 | MASK |
| PS-026 | NX214\_1407-006\_V3 | 109.0 | 0.6 | Fp1;Fp2 | Eye movement | 0.85 | MARK |
| PS-027 | NX214\_1407-006\_V3 | 113.2 | 0.3 | Fp1;Fp2 | Eye movement | 0.84 | MARK |
| PS-028 | NX214\_1407-006\_V3 | 117.7 | 0.4 | Fp1;Fp2 | Eye movement | 0.77 | MARK |
| PS-029 | NX214\_1407-006\_V3 | 121.0 | 13.2 | P3 | Electrode artifact | 0.66 | MASK |
| PS-030 | NX214\_1407-006\_V3 | 122.2 | 0.4 | Fp1;Fp2 | Eye movement | 0.71 | MARK |
| PS-031 | NX214\_1407-006\_V3 | 125.1 | 0.6 | T8 | Electrode artifact | 0.94 | MASK |
| PS-032 | NX214\_1407-006\_V3 | 133.7 | 0.8 | T8 | Spike/sharp | 0.60 | KEEP |
| PS-033 | NX214\_1407-006\_V3 | 136.7 | 0.3 | T8 | Spike/sharp | 0.70 | KEEP |
| PS-034 | NX214\_1407-006\_V3 | 140.3 | 4.8 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.89 | MARK |
| PS-035 | NX214\_1407-006\_V3 | 147.9 | 9.2 | T8;F8;P8;C4 | Movement | 0.64 | MASK |
| PS-036 | NX214\_1407-006\_V3 | 160.0 | 6.5 | F7;T7 | EMG | 0.57 | MASK |
| PS-037 | NX214\_1407-006\_V3 | 163.2 | 0.3 | T8 | Electrode artifact | 0.72 | MASK |
| PS-038 | NX214\_1407-006\_V3 | 171.4 | 3.7 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.61 | MARK |
| PS-039 | NX214\_1407-006\_V3 | 181.6 | 0.7 | T8 | Spike/sharp | 0.92 | KEEP |
| PS-040 | NX214\_1407-006\_V3 | 191.0 | 7.0 | F7;F8 | Focal slow | 0.82 | KEEP |
| PS-041 | NX214\_1407-006\_V3 | 199.2 | 0.3 | Cz | Movement | 0.88 | MASK |
| PS-042 | NX214\_1407-006\_V3 | 203.6 | 4.7 | Fp1;Fp2;F3;F4;Fz | Eye movement | 0.85 | MARK |
| PS-043 | NX214\_1407-006\_V3 | 212.3 | 0.5 | Cz | Electrode artifact | 0.83 | MASK |
| PS-044 | NX214\_1407-006\_V3 | 217.2 | 0.5 | T8 | Electrode artifact | 0.59 | MASK |
| PS-045 | NX214\_1407-006\_V3 | 218.9 | 12.0 | F7;F8 | Focal slow | 0.54 | KEEP |
| PS-046 | NX214\_1407-006\_V3 | 225.9 | 0.6 | Cz | Electrode artifact | 0.92 | MASK |
| PS-047 | NX214\_1407-006\_V3 | 232.9 | 17.0 | P3 | Electrode artifact | 0.71 | MASK |
| PS-048 | NX214\_1407-006\_V3 | 239.5 | 0.5 | Cz | Movement | 0.94 | MASK |
| PS-049 | NX214\_1407-006\_V3 | 246.2 | 0.6 | T8 | Electrode artifact | 0.67 | MASK |
| PS-050 | NX214\_1407-006\_V3 | 256.8 | 0.3 | Cz | Electrode artifact | 0.91 | MASK |
| PS-051 | NX214\_1407-006\_V3 | 261.9 | 0.6 | Cz | Electrode artifact | 0.76 | MASK |
| PS-052 | NX214\_1407-006\_V3 | 267.9 | 24.1 | All | Movement | 0.54 | MASK |
| PS-053 | NX214\_1407-011\_V3 | 0.0 | 300.0 | O2 | Mains interference | 0.54 | MASK |
| PS-054 | NX214\_1407-011\_V3 | 4.0 | 6.0 | O1;P8 | Rhythmic activity | 0.89 | KEEP |
| PS-055 | NX214\_1407-011\_V3 | 15.7 | 0.8 | Fp2 | Electrode artifact | 0.74 | MASK |
| PS-056 | NX214\_1407-011\_V3 | 19.6 | 0.7 | Fp2 | Focal slow | 0.76 | KEEP |
| PS-057 | NX214\_1407-011\_V3 | 23.3 | 0.6 | Fp2 | Electrode artifact | 0.80 | MASK |
| PS-058 | NX214\_1407-011\_V3 | 25.4 | 1.5 | F8 | Eye movement | 0.82 | MARK |
| PS-059 | NX214\_1407-011\_V3 | 28.2 | 0.9 | Fp2 | Focal slow | 0.86 | KEEP |

… (74 more rows in the original file)

## NX214\_site1407\_V3\_recording\_worksheets.pdf

[Open the file](inputs/NX214_site1407_V3_recording_worksheets.pdf) · PDF, 11 KB

```
--- page 1 of 3 ---
EEG RECORDING WORKSHEET
Conneaut Valley Neurology  |  Site 1407
Study NX-214  |  Form EEG-02 rev C  |  Visit 3 (Week 12)
Participant
1407-006
Age / sex
41 F
Handed
R
Date
13 Jan 2026
Cart / headbox
CART-A / JB-2207
Recorded by
R. Myers
Diagnosis
Focal epilepsy, right temporal, onset age 19. Last seizure reported 04 Jan.
Medication
Lamotrigine 200 mg bid; NX-214 or placebo (blinded)
Surgery / eyes / implants / other
Nil. No implants, no surgery. Contact lenses removed before hook-up.
State during recording
Awake, then drowsy. Slept 6 h last night.
Montage and settings
10-20, 19 scalp + A1 A2. System reference between Cz and Pz. LIO, RIO = below left / right eye. ECG
lead II. 200 Hz, 0.3-70 Hz, notch off.
Impedance (kOhm)
Electrode
Start
End
Fp1
3.1
3.3
F7
3.4
3.9
T3
4.0
4.2
T5
3.2
3.6
O1
4.4
4.9
F3
2.8
3.0
C3
3.0
3.2
P3
2.2
2.1
Fz
2.9
3.0
Cz
3.6
3.9
Pz
3.3
3.4
Electrode
Start
End
Fp2
3.0
3.2
F8
3.8
4.1
T4
9.6
2.6
T6
4.1
4.3
O2
4.2
4.6
F4
3.1
3.2
C4
2.7
2.9
P4
3.5
3.7
A1
4.8
5.1
A2
4.5
4.8
Ref
4.1
16.8
Gnd
3.9
4.2
Running log
(times stamped by the bedside tablet)
09:25:56
Hook-up done. P3 re-prepped x2 before start, reads 2 k.
09:32:06
HV 3 min, good effort. Stopped -> rest
09:41:11
Settled, eyes closed
09:43:05
Eyes open
09:43:27
Swallow / clench, asked to relax jaw
09:43:33
Eyes closed
09:44:35
Eyes open
09:44:57
Eyes closed
09:45:14
T4 re-prepped, has popped since hook-up
09:45:24
T4 done
09:45:57
Drowsy, left undisturbed
09:46:41
P3 buzzing again. Impedance still 2
09:48:18
Roused. Photic next
Transfer: 5-minute resting segment exported to Penhallow Clinical Research, Inc. as NX214_1407-006_V3
Page 1 of 3

--- page 2 of 3 ---
EEG RECORDING WORKSHEET
Conneaut Valley Neurology  |  Site 1407
Study NX-214  |  Form EEG-02 rev C  |  Visit 3 (Week 12)
Participant
1407-011
Age / sex
57 M
Handed
R
Date
22 Jan 2026
Cart / headbox
CART-B / JB-2231
Recorded by
R. Myers
Diagnosis
Focal epilepsy, left temporal, since 2016.
Medication
Levetiracetam 1000 mg bid; propranolol 40 mg bid (not taken this a.m.); NX-214 or placebo (blinded)
Surgery / eyes / implants / other
Essential tremor, hands and head. L eye enucleated 2011 (trauma), prosthesis worn. Hearing aid R,
removed.
State during recording
Awake throughout. Semi-recumbent, head on pillow.
Montage and settings
10-20, 19 scalp + A1 A2. System reference between Cz and Pz. LIO, RIO = below left / right eye. ECG
lead II. 200 Hz, 0.3-70 Hz, notch off.
Impedance (kOhm)
Electrode
Start
End
Fp1
3.9
4.0
F7
4.1
4.3
T3
3.7
3.9
T5
4.4
4.7
O1
4.6
5.0
F3
3.2
3.4
C3
3.4
3.5
P3
3.8
3.9
Fz
3.1
3.2
Cz
3.3
3.5
Pz
3.9
4.2
Electrode
Start
End
Fp2
3.6
3.8
F8
4.2
2.9
T4
4.0
4.2
T6
4.5
2.7
O2
11.5
38.0
F4
3.3
3.5
C4
6.8
9.4
P4
4.1
4.4
A1
4.4
4.6
A2
4.9
5.2
Ref
3.5
3.7
Gnd
4.0
4.1
Running log
(times stamped by the bedside tablet)
13:02:06
Hook-up done
13:10:16
HV omitted (BP)
13:16:06
Eyes closed, resting
13:17:22
Eyes open
13:17:38
Eyes closed
13:18:06
Cough
13:18:25
Answering question about meds
13:18:42
Eyes open
13:19:00
Eyes closed
13:19:02
Scratching scalp. F8 and T6 both off
13:19:14
F8, T6 back on, glued. Both < 3
13:19:57
Eyes open
13:20:19
Eyes closed
13:20:38
Cough
13:21:07
Eyes open
13:21:29
Eyes closed
13:22:46
O2 drying out, cannot get under head without sitting him up. Left
Transfer: 5-minute resting segment exported to Penhallow Clinical Research, Inc. as NX214_1407-011_V3
Page 2 of 3

--- page 3 of 3 ---
EEG RECORDING WORKSHEET
Conneaut Valley Neurology  |  Site 1407
Study NX-214  |  Form EEG-02 rev C  |  Visit 3 (Week 12)
Participant
1407-019
Age / sex
33 M
Handed
R
Date
03 Feb 2026
Cart / headbox
CART-A / JB-2207
Recorded by
R. Myers
Diagnosis
Focal epilepsy, left temporal. 2 to 3 focal seizures / month by diary.
Medication
Carbamazepine XR 600 mg bid; NX-214 or placebo (blinded)
Surgery / eyes / implants / other
L frontotemporal craniotomy 2019 (cavernoma). Bone flap, gap palpable above L ear.
State during recording
Awake, a bit sleepy. Late night.
Montage and settings
10-20, 19 scalp + A1 A2. System reference between Cz and Pz. LIO, RIO = below left / right eye. ECG
lead II. 200 Hz, 0.3-70 Hz, notch off.
Impedance (kOhm)
Electrode
Start
End
Fp1
3.2
3.4
F7
3.6
3.9
T3
3.5
3.6
T5
3.8
4.1
O1
4.1
4.4
F3
3.3
3.5
C3
2.9
3.0
P3
2.0
2.1
Fz
3.1
3.3
Cz
3.0
3.1
Pz
3.7
4.0
Electrode
Start
End
Fp2
3.4
3.7
F8
3.7
4.0
T4
3.9
4.1
T6
4.0
4.2
O2
4.3
4.6
F4
7.9
0.9
C4
8.3
0.8
P4
3.6
3.8
A1
4.4
4.7
A2
4.6
4.9
Ref
3.4
3.6
Gnd
3.8
3.9
Running log
(times stamped by the bedside tablet)
10:39:54
Hook-up done. New P3 electrode, different wire
10:45:59
HV 3 min, fair effort
10:53:14
Eyes closed
10:54:36
Eyes open
10:54:51
Eyes closed
10:55:00
Chewing gum. Asked to stop
10:55:22
Gum out
10:55:44
More gel F4, C4
10:56:05
P3 noisy, checked, 2 k
10:56:47
Asked to open eyes, no answer
10:57:06
Asked again, no answer. Sleepy?
10:57:51
Answers now. Says he is tired
10:58:21
Eyes open
10:58:36
Eyes closed
10:59:12
Cough
11:00:36
Photic next
Transfer: 5-minute resting segment exported to Penhallow Clinical Research, Inc. as NX214_1407-019_V3
Page 3 of 3
```

## RE\_NX-214\_site1407\_V3\_uploads.eml

[Open the file](inputs/RE_NX-214_site1407_V3_uploads.eml) · email, 2 KB

```
From: Russell Myers <rmyers@conneautvalleyneuro.com>
To: Crystal Vasquez <crystal.vasquez@penhallowcr.com>
Cc: Winona Ray <wray@conneautvalleyneuro.com>
Date: Fri, 06 Feb 2026 15:42:18 -0500
Subject: RE: NX-214 site 1407 - Visit 3 EEG uploads (006, 011, 019) received

Crystal,

Yes, those three are all we have for Visit 3 so far. 022 rescheduled because of the snow, now 19 Feb. The worksheets went up as one PDF because the portal would not take three.

You asked for anything your readers should know:

006 - T4 popped from the moment I put it on until I redid it partway through. Whatever sharp stuff you see at T4 is the electrode.

011 - Nice man, hard to keep still. F8 and T6 came off and went back on. O2 was poor by the end, sorry.

019 - If your software shows a long muscle and movement run on the left, that is the gum. It is in my log. He was sleepy and slow to answer for a while after that but fine when he left. P3 was a nuisance, I swapped the electrode and the wire and the number was good, so I left it.

If any of them has to be repeated, please tell Winona by the 20th. The Visit 3 window for 019 closes on 24 February and he needs a driver.

Russell Myers, R. EEG T.
Conneaut Valley Neurology

> -----Original Message-----
> From: Crystal Vasquez
> Sent: Friday, February 6, 2026 10:05 AM
> To: Russell Myers
> Cc: Winona Ray
> Subject: NX-214 site 1407 - Visit 3 EEG uploads (006, 011, 019) received
>
> Russell,
>
> We have received three Visit 3 recordings and one worksheet file. Please
> confirm that nothing else is outstanding, and let us know of anything the
> laboratory should be aware of before the recordings are marked.
>
> Crystal Vasquez
> Clinical Data Management
> Penhallow Clinical Research, Inc.
```
