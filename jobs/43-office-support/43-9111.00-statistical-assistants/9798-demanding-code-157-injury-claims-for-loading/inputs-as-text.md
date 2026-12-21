# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Coding\_instructions.docx

[Open the file](inputs/Coding_instructions.docx) · Word document, 37 KB

#### Injury coding instructions and load layout

Fall Line Manufacturers Self-Insurers' Fund, loss study 2022-2025  
Chattahoochee Actuarial Consultants. Ref. FLM-LS-07, rev. 3, January 12, 2026

##### 1. Use

The codes drive claim counts and average cost by type of injury for accident years 2022 to 2025, all lots pooled. Results are set against statewide figures kept on the same WCIO codes.

##### 2. Code lists

Part of body, nature of injury and cause of injury are the standard WCIO codes. The list file carries numbers and titles. Scope of each code is as WCIO describes it.

##### 3. Choosing the codes

3.1 One set of three codes per claim. Every claim on the first-report list is coded, including denied claims and claims with no payment.

3.2 Part and nature describe the injury as finally diagnosed. Cause is the event that produced it, from the best evidence on file.

3.3 Code accepted injuries only. A condition that stands controverted is left out, and so are its bills, paid or not. If the whole claim is controverted, code the injury alleged.

3.4 Where there is more than one accepted injury, code the one with 60 percent or more of the medical paid on the accepted injuries. If none reaches 60 percent, use a multiple code for whichever of part and nature differs between them, at the narrowest level that covers every accepted injury.

3.5 A complication, or a later injury brought on by the first, stays with the injury it came from. So do its bills.

3.6 Bills that carry only a symptom code count with the injury being worked up.

##### 4. Occurrence number

Two or more claims from one accident carry the same two-digit occurrence number, whichever member the employee works for. Numbers run in date-of-accident order and carry on from the last number used in the lot before. All other claims carry 00.

##### 5. Residual codes

Codes marked R on the lists are residual. The load edit allows a residual code, in any of the three fields, on no more than 5 percent of the claims in a lot. A lot over the limit is returned unless we have agreed to it beforehand.

##### 6. Load layout

Excel workbook, first sheet named LOAD, one row per claim in claim-number order, headings in row 1.

| Column   | Format          | Content                                                |
|----------|-----------------|--------------------------------------------------------|
| CLAIM_NO | text, 11        | As on the first-report list                            |
| PART     | text, 2         | WCIO part of body                                      |
| NATURE   | text, 2         | WCIO nature of injury, leading zero kept               |
| CAUSE    | text, 2         | WCIO cause of injury, leading zero kept                |
| OCC_NO   | text, 2         | Section 4                                              |
| REMARK   | text, up to 100 | Reason, where the codes do not follow the first report |

Second sheet named QUERIES: claim number, what is in doubt, what document or answer would settle it. No blank code fields on LOAD.

##### 7. Source files

Bill review extract: SVC is type of service, DX1 the ICD-10-CM code on the bill, STATUS PD paid or DN denied. Bills are processed through December 31, 2025. Board filings are listed by date filed. Adjuster notes are printed from the claim system as entered.

## Lot1\_coded.xlsx

[Open the file](inputs/Lot1_coded.xlsx) · Excel workbook, 9 KB

**Sheet: LOAD**

| CLAIM\_NO | MEMBER | DOI | NARRATIVE | FINAL\_DX | PART | NATURE | CAUSE | OCC\_NO | REMARK |
|---|---|---|---|---|---|---|---|---|---|
| FLM-22-0047 | Echeconnee Poultry Co. | 2022-01-11 | Cut left hand with boning knife | Laceration L hand | 35 | 40 | 16 | 00 |   |
| FLM-22-0054 | Rutland Brick &amp; Tile | 2022-01-26 | Lifting cube strap off floor, back pain | L5-S1 herniated disc | 42 | 46 | 56 | 00 |   |
| FLM-22-0058 | Flint Crossing Bakeries | 2022-02-09 | Slipped on wet floor, caught rack, did not go down. Back pulled | Lumbar strain | 42 | 52 | 29 | 00 |   |
| FLM-22-0067 | Central City Sheet Metal | 2022-02-23 | Metal in right eye while grinding | Corneal foreign body R | 14 | 25 | 87 | 00 |   |
| FLM-22-0076 | Tobesofkee Lumber &amp; Treating | 2022-03-15 | Jumped off log deck, ankle gave | Ankle sprain L | 55 | 49 | 54 | 00 |   |
| FLM-22-0079 | Bibb Narrow Fabrics | 2022-04-05 | Tripped on pallet corner, fell on both knees | Contusion both knees | 53 | 10 | 29 | 00 |   |
| FLM-22-0092 | Walnut Creek Cabinet &amp; Millwork | 2022-04-21 | Pushing cart up ramp, pop in back of lower leg | Achilles tendon rupture R | 54 | 46 | 57 | 00 |   |
| FLM-22-0097 | Twiggs White Clay Co. | 2022-05-17 | Forklift and loader met at corner, loader driver thrown about | Cervical strain | 25 | 52 | 45 | 01 |   |
| FLM-22-0105 | Twiggs White Clay Co. | 2022-05-17 | Forklift struck by loader, bruised shoulder | Contusion R shoulder | 38 | 10 | 45 | 01 |   |
| FLM-22-0118 | Echeconnee Poultry Co. | 2022-06-08 | Hands numb after 8 yrs on cone line | Carpal tunnel syndrome, bilateral | 34 | 78 | 97 | 00 |   |
| FLM-22-0123 | Rutland Brick &amp; Tile | 2022-07-12 | Overcome by heat in kiln shed | Heat exhaustion | 91 | 32 | 03 | 00 |   |
| FLM-22-0126 | Flint Crossing Bakeries | 2022-07-28 | Fell from stepladder changing filter | Fracture L distal radius | 33 | 28 | 26 | 00 |   |
| FLM-22-0130 | Bibb Narrow Fabrics | 2022-08-16 | Pulling beam truck, low back and leg pain | L4-5 disc extrusion, discectomy | 42 | 46 | 57 | 00 |   |
| FLM-22-0135 | Central City Sheet Metal | 2022-09-13 | Edge of blank cut right hand while carrying | Laceration R hand | 35 | 40 | 17 | 00 |   |
| FLM-22-0149 | Walnut Creek Cabinet &amp; Millwork | 2022-10-04 | Board fell off rack on left foot | Fracture 2nd metatarsal L | 56 | 28 | 75 | 00 |   |
| FLM-22-0163 | Tobesofkee Lumber &amp; Treating | 2022-10-20 | Stepped on loose bark and turned ankle, kept his feet | Ankle sprain R | 55 | 49 | 29 | 00 |   |
| FLM-22-0177 | Echeconnee Poultry Co. | 2022-11-09 | Slipped on grease and fell on elbow | Contusion R elbow | 32 | 10 | 27 | 00 |   |
| FLM-22-0180 | Twiggs White Clay Co. | 2022-12-06 | Lifting pump, pain to left leg | Lumbar disc herniation L4-5 | 42 | 46 | 56 | 00 |   |
| FLM-22-0184 | Flint Crossing Bakeries | 2022-12-28 | Slipped on ice on loading ramp, fell | Contusion L hip | 51 | 10 | 32 | 00 |   |
| FLM-23-0053 | Rutland Brick &amp; Tile | 2023-01-18 | Finger caught in cutter | Amputation tip R middle finger | 36 | 02 | 10 | 00 |   |
| FLM-23-0062 | Bibb Narrow Fabrics | 2023-02-07 | Weave room 22 years, hearing loss | Noise-induced hearing loss | 13 | 72 | 52 | 00 |   |
| FLM-23-0074 | Central City Sheet Metal | 2023-02-22 | Scaffold plank slipped, two men fell | Fracture L tibia | 54 | 28 | 26 | 02 |   |
| FLM-23-0086 | Central City Sheet Metal | 2023-02-22 | Scaffold plank slipped, two men fell | Fracture ribs R | 44 | 28 | 26 | 02 |   |
| FLM-23-0095 | Walnut Creek Cabinet &amp; Millwork | 2023-03-14 | Lifting door slab overhead, neck and arm pain | C5-6 herniated disc | 25 | 46 | 56 | 00 |   |
| FLM-23-0101 | Echeconnee Poultry Co. | 2023-04-12 | Caustic foam on forearm | Chemical burn R forearm | 33 | 04 | 01 | 00 |   |
| FLM-23-0115 | Tobesofkee Lumber &amp; Treating | 2023-05-03 | Groin pain lifting slab | Inguinal hernia L | 61 | 34 | 56 | 00 |   |
| FLM-23-0123 | Flint Crossing Bakeries | 2023-05-24 | Car ran into side of route truck in intersection | Lumbar strain | 42 | 52 | 45 | 00 |   |
| FLM-23-0130 | Rutland Brick &amp; Tile | 2023-06-14 | Stray dog in yard bit him on forearm | Puncture wounds L forearm | 33 | 43 | 85 | 00 |   |
| FLM-23-0140 | Twiggs White Clay Co. | 2023-06-29 | Jumped down from loader, felt snap behind ankle | Achilles tendon tear L, repaired | 54 | 46 | 54 | 00 |   |
| FLM-23-0151 | Bibb Narrow Fabrics | 2023-07-19 | Tripped on cord, caught table, twisted knee, no fall | Knee sprain L | 53 | 49 | 29 | 00 |   |
| FLM-23-0164 | Echeconnee Poultry Co. | 2023-08-08 | Carrying tub of ice, back pain | L5-S1 disc herniation, ESI | 42 | 46 | 55 | 00 |   |
| FLM-23-0177 | Walnut Creek Cabinet &amp; Millwork | 2023-08-23 | Fell down office stairs | Contusion sacrum | 45 | 10 | 33 | 00 |   |
| FLM-23-0183 | Central City Sheet Metal | 2023-09-06 | Weld spatter went down boot | 2nd degree burn L foot | 56 | 04 | 07 | 00 |   |
| FLM-23-0191 | Tobesofkee Lumber &amp; Treating | 2023-09-27 | Dropped chain he was carrying on right big toe | Fracture great toe R | 58 | 28 | 79 | 00 |   |
| FLM-23-0197 | Flint Crossing Bakeries | 2023-10-11 | Oven flashed on relight, two burned | 2nd degree burn face | 18 | 04 | 86 | 03 |   |
| FLM-23-0207 | Flint Crossing Bakeries | 2023-10-11 | Oven flashed on relight, two burned | 2nd degree burn R hand | 35 | 04 | 86 | 03 |   |
| FLM-23-0217 | Rutland Brick &amp; Tile | 2023-10-26 | Throwing scrap brick in hopper, shoulder pain | Shoulder strain R | 38 | 52 | 61 | 00 |   |
| FLM-23-0221 | Twiggs White Clay Co. | 2023-11-08 | Shoving jammed gate, back locked | Herniated disc L4-5, surgery | 42 | 46 | 57 | 00 |   |
| FLM-23-0235 | Echeconnee Poultry Co. | 2023-11-29 | Wall corner, hit elbow | Contusion L elbow | 32 | 10 | 68 | 00 |   |
| FLM-23-0239 | Bibb Narrow Fabrics | 2023-12-13 | Broken jar cut finger | Laceration R index finger | 36 | 40 | 15 | 00 |   |

## Lot2\_adjuster\_notes.pdf

[Open the file](inputs/Lot2_adjuster_notes.pdf) · PDF, 33 KB

