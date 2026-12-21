# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvant\_release\_notes\_2026.06.pdf

[Open the file](inputs/Corvant_release_notes_2026.06.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Corvant Drug Data  |  Release notes 2026.06  |  Site 04471
Page 1
Corvant Drug Data: Infusion Content
Release notes, content release 2026.06 (schema 8.0). Published May 22, 2026. Customer: Kern Bluffs Home
Infusion, site 04471.
1. About this release
Release 2026.06 is the first monthly release delivered in schema 8.0. Schema 7.3 feeds end with this release. The
file layout is unchanged: the same columns appear in the same order, and no interface work is expected at most
sites. Customers moving from 7.3 should run one full load. Later monthly releases can be run as updates.
2. Content summary
Category
Count
Remarks
Items in site subset
144
New items
2
penicillin G potassium 20 MU alternate source; daptomycin 350 mg
NDC or labeler replaced
8
see section 4
Package price updated
103
WAC effective 06/01/2026
Items inactivated
0
3. Editorial and schema changes
Ref
Applies to
Change
R-02
All
Price effective dates aligned to first of month.
R-05
Descriptions
Trailing package text removed where it repeated the form code. No change for this site.
R-07
Powders for injection
VOL_ML is populated from labeled diluent quantity (DIL_QTY), so that all powder items
report the same source element. Labeled final volume is carried as RV_FINAL in the 8.0
extended feed, available on request at no charge.
R-09
Storage
Storage classes reduced from nine to two for infusion items (CRT, REFRIG).
R-11
Multi-ingredient
anti-infectives
STR_QTY reports the first-listed active ingredient, in line with the ingredient-level concept
used elsewhere in the knowledge base.
R-14
Electrolytes
Alternate quantities and units are reported in SI (mmol).
R-16
Equivalence
Equivalence groups are derived from active ingredient. Previous groups were derived from
ingredient, salt or ester, and form.
R-17
HCPCS cross-reference
Moved to the billing module feed. Not part of this file.
R-19
Stability
Refrigerated stability days extended for items with published physicochemical data. Values
describe chemical and physical stability in the diluents listed.
R-22
Controlled substances
No schedule changes this month.
4. Label-driven changes
Item
Change
IV01472 potassium phosphates
Source product replaced. Potassium content 4.7 mEq per mL on current approved
labeling (phosphorus 3 mmol per mL, no change).
IV01216 ertapenem 1 g
Allowed diluents: sodium chloride 0.9% only.
IV01071 cefazolin 10 g bulk
Source product replaced. Reconstitution per new labeler: 45 mL.
IV01100 ceftriaxone 10 g bulk
Source product replaced. No change to reconstitution.
IV01393, IV01426, IV01392, IV01531,
IV01351
Source product replaced. No clinical change.

--- page 2 of 2 ---
Corvant Drug Data  |  Release notes 2026.06  |  Site 04471
Page 2
5. Loading
Back up the existing file before a full load. Site-maintained values are not part of the Corvant feed, and their handling
depends on your dispensing system. Corvant content supports, and does not replace, professional judgment and the
customer's own policies and applicable standards.
Next release: 2026.07, available June 24, 2026. Questions: content.support@corvantdata.com
```

## InfuTrak\_drugfile\_site\_guide.docx

[Open the file](inputs/InfuTrak_drugfile_site_guide.docx) · Word document, 38 KB

Kern Bluffs Home Infusion, Pharmacy Informatics. Rev 7, January 2026. Owner: D. Rogers

#### 1. What the drug file drives

One row per item. The row feeds the compounding worksheet, the bag label, order verification and stock picking. Orders store the dose, the unit and the ITEM_ID. They do not store volumes; those are worked out from the row when the worksheet is generated, so a row change reaches every open order at its next worksheet. Worksheets already printed do not change.

#### 2. Fields

| Field                            | Meaning                                                                                                                                                   |
|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| ITEM_ID                          | Our number. Stays the same when the NDC or labeler changes.                                                                                               |
| NDC11                            | 11 digits, text, no dashes.                                                                                                                               |
| STR_QTY / STR_UNIT               | Amount of drug in the container. MU = million units.                                                                                                      |
| VOL_ML                           | Volume the STR_QTY is dissolved in when the tech draws from the container. Solutions: container volume. Powders: volume in the vial after reconstitution. |
| ALT_QTY_PER_ML / ALT_UNIT        | Second way of expressing strength, per mL. Used for PN lines and any order written in that unit. K and Na phosphates carry phosphate here.                |
| ALT2_QTY_PER_ML / ALT2_UNIT      | The companion ion for phosphate products (K or Na per mL).                                                                                                |
| SUBST_GRP                        | Items sharing a code may stand in for each other, see 3.5. Blank = never substituted.                                                                     |
| DIL_ALLOW                        | Diluents accepted at order verification, separated by semicolons.                                                                                         |
| BUD_RT_H / BUD_REF_D / BUD_FRZ_D | Hours at room temperature, days refrigerated, days frozen, printed on the label. See 3.6.                                                                 |
| LOCAL_OVR                        | Y = our values. In UPDATE mode the loader skips the whole row. FULL mode does not look at it.                                                             |
| SRC                              | CORVANT or LOCAL.                                                                                                                                         |
| EFF_DATE                         | YYYYMMDD, date the row was loaded.                                                                                                                        |

#### 3. How the worksheet is worked out

3.1 Reconstitution. The worksheet does not tell the tech how much diluent to add to a vial. The IV room reconstitutes from the label on the product in hand.

3.2 Draw volume. concentration = STR_QTY / VOL_ML. draw = dose / concentration, after mg/g conversion, rounded to 0.1 mL. Orders are entered in the amount the prescriber wrote.

3.3 PN and other orders in the alternate unit. draw = ordered quantity / ALT_QTY_PER_ML, rounded to 0.1 mL. ALT_UNIT is carried to the printout as text. It is not compared with the unit on the order.

3.4 PN potassium. Phosphate is drawn first from the potassium phosphate vial. Potassium already supplied = mL drawn x ALT2_QTY_PER_ML. The rest of the ordered potassium comes from potassium chloride. Water is added to total volume.

3.5 Stock picking. When the worksheet is generated the system compares vials needed (total draw for all units / VOL_ML, rounded up) with on-hand. If the ordered item is short, it looks for an active item with the same SUBST_GRP that can cover the whole worksheet, takes the one with the most on hand, recalculates the draw from that row and prints that item on the worksheet and label. There is no prompt. If nothing can cover it, the worksheet prints with SHORT across the top.

3.6 Refrigerated dating. LABEL_BUD = batch date + BUD_REF_D. The number in the row is the number that prints. InfuTrak applies no other limit. A pharmacist can overtype the date on an individual worksheet before it is released. PN sheets use a fixed 9 days and ignore the field.

3.7 Order holds. Any order can be put on hold from the order screen. Held orders do not generate worksheets.

#### 4. IV room and routes, for reference

- Cleanroom suite, ISO 7 buffer room with ISO 5 hoods. Everything is made aseptically from sterile starting components. Finished bags are not sent for sterility testing. Bags are stored and shipped refrigerated, none are frozen.

- Worksheets generate at 04:00 on the batch day for every order with that NEXT_BATCH. Batch starts 06:00.

- Vans leave at 16:30. In the worksheet log, STAGED means made and in the outgoing fridge, DELIVERED means it has reached the home.

- FIRST_USE and LAST_USE are the days the bags are meant to be infused. PN runs overnight and is counted on the evening it is hung.

- Patient-activated items (vial plus bag, mixed at home) have no IV room worksheet.

#### 5. Loads

- UPDATE: adds new rows and refreshes rows where LOCAL_OVR is N. This is how the monthly vendor file is meant to run.

- FULL: empties the table and writes the feed. LOCAL_OVR is not looked at.

- CORRECTION: our own .csv. Each row in the file replaces the whole live row with the same ITEM_ID. An empty column is written as empty.

Correction file layout: comma-separated, header row, the same 23 columns in the same order as the drug file export. NDC11 keeps its 11 digits. Set LOCAL_OVR to Y and SRC to LOCAL, and EFF_DATE to the load date. One row per ITEM_ID. Name it DRUGFILE_EMG_yyyymmdd.csv or DRUGFILE_STD_yyyymmdd.csv by load type and date. Who may load what and when is in policy PP-418.

Keep the override register up to date. The register is the only place that says why a row is ours.

## PP-418\_drug\_file\_changes.pdf

[Open the file](inputs/PP-418_drug_file_changes.pdf) · PDF, 4 KB

```
PP-418 rev 11/10/2025  |  Kern Bluffs Home Infusion
Page 1
Kern Bluffs Home Infusion
PP-418 Drug file changes and dispensing variances
Effective
Revised
Approved by
Applies to
03/01/2021
11/10/2025
H. Duncan, Pharmacist-in-Charge
Pharmacy, IV room, Informatics, IT
1. Purpose
To keep changes to the InfuTrak drug file controlled, and to say what happens when a dispensed preparation does
not match the order.
2. Loads
Standard load
Emergency load
When
Fridays at 20:00
Any night at 20:00, with the PIC's approval
File due
Wednesday 17:00 of the same week
17:00 the same day
Size
No limit
No more than 12 item rows
Checking
Test copy runs for 48 hours, sampled by a
pharmacist
Every row checked by a second pharmacist against the
product in hand before the next 04:00 worksheet run
Takes effect
Next worksheet run (Monday)
Next worksheet run
2.1 The row limit is not waived and emergency loads are not stacked on consecutive nights. The limit reflects what
one pharmacist can check properly in an evening.
2.2 If an item is known to be wrong and is not in the emergency load, its orders are held, or are made from a manual
worksheet calculated by one pharmacist and independently recalculated by a second. Manual worksheets are for
single orders. They are slow, and the IV room should not be asked to run a product line on them.
2.3 A load file may not change a row that does not need changing.
3. Order edits
A dose on an order is changed only on a prescriber's order, with the reference recorded. Other edits use ADM, WKS
or DATA as the reason code.
4. Dispensing variances
4.1 A variance is any difference between what the prescriber ordered and what was in the dispensed unit, for any
component, after the IV room's own adjustments are taken into account.
Size, per component
Action
10% or more, over or under
Prescriber and patient contacted the day it is found. Event report. PIC decides on
replacement.
Under 10%
Logged for the monthly quality meeting. No calls unless a pharmacist judges the patient
needs one.
4.2 Pharmacist judgment can move a case up the list. It cannot move one off it.
5. Records
Load files, the second-pharmacist check and event reports are kept for three years.
Signed: H. Duncan, PharmD, 11/10/2025
```

## active\_orders\_20260616.xlsx

[Open the file](inputs/active_orders_20260616.xlsx) · Excel workbook, 19 KB

**Sheet: Orders**

| ORDER\_ID | PATIENT\_ID | CITY | WT\_KG | CRCL\_ML\_MIN | DX | DRUG | ITEM\_ID | DOSE | DOSE\_UNIT | FREQ | UNITS\_PER\_DAY | DILUENT | BAG\_ML | PREP | START |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O-55105 | PC-10420 | Ridgecrest | 93 | 74 | septic arthritis | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-24 |
| O-55107 | PC-10429 | Bakersfield | 72 | 84 | septic arthritis | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-19 |
| O-55110 | PC-10435 | Bakersfield | 81 | 98 | meningitis | CEFTRIAXONE | IV01100 | 2 | G | q12h | 2 | NS | 50 | IV room | 2026-06-05 |
| O-55115 | PC-10441 | Bakersfield | 85 | 62 | osteomyelitis | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-14 |
| O-55118 | PC-10445 | Bakersfield | 65 | 85 | lyme, disseminated | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-09 |
| O-55123 | PC-10446 | Tehachapi | 64 | 98 | lyme, disseminated | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-09 |
| O-55128 | PC-10447 | Bakersfield | 76 | 106 | osteomyelitis | CEFTRIAXONE | IV01100 | 1 | G | q24h | 1 | NS | 50 | IV room | 2026-05-10 |
| O-55133 | PC-10449 | Ridgecrest | 100 | 86 | osteomyelitis | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-12 |
| O-55135 | PC-10458 | Tehachapi | 91 | 76 | osteomyelitis | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-15 |
| O-55136 | PC-10460 | Taft | 70 | 67 | prosthetic joint infection | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-20 |
| O-55139 | PC-10463 | Bakersfield | 96 | 109 | bacteremia | CEFTRIAXONE | IV01100 | 2 | G | q24h | 1 | NS | 50 | IV room | 2026-05-22 |
| O-55142 | PC-10466 | Bakersfield | 81 | 72 | UTI, complicated | CEFTRIAXONE | IV01105 | 2 | G | q24h | 1 | D5W | 50 | IV room | 2026-05-17 |
| O-55143 | PC-10472 | Bakersfield | 86 | 112 | cellulitis | CEFTRIAXONE | IV01095 | 1 | G | q24h | 1 | NS | 50 | IV room | 2026-05-11 |
| O-55146 | PC-10478 | Taft | 65 | 113 | MSSA bacteremia | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-13 |
| O-55147 | PC-10479 | Arvin | 91 | 63 | osteomyelitis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-17 |
| O-55150 | PC-10481 | Shafter | 77 | 52 | MSSA bacteremia | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-13 |
| O-55153 | PC-10485 | Oildale | 57 | 110 | septic arthritis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-12 |
| O-55155 | PC-10494 | Shafter | 81 | 98 | septic arthritis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-24 |
| O-55160 | PC-10503 | Taft | 90 | 84 | MSSA bacteremia | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-20 |
| O-55165 | PC-10512 | Tehachapi | 95 | 91 | septic arthritis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-09 |
| O-55170 | PC-10518 | Bakersfield | 84 | 103 | osteomyelitis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-21 |
| O-55172 | PC-10522 | Oildale | 75 | 106 | osteomyelitis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-13 |
| O-55175 | PC-10526 | Bakersfield | 85 | 24 | MSSA bacteremia | CEFAZOLIN | IV01071 | 1 | G | q12h | 2 | NS | 50 | IV room | 2026-05-23 |
| O-55176 | PC-10529 | Ridgecrest | 104 | 73 | MSSA osteomyelitis | CEFAZOLIN | IV01071 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-18 |
| O-55179 | PC-10535 | Taft | 89 | 79 | osteomyelitis | CEFEPIME | IV01076 | 2.5 | G | q12h | 2 | NS | 100 | IV room | 2026-05-14 |
| O-55182 | PC-10544 | Arvin | 89 | 41 | pseudomonal UTI | CEFEPIME | IV01076 | 1 | G | q12h | 2 | NS | 100 | IV room | 2026-05-28 |
| O-55183 | PC-10548 | McFarland | 80 | 100 | pneumonia | CEFEPIME | IV01076 | 2 | G | q8h | 3 | NS | 100 | IV room | 2026-05-11 |
| O-55188 | PC-10552 | Bakersfield | 77 | 87 | diabetic foot infection | CEFEPIME | IV01076 | 2 | G | q12h | 2 | NS | 100 | IV room | 2026-05-10 |
| O-55193 | PC-10561 | Bakersfield | 71 | 104 | diabetic foot infection | CEFEPIME | IV01076 | 2 | G | q12h | 2 | NS | 100 | IV room | 2026-05-17 |
| O-55195 | PC-10562 | Bakersfield | 67 | 76 | diabetic foot infection | CEFEPIME | IV01076 | 2 | G | q12h | 2 | NS | 100 | IV room | 2026-05-22 |
| O-55197 | PC-10563 | Delano | 79 | 33 | diabetic foot infection | CEFEPIME | IV01076 | 1 | G | q12h | 2 | NS | 50 | IV room | 2026-05-22 |
| O-55200 | PC-10566 | Delano | 75 | 74 | pseudomonal osteomyelitis | CEFTAZIDIME | IV01085 | 6.9 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-28 |
| O-55201 | PC-10567 | Ridgecrest | 51 | 81 | CF exacerbation | CEFTAZIDIME | IV01085 | 6 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-10 |
| O-55206 | PC-10568 | Tehachapi | 101 | 100 | malignant otitis externa | CEFTAZIDIME | IV01085 | 6 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-22 |
| O-55208 | PC-10577 | Arvin | 89 | 113 | strep endocarditis | PENICILLIN G POTASSIUM | IV01439 | 30.5 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-12 |
| O-55213 | PC-10581 | Bakersfield | 94 | 38 | enterococcal endocarditis | PENICILLIN G POTASSIUM | IV01439 | 22.9 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-13 |
| O-55218 | PC-10587 | Taft | 66 | 112 | neurosyphilis | PENICILLIN G POTASSIUM | IV01439 | 24 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-29 |
| O-55220 | PC-10593 | Bakersfield | 86 | 94 | strep endocarditis | PENICILLIN G POTASSIUM | IV01439 | 24 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-08 |
| O-55223 | PC-10596 | Delano | 79 | 75 | group B strep osteomyelitis | PENICILLIN G POTASSIUM | IV01439 | 18 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-09 |
| O-55225 | PC-10605 | Bakersfield | 61 | 48 | actinomycosis, cervicofacial | PENICILLIN G POTASSIUM | IV01440 | 12 | MU | cont over 24h | 1 | D5W | 250 | IV room | 2026-05-23 |
| O-55227 | PC-10614 | Bakersfield | 54 | 58 | diabetic foot infection | AMPICILLIN-SULBACTAM | IV01043 | 2.5 | G | q6h | 4 | NS | 100 | IV room | 2026-05-23 |
| O-55232 | PC-10623 | Delano | 56 | 71 | aspiration pneumonia / abscess | AMPICILLIN-SULBACTAM | IV01043 | 3 | G | q6h | 4 | NS | 100 | IV room | 2026-05-23 |
| O-55233 | PC-10627 | Oildale | 95 | 36 | diabetic foot infection | AMPICILLIN-SULBACTAM | IV01043 | 3 | G | q8h | 3 | NS | 100 | IV room | 2026-06-08 |
| O-55234 | PC-10636 | Bakersfield | 90 | 65 | diabetic foot infection | PIPERACILLIN-TAZOBACTAM | IV01453 | 13.5 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-27 |
| O-55235 | PC-10645 | Bakersfield | 88 | 78 | diabetic foot infection | PIPERACILLIN-TAZOBACTAM | IV01453 | 13.5 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-23 |
| O-55237 | PC-10654 | Taft | 64 | 81 | intra-abdominal abscess | PIPERACILLIN-TAZOBACTAM | IV01453 | 13.5 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-21 |
| O-55239 | PC-10658 | Wasco | 70 | 65 | intra-abdominal abscess | PIPERACILLIN-TAZOBACTAM | IV01453 | 13.5 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-27 |
| O-55240 | PC-10662 | Oildale | 101 | 63 | diabetic foot infection | PIPERACILLIN-TAZOBACTAM | IV01453 | 18 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-25 |
| O-55243 | PC-10666 | Delano | 87 | 72 | intra-abdominal abscess | PIPERACILLIN-TAZOBACTAM | IV01453 | 13.5 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-18 |
| O-55248 | PC-10675 | Shafter | 75 | 100 | MSSA endocarditis | NAFCILLIN | IV01402 | 12 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-14 |
| O-55250 | PC-10676 | Tehachapi | 68 | 103 | MSSA epidural abscess | NAFCILLIN | IV01402 | 12 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-08 |
| O-55253 | PC-10685 | Bakersfield | 75 | 73 | MSSA bacteremia | OXACILLIN | IV01431 | 12.9 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-09 |
| O-55256 | PC-10686 | Bakersfield | 59 | 79 | MSSA endocarditis | OXACILLIN | IV01431 | 12 | G | cont over 24h | 1 | NS | 250 | IV room | 2026-05-18 |
| O-55257 | PC-10687 | Bakersfield | 100 | 68 | MRSA osteomyelitis | VANCOMYCIN | IV01558 | 1250 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-20 |
| O-55260 | PC-10689 | Bakersfield | 102 | 111 | MRSA bacteremia | VANCOMYCIN | IV01558 | 1250 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-22 |
| O-55265 | PC-10692 | Bakersfield | 63 | 88 | MRSA osteomyelitis | VANCOMYCIN | IV01558 | 1250 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-21 |
| O-55266 | PC-10693 | Bakersfield | 76 | 109 | MRSA bacteremia | VANCOMYCIN | IV01558 | 1000 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-16 |
| O-55268 | PC-10695 | Oildale | 64 | 62 | MRSA bacteremia | VANCOMYCIN | IV01558 | 1250 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-09 |
| O-55269 | PC-10697 | Bakersfield | 80 | 96 | MRSA osteomyelitis | VANCOMYCIN | IV01558 | 750 | MG | q12h | 2 | NS | 250 | IV room | 2026-05-20 |

… (48 more rows and more columns in the original file)

**Sheet: PN orders**

| ORDER\_ID | PATIENT\_ID | CITY | WT\_KG | CRCL\_ML\_MIN | DX | TOTAL\_ML | AMINO\_ACIDS\_G | DEXTROSE\_G | LIPID\_G | NACL\_MEQ | NA\_ACETATE\_MEQ | K\_TOTAL\_MEQ | PHOS\_MMOL (as K phos) | CALCIUM\_MEQ (gluconate) | MAGNESIUM\_MEQ (sulfate) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O-55396 | PC-10918 | Shafter | 58 | 78 | short bowel syndrome | 1600 | 80 | 250 | 50 | 60 | 40 | 60 | 24 | 12 | 12 |
| O-55398 | PC-10920 | Bakersfield | 71 | 91 | Crohn's, high-output ileostomy | 2000 | 100 | 300 | 50 | 80 | 30 | 70 | 20 | 10 | 16 |
| O-55400 | PC-10923 | Delano | 62 | 41 | radiation enteritis | 1800 | 85 | 240 | 45 | 70 | 30 | 60 | 18 | 10 | 6 |
| O-55402 | PC-10928 | Bakersfield | 80 | 102 | enterocutaneous fistula | 2200 | 110 | 330 | 60 | 90 | 40 | 80 | 30 | 12 | 10 |
| O-55404 | PC-10933 | Arvin | 55 | 66 | gastroparesis | 1500 | 75 | 210 | 0 | 60 | 20 | 40 | 15 | 8 | 8 |
| O-55406 | PC-10935 | Bakersfield | 76 | 84 | short bowel syndrome | 2400 | 105 | 310 | 55 | 110 | 40 | 80 | 20 | 10 | 20 |
| O-55408 | PC-10937 | Tehachapi | 67 | 73 | chronic pseudo-obstruction | 2000 | 90 | 280 | 50 | 70 | 40 | 66 | 20 | 10 | 14 |
| O-55410 | PC-10939 | Bakersfield | 49 | 34 | malignant bowel obstruction | 1400 | 70 | 200 | 40 | 40 | 40 | 40 | 18 | 10 | 10 |

… (more columns in the original file)

## drugfile\_export\_20260529.csv

[Open the file](inputs/drugfile_export_20260529.csv) · CSV table, 18 KB

| ITEM\_ID | NDC11 | DESCRIPTION | LABELER | FORM | STR\_QTY | STR\_UNIT | VOL\_ML | ALT\_QTY\_PER\_ML | ALT\_UNIT | ALT2\_QTY\_PER\_ML | ALT2\_UNIT | SUBST\_GRP | DIL\_ALLOW | BUD\_RT\_H | BUD\_REF\_D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IV01004 | 73211097730 | ACETAMINOPHEN 1 G/100 ML VIAL | Medline Pacific | SOL | 1 | G | 100 |   |   |   |   | ACETAM |   |   |   |
| IV01011 | 74093050125 | ACYCLOVIR 50 MG/ML 20 ML VIAL | Haldane | SOL | 1000 | MG | 20 |   |   |   |   | ACY | NS;D5W | 24 |   |
| IV01012 | 74632083325 | ALBUMIN HUMAN 25% 100 ML | Alderport | SOL | 25 | G | 100 |   |   |   |   | ALBUMI |   |   |   |
| IV01019 | 71888000430 | ALTEPLASE 2 MG CATH CLEARANCE VIAL | Bexley Labs | SOL | 2 | MG | 2 |   |   |   |   | ALTEPL |   |   |   |
| IV01021 | 73211002902 | AMIKACIN 250 MG/ML 4 ML VIAL | Medline Pacific | SOL | 1000 | MG | 4 |   |   |   |   | AMIK | NS;D5W;LR | 24 | 14 |
| IV01026 | 74996028130 | AMINO ACIDS 10% 1000 ML | Norvane | SOL | 100 | G | 1000 |   |   |   |   |   |   | 24 |   |
| IV01028 | 73211060810 | AMINO ACIDS 15% 2000 ML | Medline Pacific | SOL | 300 | G | 2000 |   |   |   |   |   |   | 24 |   |
| IV01030 | 74996011805 | AMPHOTERICIN B 50 MG VIAL | Norvane | PWD | 50 | MG | 10 |   |   |   |   | AMPHB-CONV | D5W | 24 | 7 |
| IV01037 | 79884019302 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | Sanbury | PWD | 50 | MG | 12 |   |   |   |   | AMPHB-LIPO | D5W | 6 | 9 |
| IV01042 | 77132098502 | AMPICILLIN 10 G BULK VIAL | Kestrel Inj | PWD | 10 | G | 100 |   |   |   |   | AMP | NS | 8 | 3 |
| IV01043 | 79842021510 | AMPICILLIN-SULBACTAM 3 G VIAL | Corrin | PWD | 3 | G | 8 |   |   |   |   | SAM | NS | 8 | 3 |
| IV01044 | 79842075330 | AZITHROMYCIN 500 MG VIAL | Corrin | PWD | 500 | MG | 5 |   |   |   |   | AZI | NS;D5W | 24 | 7 |
| IV01045 | 71888049405 | AZTREONAM 2 G VIAL | Bexley Labs | PWD | 2 | G | 10 |   |   |   |   | AZT | NS;D5W | 48 | 7 |
| IV01046 | 77132097005 | BACTERIOSTATIC NACL 0.9% 30 ML VIAL | Kestrel Inj | VIAL | 30 | ML | 30 |   |   |   |   |   |   |   |   |
| IV01051 | 79884032901 | CALCIUM CHLORIDE 10% 10 ML VIAL | Sanbury | SOL | 1 | G | 10 | 1.36 | MEQ |   |   | CACL | NS;D5W | 24 |   |
| IV01054 | 74632010105 | CALCIUM GLUCONATE 10% 10 ML VIAL | Alderport | SOL | 1 | G | 10 | 0.465 | MEQ |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01059 | 74632049002 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | Alderport | SOL | 10 | G | 100 | 0.465 | MEQ |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01064 | 77132072702 | CASPOFUNGIN 50 MG VIAL | Kestrel Inj | PWD | 50 | MG | 10 |   |   |   |   | CAS | NS;LR | 24 | 9 |
| IV01065 | 71888042925 | CASPOFUNGIN 70 MG VIAL | Bexley Labs | PWD | 70 | MG | 10 |   |   |   |   | CAS | NS;LR | 24 | 9 |
| IV01068 | 74632084102 | CEFAZOLIN 1 G VIAL | Alderport | PWD | 1 | G | 3 |   |   |   |   | CFZ | NS;D5W | 24 | 14 |
| IV01071 | 77876087101 | CEFAZOLIN 10 G BULK VIAL | Sanbury | PWD | 10 | G | 100 |   |   |   |   | CFZ | NS;D5W | 24 | 14 |
| IV01076 | 74632069425 | CEFEPIME 2 G VIAL | Alderport | PWD | 2 | G | 12.5 |   |   |   |   | FEP | NS;D5W | 24 | 9 |
| IV01078 | 73211020301 | CEFOXITIN 10 G BULK VIAL | Medline Pacific | PWD | 10 | G | 100 |   |   |   |   | FOX | NS;D5W | 24 | 9 |
| IV01080 | 74093031405 | CEFTAROLINE 600 MG VIAL | Haldane | PWD | 600 | MG | 20 |   |   |   |   | CPT | NS;D5W | 6 | 1 |
| IV01085 | 79842052601 | CEFTAZIDIME 6 G BULK VIAL | Corrin | PWD | 6 | G | 30 |   |   |   |   | CAZ | NS;D5W | 24 | 9 |
| IV01088 | 73211062910 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | Medline Pacific | PWD | 2.5 | G | 12 |   |   |   |   | CZA | NS;D5W | 12 | 1 |
| IV01095 | 79842054405 | CEFTRIAXONE 1 G VIAL | Corrin | PWD | 1 | G | 10 |   |   |   |   | CTX | NS;D5W | 48 | 14 |
| IV01100 | 79659087501 | CEFTRIAXONE 10 G BULK VIAL | Medline Pacific | PWD | 10 | G | 100 |   |   |   |   | CTX | NS;D5W | 48 | 14 |
| IV01105 | 79842099902 | CEFTRIAXONE 2 G VIAL | Corrin | PWD | 2 | G | 20 |   |   |   |   | CTX | NS;D5W | 48 | 14 |
| IV01112 | 79842088102 | CIPROFLOXACIN 400 MG/200 ML D5W PREMIX | Corrin | SOL | 400 | MG | 200 |   |   |   |   | CIPROF |   |   |   |
| IV01114 | 74632048510 | CLINDAMYCIN 600 MG/50 ML D5W PREMIX | Alderport | SOL | 600 | MG | 50 |   |   |   |   | CLINDA |   |   |   |
| IV01119 | 74093045602 | CLINDAMYCIN 900 MG/50 ML D5W PREMIX | Haldane | SOL | 900 | MG | 50 |   |   |   |   | CLINDA |   |   |   |
| IV01120 | 79842068925 | CYANOCOBALAMIN 1 MG/ML 1 ML VIAL | Corrin | SOL | 1 | MG | 1 |   |   |   |   | CYANOC |   |   |   |
| IV01122 | 77132023702 | DALBAVANCIN 500 MG VIAL | Kestrel Inj | PWD | 500 | MG | 25 |   |   |   |   | DAL | D5W | 48 | 2 |
| IV01127 | 74093051802 | DAPTOMYCIN 500 MG VIAL | Haldane | PWD | 500 | MG | 10 |   |   |   |   | DAP | NS;LR | 12 | 14 |
| IV01132 | 71888057105 | DEFEROXAMINE 2 G VIAL | Bexley Labs | PWD | 2 | G | 20 |   |   |   |   | DFO | NS;D5W | 24 | 9 |
| IV01134 | 74093030502 | DEXAMETHASONE 4 MG/ML 5 ML VIAL | Haldane | SOL | 20 | MG | 5 |   |   |   |   | DEXAME |   |   |   |
| IV01141 | 73211039930 | DEXTROSE 10% 1000 ML BAG | Medline Pacific | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01148 | 79884033325 | DEXTROSE 5% 100 ML BAG | Sanbury | BAG | 100 | ML | 100 |   |   |   |   |   |   |   |   |
| IV01151 | 73211021902 | DEXTROSE 5% 1000 ML BAG | Medline Pacific | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01156 | 74996037125 | DEXTROSE 5% 250 ML BAG | Norvane | BAG | 250 | ML | 250 |   |   |   |   |   |   |   |   |
| IV01157 | 79842034802 | DEXTROSE 5% 50 ML BAG | Corrin | BAG | 50 | ML | 50 |   |   |   |   |   |   |   |   |
| IV01164 | 71888034825 | DEXTROSE 5% 500 ML BAG | Bexley Labs | BAG | 500 | ML | 500 |   |   |   |   |   |   |   |   |
| IV01171 | 74093061125 | DEXTROSE 5%-NACL 0.45% 1000 ML BAG | Haldane | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01176 | 74996013730 | DEXTROSE 70% 2000 ML | Norvane | SOL | 1400 | G | 2000 |   |   |   |   |   |   | 24 |   |
| IV01183 | 73211067110 | DIPHENHYDRAMINE 50 MG/ML 1 ML VIAL | Medline Pacific | SOL | 50 | MG | 1 |   |   |   |   | DIPHEN |   |   |   |
| IV01186 | 73211087210 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | Medline Pacific | SOL | 500 | MG | 40 |   |   |   |   | DOBU | NS;D5W | 24 | 9 |
| IV01188 | 74632021801 | DOXYCYCLINE 100 MG VIAL | Alderport | PWD | 100 | MG | 10 |   |   |   |   | DOX | NS;D5W | 12 | 3 |
| IV01195 | 73211099301 | EDARAVONE 30 MG/100 ML BAG | Medline Pacific | SOL | 30 | MG | 100 |   |   |   |   | EDARAV |   |   |   |
| IV01202 | 74632091410 | ENOXAPARIN 100 MG/1 ML SYR | Alderport | SOL | 100 | MG | 1 |   |   |   |   | ENOXAP |   |   |   |
| IV01203 | 74093007801 | ENOXAPARIN 40 MG/0.4 ML SYR | Haldane | SOL | 40 | MG | 0.4 |   |   |   |   | ENOXAP |   |   |   |
| IV01206 | 73211089710 | ENOXAPARIN 80 MG/0.8 ML SYR | Medline Pacific | SOL | 80 | MG | 0.8 |   |   |   |   | ENOXAP |   |   |   |
| IV01213 | 71888071825 | EPINEPHRINE 1 MG/ML 1 ML VIAL | Bexley Labs | SOL | 1 | MG | 1 |   |   |   |   | EPINEP |   |   |   |
| IV01216 | 71888056410 | ERTAPENEM 1 G VIAL | Bexley Labs | PWD | 1 | G | 10 |   |   |   |   | ERT | NS;D5W | 6 | 1 |
| IV01218 | 74632060930 | FAMOTIDINE 10 MG/ML 20 ML VIAL | Alderport | SOL | 200 | MG | 20 |   |   |   |   | FAMO | NS;D5W;LR | 48 | 14 |
| IV01220 | 71888021810 | FENTANYL 50 MCG/ML 50 ML VIAL | Bexley Labs | SOL | 2500 | MCG | 50 |   |   |   |   | FENT | NS;D5W | 96 | 14 |
| IV01221 | 74996077602 | FERRIC CARBOXYMALTOSE 50 MG/ML 15 ML VIAL | Norvane | SOL | 750 | MG | 15 |   |   |   |   | FERRIC |   |   |   |
| IV01224 | 74632073201 | FLUCONAZOLE 200 MG/100 ML NS PREMIX | Alderport | SOL | 200 | MG | 100 |   |   |   |   | FLUCON |   |   |   |
| IV01231 | 71888030625 | FLUCONAZOLE 400 MG/200 ML NS PREMIX | Bexley Labs | SOL | 400 | MG | 200 |   |   |   |   | FLUCON |   |   |   |

… (83 more rows and more columns in the original file)

## drugfile\_export\_20260616.csv

[Open the file](inputs/drugfile_export_20260616.csv) · CSV table, 18 KB

| ITEM\_ID | NDC11 | DESCRIPTION | LABELER | FORM | STR\_QTY | STR\_UNIT | VOL\_ML | ALT\_QTY\_PER\_ML | ALT\_UNIT | ALT2\_QTY\_PER\_ML | ALT2\_UNIT | SUBST\_GRP | DIL\_ALLOW | BUD\_RT\_H | BUD\_REF\_D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IV01004 | 73211097730 | ACETAMINOPHEN 1 G/100 ML VIAL | Medline Pacific | SOL | 1 | G | 100 |   |   |   |   | ACETAM |   |   |   |
| IV01011 | 74093050125 | ACYCLOVIR 50 MG/ML 20 ML VIAL | Haldane | SOL | 1000 | MG | 20 |   |   |   |   | ACY | NS;D5W | 24 |   |
| IV01012 | 74632083325 | ALBUMIN HUMAN 25% 100 ML | Alderport | SOL | 25 | G | 100 |   |   |   |   | ALBUMI |   |   |   |
| IV01019 | 71888000430 | ALTEPLASE 2 MG CATH CLEARANCE VIAL | Bexley Labs | SOL | 2 | MG | 2 |   |   |   |   | ALTEPL |   |   |   |
| IV01021 | 73211002902 | AMIKACIN 250 MG/ML 4 ML VIAL | Medline Pacific | SOL | 1000 | MG | 4 |   |   |   |   | AMIK | NS;D5W;LR | 24 | 30 |
| IV01026 | 74996028130 | AMINO ACIDS 10% 1000 ML | Norvane | SOL | 100 | G | 1000 |   |   |   |   |   |   | 24 |   |
| IV01028 | 73211060810 | AMINO ACIDS 15% 2000 ML | Medline Pacific | SOL | 300 | G | 2000 |   |   |   |   |   |   | 24 |   |
| IV01030 | 74996011805 | AMPHOTERICIN B 50 MG VIAL | Norvane | PWD | 50 | MG | 10 |   |   |   |   | AMPHB | D5W | 24 | 7 |
| IV01037 | 79884019302 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | Sanbury | PWD | 50 | MG | 12 |   |   |   |   | AMPHB | D5W | 6 | 14 |
| IV01042 | 77132098502 | AMPICILLIN 10 G BULK VIAL | Kestrel Inj | PWD | 10 | G | 94 |   |   |   |   | AMP | NS | 8 | 3 |
| IV01043 | 79842021510 | AMPICILLIN-SULBACTAM 3 G VIAL | Corrin | PWD | 2 | G | 6.4 |   |   |   |   | SAM | NS | 8 | 3 |
| IV01044 | 79842075330 | AZITHROMYCIN 500 MG VIAL | Corrin | PWD | 500 | MG | 4.8 |   |   |   |   | AZI | NS;D5W | 24 | 7 |
| IV01045 | 71888049405 | AZTREONAM 2 G VIAL | Bexley Labs | PWD | 2 | G | 10 |   |   |   |   | AZT | NS;D5W | 48 | 7 |
| IV01046 | 77132097005 | BACTERIOSTATIC NACL 0.9% 30 ML VIAL | Kestrel Inj | VIAL | 30 | ML | 30 |   |   |   |   |   |   |   |   |
| IV01051 | 79884032901 | CALCIUM CHLORIDE 10% 10 ML VIAL | Sanbury | SOL | 1 | G | 10 | 0.68 | MMOL |   |   | CACL | NS;D5W | 24 |   |
| IV01054 | 74632010105 | CALCIUM GLUCONATE 10% 10 ML VIAL | Alderport | SOL | 1 | G | 10 | 0.2325 | MMOL |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01059 | 74632049002 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | Alderport | SOL | 10 | G | 100 | 0.2325 | MMOL |   |   | CAGLUC | NS;D5W | 24 |   |
| IV01064 | 77132072702 | CASPOFUNGIN 50 MG VIAL | Kestrel Inj | PWD | 50 | MG | 10.8 |   |   |   |   | CAS | NS;LR | 24 | 14 |
| IV01065 | 71888042925 | CASPOFUNGIN 70 MG VIAL | Bexley Labs | PWD | 70 | MG | 10.8 |   |   |   |   | CAS | NS;LR | 24 | 14 |
| IV01068 | 74632084102 | CEFAZOLIN 1 G VIAL | Alderport | PWD | 1 | G | 2.5 |   |   |   |   | CFZ | NS;D5W | 24 | 30 |
| IV01071 | 77132099625 | CEFAZOLIN 10 G BULK VIAL | Kestrel Inj | PWD | 10 | G | 45 |   |   |   |   | CFZ | NS;D5W | 24 | 30 |
| IV01076 | 74632069425 | CEFEPIME 2 G VIAL | Alderport | PWD | 2 | G | 10 |   |   |   |   | FEP | NS;D5W | 24 | 14 |
| IV01078 | 73211020301 | CEFOXITIN 10 G BULK VIAL | Medline Pacific | PWD | 10 | G | 93 |   |   |   |   | FOX | NS;D5W | 24 | 14 |
| IV01080 | 74093031405 | CEFTAROLINE 600 MG VIAL | Haldane | PWD | 600 | MG | 20 |   |   |   |   | CPT | NS;D5W | 6 | 1 |
| IV01085 | 79842052601 | CEFTAZIDIME 6 G BULK VIAL | Corrin | PWD | 6 | G | 26 |   |   |   |   | CAZ | NS;D5W | 24 | 14 |
| IV01088 | 73211062910 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | Medline Pacific | PWD | 2 | G | 10 |   |   |   |   | CZA | NS;D5W | 12 | 1 |
| IV01095 | 79842054405 | CEFTRIAXONE 1 G VIAL | Corrin | PWD | 1 | G | 9.6 |   |   |   |   | CTX | NS;D5W | 48 | 30 |
| IV01100 | 71888068602 | CEFTRIAXONE 10 G BULK VIAL | Bexley Labs | PWD | 10 | G | 95 |   |   |   |   | CTX | NS;D5W | 48 | 30 |
| IV01105 | 79842099902 | CEFTRIAXONE 2 G VIAL | Corrin | PWD | 2 | G | 19.2 |   |   |   |   | CTX | NS;D5W | 48 | 30 |
| IV01112 | 79842088102 | CIPROFLOXACIN 400 MG/200 ML D5W PREMIX | Corrin | SOL | 400 | MG | 200 |   |   |   |   | CIPROF |   |   |   |
| IV01114 | 74632048510 | CLINDAMYCIN 600 MG/50 ML D5W PREMIX | Alderport | SOL | 600 | MG | 50 |   |   |   |   | CLINDA |   |   |   |
| IV01119 | 74093045602 | CLINDAMYCIN 900 MG/50 ML D5W PREMIX | Haldane | SOL | 900 | MG | 50 |   |   |   |   | CLINDA |   |   |   |
| IV01120 | 79842068925 | CYANOCOBALAMIN 1 MG/ML 1 ML VIAL | Corrin | SOL | 1 | MG | 1 |   |   |   |   | CYANOC |   |   |   |
| IV01122 | 77132023702 | DALBAVANCIN 500 MG VIAL | Kestrel Inj | PWD | 500 | MG | 25 |   |   |   |   | DAL | D5W | 48 | 2 |
| IV01127 | 74093051802 | DAPTOMYCIN 500 MG VIAL | Haldane | PWD | 500 | MG | 10 |   |   |   |   | DAP | NS;LR | 12 | 14 |
| IV01132 | 71888057105 | DEFEROXAMINE 2 G VIAL | Bexley Labs | PWD | 2 | G | 20 |   |   |   |   | DFO | NS;D5W | 24 | 14 |
| IV01134 | 74093030502 | DEXAMETHASONE 4 MG/ML 5 ML VIAL | Haldane | SOL | 20 | MG | 5 |   |   |   |   | DEXAME |   |   |   |
| IV01141 | 73211039930 | DEXTROSE 10% 1000 ML BAG | Medline Pacific | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01148 | 79884033325 | DEXTROSE 5% 100 ML BAG | Sanbury | BAG | 100 | ML | 100 |   |   |   |   |   |   |   |   |
| IV01151 | 73211021902 | DEXTROSE 5% 1000 ML BAG | Medline Pacific | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01156 | 74996037125 | DEXTROSE 5% 250 ML BAG | Norvane | BAG | 250 | ML | 250 |   |   |   |   |   |   |   |   |
| IV01157 | 79842034802 | DEXTROSE 5% 50 ML BAG | Corrin | BAG | 50 | ML | 50 |   |   |   |   |   |   |   |   |
| IV01164 | 71888034825 | DEXTROSE 5% 500 ML BAG | Bexley Labs | BAG | 500 | ML | 500 |   |   |   |   |   |   |   |   |
| IV01171 | 74093061125 | DEXTROSE 5%-NACL 0.45% 1000 ML BAG | Haldane | BAG | 1000 | ML | 1000 |   |   |   |   |   |   |   |   |
| IV01176 | 74996013730 | DEXTROSE 70% 2000 ML | Norvane | SOL | 1400 | G | 2000 |   |   |   |   |   |   | 24 |   |
| IV01183 | 73211067110 | DIPHENHYDRAMINE 50 MG/ML 1 ML VIAL | Medline Pacific | SOL | 50 | MG | 1 |   |   |   |   | DIPHEN |   |   |   |
| IV01186 | 73211087210 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | Medline Pacific | SOL | 500 | MG | 40 |   |   |   |   | DOBU | NS;D5W | 24 | 14 |
| IV01188 | 74632021801 | DOXYCYCLINE 100 MG VIAL | Alderport | PWD | 100 | MG | 10 |   |   |   |   | DOX | NS;D5W | 12 | 3 |
| IV01195 | 73211099301 | EDARAVONE 30 MG/100 ML BAG | Medline Pacific | SOL | 30 | MG | 100 |   |   |   |   | EDARAV |   |   |   |
| IV01202 | 74632091410 | ENOXAPARIN 100 MG/1 ML SYR | Alderport | SOL | 100 | MG | 1 |   |   |   |   | ENOXAP |   |   |   |
| IV01203 | 74093007801 | ENOXAPARIN 40 MG/0.4 ML SYR | Haldane | SOL | 40 | MG | 0.4 |   |   |   |   | ENOXAP |   |   |   |
| IV01206 | 73211089710 | ENOXAPARIN 80 MG/0.8 ML SYR | Medline Pacific | SOL | 80 | MG | 0.8 |   |   |   |   | ENOXAP |   |   |   |
| IV01213 | 71888071825 | EPINEPHRINE 1 MG/ML 1 ML VIAL | Bexley Labs | SOL | 1 | MG | 1 |   |   |   |   | EPINEP |   |   |   |
| IV01216 | 71888056410 | ERTAPENEM 1 G VIAL | Bexley Labs | PWD | 1 | G | 10 |   |   |   |   | ERT | NS | 6 | 1 |
| IV01218 | 74632060930 | FAMOTIDINE 10 MG/ML 20 ML VIAL | Alderport | SOL | 200 | MG | 20 |   |   |   |   | FAMO | NS;D5W;LR | 48 | 14 |
| IV01220 | 71888021810 | FENTANYL 50 MCG/ML 50 ML VIAL | Bexley Labs | SOL | 2500 | MCG | 50 |   |   |   |   | FENT | NS;D5W | 96 | 30 |
| IV01221 | 74996077602 | FERRIC CARBOXYMALTOSE 50 MG/ML 15 ML VIAL | Norvane | SOL | 750 | MG | 15 |   |   |   |   | FERRIC |   |   |   |
| IV01224 | 74632073201 | FLUCONAZOLE 200 MG/100 ML NS PREMIX | Alderport | SOL | 200 | MG | 100 |   |   |   |   | FLUCON |   |   |   |
| IV01231 | 71888030625 | FLUCONAZOLE 400 MG/200 ML NS PREMIX | Bexley Labs | SOL | 400 | MG | 200 |   |   |   |   | FLUCON |   |   |   |

… (85 more rows and more columns in the original file)

## helpdesk\_export\_202606.txt

[Open the file](inputs/helpdesk_export_202606.txt) · text, 6 KB

```
KERN BLUFFS HOME INFUSION - HELP DESK EXPORT
Queue: Pharmacy systems + equipment   Range: 06/01/2026 - 06/16/2026 10:45
============================================================================================
HD-20417   opened 06/01/2026 08:12   by R. Allen   assigned F. Vargas   status Closed
Subject: Cefazolin 10 g scan fails at the hood
  New box scans as unknown item. NDC ends in a different package code.
    FV 06/01 09:30 - new NDC came in with this morning's load, scan again. RA confirms OK.
--------------------------------------------------------------------------------------------
HD-20421   opened 06/02/2026 10:47   by A. James   assigned F. Vargas   status Closed
Subject: PN worksheet prints MMOL
  Electrolyte lines on the PN sheets and labels say MMOL next to the conversion where it
  used to say MEQ. Order screen still says MEQ. Two nurses asked.
    FV 06/02 11:05 - unit text comes from the vendor file now. Display only, no order data
      changed. Closing as cosmetic.
--------------------------------------------------------------------------------------------
HD-20426   opened 06/02/2026 14:20   by J. Morgan   assigned F. Vargas   status Open
Subject: Ertapenem in D5W rejected
  Order O-55394 (PC-10915) will not verify, says diluent not allowed. We have done
  ertapenem in D5W 50 for low-sodium patients for years and it was fine until Monday.
  Please put the diluent list back the way it was.
    FV 06/03 - can see the May value, waiting on D. Rogers to OK the change.
--------------------------------------------------------------------------------------------
HD-20430   opened 06/03/2026 09:02   by P. Alexander   assigned F. Vargas   status Closed
Subject: Longer dating on fridge bags?
  Ceftriaxone label printed a 30 day refrigerated BUD. Is that real? If so I would like to
  go to 14-day fills for the far routes (Ridgecrest, Tehachapi, Taft, Wasco).
    FV 06/03 09:40 - yes, new stability data from the vendor, was in the release notes.
    PA 06/03 - great, switching those over as they come due.
--------------------------------------------------------------------------------------------
HD-20433   opened 06/03/2026 12:15   by R. Allen   assigned (none)   status Open
Subject: PCN G bags
  Draw volume on the 24 million unit bags dropped from 48 to 37.8. Vial and mixing are the
  same as ever. Seen on O-55220 today. Told Hassan.
    HM 06/04 - handling on the order side for the ones I see.
--------------------------------------------------------------------------------------------
HD-20438   opened 06/04/2026 08:31   by C. Hollis RN   assigned F. Vargas   status Closed
Subject: Nursing portal login
  Two field RNs locked out after password change.
    FV 06/04 - reset.
--------------------------------------------------------------------------------------------
HD-20440   opened 06/04/2026 13:44   by R. Allen   assigned (none)   status Open
Subject: Unasyn taking two vials
  3 g dose calls for 9.6 mL and you only get 8 out of the vial, so every dose is opening a
  second one. O-55232 is 28 vials a week and now we are burning 56. Purchasing is asking.
--------------------------------------------------------------------------------------------
HD-20447   opened 06/08/2026 12:26   by J. Morgan   assigned F. Vargas   status Closed
Subject: Mag on PN
  Draw for Mg looked double on O-55400. Changed on the order. FYI.
    FV 06/08 - thanks, closing since fixed.
--------------------------------------------------------------------------------------------
HD-20451   opened 06/09/2026 15:10   by A. James   assigned F. Vargas   status Closed
Subject: Label printer 2 offset
  Second label printer prints low and cuts off the Rx number.
    FV 06/09 - recalibrated, replaced roller.
--------------------------------------------------------------------------------------------
HD-20455   opened 06/11/2026 11:58   by H. Murray   assigned (none)   status Open
Subject: Caspofungin volume
  Asks for 10.8 mL for a 50 mg dose. Techs cannot get 10.8 out of a vial, they are topping
  up from a second one.
--------------------------------------------------------------------------------------------
HD-20458   opened 06/12/2026 16:35   by P. Alexander   assigned (none)   status Open
Subject: New start, AmBisome
  O-55272 started today. Stock is thin, will need more before next Thursday. Not a system
  issue, just so it is written down somewhere.
--------------------------------------------------------------------------------------------
HD-20462   opened 06/15/2026 09:20   by C. Hollis RN   assigned Equipment   status Routed
Subject: Pump - high pressure alarms
  PC-10918 (Shafter), nightly PN. Downstream occlusion alarms Saturday and again last
  night around 2 am, RN changed the in-line filter both times and it ran after. Line
  flushes fine and has blood return. Bag looks normal, same milky white as always. Pt says
  a bit short of breath last night but thinks it is the valley dust. Please send a loaner
  pump with the Tuesday driver.
    EQUIP 06/15 13:15 - loaner pulled, goes out Tue 6/16.
--------------------------------------------------------------------------------------------
HD-20465   opened 06/15/2026 14:02   by H. Duncan   assigned D. Rogers   status Open
Subject: Drug file - please own this
  Too many of these look like the same thing. Danielle, please pull it together: what is
  wrong in the file, what we sent out, what we do about it. Wednesday batch is paused
  until I hear back. No more one-off fixes on orders or at the hood from now on.
--------------------------------------------------------------------------------------------
```

## iv\_shelf\_check\_20260615.xlsx

[Open the file](inputs/iv_shelf_check_20260615.xlsx) · Excel workbook, 10 KB

**Sheet: Shelf check 6-15**

| IV room shelf check - Mon 6/15/2026 after batch. R. Allen. Read off the product in hand, not the screen. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ITEM\_ID | NDC ON BOX | ITEM | LABELER | LABEL SAYS (IV reconstitution / strength) | ON HAND | COMMENT |
| IV01011 | 74093050125 | ACYCLOVIR 50 MG/ML 20 ML VIAL | Haldane | (solution - as described) | 40 |   |
| IV01021 | 73211002902 | AMIKACIN 250 MG/ML 4 ML VIAL | Medline Pacific | (solution - as described) | 20 |   |
| IV01026 | 74996028130 | AMINO ACIDS 10% 1000 ML | Norvane | (solution - as described) | 12 |   |
| IV01028 | 73211060810 | AMINO ACIDS 15% 2000 ML | Medline Pacific | (solution - as described) | 16 |   |
| IV01030 | 74996011805 | AMPHOTERICIN B 50 MG VIAL | Norvane | Add 10 mL SWFI. 5 mg/mL. (left from bladder irrig pt, d/c April) | 30 | use up or return? |
| IV01037 | 79884019302 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | Sanbury | Add 12 mL SWFI. 4 mg/mL. Filter on transfer | 14 | short - wholesaler allocates, orders in by 2 pm come next day |
| IV01042 | 77132098502 | AMPICILLIN 10 G BULK VIAL | Kestrel Inj | Add 94 mL. 100 mg/mL | 4 |   |
| IV01043 | 79842021510 | AMPICILLIN-SULBACTAM 3 G VIAL | Corrin | 3 g (2 g amp + 1 g sulb). Add 6.4 mL, withdraw 8.0 mL, 375 mg/mL (250/125) | 160 |   |
| IV01044 | 79842075330 | AZITHROMYCIN 500 MG VIAL | Corrin | Add 4.8 mL SWFI. 100 mg/mL | 10 |   |
| IV01045 | 71888049405 | AZTREONAM 2 G VIAL | Bexley Labs | Add 10 mL. 200 mg/mL | 20 |   |
| IV01051 | 79884032901 | CALCIUM CHLORIDE 10% 10 ML VIAL | Sanbury | 10% (100 mg/mL) | 5 |   |
| IV01054 | 74632010105 | CALCIUM GLUCONATE 10% 10 ML VIAL | Alderport | 10% (100 mg/mL) | 25 |   |
| IV01059 | 74632049002 | CALCIUM GLUCONATE 10% 100 ML BULK VIAL | Alderport | 10% (100 mg/mL) | 14 |   |
| IV01064 | 77132072702 | CASPOFUNGIN 50 MG VIAL | Kestrel Inj | Add 10.8 mL. 5 mg/mL. Withdraw 10 mL for 50 mg | 22 | cannot pull more than 10 mL out of these |
| IV01065 | 71888042925 | CASPOFUNGIN 70 MG VIAL | Bexley Labs | Add 10.8 mL. 7 mg/mL. Withdraw 10 mL for 70 mg | 3 |   |
| IV01068 | 74632084102 | CEFAZOLIN 1 G VIAL | Alderport | Add 2.5 mL SWFI. Approx vol 3.0 mL, 330 mg/mL | 75 | only for test doses |
| IV01071 | 77132099625 | CEFAZOLIN 10 G BULK VIAL | Kestrel Inj | Add 45 mL. 1 g per 5 mL | 62 | changed NDC - last of the old one used Fri 5/29, this one from 6/1 batch on |
| IV01076 | 74632069425 | CEFEPIME 2 G VIAL | Alderport | IV: add 10 mL. Approx avail vol 12.5 mL, 160 mg/mL | 240 |   |
| IV01078 | 73211020301 | CEFOXITIN 10 G BULK VIAL | Medline Pacific | Add 93 mL for 100 mg/mL | 11 |   |
| IV01080 | 74093031405 | CEFTAROLINE 600 MG VIAL | Haldane | Add 20 mL. 30 mg/mL | 14 |   |
| IV01085 | 79842052601 | CEFTAZIDIME 6 G BULK VIAL | Corrin | Add 26 mL. Approx 200 mg/mL | 38 |   |
| IV01088 | 73211062910 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | Medline Pacific | 2 g caz + 0.5 g avi. Add 10 mL. Approx vol 12 mL | 4 |   |
| IV01095 | 79842054405 | CEFTRIAXONE 1 G VIAL | Corrin | Add 9.6 mL. Each mL = 100 mg | 50 |   |
| IV01100 | 71888068602 | CEFTRIAXONE 10 G BULK VIAL | Bexley Labs | Add 95 mL. Each mL = 100 mg | 44 | new labeler |
| IV01105 | 79842099902 | CEFTRIAXONE 2 G VIAL | Corrin | Add 19.2 mL. Each mL = 100 mg | 25 |   |
| IV01122 | 77132023702 | DALBAVANCIN 500 MG VIAL | Kestrel Inj | Add 25 mL SWFI. 20 mg/mL. D5W only | 6 |   |
| IV01580 | 74632018810 | DAPTOMYCIN 350 MG VIAL | Alderport | Add 7 mL. 50 mg/mL | 20 |   |
| IV01127 | 74093051802 | DAPTOMYCIN 500 MG VIAL | Haldane | Add 10 mL. 50 mg/mL | 150 |   |
| IV01132 | 71888057105 | DEFEROXAMINE 2 G VIAL | Bexley Labs | Add 20 mL SWFI. Approx 100 mg/mL | 22 |   |
| IV01176 | 74996013730 | DEXTROSE 70% 2000 ML | Norvane | (solution - as described) | 20 |   |
| IV01186 | 73211087210 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | Medline Pacific | (solution - as described) | 20 |   |
| IV01188 | 74632021801 | DOXYCYCLINE 100 MG VIAL | Alderport | Add 10 mL. 10 mg/mL | 10 |   |
| IV01216 | 71888056410 | ERTAPENEM 1 G VIAL | Bexley Labs | Add 10 mL. Use within 24 h refrig | 110 |   |
| IV01218 | 74632060930 | FAMOTIDINE 10 MG/ML 20 ML VIAL | Alderport | (solution - as described) | 15 |   |
| IV01220 | 71888021810 | FENTANYL 50 MCG/ML 50 ML VIAL | Bexley Labs | (solution - as described) | 4 |   |
| IV01243 | 79842073205 | FOSCARNET 24 MG/ML 250 ML BTL | Corrin | (solution - as described) | 8 |   |
| IV01248 | 71888015905 | FUROSEMIDE 10 MG/ML 10 ML VIAL | Bexley Labs | (solution - as described) | 20 |   |
| IV01250 | 73211030302 | GANCICLOVIR 500 MG VIAL | Medline Pacific | Add 10 mL SWFI. 50 mg/mL. HAZARDOUS | 20 |   |
| IV01251 | 77132078805 | GENTAMICIN 40 MG/ML 20 ML VIAL | Kestrel Inj | (solution - as described) | 15 |   |
| IV01256 | 71888004902 | HEPARIN 1,000 UNITS/ML 30 ML VIAL | Bexley Labs | (solution - as described) | 10 |   |
| IV01259 | 77132026125 | HEPARIN 5,000 UNITS/ML 10 ML VIAL | Kestrel Inj | (solution - as described) | 10 |   |
| IV01272 | 74996094701 | HYDROMORPHONE 2 MG/ML 20 ML VIAL | Norvane | (solution - as described) | 10 |   |
| IV01273 | 73211019425 | HYDROMORPHONE PF 10 MG/ML 50 ML VIAL | Medline Pacific | (solution - as described) | 12 |   |
| IV01304 | 79884095201 | INFLIXIMAB 100 MG VIAL | Sanbury | Add 10 mL SWFI. 10 mg/mL | 18 |   |
| IV01318 | 74996048805 | KETOROLAC 30 MG/ML 1 ML VIAL | Norvane | (solution - as described) | 25 |   |
| IV01351 | 74093027210 | LIPID EMULSION 20% 500 ML | Haldane | (solution - as described) | 24 |   |
| IV01356 | 77132039825 | MAGNESIUM SULFATE 4 G/100 ML SWFI PREMIX | Kestrel Inj | 4% (40 mg/mL) | 12 |   |
| IV01363 | 79842023201 | MAGNESIUM SULFATE 50% 10 ML VIAL | Corrin | 50% (500 mg/mL) | 30 |   |
| IV01364 | 79842087210 | MAGNESIUM SULFATE 50% 50 ML VIAL | Corrin | 50% (500 mg/mL) | 12 |   |
| IV01369 | 74632076110 | MEROPENEM 1 G VIAL | Alderport | Add 20 mL. 50 mg/mL | 180 |   |
| IV01376 | 73211065105 | METHYLPREDNISOLONE ACETATE 80 MG/ML 5 ML VIAL | Medline Pacific | 80 mg/mL susp. IM / intra-articular | 9 | for clinic |
| IV01381 | 74093084810 | METHYLPREDNISOLONE SOD SUCC 1 G VIAL | Haldane | Add 16 mL. 62.5 mg/mL | 12 |   |
| IV01392 | 77132039201 | MICAFUNGIN 100 MG VIAL | Kestrel Inj | Add 5 mL. 20 mg/mL | 70 |   |
| IV01393 | 73211047802 | MILRINONE 1 MG/ML 50 ML VIAL | Medline Pacific | (solution - as described) | 36 |   |
| IV01394 | 73211014925 | MORPHINE PF 25 MG/ML 20 ML VIAL | Medline Pacific | (solution - as described) | 8 |   |
| IV01397 | 79884017125 | MULTIVITAMIN ADULT 2-VIAL SET 10 ML | Sanbury | (solution - as described) | 90 |   |
| IV01402 | 74996010510 | NAFCILLIN 10 G BULK VIAL | Norvane | Add 93 mL. 100 mg/mL | 36 |   |
| IV01414 | 73211036210 | OCTREOTIDE 1 MG/ML 5 ML VIAL | Medline Pacific | (solution - as described) | 12 |   |

… (20 more rows in the original file)

## load\_log\_20260601.txt

[Open the file](inputs/load_log_20260601.txt) · text, 1 KB

```
InfuTrak 9.4  DRUG FILE LOADER                                   host: KBHI-APP02
-------------------------------------------------------------------------------
06/01/2026 04:51:07  user FVARGAS  job DFLOAD-0611
06/01/2026 04:51:07  source CORVANT_CONTENT_2026.06_v8.zip
06/01/2026 04:51:09  schema check: feed v8.0, last loaded v7.3
06/01/2026 04:51:09  WARN  schema version differs - UPDATE mode not available for this load
06/01/2026 04:52:40  operator response: continue, MODE=FULL
06/01/2026 04:52:41  snapshot written: DRUGFILE_20260529 (read only)
06/01/2026 04:53:02  table DRUGFILE truncated (142 rows)
06/01/2026 04:58:33  144 rows read, 144 rows written, 0 rejected
06/01/2026 04:58:33  2 new ITEM_ID assigned (IV01575, IV01580)
06/01/2026 04:58:34  INFO  46 rows carried LOCAL_OVR=Y in prior table; not evaluated in FULL mode
06/01/2026 04:58:35  row count check OK   field type check OK   NDC check digit length OK
06/01/2026 05:01:12  indexes rebuilt
06/01/2026 05:10:00  worksheets released to IV room queue
06/01/2026 05:10:00  job complete  RC=0
-------------------------------------------------------------------------------
next scheduled: CORVANT_CONTENT_2026.07  Wed 07/01/2026 04:50   MODE=(prompt)
```

## local\_override\_register.xlsx

[Open the file](inputs/local_override_register.xlsx) · Excel workbook, 8 KB

**Sheet: Overrides**

| DATE | ITEM\_ID | ITEM | FIELD | VENDOR VALUE THEN | OUR VALUE | BY | REASON |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | IV01216 | ERTAPENEM 1 G VIAL | DIL\_ALLOW | NS | NS;D5W | PALEXANDER | nursing request, fluid restricted/low sodium pts |
| 2018-03-06 | IV01472 | POTASSIUM PHOSPHATES 3 MMOL P/ML 50 ML VIAL | ALT2\_QTY\_PER\_ML | (blank) | 4.4 | DROGERS | per vial label |
| 2018-08-21 | IV01043 | AMPICILLIN-SULBACTAM 3 G VIAL | STR\_QTY | 2 | 3 | DROGERS | orders are written in total grams |
| 2018-08-21 | IV01453 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | STR\_QTY | 36 | 40.5 | DROGERS | orders are written in total grams (pip + tazo) |
| 2019-02-11 | IV01076 | CEFEPIME 2 G VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01078 | CEFOXITIN 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01127 | DAPTOMYCIN 500 MG VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01186 | DOBUTAMINE 12.5 MG/ML 40 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01256 | HEPARIN 1,000 UNITS/ML 30 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01272 | HYDROMORPHONE 2 MG/ML 20 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01364 | MAGNESIUM SULFATE 50% 50 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01393 | MILRINONE 1 MG/ML 50 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01394 | MORPHINE PF 25 MG/ML 20 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01431 | OXACILLIN 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01433 | PANTOPRAZOLE 40 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-11 | IV01439 | PENICILLIN G POTASSIUM 20 MU VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01441 | PENICILLIN G SODIUM 5 MU VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-11 | IV01558 | VANCOMYCIN 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01071 | CEFAZOLIN 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01095 | CEFTRIAXONE 1 G VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01251 | GENTAMICIN 40 MG/ML 20 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01392 | MICAFUNGIN 100 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-12 | IV01402 | NAFCILLIN 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-12 | IV01426 | ONDANSETRON 2 MG/ML 20 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-12 | IV01440 | PENICILLIN G POTASSIUM 5 MU VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01531 | TOBRAMYCIN 40 MG/ML 30 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-12 | IV01556 | VANCOMYCIN 1 G VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01021 | AMIKACIN 250 MG/ML 4 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01037 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01064 | CASPOFUNGIN 50 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01065 | CASPOFUNGIN 70 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01068 | CEFAZOLIN 1 G VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01085 | CEFTAZIDIME 6 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01100 | CEFTRIAXONE 10 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01105 | CEFTRIAXONE 2 G VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01132 | DEFEROXAMINE 2 G VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01218 | FAMOTIDINE 10 MG/ML 20 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01220 | FENTANYL 50 MCG/ML 50 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01243 | FOSCARNET 24 MG/ML 250 ML BTL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01250 | GANCICLOVIR 500 MG VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01259 | HEPARIN 5,000 UNITS/ML 10 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01273 | HYDROMORPHONE PF 10 MG/ML 50 ML VIAL | BUD\_REF\_D | (longer or blank) | 14 | DROGERS | 797 low risk - 14 d max refrig |
| 2019-02-13 | IV01318 | KETOROLAC 30 MG/ML 1 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01363 | MAGNESIUM SULFATE 50% 10 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01414 | OCTREOTIDE 1 MG/ML 5 ML VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-02-13 | IV01453 | PIPERACILLIN-TAZOBACTAM 40.5 G BULK VIAL | BUD\_REF\_D | (longer or blank) | 9 | DROGERS | 797 medium risk - 9 d max refrig |
| 2019-06-04 | IV01088 | CEFTAZIDIME-AVIBACTAM 2.5 G VIAL | STR\_QTY | 2 | 2.5 | DROGERS | orders are written in total grams |
| 2020-10-15 | IV01064 | CASPOFUNGIN 50 MG VIAL | VOL\_ML | 10.8 | 10 | HMURRAY | label: withdraw 10 mL; concentration 5 mg/mL |
| 2020-10-15 | IV01065 | CASPOFUNGIN 70 MG VIAL | VOL\_ML | 10.8 | 10 | HMURRAY | label: withdraw 10 mL; concentration 7 mg/mL |
| 2021-05-19 | IV01037 | AMPHOTERICIN B LIPOSOMAL 50 MG VIAL | VOL\_ML | (blank) | 12 | PALEXANDER | vendor file was blank; used diluent amount on the box |

## order\_edit\_log\_202606.csv

[Open the file](inputs/order_edit_log_202606.csv) · CSV table, 6 KB

| EDIT\_TS | USER | PATIENT\_ID | ORDER\_ID | FIELD | OLD\_VALUE | NEW\_VALUE | REASON\_CD | RX\_REF | COMMENT |
|---|---|---|---|---|---|---|---|---|---|
| 06/01/2026 09:56:38 | JMORGAN | PC-10552 | O-55188 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/01/2026 10:01:26 | CHOLLIS | PC-10800 | O-55325 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/01/2026 10:12:31 | CHOLLIS | PC-10816 | O-55343 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/01/2026 13:51:17 | JMORGAN | PC-10593 | O-55220 | RN\_AGENCY | Westside | Oleander | ADM |   |   |
| 06/01/2026 16:12:45 | CHOLLIS | PC-10803 | O-55328 | RN\_AGENCY | Westside | Oleander | ADM |   |   |
| 06/02/2026 09:42:25 | AJAMES | PC-10871 | O-55370 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/02/2026 14:17:56 | CHOLLIS | PC-10887 | O-55379 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/02/2026 14:23:29 | JMORGAN | PC-10529 | O-55176 | STOP\_DATE | 06/24/2026 | 07/08/2026 | RXC | TO-60937 | new stop date |
| 06/03/2026 08:02:47 | HMURRAY | PC-10512 | O-55165 | STOP\_DATE | 07/01/2026 | 07/15/2026 | RXC | FX-60958 | clinic visit, extend |
| 06/03/2026 10:51:40 | PALEXANDER | PC-10791 | O-55322 | STOP\_DATE | 07/03/2026 | 07/10/2026 | RXC | TO-60959 | clinic visit, extend |
| 06/03/2026 11:08:00 | HMURRAY | PC-10463 | O-55139 | DOSE | 1 | 2 | RXC | FX-60971 | incr per ID, wt 96 kg |
| 06/03/2026 16:02:37 | AJAMES | PC-10843 | O-55359 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/03/2026 16:20:16 | PALEXANDER | PC-10449 | O-55133 | DAYS\_SUPPLY | 7 | 14 | ADM |   | Ridgecrest route, every other wk |
| 06/03/2026 16:37:32 | HMURRAY | PC-10435 | O-55110 | DELIV\_ADDR | (on file) | (updated) | ADM |   | gate code added |
| 06/04/2026 08:55:34 | JMORGAN | PC-10666 | O-55243 | DOSE | 18 | 13.5 | RXC | FX-60983 | ID de-escalated |
| 06/04/2026 09:04:35 | CHOLLIS | PC-10529 | O-55176 | DELIV\_ADDR | (on file) | (updated) | ADM |   | staying w/ daughter |
| 06/04/2026 14:18:23 | HMURRAY | PC-10581 | O-55213 | DOSE | 24 | 30.5 | WKS |   | same adj as other PCN pts |
| 06/04/2026 14:36:47 | JMORGAN | PC-10420 | O-55105 | STOP\_DATE | 06/27/2026 | 07/11/2026 | RXC | FX-60970 | ext per ID |
| 06/04/2026 15:54:08 | PALEXANDER | PC-10458 | O-55135 | DAYS\_SUPPLY | 7 | 14 | ADM |   | every other wk delivery |
| 06/04/2026 16:02:01 | JMORGAN | PC-10441 | O-55115 | STOP\_DATE | 06/26/2026 | 07/03/2026 | RXC | FX-60974 | clinic visit, extend |
| 06/04/2026 16:13:06 | AJAMES | PC-10535 | O-55179 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/05/2026 08:21:50 | AJAMES | PC-10837 | O-55357 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/05/2026 11:31:39 | AJAMES | PC-10518 | O-55170 | DELIV\_WINDOW | AM | PM | ADM |   | works days |
| 06/05/2026 12:48:57 | CHOLLIS | PC-10737 | O-55282 | DELIV\_ADDR | (on file) | (updated) | ADM |   | staying w/ daughter |
| 06/05/2026 13:12:04 | PALEXANDER | PC-10685 | O-55253 | DOSE | 12 | 12.9 | ADM |   | vol |
| 06/05/2026 14:39:08 | JMORGAN | PC-10742 | O-55288 | RN\_AGENCY | Westside | Oleander | ADM |   |   |
| 06/05/2026 15:01:18 | PALEXANDER | PC-10706 | O-55270 | DAYS\_SUPPLY | 7 | 14 | ADM |   | every other wk delivery |
| 06/05/2026 15:45:58 | PALEXANDER | PC-10529 | O-55176 | DAYS\_SUPPLY | 7 | 14 | ADM |   | every other wk delivery |
| 06/05/2026 16:09:47 | PALEXANDER | PC-10772 | O-55316 | STOP\_DATE | 06/30/2026 | 07/14/2026 | RXC | FX-60989 | clinic visit, extend |
| 06/08/2026 09:14:26 | JMORGAN | PC-10544 | O-55182 | DOSE | 2 | 1 | RXC | TO-61102 | renal adj per ID clinic, CrCl 41 |
| 06/08/2026 09:49:08 | PALEXANDER | PC-10728 | O-55277 | STOP\_DATE | 07/05/2026 | 07/19/2026 | RXC | FX-61042 | ext per ID |
| 06/08/2026 10:08:30 | HMURRAY | PC-10449 | O-55133 | STOP\_DATE | 06/26/2026 | 07/03/2026 | RXC | TO-61040 | ext per ID |
| 06/08/2026 10:27:19 | AJAMES | PC-10728 | O-55277 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/08/2026 10:42:50 | HMURRAY | PC-10577 | O-55208 | DOSE | 24 | 30.5 | WKS |   | adj so draw comes out at 48 mL like the old sheet |
| 06/08/2026 11:43:45 | JMORGAN | PC-10447 | O-55128 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/08/2026 12:20:16 | JMORGAN | PC-10923 | O-55400 | MG | 12 | 6 | WKS |   | Mg draw was double, RA caught it |
| 06/08/2026 14:24:52 | AJAMES | PC-10662 | O-55240 | DELIV\_ADDR | (on file) | (updated) | ADM |   | staying w/ daughter |
| 06/08/2026 14:40:30 | HMURRAY | PC-10689 | O-55260 | DOSE | 1000 | 1250 | RXC | TO-61110 | AUC 388, incr per protocol |
| 06/08/2026 14:59:12 | JMORGAN | PC-10568 | O-55206 | DELIV\_WINDOW | AM | PM | ADM |   |   |
| 06/09/2026 09:48:41 | JMORGAN | PC-10935 | O-55406 | K | 70 | 80 | RXC | FX-61118 | K 3.3 on 6/8 labs |
| 06/09/2026 10:03:13 | PALEXANDER | PC-10692 | O-55265 | DOSE | 1500 | 1250 | RXC | TO-61121 | trough 22.4 |
| 06/09/2026 15:28:52 | PALEXANDER | PC-10460 | O-55136 | DAYS\_SUPPLY | 7 | 14 | ADM |   | every other wk delivery |
| 06/10/2026 11:33:47 | HMURRAY | PC-10614 | O-55227 | DOSE | 3 | 2.5 | WKS |   | back to one vial per dose |
| 06/10/2026 11:35:19 | AJAMES | PC-10481 | O-55150 | LINE\_TYPE | PICC SL | PICC DL | ADM |   |   |
| 06/10/2026 13:29:45 | JMORGAN | PC-10939 | O-55410 | NACL | 50 | 40 | RXC | FX-61139 | edema |
| 06/10/2026 14:25:20 | JMORGAN | PC-10906 | O-55386 | DELIV\_ADDR | (on file) | (updated) | ADM |   | staying w/ daughter |
| 06/10/2026 15:21:51 | AJAMES | PC-10750 | O-55292 | DELIV\_WINDOW | AM | PM | ADM |   | works days |
| 06/10/2026 15:36:09 | PALEXANDER | PC-10831 | O-55351 | DAYS\_SUPPLY | 7 | 14 | ADM |   | every other wk delivery |
| 06/10/2026 15:51:41 | PALEXANDER | PC-10535 | O-55179 | DOSE | 2 | 2.5 | ADM |   |   |
| 06/11/2026 09:27:57 | JMORGAN | PC-10581 | O-55213 | DOSE | 30.5 | 22.9 | RXC | TO-61147 | TO 6/11 decr to 18 MU/24h, SCr up (CrCl 38). kept factor |
| 06/11/2026 13:12:47 | JMORGAN | PC-10880 | O-55375 | DELIV\_ADDR | (on file) | (updated) | ADM |   |   |
| 06/11/2026 14:35:27 | AJAMES | PC-10548 | O-55183 | DELIV\_WINDOW | AM | PM | ADM |   | works days |
| 06/11/2026 15:07:29 | HMURRAY | PC-10577 | O-55208 | LAB\_SCHED | Mon | Thu | RXC | FX-61087 | weekly CBC/CMP |
| 06/11/2026 16:05:05 | AJAMES | PC-10689 | O-55260 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/11/2026 16:05:21 | JMORGAN | PC-10566 | O-55200 | DOSE | 6 | 6.9 | DATA |   | corr |
| 06/12/2026 13:32:35 | AJAMES | PC-10485 | O-55153 | PHONE | (on file) | (updated) | ADM |   |   |
| 06/15/2026 08:03:06 | HMURRAY | PC-10717 | O-55272 | STOP\_DATE | 07/15/2026 | 07/22/2026 | RXC | TO-61157 | new stop date |
| 06/15/2026 09:13:36 | AJAMES | PC-10614 | O-55227 | DELIV\_ADDR | (on file) | (updated) | ADM |   | staying w/ daughter |
| 06/15/2026 11:30:44 | PALEXANDER | PC-10888 | O-55380 | LAB\_SCHED | Mon | Thu | RXC | FX-61155 | weekly CBC/CMP |

… (8 more rows in the original file)

## worksheet\_log\_202606.csv

[Open the file](inputs/worksheet_log_202606.csv) · CSV table, 62 KB

| WS\_NO | LINE | BATCH\_DATE | PRINT\_TS | PATIENT\_ID | ORDER\_ID | ITEM\_ID | ITEM\_LOT | QTY\_PER\_UNIT | QTY\_UNIT | CALC\_VOL\_ML | USED\_VOL\_ML | UNITS\_MADE | FIRST\_USE | LAST\_USE | LABEL\_BUD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88212 | 1 | 06/01/2026 | 05/29/2026 16:11 | PC-10420 | O-55105 | IV01100 | E56993 | 2 | G | 20.0 | 20.0 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88213 | 1 | 06/01/2026 | 06/01/2026 05:24 | PC-10447 | O-55128 | IV01100 | E56993 | 1 | G | 9.5 | 9.5 | 7 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88214 | 1 | 06/01/2026 | 06/01/2026 05:30 | PC-10478 | O-55146 | IV01071 | A71030 | 2 | G | 9.0 | 9.0 | 21 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88215 | 1 | 06/01/2026 | 05/29/2026 16:09 | PC-10522 | O-55172 | IV01071 | A71030 | 2 | G | 20.0 | 20.0 | 21 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88216 | 1 | 06/01/2026 | 06/01/2026 05:38 | PC-10529 | O-55176 | IV01071 | A71030 | 2 | G | 9.0 | 9.0 | 21 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88218 | 1 | 06/01/2026 | 06/01/2026 05:39 | PC-10548 | O-55183 | IV01076 | D95062 | 2 | G | 10.0 | 10.0 | 21 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88219 | 1 | 06/01/2026 | 06/01/2026 05:39 | PC-10568 | O-55206 | IV01085 | A30558 | 6 | G | 26.0 | 26.0 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88220 | 1 | 06/01/2026 | 05/29/2026 16:23 | PC-10587 | O-55218 | IV01439 | B58731 | 24 | MU | 48.0 | 48.0 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88221 | 1 | 06/01/2026 | 06/01/2026 05:19 | PC-10614 | O-55227 | IV01043 | H42318 | 3 | G | 9.6 | 9.6 | 12 | 06/01/2026 | 06/03/2026 | 06/04/2026 |
| 88222 | 1 | 06/01/2026 | 06/01/2026 05:33 | PC-10623 | O-55232 | IV01043 | H42318 | 3 | G | 9.6 | 9.6 | 12 | 06/01/2026 | 06/03/2026 | 06/04/2026 |
| 88223 | 1 | 06/01/2026 | 06/01/2026 05:40 | PC-10636 | O-55234 | IV01453 | G81271 | 13.5 | G | 57.0 | 57.0 | 7 | 06/03/2026 | 06/09/2026 | 06/29/2026 |
| 88224 | 1 | 06/01/2026 | 06/01/2026 05:29 | PC-10676 | O-55250 | IV01402 | B85227 | 12 | G | 111.6 | 111.6 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88226 | 1 | 06/01/2026 | 06/01/2026 05:33 | PC-10685 | O-55253 | IV01431 | D11718 | 12 | G | 111.6 | 111.6 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88228 | 1 | 06/01/2026 | 06/01/2026 05:29 | PC-10687 | O-55257 | IV01558 | D63497 | 1250 | MG | 11.9 | 11.9 | 14 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88229 | 1 | 06/01/2026 | 06/01/2026 05:35 | PC-10706 | O-55270 | IV01558 | D63497 | 1000 | MG | 9.5 | 9.5 | 14 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88230 | 1 | 06/01/2026 | 06/01/2026 05:31 | PC-10756 | O-55300 | IV01392 | E33865 | 150 | MG | 7.5 | 7.5 | 7 | 06/03/2026 | 06/09/2026 | 06/15/2026 |
| 88231 | 1 | 06/01/2026 | 06/01/2026 05:38 | PC-10772 | O-55316 | IV01273 | G30919 | 24 | MG | 2.4 | 2.4 | 7 | 06/03/2026 | 06/09/2026 | 07/01/2026 |
| 88232 | 1 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01028 | B28188 | 80 | G | 533.3 | 533.3 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 2 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01176 | H26606 | 250 | G | 357.1 | 357.1 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 3 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01351 | C10232 | 50 | G | 250.0 | 250.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 4 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01506 | A37453 | 60 | MEQ | 15.0 | 15.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 5 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01479 | D31739 | 40 | MEQ | 20.0 | 20.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 6 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01472 | C47919 | 24 | MMOL P | 8.0 | 8.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 7 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01465 | F36068 | 22.4 | MEQ | 11.2 | 11.2 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 8 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01059 | D33811 | 12 | MEQ | 51.6 | 51.6 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 9 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01364 | D60229 | 12 | MEQ | 5.9 | 5.9 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 10 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01543 | E12827 | 1 | ML | 1.0 | 1.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88232 | 11 | 06/01/2026 | 06/01/2026 05:15 | PC-10918 | O-55396 | IV01516 | F64382 | 346.9 | ML QS | 346.9 | 346.9 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 1 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01028 | B28188 | 100 | G | 666.7 | 666.7 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 2 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01176 | H26606 | 300 | G | 428.6 | 428.6 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 3 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01351 | C10232 | 50 | G | 250.0 | 250.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 4 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01506 | A37453 | 80 | MEQ | 20.0 | 20.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 5 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01479 | D31739 | 30 | MEQ | 15.0 | 15.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 6 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01472 | C47919 | 20 | MMOL P | 6.7 | 6.7 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 7 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01465 | F36068 | 40.5 | MEQ | 20.3 | 20.3 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 8 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01059 | D33811 | 10 | MEQ | 21.5 | 21.5 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 9 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01364 | D60229 | 16 | MEQ | 3.9 | 3.9 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 10 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01543 | E12827 | 1 | ML | 1.0 | 1.0 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88233 | 11 | 06/01/2026 | 05/29/2026 16:15 | PC-10920 | O-55398 | IV01516 | F64382 | 566.3 | ML QS | 566.3 | 566.3 | 7 | 06/03/2026 | 06/09/2026 | 06/10/2026 |
| 88235 | 1 | 06/02/2026 | 06/02/2026 04:13 | PC-10429 | O-55107 | IV01100 | E56993 | 2 | G | 19.0 | 19.0 | 7 | 06/04/2026 | 06/10/2026 | 07/02/2026 |
| 88236 | 1 | 06/02/2026 | 06/02/2026 04:10 | PC-10479 | O-55147 | IV01071 | A71030 | 2 | G | 9.0 | 9.0 | 21 | 06/04/2026 | 06/10/2026 | 07/02/2026 |
| 88237 | 1 | 06/02/2026 | 06/02/2026 04:06 | PC-10481 | O-55150 | IV01071 | A71030 | 2 | G | 9.0 | 9.0 | 21 | 06/04/2026 | 06/10/2026 | 07/02/2026 |
| 88238 | 1 | 06/02/2026 | 06/02/2026 04:05 | PC-10544 | O-55182 | IV01076 | D95062 | 2 | G | 10.0 | 10.0 | 14 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88239 | 1 | 06/02/2026 | 06/02/2026 04:03 | PC-10596 | O-55223 | IV01439 | B58731 | 18 | MU | 28.4 | 28.4 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88241 | 1 | 06/02/2026 | 06/02/2026 04:00 | PC-10645 | O-55235 | IV01453 | G81271 | 13.5 | G | 57.0 | 57.0 | 7 | 06/04/2026 | 06/10/2026 | 06/30/2026 |
| 88242 | 1 | 06/02/2026 | 06/02/2026 04:07 | PC-10686 | O-55256 | IV01431 | D11718 | 12 | G | 111.6 | 111.6 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88243 | 1 | 06/02/2026 | 06/02/2026 04:05 | PC-10689 | O-55260 | IV01558 | D63497 | 1000 | MG | 9.5 | 9.5 | 14 | 06/04/2026 | 06/10/2026 | 07/02/2026 |
| 88244 | 1 | 06/02/2026 | 06/02/2026 04:08 | PC-10722 | O-55276 | IV01064 | C29097 | 50 | MG | 10.8 | 10.8 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88245 | 1 | 06/02/2026 | 06/02/2026 04:04 | PC-10744 | O-55289 | IV01127 | E18537 | 600 | MG | 12.0 | 12.0 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88246 | 1 | 06/02/2026 | 06/02/2026 04:02 | PC-10751 | O-55295 | IV01392 | E33865 | 100 | MG | 5.0 | 5.0 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88248 | 1 | 06/02/2026 | 06/02/2026 04:13 | PC-10767 | O-55310 | IV01393 | F49499 | 60 | MG | 60.0 | 60.0 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88249 | 1 | 06/02/2026 | 06/02/2026 04:09 | PC-10788 | O-55321 | IV01364 | D60229 | 2 | G | 4.0 | 4.0 | 7 | 06/04/2026 | 06/10/2026 | 06/16/2026 |
| 88250 | 1 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01028 | B28188 | 85 | G | 566.7 | 566.7 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 2 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01176 | H26606 | 240 | G | 342.9 | 342.9 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 3 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01351 | C10232 | 45 | G | 225.0 | 225.0 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 4 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01506 | A37453 | 70 | MEQ | 17.5 | 17.5 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 5 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01479 | D31739 | 30 | MEQ | 15.0 | 15.0 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 6 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01472 | C47919 | 18 | MMOL P | 6.0 | 6.0 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |
| 88250 | 7 | 06/02/2026 | 06/02/2026 04:08 | PC-10923 | O-55400 | IV01465 | F36068 | 31.8 | MEQ | 15.9 | 15.9 | 7 | 06/04/2026 | 06/10/2026 | 06/11/2026 |

… (372 more rows and more columns in the original file)
