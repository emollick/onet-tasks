# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## charge\_log\_template.xlsx

[Open the file](inputs/charge_log_template.xlsx) · Excel workbook, 14 KB

**Sheet: Log**

| Bushnell Orthopaedic Group - Hand Therapy Charge Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Team B    Week of:                    Billing provider: D. Bergstrom, OTR/L, CHT    Entered by:                    Date sent: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DOS | MRN | Pt | Payer | ICD-10 | Code | Description | By | Min (timed codes) | Visit timed min | Units | Mod 1 | Mod 2 | Mod 3 | Mod 4 | Comment |

**Sheet: Batch totals**

| Batch totals - ties to Log tab |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Day | Visits seen | Cancelled | No-show | Charge lines | Timed units | Untimed units (incl. evals) | L-code qty | Total units |
| Mon |   |   |   |   |   |   |   |   |
| Tue |   |   |   |   |   |   |   |   |
| Wed |   |   |   |   |   |   |   |   |
| Thu |   |   |   |   |   |   |   |   |
| Fri |   |   |   |   |   |   |   |   |
| Week total |   |   |   |   |   |   |   |   |
| CX and NS rows are not charge lines. |   |   |   |   |   |   |   |   |
| Payer | Visits seen | Charge lines | Total units |   |   |   |   |   |
| Medicare Part B |   |   |   |   |   |   |   |   |
| Nutmeg Advantage HMO |   |   |   |   |   |   |   |   |
| Constitution Health Plan |   |   |   |   |   |   |   |   |
| Tolland Valley Health |   |   |   |   |   |   |   |   |
| Harbor Mutual WC |   |   |   |   |   |   |   |   |
| Week total |   |   |   |   |   |   |   |   |

**Sheet: Sample**