```
--- page 1 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 1
FLM-24-0105  DOI 01/11/2024  BIBB NARROW FABRICS
01/12/24 LW  WC-1 rec'd from member, set up.
02/26/24 LW  Bill rec'd, to bill review.
FLM-24-0108  DOI 01/17/2024  ECHECONNEE POULTRY CO.
01/18/24 JH  WC-1 rec'd from member, set up.
01/18/24 JH  6 sutures, glove was off.
01/22/24 JH  3-pt contact complete.
FLM-24-0109  DOI 01/23/2024  CENTRAL CITY SHEET METAL
01/24/24 LW  WC-1 rec'd from member, set up.
01/24/24 LW  Removed at eye clinic, rust ring.
01/29/24 LW  3-pt contact complete.
02/05/24 LW  Reserve reviewed, no change.
FLM-24-0116  DOI 01/25/2024  WALNUT CREEK CABINET & MILLWORK
01/25/24 JH  WC-1 rec'd from member, set up.
01/26/24 JH  Staple removed, no bone.
01/29/24 JH  3-pt contact complete.
01/29/24 JH  Employer confirms RTW.
02/19/24 JH  Work status slip in file.
FLM-24-0120  DOI 01/30/2024  TOBESOFKEE LUMBER & TREATING
01/30/24 JH  WC-1 rec'd from member, set up.
01/31/24 JH  Tib/fib shaft fx. IM nail same night.
12/05/24 JH  MMI 12% leg.
FLM-24-0121  DOI 02/06/2024  TWIGGS WHITE CLAY CO.
02/07/24 LW  WC-1 rec'd from member, set up.
02/09/24 LW  EE seen at occ clinic, dx lumbar strain, light duty 10 lb.
02/09/24 LW  3-pt contact complete.
03/01/24 LW  No better w/ PT. R leg numb to the foot. Referred to ortho.
03/18/24 LW  MRI in: L5-S1 HNP, R paracentral, contacts S1 root. Ortho recommends
              microdisc.
04/19/24 LW  Surgery done. No issues.
07/15/24 LW  Released full duty. 8% impairment rating.
07/17/24 LW  Employer confirms RTW.
FLM-24-0123  DOI 02/13/2024  CENTRAL CITY SHEET METAL
02/14/24 LG  WC-1 rec'd from member, set up.
02/19/24 LG  3-pt contact complete.
FLM-24-0126  DOI 02/15/2024  ECHECONNEE POULTRY CO.
02/16/24 JH  WC-1 rec'd from member, set up.
02/16/24 JH  Nasal bone fx, no surgery.
02/19/24 JH  3-pt contact complete.
FLM-24-0133  DOI 02/20/2024  WALNUT CREEK CABINET & MILLWORK
02/21/24 LW  WC-1 rec'd from member, set up.
02/21/24 LW  ER: distal tip gone thru the bone at the tuft. Could not be reattached.
02/23/24 LW  Revision amputation and closure by hand surgeon.
04/11/24 LW  Reserve reviewed, no change.
06/19/24 LW  PPD paid, index finger.
FLM-24-0138  DOI 02/27/2024  BIBB NARROW FABRICS
02/29/24 LW  WC-1 rec'd from member, set up.
02/29/24 LW  2nd degree, dressings.
03/04/24 LW  3-pt contact complete.
03/18/24 LW  Employer confirms RTW.
04/11/24 LW  Bill rec'd, to bill review.
FLM-24-0141  DOI 03/05/2024  RUTLAND BRICK & TILE
03/06/24 JH  WC-1 rec'd from member, set up.
04/22/24 JH  Mileage request paid.
05/01/24 JH  Reserve reviewed, no change.

--- page 2 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 2
FLM-24-0143  DOI 03/12/2024  BIBB NARROW FABRICS
03/14/24 LG  WC-1 rec'd from member, set up.
03/15/24 LG  3-pt contact complete.
03/18/24 LG  Coccyx films neg. Dx low back contusion.
04/15/24 LG  MRI L4-5 extrusion. Employer says he had a bad back before. Controverting the
              disc.
04/16/24 LG  Mileage request paid.
09/18/24 LG  Hearing held. Waiting on ALJ.
11/13/24 LG  Award in. We lost. Pay back TTD and surgery bills.
FLM-24-0148  DOI 03/14/2024  FLINT CROSSING BAKERIES
03/15/24 LG  WC-1 rec'd from member, set up.
03/18/24 LG  Strain.
FLM-24-0151  DOI 03/19/2024  CENTRAL CITY SHEET METAL
03/22/24 JH  WC-1 rec'd from member, set up.
03/22/24 JH  ER: photokeratitis both eyes. No foreign body. Drops, 2 days off.
03/25/24 JH  3-pt contact complete.
FLM-24-0154  DOI 03/28/2024  TOBESOFKEE LUMBER & TREATING
03/28/24 MG  WC-1 rec'd from member, set up.
04/05/24 MG  R inguinal hernia. Surgeon consult.
04/29/24 MG  Lap repair.
05/13/24 MG  Employer confirms RTW.
FLM-24-0155  DOI 03/26/2024  WALNUT CREEK CABINET & MILLWORK
03/29/24 MG  WC-1 rec'd from member, set up.
03/29/24 MG  UC film read: ankle neg, base of 5th metatarsal fx (Jones).
04/01/24 MG  3-pt contact complete.
05/13/24 MG  Healing slow, bone stim ok'd.
05/22/24 MG  Index run, nothing open.
05/28/24 MG  Work status slip in file.
FLM-24-0158  DOI 04/04/2024  FLINT CROSSING BAKERIES
04/08/24 MG  WC-1 rec'd from member, set up.
FLM-24-0163  DOI 04/09/2024  CENTRAL CITY SHEET METAL
04/10/24 JH  WC-1 rec'd from member, set up.
04/10/24 JH  ER: distal radius fx R, ribs 5-7 fx R, concussion, no LOC.
04/15/24 JH  3-pt contact complete.
04/29/24 JH  Wrist cast, neuro following headaches.
05/03/24 JH  Index run, nothing open.
08/07/24 JH  All resolved, MMI 4% arm.
FLM-24-0164  DOI 04/17/2024  FLINT CROSSING BAKERIES
04/22/24 JH  WC-1 rec'd from member, set up.
04/22/24 JH  Recorded stmt: both hands on the rack, pushing hard with legs, felt it catch
              at beltline. No fall, nothing struck him.
05/17/24 JH  MRI shows L4-5 herniation with nerve root impingement. Two ESIs authorized.
08/13/24 JH  MMI. No surgery.
FLM-24-0168  DOI 04/23/2024  WALNUT CREEK CABINET & MILLWORK
04/24/24 LW  WC-1 rec'd from member, set up.
04/24/24 LW  Mandible fx, wired.
04/25/24 LW  3-pt contact complete.
04/29/24 LW  Not the aggressor per 3 witnesses. Personal dispute. Counsel wants it denied.
05/13/24 LW  Controverted in full.
FLM-24-0171  DOI 04/23/2024  WALNUT CREEK CABINET & MILLWORK
04/26/24 MG  WC-1 rec'd from member, set up.
04/26/24 MG  2 ribs fx R. Was trying to walk past.
04/30/24 MG  Employer confirms RTW.
04/30/24 MG  Index run, nothing open.

--- page 3 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 3
FLM-24-0172  DOI 04/30/2024  TWIGGS WHITE CLAY CO.
04/30/24 LG  WC-1 rec'd from member, set up.
05/01/24 LG  3-pt contact complete.
05/02/24 LG  Hand surgeon: Bennett's fx R. Pinning Friday.
05/22/24 LG  Mileage request paid.
07/19/24 LG  Pins out, OT.
FLM-24-0175  DOI 04/25/2024  ECHECONNEE POULTRY CO.
04/30/24 LG  WC-1 rec'd from member, set up.
04/30/24 LG  Contusion, films neg.
05/02/24 LG  3-pt contact complete.
05/07/24 LG  Reserve reviewed, no change.
05/08/24 LG  Employer confirms RTW.
FLM-24-0177  DOI 05/02/2024  WALNUT CREEK CABINET & MILLWORK
05/06/24 JH  WC-1 rec'd from member, set up.
05/08/24 JH  3-pt contact complete.
05/20/24 JH  Mileage request paid.
FLM-24-0180  DOI 05/07/2024  FLINT CROSSING BAKERIES
05/09/24 JH  WC-1 rec'd from member, set up.
05/13/24 JH  3-pt contact complete.
05/13/24 JH  Strain. 2 wks PT.
05/20/24 JH  Mileage request paid.
FLM-24-0185  DOI 05/09/2024  BIBB NARROW FABRICS
05/10/24 LW  WC-1 rec'd from member, set up.
05/13/24 LW  3-pt contact complete.
FLM-24-0186  DOI 05/14/2024  RUTLAND BRICK & TILE
05/15/24 LG  WC-1 rec'd from member, set up.
05/17/24 LG  3-pt contact complete.
05/20/24 LG  Laxity at MCP thumb, ulnar side. MRI ordered.
06/03/24 LG  Complete UCL tear. Repair.
07/15/24 LG  Bill rec'd, to bill review.
09/03/24 LG  Released.
FLM-24-0189  DOI 05/16/2024  TOBESOFKEE LUMBER & TREATING
05/21/24 LG  WC-1 rec'd from member, set up.
05/21/24 LG  Humeral shaft fx L. No other injury of note.
05/24/24 LG  Plate and screws.
06/10/24 LG  Employer confirms RTW.
FLM-24-0193  DOI 05/21/2024  ECHECONNEE POULTRY CO.
05/24/24 LW  WC-1 rec'd from member, set up.
05/28/24 LW  RTW same day, HEP only.
05/28/24 LW  3-pt contact complete.
06/03/24 LW  Employer confirms RTW.
FLM-24-0200  DOI 05/29/2024  BIBB NARROW FABRICS
05/30/24 JH  WC-1 rec'd from member, set up.
05/31/24 JH  3-pt contact complete.
06/03/24 JH  Elbow contusion, films neg. Shoulder sore.
06/20/24 JH  Bill rec'd, to bill review.
07/01/24 JH  MRI R shoulder: full thickness cuff tear w/ fatty atrophy and retraction,
              longstanding per radiologist.
07/12/24 JH  ATP agrees the tear predates the fall. Controverting shoulder.
10/16/24 JH  Claimant's atty asked about shoulder again. Position unchanged.
10/28/24 JH  Employer confirms RTW.
FLM-24-0207  DOI 06/04/2024  ECHECONNEE POULTRY CO.
06/05/24 LW  WC-1 rec'd from member, set up.
06/06/24 LW  3-pt contact complete.

--- page 4 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 4
FLM-24-0209  DOI 06/06/2024  CENTRAL CITY SHEET METAL
06/07/24 MG  WC-1 rec'd from member, set up.
06/10/24 MG  Crown on #8.
06/10/24 MG  3-pt contact complete.
06/26/24 MG  Employer confirms RTW.
FLM-24-0210  DOI 06/11/2024  CENTRAL CITY SHEET METAL
06/11/24 JH  WC-1 rec'd from member, set up.
06/13/24 JH  3-pt contact complete.
06/17/24 JH  ATP thinks shoulder is fine, pain is coming off the neck.
07/05/24 JH  Bill rec'd, to bill review.
07/08/24 JH  MRI c-spine: C6-7 disc herniation left. Shoulder films neg.
09/09/24 JH  ACDF C6-7 performed.
02/06/25 JH  MMI, 15% body.
FLM-24-0211  DOI 06/18/2024  TOBESOFKEE LUMBER & TREATING
06/20/24 LW  WC-1 rec'd from member, set up.
06/20/24 LW  Tetanus, abx.
06/24/24 LW  3-pt contact complete.
07/09/24 LW  EE diabetic. Foot infected, osteomyelitis on MRI. IV abx PICC line.
08/19/24 LW  Mileage request paid.
09/03/24 LW  Debridement.
11/25/24 LW  Closed wound, RTW.
FLM-24-0216  DOI 06/20/2024  TWIGGS WHITE CLAY CO.
06/24/24 JH  WC-1 rec'd from member, set up.
06/25/24 JH  LM for EE.
07/02/24 JH  LM 2nd.
07/10/24 JH  3rd call, number disconnected. Employer has nothing. EE quit.
08/05/24 JH  No bills. Closing.
FLM-24-0223  DOI 06/25/2024  WALNUT CREEK CABINET & MILLWORK
06/26/24 LG  WC-1 rec'd from member, set up.
06/27/24 LG  Fx proximal phalanx great toe per UC. Buddy tape, stiff shoe.
07/01/24 LG  3-pt contact complete.
FLM-24-0225  DOI 06/27/2024  RUTLAND BRICK & TILE
07/01/24 JH  WC-1 rec'd from member, set up.
07/01/24 JH  Anaphylaxis. Epi x2, overnight obs.
07/03/24 JH  3-pt contact complete.
07/22/24 JH  Bill rec'd, to bill review.
FLM-24-0232  DOI 07/02/2024  TOBESOFKEE LUMBER & TREATING
07/05/24 MG  WC-1 rec'd from member, set up.
07/05/24 MG  14 sutures, joint not open.
08/16/24 MG  Work status slip in file.
08/28/24 MG  Reserve reviewed, no change.
FLM-24-0239  DOI 07/10/2024  RUTLAND BRICK & TILE
07/11/24 LG  WC-1 rec'd from member, set up.
07/11/24 LG  Core temp 103.1 at ER, cramping, IV fluids x3. Heat exhaustion. Heat index in
              shed was 114.
07/15/24 LG  3-pt contact complete.
07/15/24 LG  Mileage request paid.
07/25/24 LG  Bill rec'd, to bill review.
FLM-24-0246  DOI 07/09/2024  ECHECONNEE POULTRY CO.
07/15/24 JH  WC-1 rec'd from member, set up.
07/17/24 JH  3-pt contact complete.
07/19/24 JH  De Quervain's tenosynovitis. Injection, job rotation.
08/05/24 JH  Mileage request paid.
08/21/24 JH  Index run, nothing open.

--- page 5 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 5
FLM-24-0250  DOI 07/16/2024  TWIGGS WHITE CLAY CO.
07/17/24 MG  WC-1 rec'd from member, set up.
07/17/24 MG  Flown to burn center Augusta. 3rd degree R hand, 2nd degree face.
07/22/24 MG  3-pt contact complete.
07/31/24 MG  Graft to hand.
08/19/24 MG  Employer confirms RTW.
FLM-24-0255  DOI 07/18/2024  BIBB NARROW FABRICS
07/18/24 LG  WC-1 rec'd from member, set up.
07/19/24 LG  Crush, no fx, nails lost.
07/30/24 LG  Work status slip in file.
FLM-24-0262  DOI 07/23/2024  FLINT CROSSING BAKERIES
07/23/24 MG  WC-1 rec'd from member, set up.
07/24/24 MG  3-pt contact complete.
07/25/24 MG  UC thought calf strain, gave boot.
07/31/24 MG  Mileage request paid.
08/01/24 MG  Ortho: Thompson test positive. Complete tear Achilles tendon.
08/08/24 MG  Repair done outpt.
08/19/24 MG  Employer confirms RTW.
FLM-24-0264  DOI 07/25/2024  TWIGGS WHITE CLAY CO.
07/30/24 LG  WC-1 rec'd from member, set up.
07/30/24 LG  Stent x1 at hospital. Cardiac hx, smoker.
07/31/24 LG  3-pt contact complete.
08/13/24 LG  IME: not work related. Denied.
FLM-24-0266  DOI 07/30/2024  WALNUT CREEK CABINET & MILLWORK
07/31/24 LW  WC-1 rec'd from member, set up.
08/02/24 LW  3-pt contact complete.
08/19/24 LW  Employer confirms RTW.
09/09/24 LW  Work status slip in file.
FLM-24-0269  DOI 08/06/2024  ECHECONNEE POULTRY CO.
08/08/24 LG  WC-1 rec'd from member, set up.
08/09/24 LG  3-pt contact complete.
08/12/24 LG  Knee contusion/sprain. Films show mild OA.
09/04/24 LG  MRI: bucket handle tear medial meniscus. Employer wants it denied as OA.
09/09/24 LG  WC-3 going out on meniscus.
09/09/24 LG  Bill rec'd, to bill review.
10/22/24 LG  ATP narrative: bucket handle tear is acute, not degenerative. Defense counsel
              says accept.
11/15/24 LG  Scope done.
FLM-24-0270  DOI 08/08/2024  WALNUT CREEK CABINET & MILLWORK
08/13/24 JH  WC-1 rec'd from member, set up.
08/16/24 JH  3-pt contact complete.
08/28/24 JH  Work status slip in file.
FLM-24-0274  DOI 08/13/2024  BIBB NARROW FABRICS
08/14/24 JH  WC-1 rec'd from member, set up.
08/16/24 JH  3-pt contact complete.
09/03/24 JH  EMG bilat CTS.
10/11/24 JH  Bill rec'd, to bill review.
12/23/24 JH  Both sides released 6 wks apart.
FLM-24-0277  DOI 08/14/2024  ECHECONNEE POULTRY CO.
08/15/24 JH  WC-1 rec'd from member, set up.
08/15/24 JH  Admitted ICU step down 2 nights. O2, nebs.
08/26/24 JH  Index run, nothing open.
09/13/24 JH  Reactive airways. Pulm following.

--- page 6 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 6
FLM-24-0282  DOI 08/14/2024  ECHECONNEE POULTRY CO.
08/16/24 LG  WC-1 rec'd from member, set up.
08/16/24 LG  ER, nebs, home same night. Clear at recheck.
08/19/24 LG  3-pt contact complete.
09/03/24 LG  Reserve reviewed, no change.
FLM-24-0289  DOI 08/15/2024  ECHECONNEE POULTRY CO.
08/16/24 JH  WC-1 rec'd from member, set up.
08/19/24 JH  Ankle sprain gr 2. Was not exposed.
08/19/24 JH  3-pt contact complete.
08/21/24 JH  Mileage request paid.
09/04/24 JH  RTW.
FLM-24-0291  DOI 08/14/2024  ECHECONNEE POULTRY CO.
08/16/24 LW  WC-1 rec'd from member, set up.
08/29/24 LW  Employer confirms RTW.
FLM-24-0294  DOI 08/15/2024  TOBESOFKEE LUMBER & TREATING
08/19/24 MG  WC-1 rec'd from member, set up.
08/19/24 MG  Chemical burn both corneas, mild. Drops.
08/21/24 MG  3-pt contact complete.
08/26/24 MG  Eyes clear.
09/24/24 MG  Work status slip in file.
FLM-24-0301  DOI 08/20/2024  CENTRAL CITY SHEET METAL
08/23/24 JH  WC-1 rec'd from member, set up.
08/23/24 JH  Supervisor was not there, put down ladder because there was one set up. EE
              recorded stmt: he was already up on the mezzanine, reached out for the hoist
              hook, overbalanced and went off the open edge. 9 ft. Never was on the ladder.
08/23/24 JH  Witness says the same. Safety has photos.
08/26/24 JH  ORIF both bones L forearm.
08/26/24 JH  3-pt contact complete.
FLM-24-0304  DOI 08/27/2024  TOBESOFKEE LUMBER & TREATING
08/29/24 MG  WC-1 rec'd from member, set up.
08/29/24 MG  Recorded stmt. EE didn't want to walk round to the steps so he jumped off the
              side of the bed, about 4 1/2 ft, and landed flat on his heels. Did not fall
              over.
08/29/24 MG  CT: comminuted fx R calcaneus. Ankle joint clear.
09/03/24 MG  3-pt contact complete.
09/11/24 MG  ORIF.
04/14/25 MG  MMI, 14% foot.
FLM-24-0305  DOI 08/29/2024  FLINT CROSSING BAKERIES
08/30/24 LG  WC-1 rec'd from member, set up.
09/03/24 LG  2nd degree.
09/03/24 LG  3-pt contact complete.
09/18/24 LG  Employer confirms RTW.
10/21/24 LG  Mileage request paid.
FLM-24-0310  DOI 09/03/2024  WALNUT CREEK CABINET & MILLWORK
09/03/24 JH  WC-1 rec'd from member, set up.
09/05/24 JH  EE stmt: was not lifting. Walking back from the bench empty handed, tripped on
              extension cord and landed on the left shoulder. Lead confirms, helped him up.
09/10/24 JH  AC joint sprain gr 2.
10/02/24 JH  Mileage request paid.
FLM-24-0314  DOI 09/10/2024  BIBB NARROW FABRICS
09/11/24 LW  WC-1 rec'd from member, set up.
09/12/24 LW  3-pt contact complete.
10/29/24 LW  Reserve reviewed, no change.
11/07/24 LW  Work status slip in file.

--- page 7 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 7
FLM-24-0316  DOI 09/12/2024  TOBESOFKEE LUMBER & TREATING
09/16/24 JH  WC-1 rec'd from member, set up.
09/16/24 JH  Admitted, antivenom 6 vials. Swelling to forearm.
09/19/24 JH  3-pt contact complete.
10/07/24 JH  RTW.
10/09/24 JH  Employer confirms RTW.
FLM-24-0317  DOI 09/17/2024  ECHECONNEE POULTRY CO.
09/19/24 LG  WC-1 rec'd from member, set up.
09/19/24 LG  R radial head fx, L distal radius fx.
09/20/24 LG  3-pt contact complete.
10/09/24 LG  R elbow stiff, L in cast.
02/14/25 LG  MMI both.
FLM-24-0320  DOI 09/19/2024  FLINT CROSSING BAKERIES
09/20/24 MG  WC-1 rec'd from member, set up.
09/23/24 MG  3-pt contact complete.
11/15/24 MG  Index run, nothing open.
FLM-24-0327  DOI 09/24/2024  TOBESOFKEE LUMBER & TREATING
09/26/24 LW  WC-1 rec'd from member, set up.
09/27/24 LW  3-pt contact complete.
11/07/24 LW  Reserve reviewed, no change.
FLM-24-0334  DOI 09/26/2024  CENTRAL CITY SHEET METAL
09/27/24 LW  WC-1 rec'd from member, set up.
10/01/24 LW  Sprain. MRI neg.
10/09/24 LW  Employer confirms RTW.
FLM-24-0336  DOI 10/01/2024  RUTLAND BRICK & TILE
10/01/24 MG  WC-1 rec'd from member, set up.
10/04/24 MG  3-pt contact complete.
10/08/24 MG  Ortho: bilateral prepatellar bursitis from kneeling.
11/05/24 MG  Bill rec'd, to bill review.
11/11/24 MG  Aspirated x2, knee pads issued, RTW.
11/25/24 MG  Employer confirms RTW.
FLM-24-0338  DOI 10/08/2024  FLINT CROSSING BAKERIES
10/08/24 MG  WC-1 rec'd from member, set up.
10/09/24 MG  3-pt contact complete.
10/10/24 MG  Chest wall contusion from belt. CT clear.
10/14/24 MG  Citation issued. Helper has own claim.
10/31/24 MG  Index run, nothing open.
11/22/24 MG  Mileage request paid.
FLM-24-0340  DOI 10/10/2024  TWIGGS WHITE CLAY CO.
10/11/24 LG  WC-1 rec'd from member, set up.
10/11/24 LG  Femoral neck fx L. Pinned.
10/14/24 LG  3-pt contact complete.
10/30/24 LG  Reserve reviewed, no change.
06/17/25 LG  MMI 18% leg.
FLM-24-0342  DOI 10/08/2024  FLINT CROSSING BAKERIES
10/14/24 LW  WC-1 rec'd from member, set up.
10/14/24 LW  Knee contusion. Films neg.
10/16/24 LW  EE was asleep, does not know what happened.
10/16/24 LW  3-pt contact complete.
10/23/24 LW  Mileage request paid.
11/05/24 LW  Employer confirms RTW.
FLM-24-0346  DOI 10/15/2024  WALNUT CREEK CABINET & MILLWORK
10/17/24 LG  WC-1 rec'd from member, set up.
10/21/24 LG  3-pt contact complete.
10/21/24 LG  OCC clinic: lumbar strain. PT ordered.
11/11/24 LG  MRI back. Multilevel degenerative disc change L3-S1 w/ broad-based bulges, no
              focal herniation, no acute finding. ATP: work injury is a lumbar strain, the
              rest is age.

--- page 8 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 8
11/15/24 LG  Bill rec'd, to bill review.
12/12/24 LG  RTW full duty, discharged.
FLM-24-0353  DOI 10/17/2024  RUTLAND BRICK & TILE
10/22/24 JH  WC-1 rec'd from member, set up.
10/25/24 JH  3-pt contact complete.
11/07/24 JH  Employer confirms RTW.
FLM-24-0357  DOI 10/22/2024  FLINT CROSSING BAKERIES
10/24/24 LG  WC-1 rec'd from member, set up.
10/28/24 LG  3-pt contact complete.
11/11/24 LG  Mileage request paid.
12/09/24 LG  Work status slip in file.
FLM-24-0359  DOI 10/24/2024  ECHECONNEE POULTRY CO.
10/25/24 MG  WC-1 rec'd from member, set up.
11/18/24 MG  Index run, nothing open.
FLM-24-0364  DOI 10/29/2024  BIBB NARROW FABRICS
10/29/24 LW  WC-1 rec'd from member, set up.
10/31/24 LW  Asked which stairs. No stairs, it was the 3-step stepladder at the inspection
              frame. It tipped.
10/31/24 LW  3-pt contact complete.
11/04/24 LW  Coccyx contusion, no fx.
11/15/24 LW  Reserve reviewed, no change.
FLM-24-0369  DOI 11/05/2024  TOBESOFKEE LUMBER & TREATING
11/06/24 MG  WC-1 rec'd from member, set up.
11/07/24 MG  3-pt contact complete.
11/25/24 MG  Bill rec'd, to bill review.
FLM-24-0374  DOI 11/07/2024  ECHECONNEE POULTRY CO.
11/07/24 LG  WC-1 rec'd from member, set up.
11/08/24 LG  3-pt contact complete.
11/15/24 LG  Dx lumbar strain. Off work 10 days.
12/16/24 LG  MRI: L5-S1 protrusion with L S1 compression. Requesting prior records.
01/07/25 LG  Prior records in: same level herniation on 2021 MRI, same side, injections
              then. IME says unchanged and not from this accident.
01/13/25 LG  Filing partial controvert, disc only. Strain stays accepted.
04/07/25 LG  Surgery went thru her group health.
FLM-24-0378  DOI 11/12/2024  FLINT CROSSING BAKERIES
11/14/24 LW  WC-1 rec'd from member, set up.
11/18/24 LW  Cervical strain, lumbar strain. Chiro plus PT.
11/18/24 LW  3-pt contact complete.
01/21/25 LW  Released full.
FLM-24-0382  DOI 11/14/2024  CENTRAL CITY SHEET METAL
11/18/24 JH  WC-1 rec'd from member, set up.
11/18/24 JH  ER: concussion, knot on back of head. Tox neg. EKG and CT neg. EE has no
              memory of it.
11/18/24 JH  No camera on that aisle, no witness, floor dry.
12/16/24 JH  Cleared. Still no history.
FLM-24-0385  DOI 11/19/2024  WALNUT CREEK CABINET & MILLWORK
11/20/24 LG  WC-1 rec'd from member, set up.
11/20/24 LG  9 sutures.
12/24/24 LG  Reserve reviewed, no change.
01/03/25 LG  Work status slip in file.
FLM-24-0389  DOI 11/21/2024  BIBB NARROW FABRICS
11/25/24 LW  WC-1 rec'd from member, set up.
11/26/24 LW  3-pt contact complete.
01/07/25 LW  Mileage request paid.

--- page 9 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 9
FLM-24-0394  DOI 11/26/2024  RUTLAND BRICK & TILE
11/27/24 LG  WC-1 rec'd from member, set up.
11/27/24 LG  Crush L lower leg, no fx. Fasciotomy.
11/29/24 LG  3-pt contact complete.
02/24/25 LG  Skin graft healed.
FLM-24-0396  DOI 12/03/2024  CENTRAL CITY SHEET METAL
12/04/24 LW  WC-1 rec'd from member, set up.
12/04/24 LW  Crush, no fx, deep tissue. Admitted for compartment watch.
12/05/24 LW  3-pt contact complete.
01/22/25 LW  Bill rec'd, to bill review.
02/03/25 LW  Burning, color change, hypersensitive. Dx CRPS R upper limb. To pain mgmt.
07/01/25 LW  Stellate blocks x6, stim trial.
FLM-24-0399  DOI 12/04/2024  RUTLAND BRICK & TILE
12/05/24 LG  WC-1 rec'd from member, set up.
12/27/24 LG  Reserve reviewed, no change.
FLM-24-0404  DOI 12/05/2024  ECHECONNEE POULTRY CO.
12/10/24 JH  WC-1 rec'd from member, set up.
12/10/24 JH  Alkali burn cornea L, irrigated 2 hrs.
12/11/24 JH  3-pt contact complete.
12/16/24 JH  Work status slip in file.
12/23/24 JH  Index run, nothing open.
12/26/24 JH  Vision back to 20/25.
FLM-24-0406  DOI 12/10/2024  FLINT CROSSING BAKERIES
12/12/24 LW  WC-1 rec'd from member, set up.
12/16/24 LW  3-pt contact complete.
12/16/24 LW  Full duty, no PT.
FLM-24-0411  DOI 12/11/2024  WALNUT CREEK CABINET & MILLWORK
12/12/24 MG  WC-1 rec'd from member, set up.
12/13/24 MG  3-pt contact complete.
12/16/24 MG  Gr 2 sprain R ankle. Crutches.
12/20/24 MG  Reserve reviewed, no change.
12/23/24 MG  EE fell at home on the crutches, landed on left wrist. ATP relates it to the
              ankle. Wrist sprain, possible TFCC.
01/30/25 MG  Index run, nothing open.
03/11/25 MG  Wrist took longer than the ankle. Both released.
FLM-24-0416  DOI 12/12/2024  TWIGGS WHITE CLAY CO.
12/16/24 JH  WC-1 rec'd from member, set up.
12/16/24 JH  Sprain, brace.
12/23/24 JH  Mileage request paid.
FLM-24-0423  DOI 12/17/2024  BIBB NARROW FABRICS
12/20/24 MG  WC-1 rec'd from member, set up.
12/20/24 MG  Open fx L index middle phalanx. Laceration back of hand, 5 sutures.
12/23/24 MG  3-pt contact complete.
01/30/25 MG  Reserve reviewed, no change.
02/17/25 MG  Pin out.
02/24/25 MG  Employer confirms RTW.
FLM-24-0426  DOI 12/19/2024  TOBESOFKEE LUMBER & TREATING
12/20/24 MG  WC-1 rec'd from member, set up.
12/26/24 MG  EE seen once. Clinic note says knee pain, exam normal, no history written
              down.
01/20/25 MG  EE moved to Alabama, no forwarding.
FLM-24-0427  DOI 12/18/2024  CENTRAL CITY SHEET METAL
12/23/24 LW  WC-1 rec'd from member, set up.
12/23/24 LW  Chemical bronchitis, inhaler, 2 days off.
12/30/24 LW  Index run, nothing open.
02/18/25 LW  Bill rec'd, to bill review.

--- page 10 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 10
FLM-25-0101  DOI 01/07/2025  ECHECONNEE POULTRY CO.
01/08/25 JH  WC-1 rec'd from member, set up.
01/08/25 JH  Cleaned, 3 sutures.
01/13/25 JH  3-pt contact complete.
01/13/25 JH  Hand red and swollen to elbow. Admitted. MRSA.
01/16/25 JH  I&D in OR x2, IV vanc.
02/03/25 JH  Work status slip in file.
02/21/25 JH  Healed, RTW.
03/12/25 JH  Employer confirms RTW.
FLM-25-0103  DOI 01/14/2025  RUTLAND BRICK & TILE
01/15/25 LW  WC-1 rec'd from member, set up.
01/15/25 LW  ER: talar neck fracture, L.
01/16/25 LW  3-pt contact complete.
01/20/25 LW  ORIF, NWB 8 wks.
10/01/25 LW  Still treating, AVN watched for.
FLM-25-0108  DOI 01/16/2025  WALNUT CREEK CABINET & MILLWORK
01/17/25 LW  WC-1 rec'd from member, set up.
01/17/25 LW  Distal radius fx, plated.
01/20/25 LW  3-pt contact complete.
01/27/25 LW  Index run, nothing open.
FLM-25-0113  DOI 01/23/2025  ECHECONNEE POULTRY CO.
01/23/25 LG  WC-1 rec'd from member, set up.
01/24/25 LG  Fx tip ring finger, splint.
01/27/25 LG  3-pt contact complete.
02/19/25 LG  Bill rec'd, to bill review.
03/24/25 LG  Reserve reviewed, no change.
FLM-25-0115  DOI 01/22/2025  FLINT CROSSING BAKERIES
01/24/25 MG  WC-1 rec'd from member, set up.
01/24/25 MG  ER films neg, splint.
01/27/25 MG  3-pt contact complete.
02/04/25 MG  Repeat film: scaphoid waist fx. Cast.
04/22/25 MG  Healed.
05/06/25 MG  Employer confirms RTW.
FLM-25-0116  DOI 01/22/2025  WALNUT CREEK CABINET & MILLWORK
01/27/25 LW  WC-1 rec'd from member, set up.
01/28/25 LW  3-pt contact complete.
03/04/25 LW  Index run, nothing open.
03/25/25 LW  Reserve reviewed, no change.
FLM-25-0118  DOI 01/28/2025  CENTRAL CITY SHEET METAL
01/29/25 MG  WC-1 rec'd from member, set up.
01/29/25 MG  Boxer's fx, R. Ulnar gutter splint.
01/31/25 MG  3-pt contact complete.
FLM-25-0125  DOI 01/30/2025  BIBB NARROW FABRICS
02/05/25 LW  WC-1 rec'd from member, set up.
02/10/25 LW  3-pt contact complete.
03/03/25 LW  Audiogram: bilateral sensorineural loss, 4k notch. ENT says noise induced.
03/03/25 LW  Bill rec'd, to bill review.
05/30/25 LW  Accepted for hearing aids.
FLM-25-0132  DOI 02/04/2025  TWIGGS WHITE CLAY CO.
02/06/25 LG  WC-1 rec'd from member, set up.
02/07/25 LG  Video pulled. Two other EEs horsing around, one shoves the other into him and
              knocks him over the bench. He was standing still.
02/10/25 LG  Wrist sprain, splint. EE not a participant, accept.
03/31/25 LG  Index run, nothing open.

--- page 11 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 11
FLM-25-0136  DOI 02/06/2025  TOBESOFKEE LUMBER & TREATING
02/11/25 LW  WC-1 rec'd from member, set up.
02/14/25 LW  3-pt contact complete.
FLM-25-0137  DOI 02/11/2025  CENTRAL CITY SHEET METAL
02/13/25 JH  WC-1 rec'd from member, set up.
02/14/25 JH  Employee confirmed it was just the glove, nothing heavy. Strain per clinic.
02/14/25 JH  3-pt contact complete.
03/18/25 JH  Reserve reviewed, no change.
FLM-25-0139  DOI 02/18/2025  BIBB NARROW FABRICS
02/19/25 JH  WC-1 rec'd from member, set up.
02/24/25 JH  Sprain knee and sprain ankle, R. Same PT script for both.
04/07/25 JH  Mileage request paid.
FLM-25-0140  DOI 02/20/2025  FLINT CROSSING BAKERIES
02/21/25 LG  WC-1 rec'd from member, set up.
02/24/25 LG  3-pt contact complete.
03/03/25 LG  Employer confirms RTW.
FLM-25-0142  DOI 02/25/2025  ECHECONNEE POULTRY CO.
02/26/25 LG  WC-1 rec'd from member, set up.
02/28/25 LG  Gr 1 sprain. Brace.
02/28/25 LG  3-pt contact complete.
03/25/25 LG  Work status slip in file.
04/09/25 LG  Reserve reviewed, no change.
FLM-25-0149  DOI 02/27/2025  RUTLAND BRICK & TILE
02/28/25 LG  WC-1 rec'd from member, set up.
03/03/25 LG  Wrist sprain.
03/03/25 LG  3-pt contact complete.
04/04/25 LG  Bill rec'd, to bill review.
FLM-25-0151  DOI 02/27/2025  RUTLAND BRICK & TILE
02/28/25 LG  WC-1 rec'd from member, set up.
03/03/25 LG  3-pt contact complete.
03/12/25 LG  Employer confirms RTW.
04/08/25 LG  Bill rec'd, to bill review.
FLM-25-0155  DOI 02/27/2025  RUTLAND BRICK & TILE
03/04/25 MG  WC-1 rec'd from member, set up.
03/04/25 MG  2nd degree face, no airway.
03/07/25 MG  3-pt contact complete.
03/14/25 MG  Healing well.
03/17/25 MG  Bill rec'd, to bill review.
FLM-25-0156  DOI 03/06/2025  BIBB NARROW FABRICS
03/06/25 LG  WC-1 rec'd from member, set up.
03/10/25 LG  No attachment came with the WC-1. Asked plant to resend.
03/31/25 LG  Plant cannot find it. EE back at work, says it's fine now.
04/15/25 LG  Closed.
FLM-25-0160  DOI 03/04/2025  TOBESOFKEE LUMBER & TREATING
03/07/25 LG  WC-1 rec'd from member, set up.
03/07/25 LG  Clavicle fx midshaft. Sling.
03/10/25 LG  3-pt contact complete.
03/24/25 LG  Employer confirms RTW.
04/08/25 LG  Bill rec'd, to bill review.
FLM-25-0165  DOI 03/12/2025  FLINT CROSSING BAKERIES
03/13/25 JH  WC-1 rec'd from member, set up.
03/13/25 JH  Punctures, abx, dog has shots.
03/17/25 JH  3-pt contact complete.
03/25/25 JH  Index run, nothing open.

--- page 12 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 12
FLM-25-0170  DOI 03/11/2025  RUTLAND BRICK & TILE
03/13/25 MG  WC-1 rec'd from member, set up.
03/17/25 MG  Three areas complained of. Back and knee look minor.
04/08/25 MG  MRI R shoulder: complete cuff tear, chronic.
04/25/25 MG  Records from 2022 show same tear and an offer of surgery then. Shoulder coming
              out of the claim.
04/29/25 MG  Reserve reviewed, no change.
05/12/25 MG  Employer confirms RTW.
FLM-25-0177  DOI 03/19/2025  TWIGGS WHITE CLAY CO.
03/19/25 LW  WC-1 rec'd from member, set up.
03/20/25 LW  ER admitted overnight. L1 wedge compression fx, stable. TLSO brace.
03/21/25 LW  3-pt contact complete.
04/28/25 LW  Bill rec'd, to bill review.
06/23/25 LW  Brace off, PT.
09/25/25 LW  MMI.
FLM-25-0180  DOI 03/18/2025  WALNUT CREEK CABINET & MILLWORK
03/21/25 LW  WC-1 rec'd from member, set up.
03/24/25 LW  3-pt contact complete.
03/31/25 LW  Mileage request paid.
05/08/25 LW  Reserve reviewed, no change.
FLM-25-0184  DOI 03/25/2025  ECHECONNEE POULTRY CO.
03/27/25 LW  WC-1 rec'd from member, set up.
03/27/25 LW  Plant nurse log: 'feet went, grabbed rail with R arm and held on. Did not go
              to floor.'
03/31/25 LW  EE agrees, never hit the floor. Shoulder wrenched.
04/03/25 LW  Strain R shoulder, PT.
04/07/25 LW  Employer confirms RTW.
04/07/25 LW  Index run, nothing open.
FLM-25-0191  DOI 04/01/2025  TOBESOFKEE LUMBER & TREATING
04/02/25 JH  WC-1 rec'd from member, set up.
04/07/25 JH  3-pt contact complete.
04/07/25 JH  Irritant contact dermatitis. Steroid cream, sleeves.
FLM-25-0193  DOI 04/03/2025  FLINT CROSSING BAKERIES
04/04/25 LG  WC-1 rec'd from member, set up.
FLM-25-0198  DOI 04/10/2025  CENTRAL CITY SHEET METAL
04/11/25 JH  WC-1 rec'd from member, set up.
04/16/25 JH  ENT: acoustic trauma L, drum intact. Permanent loss at 4-8k.
07/09/25 JH  No change, MMI.
07/16/25 JH  Employer confirms RTW.
FLM-25-0205  DOI 04/08/2025  ECHECONNEE POULTRY CO.
04/14/25 MG  WC-1 rec'd from member, set up.
04/17/25 MG  3-pt contact complete.
04/22/25 MG  NCV positive, moderate median neuropathy at wrist.
05/28/25 MG  Release done R.
07/14/25 MG  RTW full.
FLM-25-0208  DOI 04/15/2025  WALNUT CREEK CABINET & MILLWORK
04/17/25 LW  WC-1 rec'd from member, set up.
04/17/25 LW  8 sutures forearm. Hit on the head too, no LOC they say.
04/18/25 LW  3-pt contact complete.
04/28/25 LW  Headache, light bothers him. Concussion clinic.
06/24/25 LW  Cleared.
FLM-25-0212  DOI 04/22/2025  BIBB NARROW FABRICS
04/23/25 LG  WC-1 rec'd from member, set up.
05/13/25 LG  Work status slip in file.
05/27/25 LG  Bill rec'd, to bill review.

--- page 13 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 13
FLM-25-0214  DOI 04/24/2025  TWIGGS WHITE CLAY CO.
04/24/25 JH  WC-1 rec'd from member, set up.
04/25/25 JH  2 staples. No concussion.
05/19/25 JH  Mileage request paid.
05/28/25 JH  Work status slip in file.
FLM-25-0216  DOI 04/29/2025  RUTLAND BRICK & TILE
05/05/25 MG  WC-1 rec'd from member, set up.
05/05/25 MG  Gr 2 sprain, boot, NWB.
05/09/25 MG  Bill rec'd, to bill review.
05/16/25 MG  Calf swollen. DVT L leg, admitted 2 nights, anticoag 3 mo. ATP says from
              immobilization.
06/18/25 MG  Reserve reviewed, no change.
08/27/25 MG  Off thinners. RTW.
FLM-25-0219  DOI 05/01/2025  BIBB NARROW FABRICS
05/06/25 JH  WC-1 rec'd from member, set up.
05/07/25 JH  3-pt contact complete.
FLM-25-0222  DOI 05/06/2025  FLINT CROSSING BAKERIES
05/08/25 LG  WC-1 rec'd from member, set up.
05/09/25 LG  Wrist sprain, splint. Knee swollen.
05/12/25 LG  3-pt contact complete.
05/27/25 LG  MRI knee: medial meniscus tear. ATP trying conservative.
08/11/25 LG  Both released. No surgery.
FLM-25-0225  DOI 05/13/2025  CENTRAL CITY SHEET METAL
05/14/25 MG  WC-1 rec'd from member, set up.
05/16/25 MG  Films neg, 3rd and 4th toes bruised.
FLM-25-0232  DOI 05/15/2025  CENTRAL CITY SHEET METAL
05/19/25 LW  WC-1 rec'd from member, set up.
05/19/25 LW  2nd and 3rd metatarsal fx.
05/19/25 LW  Asked bakery's carrier contact for the incident report, same Fund.
05/20/25 LW  3-pt contact complete.
06/24/25 LW  Mileage request paid.
FLM-25-0235  DOI 05/15/2025  FLINT CROSSING BAKERIES
05/19/25 LG  WC-1 rec'd from member, set up.
05/22/25 LG  3-pt contact complete.
07/18/25 LG  Mileage request paid.
FLM-25-0240  DOI 05/15/2025  FLINT CROSSING BAKERIES
05/19/25 LG  WC-1 rec'd from member, set up.
05/19/25 LG  Thoracic contusion, films neg.
FLM-25-0244  DOI 05/20/2025  TOBESOFKEE LUMBER & TREATING
05/22/25 JH  WC-1 rec'd from member, set up.
05/22/25 JH  One rib fx L.
05/27/25 JH  3-pt contact complete.
07/21/25 JH  Bill rec'd, to bill review.
FLM-25-0249  DOI 05/28/2025  ECHECONNEE POULTRY CO.
05/29/25 JH  WC-1 rec'd from member, set up.
05/29/25 JH  12 sutures. Knife was the coworker's, accident.
06/02/25 JH  3-pt contact complete.
06/23/25 JH  Work status slip in file.
FLM-25-0251  DOI 06/03/2025  BIBB NARROW FABRICS
06/04/25 MG  WC-1 rec'd from member, set up.
06/05/25 MG  3-pt contact complete.
06/09/25 MG  Index run, nothing open.

--- page 14 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 14
FLM-25-0253  DOI 06/05/2025  RUTLAND BRICK & TILE
06/06/25 LG  WC-1 rec'd from member, set up.
06/06/25 LG  11 sutures. No tendon.
06/09/25 LG  3-pt contact complete.
06/19/25 LG  Reserve reviewed, no change.
FLM-25-0254  DOI 05/30/2025  TWIGGS WHITE CLAY CO.
06/09/25 JH  WC-1 rec'd from member, set up.
06/10/25 JH  3-pt contact complete.
07/09/25 JH  B-read and CT consistent with simple silicosis.
10/07/25 JH  Accepted. Last injurious exposure is the DOI used.
FLM-25-0255  DOI 06/10/2025  WALNUT CREEK CABINET & MILLWORK
06/12/25 JH  WC-1 rec'd from member, set up.
06/12/25 JH  Hip contusion. Films neg.
06/16/25 JH  3-pt contact complete.
06/30/25 JH  Employer confirms RTW.
FLM-25-0259  DOI 06/17/2025  RUTLAND BRICK & TILE
06/19/25 LW  WC-1 rec'd from member, set up.
06/23/25 LW  3-pt contact complete.
FLM-25-0266  DOI 06/19/2025  CENTRAL CITY SHEET METAL
06/20/25 LW  WC-1 rec'd from member, set up.
06/20/25 LW  Zygoma fx, nondisplaced.
06/23/25 LW  3-pt contact complete.
FLM-25-0267  DOI 06/24/2025  FLINT CROSSING BAKERIES
06/27/25 MG  WC-1 rec'd from member, set up.
06/27/25 MG  ER: scalp lac 7 staples. Ribs kicked, bruised.
06/30/25 MG  3-pt contact complete.
07/21/25 MG  Can't go back on the route, nightmares. Referred to psych by ATP.
08/25/25 MG  PTSD dx. Accepted as coming from the physical injury.
12/11/25 MG  Back to work in the plant.
FLM-25-0272  DOI 06/26/2025  ECHECONNEE POULTRY CO.
06/30/25 JH  WC-1 rec'd from member, set up.
06/30/25 JH  Nurse log has the time and a name, nothing else. EE no-showed the clinic.
07/11/25 JH  EE terminated for attendance. Closed.
FLM-25-0275  DOI 07/01/2025  FLINT CROSSING BAKERIES
07/07/25 JH  WC-1 rec'd from member, set up.
07/07/25 JH  Superficial frostbite, no blister.
FLM-25-0277  DOI 07/08/2025  CENTRAL CITY SHEET METAL
07/09/25 MG  WC-1 rec'd from member, set up.
07/10/25 MG  3-pt contact complete.
09/02/25 MG  Mileage request paid.
FLM-25-0281  DOI 07/10/2025  BIBB NARROW FABRICS
07/14/25 LW  WC-1 rec'd from member, set up.
08/08/25 LW  Reserve reviewed, no change.
FLM-25-0286  DOI 07/15/2025  FLINT CROSSING BAKERIES
07/17/25 MG  WC-1 rec'd from member, set up.
07/17/25 MG  Patella fx, nondisplaced. Immobilizer 6 wks.
07/21/25 MG  3-pt contact complete.
FLM-25-0290  DOI 07/17/2025  TWIGGS WHITE CLAY CO.
07/18/25 MG  WC-1 rec'd from member, set up.
07/18/25 MG  1st degree chemical.
07/21/25 MG  3-pt contact complete.
08/13/25 MG  Index run, nothing open.

--- page 15 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 15
FLM-25-0291  DOI 07/22/2025  TOBESOFKEE LUMBER & TREATING
07/23/25 LW  WC-1 rec'd from member, set up.
07/23/25 LW  Lac is thru the upper lid, not the brow. 4 sutures by ophtho. Globe ok.
09/15/25 LW  Bill rec'd, to bill review.
FLM-25-0293  DOI 07/24/2025  ECHECONNEE POULTRY CO.
07/25/25 MG  WC-1 rec'd from member, set up.
07/28/25 MG  3-pt contact complete.
09/02/25 MG  Mileage request paid.
FLM-25-0300  DOI 07/29/2025  RUTLAND BRICK & TILE
08/01/25 MG  WC-1 rec'd from member, set up.
08/04/25 MG  3-pt contact complete.
08/07/25 MG  Employer confirms RTW.
09/04/25 MG  Bill rec'd, to bill review.
FLM-25-0303  DOI 08/05/2025  RUTLAND BRICK & TILE
08/05/25 LG  WC-1 rec'd from member, set up.
08/08/25 LG  Cervical strain.
08/22/25 LG  Index run, nothing open.
FLM-25-0307  DOI 08/07/2025  ECHECONNEE POULTRY CO.
08/11/25 LW  WC-1 rec'd from member, set up.
08/12/25 LW  3-pt contact complete.
09/02/25 LW  Employer confirms RTW.
09/26/25 LW  Mileage request paid.
FLM-25-0311  DOI 08/12/2025  WALNUT CREEK CABINET & MILLWORK
08/13/25 JH  WC-1 rec'd from member, set up.
08/14/25 JH  3-pt contact complete.
08/21/25 JH  Discharged.
08/28/25 JH  Employer confirms RTW.
09/02/25 JH  Mileage request paid.
FLM-25-0318  DOI 08/14/2025  TWIGGS WHITE CLAY CO.
08/18/25 JH  WC-1 rec'd from member, set up.
08/21/25 JH  3-pt contact complete.
09/11/25 JH  Index run, nothing open.
FLM-25-0320  DOI 08/19/2025  FLINT CROSSING BAKERIES
08/20/25 JH  WC-1 rec'd from member, set up.
08/21/25 JH  Sternum contusion. RTW next day.
08/22/25 JH  3-pt contact complete.
10/20/25 JH  Index run, nothing open.
FLM-25-0327  DOI 08/26/2025  CENTRAL CITY SHEET METAL
09/02/25 JH  WC-1 rec'd from member, set up.
09/02/25 JH  EKG normal, released.
09/02/25 JH  3-pt contact complete.
10/01/25 JH  Bill rec'd, to bill review.
FLM-25-0332  DOI 09/04/2025  BIBB NARROW FABRICS
09/08/25 MG  WC-1 rec'd from member, set up.
09/08/25 MG  ER triage note: 'moving furniture at home Sunday'. Supervisor says no report
              that shift.
09/10/25 MG  3-pt contact complete.
09/15/25 MG  Denying.
FLM-25-0337  DOI 09/02/2025  ECHECONNEE POULTRY CO.
09/08/25 LW  WC-1 rec'd from member, set up.
09/29/25 LW  Bill rec'd, to bill review.

--- page 16 of 16 ---
OCMULGEE CLAIMS SERVICES, INC.   CLAIM NOTES PRINT
CLIENT: FALL LINE MFRS SELF-INSURERS' FUND   LOT 2   SEQ: CLAIM NO
RUN 01/30/2026
PAGE 16
FLM-25-0339  DOI 09/09/2025  TOBESOFKEE LUMBER & TREATING
09/11/25 LW  WC-1 rec'd from member, set up.

… (the rest is in the original file)
```

## Lot2\_bill\_review.csv

[Open the file](inputs/Lot2_bill_review.csv) · CSV table, 67 KB

| CLAIM\_NO | BILL\_NO | DOS | PROVIDER | SVC | DX1 | BILLED | PAID | STATUS | PROC\_DATE |
|---|---|---|---|---|---|---|---|---|---|
| FLM-24-0105 | 610218 | 01/12/2024 | Seventh Street Occupational Clinic | OV | S80.01XA | 280.24 | 174.00 | PD | 02/03/2024 |
| FLM-24-0108 | 610225 | 01/17/2024 | Riverside Walk-In Care | OV | S61.412A | 596.30 | 385.00 | PD | 02/16/2024 |
| FLM-24-0109 | 610232 | 01/24/2024 | Riverside Eye Clinic | OV | T15.02XA | 408.21 | 201.23 | PD | 02/16/2024 |
| FLM-24-0109 | 610299 | 02/14/2024 | Riverside Eye Clinic | OV | T15.02XA | 305.76 | 208.77 | PD | 03/11/2024 |
| FLM-24-0116 | 610239 | 01/25/2024 | Riverside Walk-In Care | OV | S61.231A | 468.67 | 310.00 | PD | 02/21/2024 |
| FLM-24-0120 | 610262 | 01/30/2024 | Mid-State Ambulance | AMB | S82.201A | 2905.26 | 1240.00 | PD | 02/28/2024 |
| FLM-24-0120 | 610254 | 01/30/2024 | Ocmulgee Regional Medical Ctr | ER | S82.201A | 6002.74 | 3100.00 | PD | 02/22/2024 |
| FLM-24-0120 | 610266 | 01/30/2024 | Fall Line Surgery Center | SURG | S82.201A | 47012.84 | 21800.00 | PD | 02/28/2024 |
| FLM-24-0120 | 610248 | 01/31/2024 | Ocmulgee Regional Medical Ctr | INPT | S82.201A | 27123.67 | 14600.00 | PD | 02/21/2024 |
| FLM-24-0120 | 610272 | 02/08/2024 | Bibb Orthopaedic Assoc | OV | S82.201A | 465.22 | 244.70 | PD | 03/02/2024 |
| FLM-24-0120 | 610279 | 02/13/2024 | Vineville Physical Therapy | PT | S82.201A | 929.10 | 678.59 | PD | 03/04/2024 |
| FLM-24-0120 | 610323 | 02/22/2024 | Vineville Physical Therapy | PT | S82.201A | 1557.06 | 805.49 | PD | 03/18/2024 |
| FLM-24-0120 | 610399 | 02/29/2024 | Bibb Orthopaedic Assoc | OV | S82.201A | 418.92 | 253.54 | PD | 04/01/2024 |
| FLM-24-0120 | 610411 | 03/04/2024 | Vineville Physical Therapy | PT | S82.201A | 1308.09 | 763.95 | PD | 04/04/2024 |
| FLM-24-0120 | 610363 | 03/11/2024 | Vineville Physical Therapy | PT | S82.201A | 1269.86 | 623.48 | PD | 03/29/2024 |
| FLM-24-0120 | 610434 | 03/20/2024 | Vineville Physical Therapy | PT | S82.201A | 1474.69 | 677.60 | PD | 04/09/2024 |
| FLM-24-0120 | 610440 | 03/21/2024 | Bibb Orthopaedic Assoc | OV | S82.201A | 350.74 | 217.00 | PD | 04/15/2024 |
| FLM-24-0120 | 610510 | 03/29/2024 | Vineville Physical Therapy | PT | S82.201A | 1388.95 | 750.89 | PD | 05/02/2024 |
| FLM-24-0120 | 610517 | 04/11/2024 | Bibb Orthopaedic Assoc | OV | S82.201A | 382.60 | 249.54 | PD | 05/02/2024 |
| FLM-24-0120 | 610648 | 05/02/2024 | Bibb Orthopaedic Assoc | OV | S82.201A | 380.78 | 215.22 | PD | 05/31/2024 |
| FLM-24-0121 | 610288 | 02/07/2024 | Seventh Street Occupational Clinic | OV | S39.012A | 405.95 | 186.00 | PD | 03/08/2024 |
| FLM-24-0121 | 610307 | 02/15/2024 | Bibb Orthopaedic Assoc | OV | M51.17 | 464.30 | 220.19 | PD | 03/15/2024 |
| FLM-24-0121 | 610341 | 02/20/2024 | Vineville Physical Therapy | PT | S39.012A | 749.74 | 328.93 | PD | 03/23/2024 |
| FLM-24-0121 | 610381 | 02/29/2024 | Vineville Physical Therapy | PT | S39.012A | 542.77 | 311.07 | PD | 03/30/2024 |
| FLM-24-0121 | 610349 | 03/01/2024 | Central Ga Imaging | MRI | M51.17 | 2497.14 | 1185.00 | PD | 03/25/2024 |
| FLM-24-0121 | 610371 | 03/07/2024 | Bibb Orthopaedic Assoc | OV | M51.17 | 324.84 | 189.81 | PD | 03/29/2024 |
| FLM-24-0121 | 610602 | 04/19/2024 | Fall Line Surgery Center | SURG | M51.17 | 31347.78 | 14820.00 | PD | 05/19/2024 |
| FLM-24-0121 | 610661 | 05/01/2024 | Vineville Physical Therapy | PT | M51.17 | 836.32 | 460.56 | PD | 06/01/2024 |
| FLM-24-0121 | 610631 | 05/10/2024 | Vineville Physical Therapy | PT | M51.17 | 968.89 | 445.68 | PD | 05/28/2024 |
| FLM-24-0121 | 610742 | 05/20/2024 | Vineville Physical Therapy | PT | M51.17 | 747.76 | 504.30 | PD | 06/17/2024 |
| FLM-24-0121 | 610809 | 05/28/2024 | Vineville Physical Therapy | PT | M51.17 | 992.61 | 455.96 | PD | 06/27/2024 |
| FLM-24-0121 | 610817 | 06/06/2024 | Vineville Physical Therapy | PT | M51.17 | 924.84 | 393.50 | PD | 06/28/2024 |
| FLM-24-0123 | 610315 | 02/13/2024 | Riverside Walk-In Care | OV | S61.411A | 879.90 | 395.00 | PD | 03/17/2024 |
| FLM-24-0126 | 610293 | 02/15/2024 | Ocmulgee Regional Medical Ctr | ER | S02.2XXA | 2429.00 | 1180.00 | PD | 03/09/2024 |
| FLM-24-0126 | 610324 | 02/23/2024 | Macon ENT | OV | S02.2XXA | 608.78 | 260.00 | PD | 03/18/2024 |
| FLM-24-0133 | 610331 | 02/20/2024 | Riverside Walk-In Care | OV | S61.211A | 280.60 | 190.00 | PD | 03/19/2024 |
| FLM-24-0133 | 610294 | 02/20/2024 | Ocmulgee Regional Medical Ctr | ER | S68.611A | 2012.25 | 1480.00 | PD | 03/10/2024 |
| FLM-24-0133 | 610358 | 02/23/2024 | Fall Line Surgery Center | SURG | S68.611A | 11375.08 | 5210.00 | PD | 03/27/2024 |
| FLM-24-0133 | 610346 | 02/26/2024 | Hand &amp; Wrist Ctr of Macon | OV | S68.611A | 433.83 | 272.70 | PD | 03/23/2024 |
| FLM-24-0133 | 610374 | 03/06/2024 | Vineville Physical Therapy | PT | S68.611A | 1056.34 | 620.00 | PD | 03/29/2024 |
| FLM-24-0133 | 610449 | 03/18/2024 | Hand &amp; Wrist Ctr of Macon | OV | S68.611A | 383.45 | 267.30 | PD | 04/16/2024 |
| FLM-24-0138 | 610334 | 02/27/2024 | Ocmulgee Regional Medical Ctr | ER | T22.212A | 2307.35 | 1060.00 | PD | 03/21/2024 |
| FLM-24-0138 | 610332 | 02/28/2024 | Seventh Street Occupational Clinic | OV | T22.212A | 280.21 | 170.20 | PD | 03/20/2024 |
| FLM-24-0138 | 610428 | 03/20/2024 | Seventh Street Occupational Clinic | OV | T22.212A | 280.81 | 169.80 | PD | 04/07/2024 |
| FLM-24-0141 | 610389 | 03/06/2024 | Seventh Street Occupational Clinic | OV | S60.041A | 250.94 | 170.00 | PD | 03/30/2024 |
| FLM-24-0141 | 610402 | 03/06/2024 | Central Ga Imaging | XRAY | S60.041A | 205.32 | 90.00 | PD | 04/03/2024 |
| FLM-24-0143 | 610409 | 03/12/2024 | Ocmulgee Regional Medical Ctr | ER | S30.0XXA | 1328.10 | 880.00 | PD | 04/03/2024 |
| FLM-24-0143 | 610392 | 03/13/2024 | Seventh Street Occupational Clinic | OV | S30.0XXA | 278.91 | 165.00 | PD | 03/31/2024 |
| FLM-24-0143 | 610439 | 03/21/2024 | Bibb Orthopaedic Assoc | OV | M51.16 | 459.81 | 211.80 | PD | 04/12/2024 |
| FLM-24-0143 | 610501 | 04/05/2024 | Central Ga Imaging | MRI | M51.16 | 2084.98 | 1205.00 | PD | 05/01/2024 |
| FLM-24-0143 | 610527 | 04/11/2024 | Bibb Orthopaedic Assoc | OV | M51.16 | 464.00 | 243.12 | PD | 05/03/2024 |
| FLM-24-0143 | 611879 | 05/02/2024 | Bibb Orthopaedic Assoc | OV | M51.16 | 413.03 | 185.08 | PD | 12/03/2024 |
| FLM-24-0143 | 611927 | 06/18/2024 | Fall Line Surgery Center | SURG | M51.16 | 29709.59 | 15240.00 | PD | 12/05/2024 |
| FLM-24-0143 | 611882 | 07/01/2024 | Vineville Physical Therapy | PT | M51.16 | 968.90 | 470.44 | PD | 12/03/2024 |
| FLM-24-0143 | 611887 | 07/09/2024 | Vineville Physical Therapy | PT | M51.16 | 745.74 | 422.98 | PD | 12/03/2024 |
| FLM-24-0143 | 611893 | 07/18/2024 | Vineville Physical Therapy | PT | M51.16 | 943.19 | 427.55 | PD | 12/03/2024 |
| FLM-24-0143 | 611900 | 07/29/2024 | Vineville Physical Therapy | PT | M51.16 | 766.67 | 375.91 | PD | 12/03/2024 |
| FLM-24-0143 | 611904 | 08/05/2024 | Vineville Physical Therapy | PT | M51.16 | 495.61 | 353.12 | PD | 12/03/2024 |
| FLM-24-0148 | 610419 | 03/15/2024 | Seventh Street Occupational Clinic | OV | S46.912A | 250.71 | 180.00 | PD | 04/06/2024 |