| Bushnell Orthopaedic Group - Hand Therapy Charge Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SAMPLE ROWS ONLY (three visits and a no-show from Fri 3/6/26, already billed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DOS | MRN | Pt | Payer | ICD-10 | Code | Description | By | Min (timed codes) | Visit timed min | Units | Mod 1 | Mod 2 | Mod 3 | Mod 4 | Comment |
| 2026-03-06 | 40655 | E.K. | Medicare Part B | G90.512 | 97022 | Fluidotherapy (whirlpool) | SB |   | 41 | 1 | GO | CO | KX |   |   |
| 2026-03-06 | 40655 | E.K. | Medicare Part B | G90.512 | 97112 | Neuromuscular re-ed | SB | 20 |   | 1 | GO | CO | KX |   |   |
| 2026-03-06 | 40655 | E.K. | Medicare Part B | G90.512 | 97140 | Manual therapy | SB | 12 |   | 1 | GO | CO | KX |   |   |
| 2026-03-06 | 40655 | E.K. | Medicare Part B | G90.512 | 97110 | Therapeutic exercise | SB | 9 |   | 1 | GO | CO | KX |   |   |
| 2026-03-06 | 40798 | N.F. | Constitution Health Plan | S62.615D | 97022 | Fluidotherapy (whirlpool) | SB |   | 35 | 1 | GO |   |   |   |   |
| 2026-03-06 | 40798 | N.F. | Constitution Health Plan | S62.615D | 97110 | Therapeutic exercise | SB | 23 |   | 2 | GO |   |   |   |   |
| 2026-03-06 | 40798 | N.F. | Constitution Health Plan | S62.615D | 97140 | Manual therapy | SB | 12 |   | 1 | GO |   |   |   |   |
| 2026-03-06 | 40784 | P.D. | Tolland Valley Health |   | NS | No-show |   |   |   | 0 |   |   |   |   | Make-up appt |
| 2026-03-06 | 40811 | H.W. | Nutmeg Advantage HMO | M65.342 | 97018 | Paraffin | SB |   | 25 | 1 | GO | CO | 59 |   |   |
| 2026-03-06 | 40811 | H.W. | Nutmeg Advantage HMO | M65.342 | 97140 | Manual therapy | SB | 9 |   | 1 | GO | CO |   |   |   |
| 2026-03-06 | 40811 | H.W. | Nutmeg Advantage HMO | M65.342 | 97110 | Therapeutic exercise | SB | 16 |   | 1 | GO | CO |   |   |   |

## hand\_therapy\_charge\_guide.docx

[Open the file](inputs/hand_therapy_charge_guide.docx) · Word document, 39 KB

#### Hand Therapy Charge Guide

Bushnell Orthopaedic Group, Hartford. Rev. January 2026. Questions on codes: Duane Bergstrom or Victoria Alexander. Questions on claims: Christina Sims, Billing.

##### Filling in the log

- One row per code billed. Order by date, then start time. The payer name goes in as it appears on the schedule.

- By: initials of whoever provided it (SB, DB). Use both, DB/SB, if two people shared one service.

- Min: minutes for that timed code. Leave blank for untimed codes and L-codes. Visit timed min: total timed minutes from the note, on the first row of the visit only.

- A timed service that does not earn a unit stays off the log. It is already in the note and in the visit timed minutes.

- Cancellations and no-shows get one row each, CX or NS in the Code column, 0 units, no ICD-10 or modifiers.

- ICD-10 comes from the tracker, or from the eval note for new patients.

##### Payers

| **Payer**                                 | **Units for timed codes**                                                 | **Modifiers**                                                                                                    | **Authorization**                    |
|-------------------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Medicare Part B                           | CMS 8-minute rule, on total timed minutes for the visit                   | GO; CO for OTA services; KX when over the threshold (\$2,480 for OT in 2026). Billing tells us when to start KX. | None                                 |
| Nutmeg Advantage HMO (Medicare Advantage) | Same as Medicare Part B                                                   | GO; CO for OTA services. No KX.                                                                                  | Yes, visits and end date             |
| Constitution Health Plan                  | Each code on its own (AMA midpoint): 8 min for 1 unit, 23 for 2, 38 for 3 | GO only                                                                                                          | No auth. 30 visits per calendar year |
| Tolland Valley Health                     | Each code on its own, as above                                            | GO only                                                                                                          | Yes, visits and end date             |
| Harbor Mutual WC                          | Each code on its own, as above                                            | GO only                                                                                                          | Yes, through the adjuster            |

Modifier order: GO, CO, 59, KX. The CMS de minimis rule applies to CO, including the midpoint rule: if the OT’s own minutes are enough to earn the unit (8 or more), it goes without CO.

##### Codes we use

| **Code**              | **Type** | **What goes here**                                                                                                                            |
|-----------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| 97165 / 97166 / 97167 | Untimed  | OT evaluation, low / moderate / high complexity, as stated in the eval. OT only.                                                              |
| 97168                 | Untimed  | OT re-evaluation. OT only.                                                                                                                    |
| 97110                 | Timed    | ROM, stretching, tendon and nerve glides, blocking, putty, gripper, weights, HEP exercise                                                     |
| 97112                 | Timed    | Desensitization, sensory re-education, mirror therapy, proprioception                                                                         |
| 97140                 | Timed    | Scar, soft tissue and edema massage; joint mobilization                                                                                       |
| 97530                 | Timed    | Functional tasks done for strength, reach or grasp: lift and carry, simulated kitchen, garden or job tasks, pinch and grasp with real objects |
| 97535                 | Timed    | Teaching ADL and home management methods: adaptive equipment, joint protection, positioning, pacing                                           |
| 97035                 | Timed    | Ultrasound                                                                                                                                    |
| 97760                 | Timed    | Training in a new orthosis, first encounter. Training minutes only, not fabrication.                                                          |
| 97763                 | Timed    | Orthosis check, adjustment or retraining at a later visit                                                                                     |
| 97018                 | Untimed  | Paraffin                                                                                                                                      |
| 97022                 | Untimed  | Fluidotherapy                                                                                                                                 |
| 97014 / G0283         | Untimed  | Unattended e-stim. G0283 for Medicare Part B and Nutmeg Advantage, 97014 for everyone else.                                                   |
| 97010                 | Untimed  | Hot or cold pack. Bill to Harbor Mutual WC only. Bundled for everyone else, so leave it off.                                                  |

##### Custom orthoses

| **L-code** | **Orthosis**                                                                   |
|------------|--------------------------------------------------------------------------------|
| L3808      | Forearm-based with fingers or thumb, static (resting hand, long thumb spica)   |
| L3906      | Wrist only, static (wrist cock-up)                                             |
| L3913      | Hand-based with fingers or thumb, static (short thumb, ulnar or radial gutter) |
| L3933      | Finger only, static (mallet, PIP gutter)                                       |

Quantity 1 each. RT or LT only, no GO, CO or KX. Fabrication and fitting time is included and is not counted in timed minutes.

##### Same-day pairs that need 59

All payers, when both codes are billed and the note shows separate minutes for each. These are the two our clearinghouse stops:

- 97530 with 97140: put 59 on 97140

- 97140 with 97018: put 59 on 97018

##### Updating the tracker

- Every kept visit counts as used, evals included. Cancellations and no-shows do not count.

- Since last PR (Medicare Part B and Nutmeg Advantage): visits since the last progress report, with the eval as visit 1. A visit with a progress report written resets the count to 0.

- New evals get a row on the Active tab. Discharges move to the Discharged tab.

- Flag column, looking 14 days out from the Friday of the week just entered (day 14 counts). AUTH: 3 or fewer visits left, or auth ends by day 14. PR: 8 or more visits since the last one (due by the 10th). RECERT: POC ends by day 14. More than one can apply. Clear old flags that no longer do.

## schedule\_team\_b\_wk\_2026-03-09.csv

[Open the file](inputs/schedule_team_b_wk_2026-03-09.csv) · CSV table, 4 KB

| Appt ID | Date | Start | Slot min | MRN | Pt | Visit type | Provider | Payer | Status | Front desk comment |
|---|---|---|---|---|---|---|---|---|---|---|
| A88214 | 03/09/2026 | 8:00 AM | 60 | 40655 | E.K. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88217 | 03/09/2026 | 8:00 AM | 45 | 40766 | M.S. | OT FU | Bergstrom | Harbor Mutual WC | Arrived |   |
| A88220 | 03/09/2026 | 9:00 AM | 60 | 40671 | J.T. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88223 | 03/09/2026 | 9:00 AM | 60 | 40833 | V.E. | OT EVAL | Bergstrom | Medicare Part B | Arrived |   |
| A88226 | 03/09/2026 | 10:00 AM | 45 | 40790 | A.P. | OT FU | Berry | Nutmeg Advantage HMO | Arrived |   |
| A88229 | 03/09/2026 | 10:45 AM | 45 | 40733 | C.V. | OT FU | Berry | Constitution Health Plan | Arrived |   |
| A88232 | 03/09/2026 | 11:30 AM | 60 | 40745 | D.C. | OT FU | Berry | Nutmeg Advantage HMO | Arrived |   |
| A88235 | 03/09/2026 | 1:00 PM | 45 | 40752 | F.N. | OT FU | Berry | Tolland Valley Health | Arrived |   |
| A88238 | 03/09/2026 | 2:00 PM | 45 | 40784 | P.D. | OT FU | Berry | Tolland Valley Health | Cancelled | Pt called 7:40, stomach bug. Keeping Thurs. |
| A88241 | 03/10/2026 | 8:00 AM | 60 | 40718 | R.M. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88244 | 03/10/2026 | 9:00 AM | 60 | 40726 | G.H. | OT FU | Berry | Nutmeg Advantage HMO | Arrived |   |
| A88247 | 03/10/2026 | 10:00 AM | 60 | 40779 | T.O. | OT FU | Berry | Harbor Mutual WC | Arrived |   |
| A88250 | 03/10/2026 | 11:00 AM | 45 | 40811 | H.W. | OT FU | Berry | Nutmeg Advantage HMO | Arrived |   |
| A88253 | 03/10/2026 | 1:00 PM | 75 | 40740 | W.J. | OT FU | Berry | Harbor Mutual WC | Arrived |   |
| A88256 | 03/10/2026 | 2:15 PM | 60 | 40798 | N.F. | OT FU | Berry | Constitution Health Plan | No-show | LM 2:35, no call back yet |
| A88259 | 03/10/2026 | 2:15 PM | 45 | 40821 | K.G. | OT FU | Bergstrom | Tolland Valley Health | Arrived |   |
| A88262 | 03/11/2026 | 8:00 AM | 60 | 40655 | E.K. | OT FU | Bergstrom/Berry | Medicare Part B | Arrived |   |
| A88265 | 03/11/2026 | 9:00 AM | 60 | 40671 | J.T. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88268 | 03/11/2026 | 9:00 AM | 60 | 40802 | L.B. | OT FU | Bergstrom | Medicare Part B | Arrived |   |
| A88271 | 03/11/2026 | 10:00 AM | 45 | 40766 | M.S. | OT FU | Berry | Harbor Mutual WC | Arrived |   |
| A88274 | 03/11/2026 | 10:00 AM | 75 | 40836 | O.D. | OT EVAL | Bergstrom | Harbor Mutual WC | Arrived |   |
| A88277 | 03/11/2026 | 11:00 AM | 45 | 40733 | C.V. | OT FU | Berry | Constitution Health Plan | Arrived |   |
| A88280 | 03/11/2026 | 11:45 AM | 45 | 40759 | B.L. | OT FU | Berry | Tolland Valley Health | Arrived |   |
| A88283 | 03/11/2026 | 1:00 PM | 45 | 40701 | I.Q. | OT FU | Bergstrom/Berry | Medicare Part B | Arrived |   |
| A88286 | 03/11/2026 | 2:00 PM | 45 | 40815 | Y.A. | OT FU | Berry | Constitution Health Plan | Arrived |   |
| A88289 | 03/12/2026 | 8:00 AM | 60 | 40718 | R.M. | OT FU | Bergstrom/Berry | Medicare Part B | Arrived |   |
| A88292 | 03/12/2026 | 9:15 AM | 45 | 40807 | S.R. | OT FU | Berry | Constitution Health Plan | Arrived |   |
| A88295 | 03/12/2026 | 10:00 AM | 60 | 40726 | G.H. | OT FU | Bergstrom/Berry | Nutmeg Advantage HMO | Arrived |   |
| A88298 | 03/12/2026 | 11:00 AM | 60 | 40779 | T.O. | OT FU | Berry | Harbor Mutual WC | Arrived |   |
| A88301 | 03/12/2026 | 1:00 PM | 45 | 40745 | D.C. | OT FU | Bergstrom/Berry | Nutmeg Advantage HMO | Arrived |   |
| A88304 | 03/12/2026 | 2:00 PM | 60 | 40784 | P.D. | OT FU | Berry | Tolland Valley Health | Arrived |   |
| A88307 | 03/12/2026 | 3:00 PM | 45 | 40752 | F.N. | OT FU | Bergstrom | Tolland Valley Health | Arrived |   |
| A88310 | 03/12/2026 | 3:00 PM | 45 | 40790 | A.P. | OT FU | Berry | Nutmeg Advantage HMO | Cancelled | Ride fell through. R/S to 3/17 |
| A88313 | 03/13/2026 | 8:00 AM | 60 | 40655 | E.K. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88316 | 03/13/2026 | 8:00 AM | 60 | 40766 | M.S. | OT FU | Bergstrom | Harbor Mutual WC | Arrived |   |
| A88319 | 03/13/2026 | 9:00 AM | 60 | 40671 | J.T. | OT FU | Berry | Medicare Part B | Arrived |   |
| A88322 | 03/13/2026 | 10:00 AM | 45 | 40811 | H.W. | OT FU | Berry | Nutmeg Advantage HMO | Arrived |   |
| A88325 | 03/13/2026 | 10:00 AM | 60 | 40841 | Z.T. | OT EVAL | Bergstrom | Constitution Health Plan | Arrived |   |
| A88328 | 03/13/2026 | 11:00 AM | 60 | 40798 | N.F. | OT FU | Berry | Constitution Health Plan | Arrived |   |
| A88331 | 03/13/2026 | 1:00 PM | 45 | 40759 | B.L. | OT FU | Berry | Tolland Valley Health | Arrived |   |
| A88334 | 03/13/2026 | 1:45 PM | 75 | 40740 | W.J. | OT FU | Berry | Harbor Mutual WC | No-show | Called 2:05, forgot. Confirmed for 3/17 |

## treatment\_notes\_2026-03-09\_to\_03-13.pdf

[Open the file](inputs/treatment_notes_2026-03-09_to_03-13.pdf) · PDF, 47 KB

```
--- page 1 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 1
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3301
Pt: E.K.   MRN: 40655
DOS: Mon 3/9/26
In/out: 8:00 AM - 9:00 AM
Dx: L distal radius fx, CRPS type I
MD: Novak
Payer: Medicare Part B
S: Pain 5/10 at rest, 7/10 with light touch. "The rice bin is getting easier."
Treatment provided
Min
By
Fluidotherapy L hand/wrist, 102°F, AROM in medium
15
SB
Mirror therapy; graded desensitization dorsal hand (cotton, fleece, rice)
23
SB
Retrograde massage L hand and forearm for edema
10
SB
Wrist and digit AROM, tendon glides
12
SB
Timed minutes: 45    Total treatment minutes: 60
O: Figure-of-8 edema L 43.1 cm (R 41.5). Composite fist 2.5 cm to DPC. Skin warm, mild hyperhidrosis.
A/P: Tolerating rougher textures than last week. Continue POC 3x/wk, progress to towel texture.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3302
Pt: M.S.   MRN: 40766
DOS: Mon 3/9/26
In/out: 8:00 AM - 8:43 AM
Dx: R index flexor tendon repair, zone II
MD: Novak
Payer: Harbor Mutual WC
S: Wearing orthosis full time. No pops or sudden pain.
Treatment provided
Min
By
Scar massage volar index, gentle IP joint mobilization gr I-II
10
DB
Place-and-hold, tenodesis, active digit flexion/extension in protected range
25
DB
Dorsal blocking orthosis check: hood re-molded at PIP, straps replaced, refit
8
DB
Timed minutes: 43    Total treatment minutes: 43
O: Index AROM PIP 10-68°, DIP 0-22°. Incision closed, scar adherent at A2.
A/P: 5.5 wks post-op. Stay in DBO to 6 wks per Dr. Novak protocol.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 2 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 2
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3303
Pt: J.T.   MRN: 40671
DOS: Mon 3/9/26
In/out: 9:00 AM - 9:52 AM
Dx: R thumb CMC arthroplasty
MD: Foster
Payer: Medicare Part B
S: Sore after making soup for a crowd Sunday, 3/10.
Treatment provided
Min
By
Moist heat R thumb/wrist
10
SB
Scar mobilization and soft tissue work, thenar and dorsoradial wrist
16
SB
Thumb palmar/radial abduction AROM, isometric pinch, light putty
14
SB
Functional pinch tasks: jar lids, clothespins, pill organizer
12
SB
Timed minutes: 42    Total treatment minutes: 52
O: Lateral pinch R 7 lb (L 13). Kapandji 8/10.
A/P: Pinch up 1 lb from last week. Continue strengthening as tolerated.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
OT Evaluation
Note HT-26-3304
Pt: V.E.   MRN: 40833
DOS: Mon 3/9/26
In/out: 9:00 AM - 9:55 AM
Dx: L distal radius fx, closed tx
MD: Foster
Payer: Medicare Part B
Hx: 72 y/o RHD retired teacher. FOOSH on ice 1/27. Cast removed 3/5 by Dr. Foster. Lives alone; trouble with bra, cutting food, car
door. PMH: osteoporosis, T2DM.
Treatment provided
Min
By
OT evaluation, moderate complexity
40
DB
Instructed and practiced wrist/forearm AROM, tendon glides, shoulder ROM for HEP
15
DB
Timed minutes: 15    Total treatment minutes: 55
O: L wrist AROM ext 22°, flex 30°, sup 40°, pro 70°. Grip deferred. Edema figure-of-8 L 42.8 cm (R 41.0). QuickDASH 63.6. Pain 4/10
with motion.
A/P: 4 performance deficits, 2 comorbidities affecting plan. STGs (3 wks): wrist ext 40°, full fist, dress independently. LTGs (8 wks):
ext/flex 55°, grip 70% of R, QuickDASH under 25.
POC: 2x/wk, 3/9/26 to 5/8/26. Dx S52.502D. Payer: Medicare Part B primary, no auth needed. Referring: R. Foster, MD. KX: no.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 3 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 3
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3305
Pt: A.P.   MRN: 40790
DOS: Mon 3/9/26
In/out: 10:00 AM - 10:34 AM
Dx: R carpal tunnel release
MD: Novak
Payer: Nutmeg Advantage HMO
S: Night tingling gone. Pillar pain with pushing up from a chair, 4/10.
Treatment provided
Min
By
Scar massage and pillar soft tissue mobilization
12
SB
Median nerve glides, tendon glides, light gripper 15 lb
14
SB
Ultrasound volar wrist 3 MHz, 0.5 W/cm², pulsed 20%
8
SB
Timed minutes: 34    Total treatment minutes: 34
O: Grip R 31 lb (L 48). 2-pt discrimination 6 mm thumb-middle.
A/P: Pillar tenderness still limits weight bearing. Continue 2x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3306
Pt: C.V.   MRN: 40733
DOS: Mon 3/9/26
In/out: 10:45 AM - 11:30 AM
Dx: R lateral epicondylitis
MD: Foster
Payer: Constitution Health Plan
S: Typed most of the weekend, 5/10 by Sunday night.
Treatment provided
Min
By
Ultrasound R lateral epicondyle 3 MHz, 1.0 W/cm², pulsed 50%
8
SB
Soft tissue mobilization wrist extensor mass, cross friction at CEO
15
SB
Eccentric wrist extension 2 lb 3x15, extensor stretching, scapular bands
22
SB
Timed minutes: 45    Total treatment minutes: 45
O: Pain-free grip R 38 lb (L 62). Cozen positive.
A/P: Up to 2 lb eccentrics with no flare. Continue.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 4 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 4
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3307
Pt: D.C.   MRN: 40745
DOS: Mon 3/9/26
In/out: 11:30 AM - 12:18 PM
Dx: R Dupuytren release, ring/small
MD: Novak
Payer: Nutmeg Advantage HMO
S: Wearing night extension orthosis 7 nights of 7. Says strap rubs by the MP.
Treatment provided
Min
By
Paraffin R hand, 6 dips, wrapped in extension stretch
10
SB
Scar mobilization palm, PIP joint mobilization gr III ring and small
18
SB
Reverse blocking, digit extension AROM, passive extension stretch
20
SB
Timed minutes: 38    Total treatment minutes: 48
O: Ring PIP ext lag 18°, small PIP 24°. Full fist to DPC.
A/P: Small PIP slow to change. Duane to look at the orthosis Thurs.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3308
Pt: F.N.   MRN: 40752
DOS: Mon 3/9/26
In/out: 1:00 PM - 1:40 PM
Dx: L ring extensor tendon repair, zone V
MD: Foster
Payer: Tolland Valley Health
S: Back to almost everything at home. Wants to be done this week if possible.
Treatment provided
Min
By
Fluidotherapy L hand, 105°F
15
SB
Composite fist stretching, putty, 3 lb wrist PREs
18
SB
Simulated garden tasks: trowel, pruner, carrying pail
7
SB
Timed minutes: 25    Total treatment minutes: 40
O: Ring MP 0-86°, no lag. Grip L 58 lb (R 66).
A/P: Ready for discharge Thurs with Duane.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 5 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 5
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3309
Pt: R.M.   MRN: 40718
DOS: Tue 3/10/26
In/out: 8:00 AM - 8:55 AM
Dx: R distal radius fx, ORIF
MD: Foster
Payer: Medicare Part B
S: Can turn the key in the front door now. Pain 2/10.
Treatment provided
Min
By
Moist heat R wrist
10
SB
Scar mobilization, radiocarpal joint mobilization gr II-III
14
SB
Wrist flex/ext and forearm rotation AAROM to AROM, 2 lb PREs
20
SB
Lift and carry: grocery bag 4 lb, skillet, pouring from pitcher
11
SB
Timed minutes: 45    Total treatment minutes: 55
O: R wrist ext 48°, flex 45°, sup 68°. Grip R 29 lb (L 47).
A/P: Supination up 6° in a week. Continue 2x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3310
Pt: G.H.   MRN: 40726
DOS: Tue 3/10/26
In/out: 9:00 AM - 9:52 AM
Dx: L distal radius fx, closed tx
MD: Novak
Payer: Nutmeg Advantage HMO
S: Swelling worse since slipping on the steps Saturday, caught self on L hand. X-ray Monday clear per Dr. Novak.
Treatment provided
Min
By
Unattended e-stim, high-volt, L hand elevated, for edema
15
SB
Retrograde massage; carpal and distal radioulnar joint mobilization gr II
13
SB
Digit blocking, composite fist, wrist AROM, dowel pronation/supination
24
SB
Timed minutes: 37    Total treatment minutes: 52
O: Figure-of-8 L 44.0 cm (was 42.9). Wrist ext 35°, was 42°.
A/P: Told Duane about the change in status; he will re-evaluate Thurs.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 6 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 6
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3311
Pt: T.O.   MRN: 40779
DOS: Tue 3/10/26
In/out: 10:00 AM - 10:48 AM
Dx: L 5th metacarpal fx
MD: Foster
Payer: Harbor Mutual WC
S: Light duty going okay. Stiff in the morning.
Treatment provided
Min
By
Moist heat L hand
10
SB
MP/IP blocking, EDC glides, gripper 25 lb, green putty
23
SB
Work simulation: pipe wrench turns, carrying 10 lb toolbox
15
SB
Timed minutes: 38    Total treatment minutes: 48
O: Small MP 0-74°. Grip L 52 lb (R 96).
A/P: Increase toolbox load Thurs if no swelling.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3312
Pt: H.W.   MRN: 40811
DOS: Tue 3/10/26
In/out: 11:00 AM - 11:34 AM
Dx: L ring trigger finger release
MD: Novak
Payer: Nutmeg Advantage HMO
S: No more locking. Tender in the palm when gripping the cane.
Treatment provided
Min
By
Paraffin L hand, 6 dips
10
SB
Hook/straight/composite fist glides, FDS and FDP blocking
15
SB
Scar massage over A1 pulley
9
SB
Timed minutes: 24    Total treatment minutes: 34
O: Ring PIP ext lag 8°. Full composite fist.
A/P: Continue 2x/wk. Scar pad issued last visit, tolerating.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 7 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 7
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3313
Pt: W.J.   MRN: 40740
DOS: Tue 3/10/26
In/out: 1:05 PM - 2:06 PM
Dx: R hand crush injury
MD: Foster
Payer: Harbor Mutual WC
S: Wants to be back on the dock by April. 3/10 after lifting.
Treatment provided
Min
By
Soft tissue mobilization, intrinsic stretch, 1st web space
8
SB
Grip and pinch PREs, wrist 5 lb 3x12
15
SB
Work simulation: box lifts 25 lb floor to waist, pallet jack handle, banding tool
38
SB
Timed minutes: 61    Total treatment minutes: 61
O: Grip R 61 lb (L 104). Lifted 25 lb x 12 with no rest breaks.
A/P: Progress to 30 lb Friday.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3314
Pt: K.G.   MRN: 40821
DOS: Tue 3/10/26
In/out: 2:15 PM - 2:53 PM
Dx: R small mallet finger
MD: Foster
Payer: Tolland Valley Health
S: 6 wks full-time splinting finished. No pain.
Treatment provided
Min
By
Fabricated custom thermoplastic DIP extension orthosis, R small (finger gutter style)
20
DB
New orthosis: trained in donning with DIP held straight, skin checks, night and sport wear schedule
8
DB
Began gentle DIP AROM, PIP blocking, template exercise to 25° flexion
10
DB
Timed minutes: 18    Total treatment minutes: 38
O: DIP ext lag 4°, holds actively. Skin intact.
A/P: Wean to night plus sport wear x 4 wks. Watch for lag.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 8 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 8
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3315
Pt: E.K.   MRN: 40655
DOS: Wed 3/11/26
In/out: 8:00 AM - 8:54 AM
Dx: L distal radius fx, CRPS type I
MD: Novak
Payer: Medicare Part B
S: Slept through the night for the first time since January.
Treatment provided
Min
By
Fluidotherapy L hand/wrist, 102°F
15
SB
Mirror therapy, towel and Velcro texture desensitization
18
SB
Retrograde massage, gentle MP joint mobilization gr I-II
12
DB
Wrist/digit AROM, tendon glides
9
SB
Timed minutes: 39    Total treatment minutes: 54
O: Composite fist 2.0 cm to DPC. Wrist ext 30°. Edema figure-of-8 L 42.8 cm.
A/P: Responding to GMI and desensitization. Skilled OT remains necessary; LTGs continue.
Progress report written this visit, D. Bergstrom, OTR/L.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3316
Pt: J.T.   MRN: 40671
DOS: Wed 3/11/26
In/out: 9:00 AM - 9:50 AM
Dx: R thumb CMC arthroplasty
MD: Foster
Payer: Medicare Part B
S: Less sore than Monday, 2/10.
Treatment provided
Min
By
Paraffin R hand, 6 dips
10
SB
Scar mobilization dorsoradial wrist, web space release
10
SB
Thumb opposition, yellow-to-red putty pinch, wrist 2 lb
16
SB
Opening containers, wringing cloth, turning keys
14
SB
Timed minutes: 40    Total treatment minutes: 50
O: Lateral pinch R 7.5 lb, 3-pt pinch 6 lb.
A/P: Fatigue, not pain, limits wringing. Continue.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 9 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 9
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3317
Pt: L.B.   MRN: 40802
DOS: Wed 3/11/26
In/out: 9:00 AM - 9:58 AM
Dx: L thumb CMC OA, non-op
MD: Novak
Payer: Medicare Part B
S: Drops the kettle when it is full. Prefab brace too bulky at work table.
Treatment provided
Min
By
Fabricated custom hand-based thumb orthosis, L, IP free
25
DB
Joint protection and adaptive equipment training: rocker knife, jar opener, built-up pen
23
DB
1st dorsal interosseous and opponens stabilization exercises
10
DB
Timed minutes: 33    Total treatment minutes: 58
O: Pain with lateral pinch 5/10 without orthosis, 2/10 with. Grind test positive.
A/P: Good fit. Recheck orthosis next week.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3318
Pt: M.S.   MRN: 40766
DOS: Wed 3/11/26
In/out: 10:00 AM - 10:40 AM
Dx: R index flexor tendon repair, zone II
MD: Novak
Payer: Harbor Mutual WC
S: Scar is touchy on the edge of the table.
Treatment provided
Min
By
Scar massage with silicone, volar index
9
SB
Place-and-hold, gentle FDS/FDP blocking, tenodesis
24
SB
Desensitization to volar index scar, textures and tapping
7
SB
Timed minutes: 40    Total treatment minutes: 40
O: Index PIP 8-74°, DIP 0-26°.
A/P: DBO off Friday per protocol if Duane agrees.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 10 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 10
Bushnell Orthopaedic Group  |  Hand Therapy
OT Evaluation
Note HT-26-3319
Pt: O.D.   MRN: 40836
DOS: Wed 3/11/26
In/out: 10:00 AM - 11:05 AM
Dx: R small proximal phalanx fx
MD: Novak
Payer: Harbor Mutual WC
Hx: 34 y/o RHD warehouse picker. Finger caught in conveyor at work 3/3. Off work. No PMH.
Treatment provided
Min
By
OT evaluation, low complexity
30
DB
Fabricated custom hand-based ulnar gutter orthosis, R ring/small, MPs flexed
25
DB
Orthosis training: wear schedule, hygiene, buddy strap use, skin checks
10
DB
Timed minutes: 10    Total treatment minutes: 65
O: R small MP 0-40°, PIP 10-55°. Moderate edema: P1 circumference 7.4 cm (L 6.5). Pain 5/10. QuickDASH 50.0.
A/P: 2 performance deficits, no comorbidities. STGs (2 wks): PIP 0-80°, independent with orthosis. LTGs (6 wks): full fist, grip 80% of
L, return to full duty.
POC: 2x/wk, 3/11/26 to 4/22/26. Dx S62.616D. Payer: Harbor Mutual WC, auth HM-WC-78466, 12 visits through 4/24/26.
Referring: W. Novak, MD.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3320
Pt: C.V.   MRN: 40733
DOS: Wed 3/11/26
In/out: 11:00 AM - 11:45 AM
Dx: R lateral epicondylitis
MD: Foster
Payer: Constitution Health Plan
S: Took breaks from typing like we talked about. 3/10.
Treatment provided
Min
By
Soft tissue mobilization extensor mass, radial head mobilization gr III
14
SB
Eccentrics 2 lb 3x15, isometric holds, posterior cuff bands
16
SB
Unattended e-stim, IFC to R lateral elbow
15
SB
Timed minutes: 30    Total treatment minutes: 45
O: Pain-free grip R 42 lb.
A/P: Good response. Continue.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 11 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 11
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3321
Pt: B.L.   MRN: 40759
DOS: Wed 3/11/26
In/out: 11:45 AM - 12:22 PM
Dx: R cubital tunnel, ulnar n. transposition
MD: Novak
Payer: Tolland Valley Health
S: Small finger still numb at the tip. Elbow straightens better.
Treatment provided
Min
By
Scar mobilization medial elbow, soft tissue work FCU
12
SB
Ulnar nerve glides, elbow ext stretch, intrinsic putty
15
SB
Sensory re-education ring/small, localization and texture matching
10
SB
Timed minutes: 37    Total treatment minutes: 37
O: Elbow 5-138°. Froment negative. Semmes-Weinstein small 3.61.
A/P: Sensation returning proximal to distal. Continue.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3322
Pt: I.Q.   MRN: 40701
DOS: Wed 3/11/26
In/out: 1:00 PM - 1:40 PM
Dx: R distal radius fx, ORIF
MD: Novak
Payer: Medicare Part B
S: "I am back to everything but the snow shovel."
Treatment provided
Min
By
Final review of strengthening: 4 lb wrist, gripper 35 lb, putty
15
SB
Lift/carry 10 lb laundry basket, vacuuming, overhead shelf
17
SB
Home management training: pacing heavier chores, safe snow shoveling technique
8
DB
Timed minutes: 40    Total treatment minutes: 40
O: Wrist ext 62°, flex 60°, sup 80°. Grip R 48 lb (L 52). QuickDASH 9.1.
A/P: All LTGs met. Discharged to HEP.
DISCHARGE visit. Discharge summary written by D. Bergstrom, OTR/L.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 12 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 12
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3323
Pt: Y.A.   MRN: 40815
DOS: Wed 3/11/26
In/out: 2:00 PM - 2:33 PM
Dx: L carpal tunnel release
MD: Novak
Payer: Constitution Health Plan
S: Incision a little tight. Numbness much better.
Treatment provided
Min
By
Moist heat L wrist
10
SB
Scar massage, carpal soft tissue mobilization
10
SB
Median nerve and tendon glides, light isometric grip
13
SB
Timed minutes: 23    Total treatment minutes: 33
O: Grip L 22 lb (R 50). Scar flat, mobile distally.
A/P: Continue 1x/wk with HEP.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3324
Pt: R.M.   MRN: 40718
DOS: Thu 3/12/26
In/out: 8:00 AM - 8:52 AM
Dx: R distal radius fx, ORIF
MD: Foster
Payer: Medicare Part B
S: Cooked dinner two-handed last night.
Treatment provided
Min
By
Radiocarpal joint mobilization gr III (DB), then scar and soft tissue mobilization (SB)
5 + 12
DB / SB
Forearm rotation with hammer, wrist 2 lb PREs, gripper
22
SB
Simulated kitchen tasks: cast iron skillet, opening jars, pouring
13
SB
Timed minutes: 52    Total treatment minutes: 52
O: R wrist ext 50°, flex 48°, sup 70°. Grip R 31 lb.
A/P: Duane added gr III mobs for end-range extension. Continue.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Stephanie Berry
SB: Stephanie Berry, COTA/L

--- page 13 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 13
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3325
Pt: S.R.   MRN: 40807
DOS: Thu 3/12/26
In/out: 9:15 AM - 9:45 AM
Dx: R de Quervain tenosynovitis
MD: Foster
Payer: Constitution Health Plan
S: Lifting the baby still hurts, 4/10, but not every time.
Treatment provided
Min
By
Ultrasound 1st dorsal compartment 3 MHz, 0.8 W/cm², pulsed 20%
8
SB
Cross friction and soft tissue mobilization APL/EPB
12
SB
Pain-free thumb AROM, isometric radial deviation
10
SB
Timed minutes: 30    Total treatment minutes: 30
O: Finkelstein mildly positive. Lateral pinch R 11 lb (L 15).
A/P: Orthosis part time now. Start eccentrics next week.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3326
Pt: G.H.   MRN: 40726
DOS: Thu 3/12/26
In/out: 10:00 AM - 10:53 AM
Dx: L distal radius fx, closed tx
MD: Novak
Payer: Nutmeg Advantage HMO
S: Swelling down some. Nervous about the steps.
Treatment provided
Min
By
OT re-evaluation (change in status after near-fall 3/7)
25
DB
Wrist and digit AROM/AAROM, rotation with dowel
16
SB
Retrograde massage, carpal joint mobilization gr II
12
SB
Timed minutes: 28    Total treatment minutes: 53
O: Wrist ext 39°, flex 41°, sup 60°. Figure-of-8 L 43.3 cm. QuickDASH 38.6.
A/P: LTG dates pushed 2 wks, added goal for safe carry on stairs. POC end date unchanged.
Re-evaluation and progress report written this visit, D. Bergstrom, OTR/L.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Stephanie Berry
SB: Stephanie Berry, COTA/L

--- page 14 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 14
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3327
Pt: T.O.   MRN: 40779
DOS: Thu 3/12/26
In/out: 11:00 AM - 11:50 AM
Dx: L 5th metacarpal fx
MD: Foster
Payer: Harbor Mutual WC
S: No swelling after Tuesday.
Treatment provided
Min
By
Moist heat L hand
10
SB
Gripper 30 lb, blue putty, EDC glides
15
SB
Work simulation: overhead pipe hold, 15 lb toolbox, crimping tool
25
SB
Timed minutes: 40    Total treatment minutes: 50
O: Small MP 0-78°. Grip L 56 lb.
A/P: Tolerated 15 lb. Return to Dr. Foster 3/19.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3328
Pt: D.C.   MRN: 40745
DOS: Thu 3/12/26
In/out: 1:00 PM - 1:42 PM
Dx: R Dupuytren release, ring/small
MD: Novak
Payer: Nutmeg Advantage HMO
S: Rub spot is sore but skin not broken.
Treatment provided
Min
By
Night extension orthosis follow-up: relieved MP edge and re-molded PIP pan (DB), strap pad and refit
(SB)
10 + 3
DB / SB
Scar mobilization, PIP mobilization gr III
15
SB
Reverse blocking, extension holds, light putty spread
14
SB
Timed minutes: 42    Total treatment minutes: 42
O: Ring PIP lag 16°, small PIP 22°.
A/P: Recheck skin at next visit. Continue night wear.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Stephanie Berry
SB: Stephanie Berry, COTA/L

--- page 15 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 15
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3329
Pt: P.D.   MRN: 40784
DOS: Thu 3/12/26
In/out: 2:00 PM - 2:46 PM
Dx: R scaphoid fx, casted
MD: Foster
Payer: Tolland Valley Health
S: Feeling better after the stomach bug. Wrist stiff from missing Monday.
Treatment provided
Min
By
Fluidotherapy R wrist, 104°F
15
SB
Wrist AROM all planes, dart-thrower motion, thumb opposition
21
SB
Scaphoid/radiocarpal joint mobilization gr I-II, forearm soft tissue
10
SB
Timed minutes: 31    Total treatment minutes: 46
O: R wrist ext 40°, flex 38°. Grip R 34 lb (L 70).
A/P: CT showed union per Dr. Foster. Add light PREs next week.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3330
Pt: F.N.   MRN: 40752
DOS: Thu 3/12/26
In/out: 3:00 PM - 3:35 PM
Dx: L ring extensor tendon repair, zone V
MD: Foster
Payer: Tolland Valley Health
S: No limits at home. Happy to finish.
Treatment provided
Min
By
HEP upgrade and return demo: blue putty, 4 lb PREs, EDC glides
12
DB
Garden simulation: digging, pruner 10 min, lifting 15 lb soil bag
23
DB
Timed minutes: 35    Total treatment minutes: 35
O: Ring MP 0-88°, PIP 0-100°. Grip L 60 lb (R 66). QuickDASH 4.5.
A/P: All goals met. Discharged to HEP.
DISCHARGE visit. Discharge summary written by D. Bergstrom, OTR/L.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 16 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 16
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3331
Pt: E.K.   MRN: 40655
DOS: Fri 3/13/26
In/out: 8:00 AM - 8:55 AM
Dx: L distal radius fx, CRPS type I
MD: Novak
Payer: Medicare Part B
S: Pain 4/10. Wore a sweater with a tight cuff all day.
Treatment provided
Min
By
Fluidotherapy L hand/wrist, 102°F
15
SB
Mirror therapy, desensitization with Velcro and burlap, weight-shift proprioception on table
25
SB
Digit blocking and wrist AROM
9
SB
Retrograde massage L hand
6
SB
Timed minutes: 40    Total treatment minutes: 55
O: Composite fist 1.8 cm to DPC.
A/P: Start scrub-and-carry at home over the weekend.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3332
Pt: M.S.   MRN: 40766
DOS: Fri 3/13/26
In/out: 8:00 AM - 8:48 AM
Dx: R index flexor tendon repair, zone II
MD: Novak
Payer: Harbor Mutual WC
S: Glad to have the orthosis off in the daytime.
Treatment provided
Min
By
Moist heat R hand in comfortable flexion
10
DB
Out of DBO: active composite fist, blocking, gentle passive IP extension
30
DB
Scar mobilization over A2
8
DB
Timed minutes: 38    Total treatment minutes: 48
O: Index PIP 8-78°, DIP 0-30°. No triggering or bowstringing.
A/P: DBO now nights and crowds only. No resistance until 8 wks.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT

--- page 17 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 17
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3333
Pt: J.T.   MRN: 40671
DOS: Fri 3/13/26
In/out: 9:00 AM - 9:53 AM
Dx: R thumb CMC arthroplasty
MD: Foster
Payer: Medicare Part B
S: Opened a pickle jar by herself Thursday.
Treatment provided
Min
By
Scar and soft tissue mobilization, CMC distraction gr I-II
15
SB
Simulated kitchen tasks: peeling, can opener, lifting 5 lb pot two-handed
26
SB
Red putty pinch, thumb abduction with band
12
SB
Timed minutes: 53    Total treatment minutes: 53
O: Lateral pinch R 8 lb. Grip R 34 lb (L 46).
A/P: Progressing. Continue 3x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3334
Pt: H.W.   MRN: 40811
DOS: Fri 3/13/26
In/out: 10:00 AM - 10:32 AM
Dx: L ring trigger finger release
MD: Novak
Payer: Nutmeg Advantage HMO
S: Padded the cane handle and it helps.
Treatment provided
Min
By
Tendon glides, light putty grip, extension stretch
14
SB
Scar massage over A1 pulley
8
SB
Carrying a full mug, coin handling, picking up small objects
10
SB
Timed minutes: 32    Total treatment minutes: 32
O: Ring PIP ext lag 5°. Grip L 28 lb (R 41).
A/P: Continue 2x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 18 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 18
Bushnell Orthopaedic Group  |  Hand Therapy
OT Evaluation
Note HT-26-3335
Pt: Z.T.   MRN: 40841
DOS: Fri 3/13/26
In/out: 10:00 AM - 10:45 AM
Dx: L trigger thumb release
MD: Novak
Payer: Constitution Health Plan
Hx: 56 y/o RHD dental hygienist. L trigger thumb release 3/2. Sutures out 3/12. Wants to be back at work 3/30.
Treatment provided
Min
By
OT evaluation, low complexity
35
DB
Thumb IP blocking, FPL glides, opposition; HEP practiced
10
DB
Timed minutes: 10    Total treatment minutes: 45
O: L thumb IP 0-45°, MP 0-40°. Kapandji 7/10. Scar tender 3/10. Lateral pinch deferred. QuickDASH 34.1.
A/P: 2 performance deficits, no comorbidities. STGs (2 wks): IP 0-65°, independent scar care. LTGs (6 wks): lateral pinch 80% of R,
full work duties.
POC: 1x/wk, 3/13/26 to 4/24/26. Dx M65.312. Payer: Constitution Health Plan, 30 visits/cal yr through 12/31/26, none used
before today. Referring: W. Novak, MD.
Duane Bergstrom
DB: Duane Bergstrom, OTR/L, CHT
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3336
Pt: N.F.   MRN: 40798
DOS: Fri 3/13/26
In/out: 11:04 AM - 11:52 AM
Dx: L ring proximal phalanx fx
MD: Foster
Payer: Constitution Health Plan
S: Sorry about Tuesday, mixed up the days.
Treatment provided
Min
By
Fluidotherapy L hand, 104°F
15
SB
PIP blocking, reverse blocking, composite fist, light putty
20
SB
PIP joint mobilization gr II-III, ring
13
SB
Timed minutes: 33    Total treatment minutes: 48
O: Ring PIP 14-82°. Buddy strap worn at work.
A/P: Emphasize PIP extension. Continue 2x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT

--- page 19 of 19 ---
Hand Therapy Team B, DOS 3/9/26 - 3/13/26. Confidential patient information.
Page 19
Bushnell Orthopaedic Group  |  Hand Therapy
Daily Treatment Note
Note HT-26-3337
Pt: B.L.   MRN: 40759
DOS: Fri 3/13/26
In/out: 1:00 PM - 1:38 PM
Dx: R cubital tunnel, ulnar n. transposition
MD: Novak
Payer: Tolland Valley Health
S: Elbow fell asleep on the phone yesterday.
Treatment provided
Min
By
Ulnar nerve glides, putty intrinsics, 2 lb biceps/triceps
18
SB
Sensory re-education ring/small, moving touch and object ID
12
SB
ADL training: positioning for phone and sleep, padded elbow at desk, dressing fasteners
8
SB
Timed minutes: 38    Total treatment minutes: 38
O: Elbow 3-140°. Key pinch R 12 lb (L 19).
A/P: Continue 2x/wk.
Stephanie Berry
SB: Stephanie Berry, COTA/L
Reviewed and co-signed D. Bergstrom, OTR/L, CHT
```

## visit\_auth\_tracker\_thru\_2026-03-06.xlsx

[Open the file](inputs/visit_auth_tracker_thru_2026-03-06.xlsx) · Excel workbook, 12 KB

**Sheet: Active**

| Hand Therapy Team B - Visit and Authorization Tracker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts through Fri 3/6/26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MRN | Pt | Dx | ICD-10 | Side | MD | Payer | Auth # / limit | Visits auth'd | Auth end | Eval | POC end | Freq | Visits used | Visits left | Since last PR |
| 40655 | E.K. | L distal radius fx, CRPS type I | G90.512 | L | Novak | Medicare Part B | none needed |   |   | 2025-12-08 | 2026-05-29 | 3x | 33 | n/a | 7 |
| 40671 | J.T. | R thumb CMC arthroplasty | M18.11 | R | Foster | Medicare Part B | none needed |   |   | 2025-12-22 | 2026-03-20 | 3x | 29 | n/a | 6 |
| 40701 | I.Q. | R distal radius fx, ORIF | S52.501D | R | Novak | Medicare Part B | none needed |   |   | 2026-01-12 | 2026-04-10 | 1x | 16 | n/a | 6 |
| 40718 | R.M. | R distal radius fx, ORIF | S52.501D | R | Foster | Medicare Part B | none needed |   |   | 2026-01-20 | 2026-04-17 | 2x | 13 | n/a | 3 |
| 40726 | G.H. | L distal radius fx, closed tx | S52.502D | L | Novak | Nutmeg Advantage HMO | NA-260117-4482 | 18 | 2026-04-03 | 2026-01-20 | 2026-04-14 | 2x | 14 | 4 | 4 |
| 40733 | C.V. | R lateral epicondylitis | M77.11 | R | Foster | Constitution Health Plan | 30 visits/cal yr | 30 | 2026-12-31 | 2026-02-02 | 2026-03-27 | 2x | 10 | 20 | n/a |
| 40740 | W.J. | R hand crush injury | S67.21XD | R | Foster | Harbor Mutual WC | HM-WC-77310 | 24 | 2026-03-20 | 2026-01-06 | 2026-04-03 | 2x | 17 | 7 | n/a |
| 40745 | D.C. | R Dupuytren release, ring/small | M72.0 | R | Novak | Nutmeg Advantage HMO | NA-260122-5107 | 20 | 2026-03-27 | 2026-01-26 | 2026-04-24 | 2x | 12 | 8 | 2 |
| 40752 | F.N. | L ring extensor tendon repair, zone V | S66.325D | L | Foster | Tolland Valley Health | TV-0091846 | 18 | 2026-04-08 | 2026-01-08 | 2026-04-03 | 2x | 15 | 3 | n/a |
| 40759 | B.L. | R cubital tunnel, ulnar n. transposition | G56.21 | R | Novak | Tolland Valley Health | TV-0093377 | 16 | 2026-03-31 | 2026-02-11 | 2026-04-08 | 2x | 7 | 9 | n/a |
| 40766 | M.S. | R index flexor tendon repair, zone II | S66.120D | R | Novak | Harbor Mutual WC | HM-WC-78054 | 24 | 2026-04-30 | 2026-02-02 | 2026-04-24 | 3x | 14 | 10 | n/a |
| 40779 | T.O. | L 5th metacarpal fx | S62.307D | L | Foster | Harbor Mutual WC | HM-WC-78219 | 12 | 2026-04-10 | 2026-02-10 | 2026-04-07 | 2x | 8 | 4 | n/a |
| 40784 | P.D. | R scaphoid fx, casted | S62.001D | R | Foster | Tolland Valley Health | TV-0093902 | 12 | 2026-04-30 | 2026-02-19 | 2026-04-16 | 2x | 5 | 7 | n/a |
| 40790 | A.P. | R carpal tunnel release | G56.01 | R | Novak | Nutmeg Advantage HMO | NA-260204-6630 | 12 | 2026-04-10 | 2026-02-09 | 2026-04-06 | 2x | 8 | 4 | 8 |
| 40798 | N.F. | L ring proximal phalanx fx | S62.615D | L | Foster | Constitution Health Plan | 30 visits/cal yr | 30 | 2026-12-31 | 2026-02-17 | 2026-04-14 | 2x | 6 | 24 | n/a |
| 40802 | L.B. | L thumb CMC OA, non-op | M18.12 | L | Novak | Medicare Part B | none needed |   |   | 2026-02-18 | 2026-04-15 | 1x | 3 | n/a | 3 |
| 40807 | S.R. | R de Quervain tenosynovitis | M65.4 | R | Foster | Constitution Health Plan | 30 visits/cal yr | 30 | 2026-12-31 | 2026-02-19 | 2026-04-16 | 1x | 3 | 27 | n/a |
| 40811 | H.W. | L ring trigger finger release | M65.342 | L | Novak | Nutmeg Advantage HMO | NA-260219-7025 | 10 | 2026-04-24 | 2026-02-24 | 2026-04-20 | 2x | 4 | 6 | 4 |
| 40815 | Y.A. | L carpal tunnel release | G56.02 | L | Novak | Constitution Health Plan | 30 visits/cal yr | 30 | 2026-12-31 | 2026-02-25 | 2026-04-08 | 1x | 2 | 28 | n/a |
| 40821 | K.G. | R small mallet finger | M20.011 | R | Foster | Tolland Valley Health | TV-0092760 | 10 | 2026-04-17 | 2026-01-27 | 2026-04-21 | 1x | 6 | 4 | n/a |

… (more columns in the original file)

**Sheet: Discharged 2026**

| Discharged 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| MRN | Pt | Dx | ICD-10 | Payer | Eval | D/C date | Total visits | Reason |
| 40588 | A.M. | L lateral epicondylitis | M77.12 | Constitution Health Plan | 2025-11-04 | 2026-01-08 | 14 | Goals met |
| 40612 | J.K. | R thumb CMC OA, non-op | M18.11 | Medicare Part B | 2025-11-18 | 2026-01-21 | 9 | Goals met |
| 40630 | T.W. | R middle trigger finger release | M65.331 | Nutmeg Advantage HMO | 2025-12-02 | 2026-01-27 | 12 | Goals met |
| 40664 | P.L. | L 5th metacarpal fx | S62.307D | Harbor Mutual WC | 2025-12-17 | 2026-02-11 | 13 | Full duty release, Dr. Foster |
| 40698 | B.N. | R carpal tunnel release | G56.01 | Tolland Valley Health | 2026-01-09 | 2026-02-20 | 8 | Stopped coming, 2 NS, letter sent 2/18 |