… (646 more rows in the original file)

## Lot2\_board\_filings.csv

[Open the file](inputs/Lot2_board_filings.csv) · CSV table, 7 KB

| FILED | CLAIM\_NO | FORM | SUMMARY |
|---|---|---|---|
| 02/06/2024 | FLM-24-0120 | WC-2 | TTD commenced. Accepted: right lower leg fracture. |
| 02/19/2024 | FLM-24-0121 | WC-2 | TTD commenced. Accepted: low back. |
| 03/01/2024 | FLM-24-0133 | WC-2 | TTD commenced. Accepted: left index finger. |
| 03/25/2024 | FLM-24-0143 | WC-2 | TTD commenced. Accepted: low back contusion. |
| 04/08/2024 | FLM-24-0155 | WC-2 | TTD commenced. Accepted: right foot. |
| 04/16/2024 | FLM-24-0143 | WC-3 | Controverts L4-5 disc. Pre-existing. |
| 04/17/2024 | FLM-24-0163 | WC-2 | TTD commenced. Accepted: right wrist, ribs, head. |
| 04/29/2024 | FLM-24-0164 | WC-2 | TTD commenced. Accepted: lumbar spine. |
| 05/06/2024 | FLM-24-0154 | WC-2 | TTD commenced. Accepted: right inguinal hernia. |
| 05/09/2024 | FLM-24-0172 | WC-2 | TTD commenced. Accepted: right hand. |
| 05/14/2024 | FLM-24-0168 | WC-3 | Controverts claim in full. Personal dispute, not arising out of employment. |
| 05/21/2024 | FLM-24-0143 | WC-14 | Hearing request by employee. |
| 05/23/2024 | FLM-24-0189 | WC-2 | TTD commenced. Accepted: left upper arm. |
| 06/03/2024 | FLM-24-0155 | WC-2 | TTD suspended. Returned to work. |
| 06/10/2024 | FLM-24-0186 | WC-2 | TTD commenced. Accepted: right hand. |
| 06/10/2024 | FLM-24-0200 | WC-2 | TTD commenced. Accepted: right elbow. |
| 06/25/2024 | FLM-24-0133 | WC-2 | TTD suspended. Returned to work. |
| 06/25/2024 | FLM-24-0210 | WC-2 | TTD commenced. Accepted: neck. |
| 07/02/2024 | FLM-24-0154 | WC-2 | TTD suspended. Returned to work. |
| 07/15/2024 | FLM-24-0200 | WC-3 | Controverts right shoulder. Longstanding tear, not causally related. Elbow remains accepted. |
| 07/15/2024 | FLM-24-0211 | WC-2 | TTD commenced. Accepted: right foot. |
| 07/19/2024 | FLM-24-0189 | WC-2 | TTD suspended. Returned to work. |
| 07/22/2024 | FLM-24-0121 | WC-2 | TTD suspended. Returned to work. |
| 07/23/2024 | FLM-24-0250 | WC-2 | TTD commenced. Accepted: burns right hand and face. |
| 07/29/2024 | FLM-24-0172 | WC-2 | TTD suspended. Returned to work. |
| 08/05/2024 | FLM-24-0262 | WC-2 | TTD commenced. Accepted: right leg. |
| 08/12/2024 | FLM-24-0163 | WC-2 | TTD suspended. Returned to work. |
| 08/14/2024 | FLM-24-0264 | WC-3 | Controverts claim in full. Cardiac event not work related. |
| 08/21/2024 | FLM-24-0164 | WC-2 | TTD suspended. Returned to work. |
| 08/26/2024 | FLM-24-0277 | WC-2 | TTD commenced. Accepted: respiratory. |
| 08/29/2024 | FLM-24-0301 | WC-2 | TTD commenced. Accepted: left forearm. |
| 09/05/2024 | FLM-24-0304 | WC-2 | TTD commenced. Accepted: right lower extremity. |
| 09/09/2024 | FLM-24-0186 | WC-2 | TTD suspended. Returned to work. |
| 09/09/2024 | FLM-24-0269 | WC-3 | Controverts left medial meniscus tear. Degenerative. |
| 09/16/2024 | FLM-24-0250 | WC-2 | TTD suspended. Returned to work. |
| 09/24/2024 | FLM-24-0317 | WC-2 | TTD commenced. Accepted: both upper extremities. |
| 09/27/2024 | FLM-24-0262 | WC-2 | TTD suspended. Returned to work. |
| 09/27/2024 | FLM-24-0274 | WC-2 | TTD commenced. Accepted: bilateral wrists. |
| 09/30/2024 | FLM-24-0316 | WC-2 | TTD commenced. Accepted: right hand. |
| 10/07/2024 | FLM-24-0327 | WC-2 | TTD commenced. Accepted: back. |
| 10/17/2024 | FLM-24-0277 | WC-2 | TTD suspended. Returned to work. |
| 10/17/2024 | FLM-24-0340 | WC-2 | TTD commenced. Accepted: left hip. |
| 10/21/2024 | FLM-24-0301 | WC-2 | TTD suspended. Returned to work. |
| 10/28/2024 | FLM-24-0269 | WC-2 | WC-3 of record withdrawn. Accepts left medial meniscus tear. TTD commenced. |
| 11/11/2024 | FLM-24-0143 | AWARD | ALJ finds L4-5 disc herniation arose out of and in the course of employment. Medical and TTD ordered. |
| 11/18/2024 | FLM-24-0374 | WC-2 | TTD commenced. Accepted: low back. |
| 11/21/2024 | FLM-24-0316 | WC-2 | TTD suspended. Returned to work. |
| 11/27/2024 | FLM-24-0378 | WC-2 | TTD commenced. Accepted: neck and low back. |
| 12/02/2024 | FLM-24-0211 | WC-2 | TTD suspended. Returned to work. |
| 12/02/2024 | FLM-24-0327 | WC-2 | TTD suspended. Returned to work. |
| 12/03/2024 | FLM-24-0394 | WC-2 | TTD commenced. Accepted: left leg. |
| 12/10/2024 | FLM-24-0120 | WC-2 | TTD suspended. Returned to work. |
| 12/11/2024 | FLM-24-0396 | WC-2 | TTD commenced. Accepted: right hand. |
| 12/26/2024 | FLM-24-0411 | WC-2 | TTD commenced. Accepted: right ankle. |
| 12/27/2024 | FLM-24-0423 | WC-2 | TTD commenced. Accepted: left hand and index finger. |
| 12/30/2024 | FLM-24-0274 | WC-2 | TTD suspended. Returned to work. |
| 01/13/2025 | FLM-24-0374 | WC-3 | Controverts L5-S1 disc and any surgery. Pre-existing, not causally related. Lumbar strain remains accepted. |
| 01/20/2025 | FLM-25-0101 | WC-2 | TTD commenced. Accepted: left hand. |
| 01/22/2025 | FLM-25-0103 | WC-2 | TTD commenced. Accepted: left foot/ankle. |

… (38 more rows in the original file)

## Lot2\_first\_reports.xlsx

[Open the file](inputs/Lot2_first_reports.xlsx) · Excel workbook, 19 KB

**Sheet: FIRST\_REPORTS**

| CLAIM\_NO | MEMBER | LOCATION | DOI | TIME | RPT\_DATE | OCCUPATION | HOW\_INJURY\_OCCURRED | INJURY\_REPORTED |
|---|---|---|---|---|---|---|---|---|
| FLM-24-0105 | Bibb Narrow Fabrics | Macon | 2024-01-11 | 15:25 | 2024-01-12 | Cloth doffer | Tripped over doff cart tongue, fell on right knee. Bruise. | R KNEE BRUISE |
| FLM-24-0108 | Echeconnee Poultry Co. | Byron | 2024-01-17 | 11:25 | 2024-01-18 | Deboner | Cut left palm with boning knife. | L HAND LACERATION |
| FLM-24-0109 | Central City Sheet Metal | Macon | 2024-01-23 | 09:05 | 2024-01-24 | Grinder | Piece of metal in left eye from grinding. | L EYE |
| FLM-24-0116 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-01-25 | 09:30 | 2024-01-25 | Upholstery | Shot staple into left index finger with staple gun. | L INDEX FINGER |
| FLM-24-0120 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-01-30 | 14:30 | 2024-01-30 | Log yard laborer | Log rolled off the deck and hit him in the right leg below the knee. | R LEG BROKEN |
| FLM-24-0121 | Twiggs White Clay Co. | Jeffersonville | 2024-02-06 | 09:15 | 2024-02-07 | Bagging operator | Lifting 50 lb bag of dispersant to the hopper, felt a pull in his low back. | LOW BACK - STRAIN |
| FLM-24-0123 | Central City Sheet Metal | Macon | 2024-02-13 | 10:10 | 2024-02-14 | Duct assembler | Carrying galvanized blank, edge slid thru glove and cut R palm. | R HAND LACERATION |
| FLM-24-0126 | Echeconnee Poultry Co. | Byron | 2024-02-15 | 20:10 | 2024-02-16 | Live hang | Shackle swung round and hit him in nose. | NOSE |
| FLM-24-0133 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-02-20 | 13:10 | 2024-02-21 | Table saw operator | Cut left index finger on saw. | L INDEX FINGER - CUT |
| FLM-24-0138 | Bibb Narrow Fabrics | Macon | 2024-02-27 | 14:15 | 2024-02-29 | Dye house operator | Steam line gasket let go, burned left forearm. | L FOREARM BURN |
| FLM-24-0141 | Rutland Brick &amp; Tile | Macon | 2024-03-05 | 14:50 | 2024-03-06 | Sorter | Pinched R ring finger between two brick he was stacking. | R RING FINGER |
| FLM-24-0143 | Bibb Narrow Fabrics | Macon | 2024-03-12 | 15:40 | 2024-03-14 | Loom fixer | Tripped over air hose in alley 6, went down on his backside. | LOW BACK AND TAILBONE - BRUISED |
| FLM-24-0148 | Flint Crossing Bakeries | Macon | 2024-03-14 | 03:45 | 2024-03-15 | Shipping clerk | Carrying a case of buns down the ramp, felt left shoulder strain. | L SHOULDER STRAIN |
| FLM-24-0151 | Central City Sheet Metal | Macon | 2024-03-19 | 17:20 | 2024-03-22 | Welder | Woke up in night with both eyes burning, had been tacking without his hood down in the afternoon. | EYES - SOMETHING IN THEM |
| FLM-24-0154 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-03-28 | 10:20 | 2024-03-28 | Edger operator | Lifted cant to clear jam, felt something give in groin. | GROIN PAIN |
| FLM-24-0155 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-03-26 | 07:55 | 2024-03-29 | Forklift operator | Rolled R ankle on edge of a pallet. Caught hold of the rack, did not go down. | R ANKLE SPRAIN |
| FLM-24-0158 | Flint Crossing Bakeries | Macon | 2024-04-04 | 22:35 | 2024-04-08 | Sanitation | Slipped in oil spill by fryer, fell and bruised left elbow. | L ELBOW BRUISE |
| FLM-24-0163 | Central City Sheet Metal | Macon | 2024-04-09 | 14:25 | 2024-04-10 | Installer | Fell from rolling scaffold about 8 ft to slab. | WRIST, RIBS, HEAD |
| FLM-24-0164 | Flint Crossing Bakeries | Macon | 2024-04-17 | 03:30 | 2024-04-22 | Oven loader | Rack wheel stuck in floor joint. EE was shoving on rack to free it and back locked up. | BACK |
| FLM-24-0168 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-04-23 | 12:20 | 2024-04-24 | Assembler | Argument with another employee over a parking place. Got punched. | JAW |
| FLM-24-0171 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-04-23 | 12:30 | 2024-04-26 | Forklift operator | Was knocked into guard rail in parking lot when two others got into it. | R RIBS |
| FLM-24-0172 | Twiggs White Clay Co. | Jeffersonville | 2024-04-30 | 06:20 | 2024-04-30 | Pug mill operator | Foot caught on hose and fell forward on concrete, landed on R hand. | BROKE HAND |
| FLM-24-0175 | Echeconnee Poultry Co. | Byron | 2024-04-25 | 20:55 | 2024-04-30 | Cooler operator | Fell off dock plate edge to the ground 4 ft, bruised left shoulder. | L SHOULDER |
| FLM-24-0177 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-05-02 | 07:30 | 2024-05-06 | Office clerk | Right thumb shut in restroom door. | R THUMB |
| FLM-24-0180 | Flint Crossing Bakeries | Macon | 2024-05-07 | 04:05 | 2024-05-09 | Pan stacker | Reached up for top pan on rack, pulled R shoulder. | R SHOULDER STRAIN |
| FLM-24-0185 | Bibb Narrow Fabrics | Macon | 2024-05-09 | 11:35 | 2024-05-10 | Dye house operator | Bleach splashed on left foot thru shoe, burned. | L FOOT BURN |
| FLM-24-0186 | Rutland Brick &amp; Tile | Macon | 2024-05-14 | 09:40 | 2024-05-15 | Packager | Yanking on a stuck band to free it, hand got bent back. | R HAND SPRAIN |
| FLM-24-0189 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-05-16 | 12:40 | 2024-05-21 | Log truck driver | Load shifted on curve on Hwy 80, truck laid over on its side. | L ARM, L SHOULDER |
| FLM-24-0193 | Echeconnee Poultry Co. | Byron | 2024-05-21 | 06:50 | 2024-05-24 | Deboner | Twisted to toss meat into tub behind her and low back grabbed. | LOW BACK STRAIN |
| FLM-24-0200 | Bibb Narrow Fabrics | Macon | 2024-05-29 | 10:50 | 2024-05-30 | Maintenance | Fell off 6 ft stepladder changing ballast, landed on right side. | R SHOULDER AND R ELBOW |
| FLM-24-0207 | Echeconnee Poultry Co. | Byron | 2024-06-04 | 19:30 | 2024-06-05 | Breast trimmer | Knife slipped, cut left middle finger thru glove. | L MIDDLE FINGER CUT |
| FLM-24-0209 | Central City Sheet Metal | Macon | 2024-06-06 | 14:35 | 2024-06-07 | Fitter | Pry bar slipped and hit him in mouth, broke front tooth. | TOOTH |
| FLM-24-0210 | Central City Sheet Metal | Macon | 2024-06-11 | 13:20 | 2024-06-11 | Duct assembler | Pulling down on chain fall to raise duct section, sharp pain neck into left arm. | NECK / L SHOULDER - STRAIN |
| FLM-24-0211 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-06-18 | 09:10 | 2024-06-20 | Laborer | Nail went thru boot into bottom of right foot. | R FOOT PUNCTURE |
| FLM-24-0216 | Twiggs White Clay Co. | Jeffersonville | 2024-06-20 |   | 2024-06-24 | Laborer | Employee states he was hurt at work. No details given. | UNKNOWN |
| FLM-24-0223 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-06-25 | 13:45 | 2024-06-26 | Lumber handler | Dropped maple plank he was carrying on his left foot. | L FOOT - CONTUSION |
| FLM-24-0225 | Rutland Brick &amp; Tile | Macon | 2024-06-27 | 16:45 | 2024-07-01 | Yard laborer | Got into wasp nest in stack, stung several times, throat closing up. | STUNG |
| FLM-24-0232 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-07-02 | 12:15 | 2024-07-04 | Chain saw operator | Chain saw kicked, cut left knee. | L KNEE CUT |
| FLM-24-0239 | Rutland Brick &amp; Tile | Macon | 2024-07-10 | 15:15 | 2024-07-11 | Kiln car unloader | Passed out unloading hot cars, lowered to floor by coworker. | FAINTED |
| FLM-24-0246 | Echeconnee Poultry Co. | Byron | 2024-07-09 | 10:30 | 2024-07-15 | Thigh trimmer | Right wrist sore at base of thumb from scissor work, worse past 2 months. | R WRIST |
| FLM-24-0250 | Twiggs White Clay Co. | Jeffersonville | 2024-07-16 | 13:55 | 2024-07-17 | Electrician | Racking 480V breaker when it arced. Burns to R hand and face. | BURNS HAND AND FACE |
| FLM-24-0255 | Bibb Narrow Fabrics | Macon | 2024-07-18 | 02:20 | 2024-07-18 | Card tender | Right index and middle finger caught in feed roll. | R FINGERS |
| FLM-24-0262 | Flint Crossing Bakeries | Macon | 2024-07-23 | 04:40 | 2024-07-23 | Shipping clerk | Pushing loaded bread dolly up dock plate, felt pop in the back of his calf like somebody kicked him. | R CALF - PULLED MUSCLE |
| FLM-24-0264 | Twiggs White Clay Co. | Jeffersonville | 2024-07-25 | 13:30 | 2024-07-30 | Laborer | Chest pain while shoveling under belt. Says the heat and the work brought on a heart attack. | HEART |
| FLM-24-0266 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-07-30 | 10:40 | 2024-07-31 | Sander | Wood dust blew into right eye. | R EYE |
| FLM-24-0269 | Echeconnee Poultry Co. | Byron | 2024-08-06 | 03:10 | 2024-08-08 | Sanitation | Caught boot in floor drain grate and wrenched left knee. Grabbed the rail, did not fall. | L KNEE |
| FLM-24-0270 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-08-08 | 07:10 | 2024-08-13 | Office clerk | Fell down four stairs from office to shop. Bruised left hip. | L HIP |
| FLM-24-0274 | Bibb Narrow Fabrics | Macon | 2024-08-13 | 07:00 | 2024-08-14 | Quilling operator | Numbness both hands from winding quills all day, wakes her up at night. | HANDS NUMB |
| FLM-24-0277 | Echeconnee Poultry Co. | Byron | 2024-08-14 | 23:50 | 2024-08-15 | Refrigeration tech | Was isolating evap 4 when the valve bonnet let go. Got a big breath of ammonia. | LUNGS |
| FLM-24-0282 | Echeconnee Poultry Co. | Byron | 2024-08-14 | 23:55 | 2024-08-16 | Second processing lead | Strong smell came thru second processing, coughing and hard to catch breath getting people out. | BREATHING |
| FLM-24-0289 | Echeconnee Poultry Co. | Byron | 2024-08-15 | 00:05 | 2024-08-16 | Deboner | Alarm was going, everybody pushing to get out, fell on the dock stairs. | R ANKLE |
| FLM-24-0291 | Echeconnee Poultry Co. | Byron | 2024-08-14 | 16:20 | 2024-08-16 | Deboner | Cut right index finger with knife at cone line. | R INDEX FINGER |
| FLM-24-0294 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-08-15 | 00:10 | 2024-08-19 | Truck driver | Dropping pallets at customer dock in Byron. Cloud came round the building, eyes burning bad. They flushed them at the scene. | BOTH EYES |
| FLM-24-0301 | Central City Sheet Metal | Macon | 2024-08-20 | 10:25 | 2024-08-23 | Maintenance mechanic | Fell from ladder. | L ELBOW, FOREARM |
| FLM-24-0304 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-08-27 | 16:15 | 2024-08-29 | Truck driver | Hurt ankle getting down off flatbed at end of shift. | R ANKLE - SPRAIN |
| FLM-24-0305 | Flint Crossing Bakeries | Macon | 2024-08-29 | 00:40 | 2024-08-30 | Donut line operator | Hot shortening splashed out of fryer on right hand. | R HAND BURN |
| FLM-24-0310 | Walnut Creek Cabinet &amp; Millwork | Gray | 2024-09-03 | 08:15 | 2024-09-03 | Assembler | Hurt shoulder lifting. | L SHOULDER |
| FLM-24-0314 | Bibb Narrow Fabrics | Macon | 2024-09-10 | 08:20 | 2024-09-11 | Spooler tender | Bumped hip on corner of creel frame walking by. | R HIP BRUISE |
| FLM-24-0316 | Tobesofkee Lumber &amp; Treating | Lizella | 2024-09-12 | 07:20 | 2024-09-16 | Yard laborer | Reached under bundle and copperhead bit him on right hand. | R HAND BITE |

… (98 more rows in the original file)

## WCIO\_code\_lists.xlsx

[Open the file](inputs/WCIO_code_lists.xlsx) · Excel workbook, 12 KB

**Sheet: PART**

| WCIO injury description codes - Part of body |   |   |   |
|---|---|---|---|
| Numbers and titles only. Scope of each code is as given in the WCIO Injury Description Table. R = residual (see coding instructions, section 5). |   |   |   |
| Group | Code | Title | R |
| Head | 10 | Multiple Head Injury |   |
| Head | 11 | Skull |   |
| Head | 12 | Brain |   |
| Head | 13 | Ear(s) |   |
| Head | 14 | Eye(s) |   |
| Head | 15 | Nose |   |
| Head | 16 | Teeth |   |
| Head | 17 | Mouth |   |
| Head | 18 | Soft Tissue |   |
| Head | 19 | Facial Bones |   |
| Neck | 20 | Multiple Neck Injury |   |
| Neck | 21 | Vertebrae |   |
| Neck | 22 | Disc |   |
| Neck | 23 | Spinal Cord |   |
| Neck | 24 | Larynx |   |
| Neck | 25 | Soft Tissue |   |
| Neck | 26 | Trachea |   |
| Upper Extremities | 30 | Multiple Upper Extremities |   |
| Upper Extremities | 31 | Upper Arm |   |
| Upper Extremities | 32 | Elbow |   |
| Upper Extremities | 33 | Lower Arm |   |
| Upper Extremities | 34 | Wrist |   |
| Upper Extremities | 35 | Hand |   |
| Upper Extremities | 36 | Finger(s) |   |
| Upper Extremities | 37 | Thumb |   |
| Upper Extremities | 38 | Shoulder(s) |   |
| Upper Extremities | 39 | Wrist(s) &amp; Hand(s) |   |
| Trunk | 40 | Multiple Trunk |   |
| Trunk | 41 | Upper Back Area (Thoracic Area) |   |
| Trunk | 42 | Lower Back Area (Lumbar Area and Lumbo-Sacral) |   |
| Trunk | 43 | Disc |   |
| Trunk | 44 | Chest |   |
| Trunk | 45 | Sacrum and Coccyx |   |
| Trunk | 46 | Pelvis |   |
| Trunk | 47 | Spinal Cord |   |
| Trunk | 48 | Internal Organs |   |
| Trunk | 49 | Heart |   |
| Trunk | 60 | Lungs |   |
| Trunk | 61 | Abdomen Including Groin |   |
| Trunk | 62 | Buttocks |   |
| Trunk | 63 | Lumbar and/or Sacral Vertebrae (Vertebra NOC Trunk) |   |
| Lower Extremities | 50 | Multiple Lower Extremities |   |
| Lower Extremities | 51 | Hip |   |
| Lower Extremities | 52 | Upper Leg |   |
| Lower Extremities | 53 | Knee |   |
| Lower Extremities | 54 | Lower Leg |   |
| Lower Extremities | 55 | Ankle |   |
| Lower Extremities | 56 | Foot |   |
| Lower Extremities | 57 | Toes |   |
| Lower Extremities | 58 | Great Toe |   |
| Multiple Body Parts | 64 | Artificial Appliance |   |
| Multiple Body Parts | 65 | Insufficient Info to Properly Identify - Unclassified | R |
| Multiple Body Parts | 66 | No Physical Injury |   |
| Multiple Body Parts | 90 | Multiple Body Parts (Including Body Systems &amp; Body Parts) |   |
| Multiple Body Parts | 91 | Body Systems and Multiple Body Systems |   |
| Multiple Body Parts | 99 | Whole Body |   |

**Sheet: NATURE**

| WCIO injury description codes - Nature of injury |   |   |   |
|---|---|---|---|
| Numbers and titles only. Scope of each code is as given in the WCIO Injury Description Table. R = residual (see coding instructions, section 5). |   |   |   |
| Group | Code | Title | R |
| Specific Injury | 01 | No Physical Injury |   |
| Specific Injury | 02 | Amputation |   |
| Specific Injury | 03 | Angina Pectoris |   |
| Specific Injury | 04 | Burn |   |
| Specific Injury | 07 | Concussion |   |
| Specific Injury | 10 | Contusion |   |
| Specific Injury | 13 | Crushing |   |
| Specific Injury | 16 | Dislocation |   |
| Specific Injury | 19 | Electric Shock |   |
| Specific Injury | 22 | Enucleation |   |
| Specific Injury | 25 | Foreign Body |   |
| Specific Injury | 28 | Fracture |   |
| Specific Injury | 30 | Freezing |   |
| Specific Injury | 31 | Hearing Loss or Impairment |   |
| Specific Injury | 32 | Heat Prostration |   |
| Specific Injury | 34 | Hernia |   |
| Specific Injury | 36 | Infection |   |
| Specific Injury | 37 | Inflammation |   |
| Specific Injury | 38 | Adverse Reaction to a Vaccination or Inoculation |   |
| Specific Injury | 40 | Laceration |   |
| Specific Injury | 41 | Myocardial Infarction |   |
| Specific Injury | 42 | Poisoning - General (Not OD or Cumulative Injury) |   |
| Specific Injury | 43 | Puncture |   |
| Specific Injury | 46 | Rupture |   |
| Specific Injury | 47 | Severance |   |
| Specific Injury | 49 | Sprain or Tear |   |
| Specific Injury | 52 | Strain or Tear |   |
| Specific Injury | 53 | Syncope |   |
| Specific Injury | 54 | Asphyxiation |   |
| Specific Injury | 55 | Vascular |   |
| Specific Injury | 58 | Vision Loss |   |
| Specific Injury | 59 | All Other Specific Injuries, NOC | R |
| Occupational Disease or Cumulative Injury | 60 | Dust Disease, NOC | R |
| Occupational Disease or Cumulative Injury | 61 | Asbestosis |   |
| Occupational Disease or Cumulative Injury | 62 | Black Lung |   |
| Occupational Disease or Cumulative Injury | 63 | Byssinosis |   |
| Occupational Disease or Cumulative Injury | 64 | Silicosis |   |
| Occupational Disease or Cumulative Injury | 65 | Respiratory Disorders |   |
| Occupational Disease or Cumulative Injury | 66 | Poisoning - Chemical (Other Than Metals) |   |
| Occupational Disease or Cumulative Injury | 67 | Poisoning - Metal |   |
| Occupational Disease or Cumulative Injury | 68 | Dermatitis |   |
| Occupational Disease or Cumulative Injury | 69 | Mental Disorder |   |
| Occupational Disease or Cumulative Injury | 70 | Radiation |   |
| Occupational Disease or Cumulative Injury | 71 | All Other Occupational Disease Injury, NOC | R |
| Occupational Disease or Cumulative Injury | 72 | Loss of Hearing |   |
| Occupational Disease or Cumulative Injury | 73 | Contagious Disease |   |
| Occupational Disease or Cumulative Injury | 74 | Cancer |   |
| Occupational Disease or Cumulative Injury | 75 | AIDS |   |
| Occupational Disease or Cumulative Injury | 76 | VDT - Related Diseases |   |
| Occupational Disease or Cumulative Injury | 77 | Mental Stress |   |
| Occupational Disease or Cumulative Injury | 78 | Carpal Tunnel Syndrome |   |
| Occupational Disease or Cumulative Injury | 79 | Hepatitis C |   |
| Occupational Disease or Cumulative Injury | 80 | All Other Cumulative Injury, NOC | R |
| Occupational Disease or Cumulative Injury | 83 | COVID-19 |   |
| Multiple Injuries | 90 | Multiple Physical Injuries Only |   |
| Multiple Injuries | 91 | Multiple Injuries Including Both Physical and Psychological |   |

**Sheet: CAUSE**

| WCIO injury description codes - Cause of injury |   |   |   |
|---|---|---|---|
| Numbers and titles only. Scope of each code is as given in the WCIO Injury Description Table. R = residual (see coding instructions, section 5). |   |   |   |
| Group | Code | Title | R |
| Burn or Scald - Heat or Cold Exposures - Contact With | 01 | Chemicals |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 02 | Hot Objects or Substances |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 03 | Temperature Extremes |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 04 | Fire or Flame |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 05 | Steam or Hot Fluids |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 06 | Dust, Gases, Fumes or Vapors |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 07 | Welding Operation |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 08 | Radiation |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 09 | Contact With, NOC | R |
| Burn or Scald - Heat or Cold Exposures - Contact With | 11 | Cold Objects or Substances |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 14 | Abnormal Air Pressure |   |
| Burn or Scald - Heat or Cold Exposures - Contact With | 84 | Electrical Current |   |
| Caught In, Under or Between | 10 | Machine or Machinery |   |
| Caught In, Under or Between | 12 | Object Handled |   |
| Caught In, Under or Between | 13 | Caught In, Under or Between, NOC | R |
| Caught In, Under or Between | 20 | Collapsing Materials (Slides of Earth) |   |
| Cut, Puncture, Scrape Injured By | 15 | Broken Glass |   |
| Cut, Puncture, Scrape Injured By | 16 | Hand Tool, Utensil; Not Powered |   |
| Cut, Puncture, Scrape Injured By | 17 | Object Being Lifted or Handled |   |
| Cut, Puncture, Scrape Injured By | 18 | Powered Hand Tool, Appliance |   |
| Cut, Puncture, Scrape Injured By | 19 | Cut, Puncture, Scrape, NOC | R |
| Fall, Slip or Trip Injury | 25 | From Different Level (Elevation) |   |
| Fall, Slip or Trip Injury | 26 | From Ladder or Scaffolding |   |
| Fall, Slip or Trip Injury | 27 | From Liquid or Grease Spills |   |
| Fall, Slip or Trip Injury | 28 | Into Openings |   |
| Fall, Slip or Trip Injury | 29 | On Same Level |   |
| Fall, Slip or Trip Injury | 30 | Slip, or Trip, Did Not Fall |   |
| Fall, Slip or Trip Injury | 31 | Fall, Slip or Trip, NOC | R |
| Fall, Slip or Trip Injury | 32 | On Ice or Snow |   |
| Fall, Slip or Trip Injury | 33 | On Stairs |   |
| Motor Vehicle | 40 | Crash of Water Vehicle |   |
| Motor Vehicle | 41 | Crash of Rail Vehicle |   |
| Motor Vehicle | 45 | Collision or Sideswipe With Another Vehicle |   |
| Motor Vehicle | 46 | Collision With a Fixed Object |   |
| Motor Vehicle | 47 | Crash of Airplane |   |
| Motor Vehicle | 48 | Vehicle Upset |   |
| Motor Vehicle | 50 | Motor Vehicle, NOC | R |
| Strain or Injury By | 52 | Continual Noise |   |
| Strain or Injury By | 53 | Twisting |   |
| Strain or Injury By | 54 | Jumping or Leaping |   |
| Strain or Injury By | 55 | Holding or Carrying |   |
| Strain or Injury By | 56 | Lifting |   |
| Strain or Injury By | 57 | Pushing or Pulling |   |
| Strain or Injury By | 58 | Reaching |   |
| Strain or Injury By | 59 | Using Tool or Machinery |   |
| Strain or Injury By | 60 | Strain or Injury By, NOC | R |
| Strain or Injury By | 61 | Wielding or Throwing |   |
| Strain or Injury By | 97 | Repetitive Motion |   |
| Striking Against or Stepping On | 65 | Moving Part of Machine |   |
| Striking Against or Stepping On | 66 | Object Being Lifted or Handled |   |
| Striking Against or Stepping On | 67 | Sanding, Scraping, Cleaning Operation |   |
| Striking Against or Stepping On | 68 | Stationary Object |   |
| Striking Against or Stepping On | 69 | Stepping on Sharp Object |   |
| Striking Against or Stepping On | 70 | Striking Against or Stepping On, NOC | R |
| Struck or Injured By | 74 | Fellow Worker, Patient or Other Person |   |
| Struck or Injured By | 75 | Falling or Flying Object |   |
| Struck or Injured By | 76 | Hand Tool or Machine in Use |   |

… (20 more rows in the original file)
