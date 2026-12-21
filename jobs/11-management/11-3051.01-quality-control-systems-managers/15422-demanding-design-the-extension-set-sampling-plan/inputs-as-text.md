# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Exhibit\_B\_sampling\_requirements.pdf

[Open the file](inputs/01_Exhibit_B_sampling_requirements.pdf) · PDF, 4 KB

```
Ardmere Infusion Therapies, Inc.   QA-2211 Exhibit B, Revision 3
Page 1
Quality Agreement QA-2211, Exhibit B
Sampling requirements for contract-manufactured sterile devices
Between Ardmere Infusion Therapies, Inc., Fort Worth, Texas (Ardmere) and Robledo Medical Manufacturing, Inc.,
Las Cruces, New Mexico (Robledo).
Revision 3, signed November 30, 2026. Applies to AIT-4107 lots bonded on or after January 11, 2027.
B.1 Characteristic classes
Class
Meaning
AIT-4107 characteristics
A
Failure could cause serious harm to the
patient
Bond strength; set leakage; pouch seal strength; pouch seal
integrity; sterility
B
Failure could stop the device working as
intended
Luer taper OD; flow
C
Appearance, convenience or count
Tube length; print quality; carton count; cosmetic marks
B.2 Protection required
For every lot accepted, the sampling and its accept rule shall show with 95 percent confidence that at least 99
percent of units conform for each Class A characteristic, and at least 95 percent for each Class B characteristic.
Class C characteristics may be sampled or controlled by any recognized method. The sterility requirement is a
sterility assurance level of 10-6.
Robledo shall also state the chance that the plan will reject a lot made at the demonstrated process level. Ardmere
expects this to be no more than 5 percent for each characteristic. Frequent rejection of good lots interrupts supply
and is not an acceptable operating state.
B.3 What counts as a lot
The figures in B.2 apply to product made under essentially the same conditions. Where product comes from more
than one machine, cavity, nest or die position, or where conditions change during the run, Robledo shall show that
the sources are alike before results are combined. Where they are not alike, the figures apply to each.
B.4 Units used in testing
Ardmere will credit up to 200 sets per lot consumed or made unsaleable by testing. This is a ceiling for planning
purposes and covers sets pulled, sets from pouches opened for test, and sets sent to outside laboratories. Sets
drawn for the quarterly sterilization dose audit are credited separately. Non-destructive checks do not count.
B.5 Failed samples
The plan shall state, for each sampling point, what product is held when a sample fails and who may release it. A
failed sample shall not be replaced by a second sample without a documented assignable cause.
B.6 Changes
A change to a process setting, process interval or release test for AIT-4107 requires Ardmere’s written agreement
before the first lot is shipped under it. Ardmere will answer a complete request within ten business days.
For Ardmere: Kathleen Rodriguez, Director, Supplier Quality     November 30, 2026
For Robledo: Delia Grant, Quality Systems Manager     November 30, 2026
```

## 02\_DS-4107\_device\_specification.pdf

[Open the file](inputs/02_DS-4107_device_specification.pdf) · PDF, 4 KB

```
DS-4107 Revision F   AIT-4107 extension set, 7 inch
Page 1
DS-4107 Device specification
AIT-4107, extension set, 7 inch, male luer lock to female luer, sterile, single use
Owner: Ardmere Infusion Therapies, Inc. Revision F, June 22, 2026 Made by: Robledo Medical Manufacturing, Inc.
Male luer lock (molded, PC)
PVC tube
Female luer (purchased)
Joint M
Joint F
178 ± 4 mm tube length
No.
Characteristic
Requirement
Method note
1
Bond strength, joints M and
F
35 N peak force, minimum
Pull set end to end at 300 mm/min. Record the peak
and the joint that fails. Cure 24 h minimum before
pulling. Destroys the set.
2
Leakage
0.50 sccm maximum at 200
kPa air
Pressure decay. Test after cure.
3
Pouch seal strength
1.50 N per 15 mm width,
minimum
Strip from each of four sides. Report the weakest
strip as the pouch result. Destroys the pouch; the
set may not be returned to stock.
4
Pouch seal integrity
No channel, void or open area
across the seal
Visual at inspection light, 10x. Dye test settles
doubtful cases.
5
Luer taper OD at gauge
plane
4.000 ± 0.030 mm
Air gauge, at least 4 h after molding.
6
Flow
Free flow of water at 1 m head
Verified by air flow at leak test.
7
Tube length
178 ± 4 mm
Rule gauge.
8
Sterility
SAL 10-6
Gamma, 25 kGy minimum. See sterilization
summary.
9
Pouch print
Legible lot, date, UDI
In-line camera.
Notes. 1. Lot size is 19,200 sets. 2. Bond strength and seal strength at the limits above were confirmed on sets
irradiated to 50 kGy and aged to three years; results before and after gamma did not differ, and either may be used.
3. Seal strength and bond strength results follow a normal distribution within a machine or die position.
```

## 03\_PF-4107\_process\_flow\_PFMEA\_complaints.xlsx

[Open the file](inputs/03_PF-4107_process_flow_PFMEA_complaints.xlsx) · Excel workbook, 10 KB

**Sheet: Flow**

| PF-4107 Process flow, AIT-4107 extension set |   |   |   |   |
|---|---|---|---|---|
| Revision C, August 3, 2026.   Lot size 19,200 sets |   |   |   |   |
| Op | Step | How it is done | Present control | Notes |
| 10 | Receive and release components | PC resin, PVC tubing (cut-length coils), female luer, film, coated web, solvent | Supplier certificates, ID check | - |
| 20 | Dry PC resin | 4 h at 120 °C, moisture meter at hopper | Dryer interlock stops press above 0.02 percent | - |
| 30 | Mold male luer lock | Press IM-04, mold T-316, 16 cavities, 30 s cycle. Parts drop into one tote. About 10 h per lot | See QCP-117 | Molded the day before bonding |
| 40 | Cut tubing | Servo cutter, 178 mm nominal | See QCP-117 | - |
| 50 | Solvent bond male and female ends | Bonders A and B in parallel, six-nest dial each, 600 sets/h each, 9,600 sets each per lot. Two shifts | See QCP-117 | Totes are tagged with bonder and 30-minute window |
| 60 | Cure | Rack, 24 h minimum at room temperature | Rack timer card | Totes stay separate by bonder |
| 70 | Leak test | Pressure decay, 100 percent, tester LT-3 with four stations, 16 h per lot | Automatic reject, reject bin locked | Runs ahead of pouching; tested sets are held in totes for at least 4 h |
| 80 | Form, load and seal pouch | FS-2, eight pouches per cycle. Pouch printed with lot, time and die position | 100 percent visual by operators; see QCP-117 | Line can be cycled without sets loaded. Sets from pouches rejected before sterilization may be re-pouched once |
| 90 | Label and UDI verify | In-line camera, 100 percent | Camera stops line on mismatch | - |
| 100 | Carton and case | 50 per carton, 8 cartons per case | Check weigher | - |
| 110 | Hold for shipment to sterilizer | Pallets staged, 1 to 4 days | - | Last point at which product can be reworked or sorted |
| 120 | Gamma sterilization | Contract sterilizer, 25 kGy minimum | Dosimeters with each load | - |
| 130 | Final release | Record review, certificate of conformance | See QCP-117 | - |

**Sheet: PFMEA**

| PFMEA-4107 Process failure modes and effects |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Revision B, November 9, 2026. Sorted by RPN.   Team: R. Friedman, S. Wheeler, J. Bergstrom |   |   |   |   |   |   |   |   |
| Occurrence scores for Ops 30, 50 and 80 are taken from in-process QC results. |   |   |   |   |   |   |   |   |
| Op | Step | Failure | Effect | S | O | D | RPN | Present control |
| 40 | Cut tubing | Length outside 178 ± 4 mm | Set slightly long or short | 3 | 6 | 7 | 126 | 5 per hour |
| 100 | Carton and case | Carton count short | Customer inconvenience | 3 | 6 | 6 | 108 | Check weigher, 5 cartons per lot |
| 90 | Label | Print light or smeared | Hard to read | 5 | 5 | 4 | 100 | Camera |
| 100 | Carton and case | Case label on wrong face | Receiving delay | 2 | 6 | 8 | 96 | None |
| 30 | Mold luer | Splay or flow mark | Cosmetic | 3 | 6 | 5 | 90 | Visual with dimensional check |
| 30 | Mold luer | Taper OD out of limits | Loose or leaking connection | 8 | 2 | 5 | 80 | 5 per hour from tote |
| 80 | Seal pouch | Strip too weak, seal opens in shipping | Loss of sterile barrier | 9 | 2 | 4 | 72 | 5 pouches per hour |
| 80 | Seal pouch | Channel or void in seal | Loss of sterile barrier | 9 | 2 | 4 | 72 | 100 percent visual |
| 10 | Receive | Wrong film lot issued | Seal may not form | 7 | 2 | 5 | 70 | ID check |
| 50 | Solvent bond | Joint pulls apart | Blood loss or air entry | 10 | 1 | 6 | 60 | 5 per bonder at start of shift |
| 70 | Leak test | Leaking set passed | Leak, air entry | 9 | 2 | 3 | 54 | Start-up challenge |
| 10 | Receive | Tubing OD out of limits | Poor joint | 7 | 2 | 3 | 42 | Supplier certificate, ID check |
| 50 | Solvent bond | Excess solvent closes bore | No flow | 8 | 1 | 5 | 40 | Flow check at leak test |
| 60 | Cure | Short cure | Weak joint | 9 | 1 | 4 | 36 | Timer card |
| 120 | Sterilize | Dose below minimum | Non-sterile product | 10 | 1 | 3 | 30 | Dosimeters, sterility test |
| 20 | Dry resin | Wet resin | Brittle luer | 7 | 1 | 4 | 28 | Dryer interlock |
| 110 | Hold | Pallet mix-up | Unsterilized product shipped | 10 | 1 | 2 | 20 | Segregated cage, indicator dots |

**Sheet: Complaints**

| Complaints received, AIT-4107, August to December 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: complaint file, Sharon Wheeler. Returned units confirmed by QC. |   |   |   |   |   |
| No. | Received | Lot | Description | Trace information | Action |
| C-26-118 | 2026-10-06 | RM26-0618 | Pouch found open at one corner | Pouch 11:42:15, position 3 | Replaced |
| C-26-121 | 2026-10-15 | RM26-0622 | Male luer separated from tube during priming | Tote card: Bonder B, 13:00 to 13:30 | Replaced |
| C-26-126 | 2026-10-27 | RM26-0625 | Carton held 49 sets | - | Credit |
| C-26-131 | 2026-11-03 | RM26-0629 | Female luer came off tube | Tote card: Bonder B, 21:00 to 21:30 | Replaced |
| C-26-133 | 2026-11-06 | RM26-0631 | Lot number faint on pouch | - | Closed |
| C-26-139 | 2026-11-19 | RM26-0636 | Male luer separated from tube | Tote card: Bonder B, 20:30 to 21:00 | Replaced |
| C-26-144 | 2026-12-04 | RM26-0646 | Visible gap in bottom seal, two pouches, found at Ardmere receiving | 11:23:31, position 5 and 2 | Replaced |

## 04\_QCP-117\_present\_sampling\_plan\_and\_lab\_time.xlsx

[Open the file](inputs/04_QCP-117_present_sampling_plan_and_lab_time.xlsx) · Excel workbook, 9 KB

**Sheet: Present plan**

| QCP-117 In-process and final sampling, AIT-4107 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Revision D, effective August 10, 2026.  Owner: Quality Systems.  Hours are QC technician hours per lot of 19,200. |   |   |   |   |   |   |   |   |
| Op | Check | Sample | Per lot | Equipment | Minutes each | Hours per lot | Accept | If it fails |
| 30 | Taper OD | 5 luers each hour from the tote, random | 50 pcs | Air gauge AG-07 | 1.5 | 1.25 | Average and range chart | Hold tote |
| 40 | Tube length | 5 pieces each hour | 80 pcs | Rule gauge | 0.5 | 0.67 | All within 178 ± 4 mm | Adjust cutter |
| 50 | Bond pull, end to end | 5 consecutive sets per bonder, within the first hour of each shift | 20 sets | TT-01, after 24 h cure | 1.5 | 0.5 | All 35 N or higher | Hold shift output |
| 70 | Leak tester challenge | Master leak LM-02 on all four stations, start of first shift | 4 tests | LT-3 |   | 0.17 | All four reject | Call maintenance |
| 80 | Seal strength | 5 pouches each hour, die positions 1 to 5. Take only after the line has been in steady running for 10 minutes | 60 pouches | TT-01 | 2.5 | 2.5 | All 1.50 N/15 mm or higher | Hold last hour |
| 100 | Carton count | 5 cartons | 5 cartons | Count | 6 | 0.5 | 50 each | Recount lot |
| 110 | Finished set audit | 315 from packed cases, ANSI/ASQ Z1.4 General Level II, AQL 0.65, accept 5, reject 6. Visual, length and luer gauge | 315 sets | Bench | 0.8333 | 4.38 | 5 or fewer defective | Sort lot |
| 130 | Product sterility test | 20 sets from each lot after gamma | 20 sets | Contract laboratory, 14 days |   | 0.25 | No growth | Hold lot |
| - | Lot record review | Each lot | - | - |   | 0.75 | Complete | - |
| Total |   |   |   |   |   | 10.97 |   |   |

**Sheet: Lab time**

| QC laboratory time and standards, AIT-4107 |   |   |   |
|---|---|---|---|
| Prepared by Sharon Wheeler, QC Laboratory, December 4, 2026. Applies to lots from January 11, 2027. No added staff or testers are budgeted. |   |   |   |
| TT-01 time is also technician time. |   |   |   |
| Item | Value | Unit | Note |
| QC technician time available per lot | 12 | hours | Two technicians across the lot, after breaks, training and other products |
| Tensile tester TT-01 time available per lot | 7 | hours | One tester. The rest of its time is committed to other customers through June 2027 |
| Bond pull, end to end | 1.5 | min per set | Includes loading and recording |
| Seal strength | 2.5 | min per pouch | Includes cutting strips from all four sides |
| Seal visual at inspection light | 12 | sec per pouch | Non-destructive. Time used in MSA-26-019 |
| Taper OD, air gauge | 1.5 | min per luer | Non-destructive |
| Leak tester challenge | 10 | min each | One master leak on all four stations in turn |
| Tube length | 0.5 | min per piece | Non-destructive |
| Lot record review | 0.75 | hours per lot |   |

**Sheet: Equipment**

| Equipment available to QC for AIT-4107 |   |   |   |
|---|---|---|---|
| Calibration list, December 4, 2026 |   |   |   |
| ID | Description | Calibrated | Due |
| TT-01 | Tensile tester, 100 N cell | 2026-07-14 | 2027-07 |
| AG-07 | Air gauge, taper OD | 2026-10-05 | 2027-04 |
| LT-3 | Pressure decay leak tester, four stations, reject set point 0.50 sccm | 2026-09-21 | 2027-03 |
| LM-01 | Master leak, 0.55 sccm at 200 kPa | 2026-09-21 | 2027-09 |
| LM-02 | Master leak, 5.0 sccm at 200 kPa | 2026-09-21 | 2027-09 |
| IL-02 | Seal inspection light, 10x | 2026-06-30 | 2027-06 |

## 05\_bond\_pull\_log\_Aug-Nov\_2026.csv

[Open the file](inputs/05_bond_pull_log_Aug-Nov_2026.csv) · CSV table, 53 KB

| lot | date\_bonded | shift | bonder | nest | time\_taken | date\_pulled | peak\_force\_N | joint\_failed | tech | remark |
|---|---|---|---|---|---|---|---|---|---|---|
| RM26-0612 | 2026-08-17 | Day | A | 1 | 06:40 | 2026-08-18 | 47.4 | F | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | A | 2 | 06:40 | 2026-08-18 | 59.6 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | A | 3 | 06:40 | 2026-08-18 | 56.9 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | A | 4 | 06:40 | 2026-08-18 | 53.3 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | A | 5 | 06:40 | 2026-08-18 | 49.8 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | B | 5 | 06:27 | 2026-08-18 | 55.1 | F | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | B | 6 | 06:27 | 2026-08-18 | 53.4 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | B | 1 | 06:27 | 2026-08-18 | 51.5 | M | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | B | 2 | 06:27 | 2026-08-18 | 55.5 | F | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Day | B | 3 | 06:27 | 2026-08-18 | 51.0 | F | C. Chavez |   |
| RM26-0612 | 2026-08-17 | Swing | A | 1 | 14:34 | 2026-08-18 | 52.3 | M | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | A | 2 | 14:34 | 2026-08-18 | 57.0 | M | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | A | 3 | 14:34 | 2026-08-18 | 53.5 | F | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | A | 4 | 14:34 | 2026-08-18 | 57.0 | F | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | A | 5 | 14:34 | 2026-08-18 | 53.8 | F | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | B | 3 | 14:30 | 2026-08-18 | 52.3 | M | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | B | 4 | 14:30 | 2026-08-18 | 56.6 | M | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | B | 5 | 14:30 | 2026-08-18 | 51.5 | M | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | B | 6 | 14:30 | 2026-08-18 | 50.8 | F | L. Stephens |   |
| RM26-0612 | 2026-08-17 | Swing | B | 1 | 14:30 | 2026-08-18 | 51.9 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Day | A | 2 | 06:36 | 2026-08-20 | 61.8 | F | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | A | 3 | 06:36 | 2026-08-20 | 57.4 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | A | 4 | 06:36 | 2026-08-20 | 52.0 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | A | 5 | 06:36 | 2026-08-20 | 55.0 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | A | 6 | 06:36 | 2026-08-20 | 50.6 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | B | 4 | 06:43 | 2026-08-20 | 57.8 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | B | 5 | 06:43 | 2026-08-20 | 51.3 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | B | 6 | 06:43 | 2026-08-20 | 53.0 | F | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | B | 1 | 06:43 | 2026-08-20 | 47.0 | M | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Day | B | 2 | 06:43 | 2026-08-20 | 55.7 | F | C. Chavez |   |
| RM26-0613 | 2026-08-19 | Swing | A | 6 | 14:19 | 2026-08-20 | 61.8 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | A | 1 | 14:19 | 2026-08-20 | 52.5 | F | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | A | 2 | 14:19 | 2026-08-20 | 51.4 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | A | 3 | 14:19 | 2026-08-20 | 53.5 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | A | 4 | 14:19 | 2026-08-20 | 53.5 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | B | 3 | 14:25 | 2026-08-20 | 47.1 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | B | 4 | 14:25 | 2026-08-20 | 52.1 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | B | 5 | 14:25 | 2026-08-20 | 58.5 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | B | 6 | 14:25 | 2026-08-20 | 60.8 | M | L. Stephens |   |
| RM26-0613 | 2026-08-19 | Swing | B | 1 | 14:25 | 2026-08-20 | 48.8 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Day | A | 5 | 06:22 | 2026-08-24 | 59.1 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | A | 6 | 06:22 | 2026-08-24 | 47.5 | M | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | A | 1 | 06:22 | 2026-08-24 | 57.1 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | A | 2 | 06:22 | 2026-08-24 | 56.9 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | A | 3 | 06:22 | 2026-08-24 | 53.8 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | B | 5 | 06:39 | 2026-08-24 | 55.4 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | B | 6 | 06:39 | 2026-08-24 | 57.6 | M | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | B | 1 | 06:39 | 2026-08-24 | 49.2 | M | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | B | 2 | 06:39 | 2026-08-24 | 58.3 | M | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Day | B | 3 | 06:39 | 2026-08-24 | 52.2 | F | C. Chavez |   |
| RM26-0614 | 2026-08-21 | Swing | A | 3 | 14:26 | 2026-08-24 | 56.2 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | A | 4 | 14:26 | 2026-08-24 | 48.9 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | A | 5 | 14:26 | 2026-08-24 | 58.9 | F | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | A | 6 | 14:26 | 2026-08-24 | 53.4 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | A | 1 | 14:26 | 2026-08-24 | 59.2 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | B | 6 | 14:41 | 2026-08-24 | 51.5 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | B | 1 | 14:41 | 2026-08-24 | 56.9 | M | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | B | 2 | 14:41 | 2026-08-24 | 51.5 | F | L. Stephens |   |
| RM26-0614 | 2026-08-21 | Swing | B | 3 | 14:41 | 2026-08-24 | 53.6 | M | L. Stephens |   |

… (741 more rows in the original file)

## 06\_solvent\_bath\_log\_Aug-Nov\_2026.csv

[Open the file](inputs/06_solvent_bath_log_Aug-Nov_2026.csv) · CSV table, 7 KB

| date | shift | bonder | bath\_filled | bath\_dumped | solvent\_lot | fill\_mL | operator | remark |
|---|---|---|---|---|---|---|---|---|
| 2026-08-17 | Day | A | 05:54 | 13:52 | SB-2611 | 396 | tm |   |
| 2026-08-17 | Day | B | 05:54 | 13:55 | SB-2611 | 398 | jq |   |
| 2026-08-17 | Swing | A | 14:03 | 21:54 | SB-2611 | 402 | rb |   |
| 2026-08-17 | Swing | B | 13:51 | 21:49 | SB-2611 | 401 | jq |   |
| 2026-08-19 | Day | A | 05:42 | 13:51 | SB-2611 | 399 | tm |   |
| 2026-08-19 | Day | B | 05:40 | 13:51 | SB-2611 | 402 | rb |   |
| 2026-08-19 | Swing | A | 13:57 | 21:53 | SB-2611 | 396 | dv |   |
| 2026-08-19 | Swing | B | 13:58 | 21:50 | SB-2611 | 404 | jq |   |
| 2026-08-21 | Day | A | 05:47 | 13:54 | SB-2611 | 404 | jq |   |
| 2026-08-21 | Day | B | 05:40 | 13:51 | SB-2611 | 402 | jq |   |
| 2026-08-21 | Swing | A | 13:52 | 21:55 | SB-2611 | 398 | tm |   |
| 2026-08-21 | Swing | B | 13:58 | 21:53 | SB-2611 | 397 | jq |   |
| 2026-08-24 | Day | A | 05:49 | 13:57 | SB-2611 | 398 | dv |   |
| 2026-08-24 | Day | B | 05:41 | 13:48 | SB-2611 | 395 | dv |   |
| 2026-08-24 | Swing | A | 13:53 | 21:52 | SB-2611 | 396 | dv |   |
| 2026-08-24 | Swing | B | 13:52 | 21:53 | SB-2611 | 398 | jq |   |
| 2026-08-26 | Day | A | 05:46 | 13:57 | SB-2611 | 404 | jq |   |
| 2026-08-26 | Day | B | 05:42 | 13:57 | SB-2611 | 399 | tm | dial stopped 4 min for tube feed jam |
| 2026-08-26 | Swing | A | 14:02 | 21:49 | SB-2611 | 404 | tm |   |
| 2026-08-26 | Swing | B | 13:54 | 21:56 | SB-2611 | 405 | jq |   |
| 2026-08-28 | Day | A | 05:41 | 13:48 | SB-2611 | 402 | tm |   |
| 2026-08-28 | Day | B | 05:47 | 13:57 | SB-2611 | 395 | dv |   |
| 2026-08-28 | Swing | A | 13:50 | 21:48 | SB-2611 | 405 | tm |   |
| 2026-08-28 | Swing | B | 14:02 | 21:48 | SB-2611 | 401 | dv |   |
| 2026-08-31 | Day | A | 05:48 | 13:49 | SB-2612 | 404 | jq |   |
| 2026-08-31 | Day | B | 05:51 | 13:55 | SB-2612 | 398 | dv |   |
| 2026-08-31 | Swing | A | 13:59 | 21:53 | SB-2612 | 397 | jq |   |
| 2026-08-31 | Swing | B | 13:56 | 21:55 | SB-2612 | 398 | jq |   |
| 2026-09-02 | Day | A | 05:53 | 13:52 | SB-2612 | 399 | jq |   |
| 2026-09-02 | Day | B | 05:49 | 13:52 | SB-2612 | 400 | rb |   |
| 2026-09-02 | Swing | A | 13:49 | 21:54 | SB-2612 | 400 | dv |   |
| 2026-09-02 | Swing | B | 13:48 | 21:55 | SB-2612 | 401 | dv |   |
| 2026-09-04 | Day | A | 05:43 | 13:49 | SB-2612 | 396 | jq |   |
| 2026-09-04 | Day | B | 05:51 | 13:57 | SB-2612 | 399 | tm |   |
| 2026-09-04 | Swing | A | 13:59 | 21:50 | SB-2612 | 399 | dv |   |
| 2026-09-04 | Swing | B | 13:58 | 21:56 | SB-2612 | 395 | jq |   |
| 2026-09-09 | Day | A | 05:49 | 13:50 | SB-2612 | 404 | tm |   |
| 2026-09-09 | Day | B | 05:51 | 13:54 | SB-2612 | 403 | jq |   |
| 2026-09-09 | Swing | A | 13:55 | 21:51 | SB-2612 | 395 | rb |   |
| 2026-09-09 | Swing | B | 13:50 | 21:53 | SB-2612 | 404 | tm |   |
| 2026-09-11 | Day | A | 05:44 | 13:56 | SB-2612 | 395 | dv |   |
| 2026-09-11 | Day | B | 05:45 | 13:57 | SB-2612 | 396 | dv |   |
| 2026-09-11 | Swing | A | 13:48 | 21:49 | SB-2612 | 397 | rb |   |
| 2026-09-11 | Swing | B | 13:53 | 21:57 | SB-2612 | 396 | jq |   |
| 2026-09-14 | Day | A | 05:48 | 13:49 | SB-2613 | 397 | dv |   |
| 2026-09-14 | Day | B | 05:42 | 13:49 | SB-2613 | 404 | dv |   |
| 2026-09-14 | Swing | A | 13:52 | 21:50 | SB-2613 | 403 | dv |   |
| 2026-09-14 | Swing | B | 14:00 | 21:53 | SB-2613 | 403 | jq |   |
| 2026-09-16 | Day | A | 05:43 | 13:50 | SB-2613 | 398 | tm |   |
| 2026-09-16 | Day | B | 05:48 | 13:49 | SB-2613 | 404 | rb |   |
| 2026-09-16 | Swing | A | 13:53 | 21:53 | SB-2613 | 404 | dv |   |
| 2026-09-16 | Swing | B | 13:48 | 21:56 | SB-2613 | 400 | dv |   |
| 2026-09-18 | Day | A | 05:40 | 13:54 | SB-2613 | 399 | rb |   |
| 2026-09-18 | Day | B | 05:43 | 13:48 | SB-2613 | 398 | dv |   |
| 2026-09-18 | Swing | A | 13:48 | 21:55 | SB-2613 | 396 | tm |   |
| 2026-09-18 | Swing | B | 14:03 | 21:52 | SB-2613 | 403 | rb |   |
| 2026-09-21 | Day | A | 05:55 | 13:48 | SB-2613 | 402 | rb |   |
| 2026-09-21 | Day | B | 05:49 | 13:56 | SB-2613 | 399 | dv |   |
| 2026-09-21 | Swing | A | 13:55 | 21:52 | SB-2613 | 397 | tm |   |

… (101 more rows in the original file)

## 07\_ER-26-041\_solvent\_loss\_study.docx

[Open the file](inputs/07_ER-26-041_solvent_loss_study.docx) · Word document, 38 KB

#### Engineering Report ER-26-041

Solvent loss from the bonding reservoirs, Bonders A and B  
Robledo Medical Manufacturing, Inc., Las Cruces, NM  
Prepared by: Russell Friedman, Process Engineering Issued: October 23, 2026  
Product run during study: AIT-4107 extension set

##### 1. Purpose

Purchasing asked for a measured loss rate for the MEK/cyclohexanone bonding solvent so that the 2027 order quantity can be set. Both bonders dip the tube ends from an open-top reservoir. The bath is filled at the start of each shift and dumped at the end of it.

##### 2. Method

One full shift was run on each bonder (A on October 13, B on October 15) at the normal rate of 600 sets per hour with room conditions at 22 to 23 °C. Reservoir weight was read at 0.5, 2, 4, 6 and 8 hours after filling. Make-up solvent was not added. At each reading two complete turns of the six-nest dial were taken (12 sets), held 24 hours, and pulled end to end on the Tensile Tester TT-01 by the method on the device specification. The pull results are tabled in Appendix A.

##### 3. Results

| Hours after fill | Bonder A, loss from 400 mL fill (mL) | Bonder B, loss from 400 mL fill (mL) |
|------------------|--------------------------------------|--------------------------------------|
| 0.5              | 5                                    | 9                                    |
| 2                | 19                                   | 36                                   |
| 4                | 38                                   | 73                                   |
| 6                | 57                                   | 109                                  |
| 8                | 77                                   | 147                                  |

Loss is close to linear: about 9.6 mL per hour on Bonder A and 18.3 mL per hour on Bonder B. The B reservoir sits under the cell exhaust drop and its lid does not close over the dip arm. MEK is the more volatile part of the blend and leaves first. Use per bath, including product pick-up and dump, is 400 mL.

##### 4. Conclusions

The 2027 order should be based on four fills of 400 mL per lot plus 10 percent. If the fill interval is changed, the order quantity scales with the number of fills. Filling takes about 20 minutes per bonder including flush and weigh-in, with the dial stopped. The bonders are scheduled 17.5 hours for a lot that needs 16.0 hours of dial time, not counting the two shift-change fills.

##### Appendix A. Pull results at each reading (peak force, N)

**Bonder A**

| Hour | Dial turn | Nest 1 | Nest 2 | Nest 3 | Nest 4 | Nest 5 | Nest 6 |
|------|-----------|--------|--------|--------|--------|--------|--------|
| 0.5  | 1         | 56.8   | 57.0   | 56.0   | 52.6   | 55.5   | 53.5   |
| 0.5  | 2         | 48.1   | 48.6   | 51.9   | 56.3   | 52.1   | 57.3   |
| 2    | 1         | 53.2   | 50.5   | 50.7   | 53.7   | 49.4   | 55.3   |
| 2    | 2         | 52.1   | 50.8   | 48.7   | 58.1   | 57.4   | 48.8   |
| 4    | 1         | 52.5   | 47.3   | 51.3   | 45.7   | 48.0   | 54.6   |
| 4    | 2         | 50.2   | 49.4   | 51.0   | 50.8   | 52.8   | 57.3   |
| 6    | 1         | 51.8   | 47.3   | 47.7   | 53.4   | 44.8   | 48.1   |
| 6    | 2         | 52.2   | 46.4   | 49.9   | 44.5   | 48.0   | 53.8   |
| 8    | 1         | 45.6   | 46.0   | 48.0   | 43.1   | 52.6   | 47.1   |
| 8    | 2         | 49.1   | 47.3   | 41.7   | 51.9   | 49.6   | 46.8   |

**Bonder B**

| Hour | Dial turn | Nest 1 | Nest 2 | Nest 3 | Nest 4 | Nest 5 | Nest 6 |
|------|-----------|--------|--------|--------|--------|--------|--------|
| 0.5  | 1         | 50.4   | 60.8   | 49.3   | 51.5   | 55.4   | 50.9   |
| 0.5  | 2         | 55.5   | 48.9   | 54.0   | 55.2   | 54.0   | 51.3   |
| 2    | 1         | 45.1   | 49.6   | 55.6   | 46.8   | 52.6   | 50.6   |
| 2    | 2         | 52.7   | 49.0   | 52.1   | 56.7   | 48.3   | 50.4   |
| 4    | 1         | 51.7   | 44.3   | 42.7   | 47.2   | 49.2   | 53.4   |
| 4    | 2         | 45.3   | 51.4   | 46.0   | 43.6   | 46.3   | 47.7   |
| 6    | 1         | 45.3   | 41.1   | 41.6   | 49.9   | 42.5   | 47.8   |
| 6    | 2         | 48.6   | 40.9   | 44.4   | 41.5   | 39.3   | 45.0   |
| 8    | 1         | 37.1   | 41.2   | 44.7   | 40.3   | 35.7   | 43.1   |
| 8    | 2         | 44.3   | 42.5   | 37.6   | 36.1   | 45.1   | 42.0   |

Reviewed: Jesse Bergstrom, Production Filed: Engineering / AIT-4107

## 08\_PQ-FS-02\_pouch\_seal\_qualification.xlsx

[Open the file](inputs/08_PQ-FS-02_pouch_seal_qualification.xlsx) · Excel workbook, 12 KB

**Sheet: Summary**

| PQ-FS-02 Performance qualification, pouch former/sealer FS-2 |   |
|---|---|
| Robledo Medical Manufacturing, Inc.    Product: AIT-4107    Run: July 13 to 17, 2026    Report approved: July 29, 2026 |   |
| Three lots, ten sealing cycles per lot, all eight pouches of each cycle. Pouches taken with the line in steady running. |   |
| Item | Result |
| Pouches tested | 240 |
| Requirement | Seal strength 1.50 N per 15 mm width, minimum (weakest strip on the pouch) |
| Mean, N/15 mm | 2.96 |
| Standard deviation, N/15 mm | 0.315 |
| Lowest result | 1.89 |
| Ppk (lower limit) | 1.54 |
| Acceptance | Ppk 1.33 or higher, no result below 1.50 |
| Conclusion | Meets acceptance. FS-2 released for production. |
| Sealing cycle | 8 pouches per cycle, 15 seconds per cycle |
| Die layout | Positions 1 to 4 on the aisle side, 5 to 8 on the wall side, numbered in the direction of film travel |
| Prepared / approved | R. Friedman / S. Wheeler |

**Sheet: Seal data**

| Seal strength, N per 15 mm |   |   |   |   |
|---|---|---|---|---|
| Weakest strip per pouch. Tester TT-01. |   |   |   |   |
| PQ lot | Time | Cycle sampled | Die position | Seal strength |
| PQ-26-01 | 06:30 | 1 | 1 | 3.27 |
| PQ-26-01 | 06:30 | 1 | 2 | 3.32 |
| PQ-26-01 | 06:30 | 1 | 3 | 3.68 |
| PQ-26-01 | 06:30 | 1 | 4 | 2.93 |
| PQ-26-01 | 06:30 | 1 | 5 | 2.8 |
| PQ-26-01 | 06:30 | 1 | 6 | 3.09 |
| PQ-26-01 | 06:30 | 1 | 7 | 2.51 |
| PQ-26-01 | 06:30 | 1 | 8 | 3.06 |
| PQ-26-01 | 07:30 | 2 | 1 | 2.9 |
| PQ-26-01 | 07:30 | 2 | 2 | 3.21 |
| PQ-26-01 | 07:30 | 2 | 3 | 2.81 |
| PQ-26-01 | 07:30 | 2 | 4 | 2.81 |
| PQ-26-01 | 07:30 | 2 | 5 | 2.87 |
| PQ-26-01 | 07:30 | 2 | 6 | 2.83 |
| PQ-26-01 | 07:30 | 2 | 7 | 2.4 |
| PQ-26-01 | 07:30 | 2 | 8 | 3.02 |
| PQ-26-01 | 08:30 | 3 | 1 | 2.98 |
| PQ-26-01 | 08:30 | 3 | 2 | 2.87 |
| PQ-26-01 | 08:30 | 3 | 3 | 3.18 |
| PQ-26-01 | 08:30 | 3 | 4 | 2.9 |
| PQ-26-01 | 08:30 | 3 | 5 | 3.34 |
| PQ-26-01 | 08:30 | 3 | 6 | 2.82 |
| PQ-26-01 | 08:30 | 3 | 7 | 2.28 |
| PQ-26-01 | 08:30 | 3 | 8 | 3.03 |
| PQ-26-01 | 09:30 | 4 | 1 | 2.91 |
| PQ-26-01 | 09:30 | 4 | 2 | 3.21 |
| PQ-26-01 | 09:30 | 4 | 3 | 3.21 |
| PQ-26-01 | 09:30 | 4 | 4 | 2.81 |
| PQ-26-01 | 09:30 | 4 | 5 | 3.19 |
| PQ-26-01 | 09:30 | 4 | 6 | 2.95 |
| PQ-26-01 | 09:30 | 4 | 7 | 2.43 |
| PQ-26-01 | 09:30 | 4 | 8 | 3.06 |
| PQ-26-01 | 10:30 | 5 | 1 | 3.15 |
| PQ-26-01 | 10:30 | 5 | 2 | 3.24 |
| PQ-26-01 | 10:30 | 5 | 3 | 3.04 |
| PQ-26-01 | 10:30 | 5 | 4 | 3.35 |
| PQ-26-01 | 10:30 | 5 | 5 | 3.06 |
| PQ-26-01 | 10:30 | 5 | 6 | 2.92 |
| PQ-26-01 | 10:30 | 5 | 7 | 2.09 |
| PQ-26-01 | 10:30 | 5 | 8 | 3.34 |
| PQ-26-01 | 11:30 | 6 | 1 | 2.76 |
| PQ-26-01 | 11:30 | 6 | 2 | 3.12 |
| PQ-26-01 | 11:30 | 6 | 3 | 3.25 |
| PQ-26-01 | 11:30 | 6 | 4 | 3.19 |
| PQ-26-01 | 11:30 | 6 | 5 | 2.95 |
| PQ-26-01 | 11:30 | 6 | 6 | 3.37 |
| PQ-26-01 | 11:30 | 6 | 7 | 1.89 |
| PQ-26-01 | 11:30 | 6 | 8 | 3.01 |
| PQ-26-01 | 12:30 | 7 | 1 | 2.84 |
| PQ-26-01 | 12:30 | 7 | 2 | 3.13 |
| PQ-26-01 | 12:30 | 7 | 3 | 3.19 |
| PQ-26-01 | 12:30 | 7 | 4 | 2.95 |
| PQ-26-01 | 12:30 | 7 | 5 | 3.16 |
| PQ-26-01 | 12:30 | 7 | 6 | 3 |
| PQ-26-01 | 12:30 | 7 | 7 | 2.6 |
| PQ-26-01 | 12:30 | 7 | 8 | 3.25 |
| PQ-26-01 | 13:30 | 8 | 1 | 3.24 |

… (183 more rows in the original file)

## 09\_FS-2\_line\_stops\_and\_rejects.xlsx

[Open the file](inputs/09_FS-2_line_stops_and_rejects.xlsx) · Excel workbook, 20 KB

**Sheet: Lots**

| FS-2 line records, six most recent AIT-4107 lots |   |   |   |   |   |
|---|---|---|---|---|---|
| Downloaded from the FS-2 controller by J. Bergstrom, December 1, 2026. Reject entries use the time printed on the pouch at sealing. |   |   |   |   |   |
| Lot | Date pouched | First cycle | Last cycle | Cycles | Pouches sealed |
| RM26-0646 | 2026-11-09 | 06:14:18 | 18:33:19 | 2400 | 19200 |
| RM26-0647 | 2026-11-11 | 06:10:48 | 17:57:07 | 2400 | 19200 |
| RM26-0648 | 2026-11-13 | 06:15:34 | 18:35:34 | 2400 | 19200 |
| RM26-0649 | 2026-11-16 | 06:15:00 | 18:06:19 | 2400 | 19200 |
| RM26-0650 | 2026-11-18 | 06:14:54 | 18:04:25 | 2400 | 19200 |
| RM26-0651 | 2026-11-20 | 06:11:44 | 17:54:29 | 2400 | 19200 |

**Sheet: Stops**

| FS-2 stop log |   |   |   |   |   |
|---|---|---|---|---|---|
| Every stop over 20 seconds. Heaters stay at set point during a stop; the platen opens. |   |   |   |   |   |
| Lot | Date | Stopped | Running again | Minutes | Reason |
| RM26-0646 | 2026-11-09 | 07:02:18 | 07:05:13 | 2.9 | Pouch mis-index |
| RM26-0646 | 2026-11-09 | 07:23:13 | 07:33:56 | 10.7 | Film splice, upper web |
| RM26-0646 | 2026-11-09 | 08:09:56 | 08:10:42 | 0.8 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 08:25:42 | 08:28:15 | 2.5 | Loader caught up |
| RM26-0646 | 2026-11-09 | 08:58:15 | 09:02:02 | 3.8 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 09:26:02 | 09:29:29 | 3.5 | E-stop test |
| RM26-0646 | 2026-11-09 | 09:53:29 | 09:57:21 | 3.9 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 10:03:21 | 10:14:13 | 10.9 | Heater guard interlock trip |
| RM26-0646 | 2026-11-09 | 10:59:13 | 11:01:09 | 1.9 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 11:13:09 | 11:23:01 | 9.9 | Heater guard interlock trip |
| RM26-0646 | 2026-11-09 | 11:26:01 | 11:27:49 | 1.8 | Load jam, station 2 |
| RM26-0646 | 2026-11-09 | 11:48:49 | 11:52:30 | 3.7 | Ribbon change |
| RM26-0646 | 2026-11-09 | 12:28:30 | 12:29:46 | 1.3 | Loader caught up |
| RM26-0646 | 2026-11-09 | 12:56:46 | 13:17:09 | 20.4 | Carton shortage at pack-off |
| RM26-0646 | 2026-11-09 | 13:20:09 | 13:22:32 | 2.4 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 13:43:32 | 13:54:01 | 10.5 | Heater guard interlock trip |
| RM26-0646 | 2026-11-09 | 14:33:01 | 14:36:51 | 3.8 | Load jam, station 2 |
| RM26-0646 | 2026-11-09 | 15:00:51 | 15:22:34 | 21.7 | Crew break |
| RM26-0646 | 2026-11-09 | 15:55:34 | 15:56:53 | 1.3 | Vision camera wipe |
| RM26-0646 | 2026-11-09 | 16:17:53 | 16:19:03 | 1.2 | Load jam, station 2 |
| RM26-0646 | 2026-11-09 | 16:28:03 | 16:31:33 | 3.5 | Loader caught up |
| RM26-0646 | 2026-11-09 | 17:04:33 | 17:06:24 | 1.9 | Loader caught up |
| RM26-0646 | 2026-11-09 | 17:51:24 | 17:54:57 | 3.5 | Pouch mis-index |
| RM26-0646 | 2026-11-09 | 17:57:57 | 18:08:43 | 10.8 | Heater guard interlock trip |
| RM26-0646 | 2026-11-09 | 18:17:43 | 18:18:19 | 0.6 | E-stop test |
| RM26-0647 | 2026-11-11 | 06:55:48 | 06:58:32 | 2.7 | Ribbon change |
| RM26-0647 | 2026-11-11 | 07:31:32 | 07:33:36 | 2.1 | E-stop test |
| RM26-0647 | 2026-11-11 | 07:36:36 | 07:54:31 | 17.9 | Carton shortage at pack-off |
| RM26-0647 | 2026-11-11 | 08:03:31 | 08:05:49 | 2.3 | Loader caught up |
| RM26-0647 | 2026-11-11 | 09:14:49 | 09:15:55 | 1.1 | Pouch mis-index |
| RM26-0647 | 2026-11-11 | 09:57:55 | 09:58:26 | 0.5 | Load jam, station 2 |
| RM26-0647 | 2026-11-11 | 10:01:26 | 10:08:51 | 7.4 | Film splice, upper web |
| RM26-0647 | 2026-11-11 | 10:20:51 | 10:21:32 | 0.7 | Pouch mis-index |
| RM26-0647 | 2026-11-11 | 10:42:32 | 10:44:41 | 2.1 | Ribbon change |
| RM26-0647 | 2026-11-11 | 11:17:41 | 11:29:09 | 11.5 | Film splice, lower web |
| RM26-0647 | 2026-11-11 | 11:32:09 | 11:35:24 | 3.2 | Pouch mis-index |
| RM26-0647 | 2026-11-11 | 12:05:24 | 12:07:10 | 1.8 | Loader caught up |
| RM26-0647 | 2026-11-11 | 12:10:10 | 12:11:09 | 1 | Loader caught up |
| RM26-0647 | 2026-11-11 | 12:23:09 | 12:26:26 | 3.3 | Ribbon change |
| RM26-0647 | 2026-11-11 | 12:59:26 | 13:14:47 | 15.3 | Crew break |
| RM26-0647 | 2026-11-11 | 13:23:47 | 13:25:58 | 2.2 | Load jam, station 2 |
| RM26-0647 | 2026-11-11 | 14:01:58 | 14:03:12 | 1.2 | Vision camera wipe |
| RM26-0647 | 2026-11-11 | 14:39:12 | 14:40:27 | 1.2 | Load jam, station 2 |
| RM26-0647 | 2026-11-11 | 15:07:27 | 15:16:05 | 8.6 | Heater guard interlock trip |
| RM26-0647 | 2026-11-11 | 15:55:05 | 15:57:58 | 2.9 | Load jam, station 2 |
| RM26-0647 | 2026-11-11 | 16:00:58 | 16:01:40 | 0.7 | Vision camera wipe |
| RM26-0647 | 2026-11-11 | 16:22:40 | 16:23:51 | 1.2 | Loader caught up |
| RM26-0647 | 2026-11-11 | 16:56:51 | 17:00:03 | 3.2 | Vision camera wipe |
| RM26-0647 | 2026-11-11 | 17:21:03 | 17:30:22 | 9.3 | Carton shortage at pack-off |
| RM26-0647 | 2026-11-11 | 17:42:22 | 17:45:07 | 2.8 | Loader caught up |
| RM26-0648 | 2026-11-13 | 06:27:34 | 06:31:06 | 3.5 | Load jam, station 2 |
| RM26-0648 | 2026-11-13 | 06:34:06 | 06:45:26 | 11.3 | Heater guard interlock trip |
| RM26-0648 | 2026-11-13 | 08:12:26 | 08:14:18 | 1.9 | E-stop test |
| RM26-0648 | 2026-11-13 | 08:26:18 | 08:36:44 | 10.4 | Heater guard interlock trip |
| RM26-0648 | 2026-11-13 | 08:42:44 | 08:44:02 | 1.3 | Vision camera wipe |
| RM26-0648 | 2026-11-13 | 09:08:02 | 09:10:39 | 2.6 | Loader caught up |
| RM26-0648 | 2026-11-13 | 09:28:39 | 09:31:24 | 2.8 | Vision camera wipe |

… (84 more rows in the original file)

**Sheet: Rejects**

| Pouches removed at the 100 percent visual station |   |   |   |   |
|---|---|---|---|---|
| One line per pouch.  CH channel in seal; VD void or incomplete seal; OP open seal; PR print; WR wrinkle outside seal; MT empty or mis-loaded |   |   |   |   |
| Lot | Date | Pouch time | Die position | Code |
| RM26-0646 | 2026-11-09 | 06:19:03 | 2 | CH |
| RM26-0646 | 2026-11-09 | 06:49:48 | 6 | CH |
| RM26-0646 | 2026-11-09 | 06:52:33 | 4 | WR |
| RM26-0646 | 2026-11-09 | 07:08:43 | 1 | VD |
| RM26-0646 | 2026-11-09 | 07:15:43 | 7 | CH |
| RM26-0646 | 2026-11-09 | 07:34:11 | 1 | CH |
| RM26-0646 | 2026-11-09 | 07:34:11 | 3 | CH |
| RM26-0646 | 2026-11-09 | 07:34:11 | 6 | CH |
| RM26-0646 | 2026-11-09 | 07:34:11 | 8 | VD |
| RM26-0646 | 2026-11-09 | 07:34:26 | 4 | CH |
| RM26-0646 | 2026-11-09 | 07:40:41 | 6 | VD |
| RM26-0646 | 2026-11-09 | 07:53:56 | 7 | CH |
| RM26-0646 | 2026-11-09 | 08:49:00 | 3 | PR |
| RM26-0646 | 2026-11-09 | 09:03:17 | 4 | CH |
| RM26-0646 | 2026-11-09 | 09:18:32 | 8 | CH |
| RM26-0646 | 2026-11-09 | 10:14:28 | 2 | OP |
| RM26-0646 | 2026-11-09 | 10:14:43 | 6 | CH |
| RM26-0646 | 2026-11-09 | 10:14:43 | 8 | CH |
| RM26-0646 | 2026-11-09 | 10:14:58 | 6 | OP |
| RM26-0646 | 2026-11-09 | 10:29:13 | 7 | CH |
| RM26-0646 | 2026-11-09 | 11:23:16 | 6 | CH |
| RM26-0646 | 2026-11-09 | 11:23:31 | 8 | VD |
| RM26-0646 | 2026-11-09 | 12:33:01 | 8 | WR |
| RM26-0646 | 2026-11-09 | 13:17:24 | 3 | VD |
| RM26-0646 | 2026-11-09 | 13:17:54 | 6 | CH |
| RM26-0646 | 2026-11-09 | 13:54:16 | 3 | VD |
| RM26-0646 | 2026-11-09 | 13:54:16 | 7 | VD |
| RM26-0646 | 2026-11-09 | 13:54:16 | 8 | CH |
| RM26-0646 | 2026-11-09 | 13:54:31 | 3 | CH |
| RM26-0646 | 2026-11-09 | 13:54:31 | 8 | CH |
| RM26-0646 | 2026-11-09 | 13:54:46 | 2 | CH |
| RM26-0646 | 2026-11-09 | 13:54:46 | 4 | VD |
| RM26-0646 | 2026-11-09 | 13:59:01 | 3 | CH |
| RM26-0646 | 2026-11-09 | 14:26:16 | 6 | CH |
| RM26-0646 | 2026-11-09 | 15:22:49 | 2 | OP |
| RM26-0646 | 2026-11-09 | 15:23:04 | 5 | CH |
| RM26-0646 | 2026-11-09 | 15:23:04 | 6 | VD |
| RM26-0646 | 2026-11-09 | 15:23:19 | 2 | VD |
| RM26-0646 | 2026-11-09 | 16:13:53 | 6 | PR |
| RM26-0646 | 2026-11-09 | 16:50:48 | 6 | PR |
| RM26-0646 | 2026-11-09 | 16:56:03 | 7 | PR |
| RM26-0646 | 2026-11-09 | 18:08:58 | 1 | VD |
| RM26-0646 | 2026-11-09 | 18:09:13 | 7 | OP |
| RM26-0646 | 2026-11-09 | 18:09:28 | 2 | CH |
| RM26-0647 | 2026-11-11 | 06:17:18 | 6 | PR |
| RM26-0647 | 2026-11-11 | 06:42:18 | 2 | WR |
| RM26-0647 | 2026-11-11 | 07:54:46 | 2 | VD |
| RM26-0647 | 2026-11-11 | 07:55:01 | 4 | VD |
| RM26-0647 | 2026-11-11 | 07:55:01 | 5 | CH |
| RM26-0647 | 2026-11-11 | 09:00:49 | 1 | WR |
| RM26-0647 | 2026-11-11 | 09:36:10 | 6 | WR |
| RM26-0647 | 2026-11-11 | 10:09:06 | 8 | CH |
| RM26-0647 | 2026-11-11 | 10:09:21 | 2 | VD |
| RM26-0647 | 2026-11-11 | 10:09:36 | 1 | VD |
| RM26-0647 | 2026-11-11 | 11:29:24 | 4 | CH |
| RM26-0647 | 2026-11-11 | 11:29:24 | 7 | OP |
| RM26-0647 | 2026-11-11 | 11:29:54 | 2 | VD |

… (233 more rows in the original file)

## 10\_luer\_mold\_T-316\_cavity\_study.xlsx

[Open the file](inputs/10_luer_mold_T-316_cavity_study.xlsx) · Excel workbook, 9 KB

**Sheet: Taper OD**

| Male luer lock, taper OD at gauge plane, mm |   |   |   |
|---|---|---|---|
| Mold T-316, 16 cavities, press IM-04. One full shot each hour, November 11, 2026. Parts held 4 hours before measuring. Air gauge AG-07. |   |   |   |
| Requirement 4.000 ± 0.030 mm.   Measured by J. Simpson |   |   |   |
| Shot | Time | Cavity | Taper OD, mm |
| 1 | 07:15 | 1 | 3.9997 |
| 1 | 07:15 | 2 | 3.9953 |
| 1 | 07:15 | 3 | 3.9969 |
| 1 | 07:15 | 4 | 4.0043 |
| 1 | 07:15 | 5 | 3.9873 |
| 1 | 07:15 | 6 | 3.9965 |
| 1 | 07:15 | 7 | 4.0067 |
| 1 | 07:15 | 8 | 4.0018 |
| 1 | 07:15 | 9 | 3.9932 |
| 1 | 07:15 | 10 | 4.0067 |
| 1 | 07:15 | 11 | 4.0237 |
| 1 | 07:15 | 12 | 4.0039 |
| 1 | 07:15 | 13 | 3.9967 |
| 1 | 07:15 | 14 | 4.0026 |
| 1 | 07:15 | 15 | 3.998 |
| 1 | 07:15 | 16 | 4.0026 |
| 2 | 08:15 | 1 | 4.0021 |
| 2 | 08:15 | 2 | 3.9973 |
| 2 | 08:15 | 3 | 3.9991 |
| 2 | 08:15 | 4 | 4.0068 |
| 2 | 08:15 | 5 | 3.9923 |
| 2 | 08:15 | 6 | 3.9982 |
| 2 | 08:15 | 7 | 4.0026 |
| 2 | 08:15 | 8 | 4.0013 |
| 2 | 08:15 | 9 | 3.9944 |
| 2 | 08:15 | 10 | 4.0109 |
| 2 | 08:15 | 11 | 4.0181 |
| 2 | 08:15 | 12 | 4.0021 |
| 2 | 08:15 | 13 | 3.9963 |
| 2 | 08:15 | 14 | 4.0065 |
| 2 | 08:15 | 15 | 4 |
| 2 | 08:15 | 16 | 4.0039 |
| 3 | 09:15 | 1 | 3.997 |
| 3 | 09:15 | 2 | 3.9932 |
| 3 | 09:15 | 3 | 3.9996 |
| 3 | 09:15 | 4 | 4.0021 |
| 3 | 09:15 | 5 | 3.9872 |
| 3 | 09:15 | 6 | 3.9957 |
| 3 | 09:15 | 7 | 4.0024 |
| 3 | 09:15 | 8 | 3.9981 |
| 3 | 09:15 | 9 | 3.9892 |
| 3 | 09:15 | 10 | 4.0083 |
| 3 | 09:15 | 11 | 4.0188 |
| 3 | 09:15 | 12 | 3.9985 |
| 3 | 09:15 | 13 | 3.9956 |
| 3 | 09:15 | 14 | 4.0041 |
| 3 | 09:15 | 15 | 3.9941 |
| 3 | 09:15 | 16 | 3.9982 |
| 4 | 10:15 | 1 | 3.9991 |
| 4 | 10:15 | 2 | 3.9905 |
| 4 | 10:15 | 3 | 3.9942 |
| 4 | 10:15 | 4 | 4.0063 |
| 4 | 10:15 | 5 | 3.9895 |
| 4 | 10:15 | 6 | 3.9969 |
| 4 | 10:15 | 7 | 4.0038 |
| 4 | 10:15 | 8 | 3.9969 |

… (104 more rows in the original file)

## 11\_MSA-26-019\_seal\_visual\_inspection\_study.xlsx

[Open the file](inputs/11_MSA-26-019_seal_visual_inspection_study.xlsx) · Excel workbook, 8 KB

**Sheet: Study**

| MSA-26-019 Visual inspection of pouch seals, attribute study |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| October 6 to 7, 2026. 60 pouches, three QC technicians, two blind trials each, 12 seconds per pouch at the inspection light. |   |   |   |   |   |   |   |   |
| Standard set by dye test after the study. P = passed by the technician, F = failed. |   |   |   |   |   |   |   |   |
| Pouch | Standard | Channel width, mm | C. Chavez, trial 1 | C. Chavez, trial 2 | L. Stephens, trial 1 | L. Stephens, trial 2 | J. Simpson, trial 1 | J. Simpson, trial 2 |
| 1 | Good |   | P | P | P | P | P | P |
| 2 | Defective | 0.15 | P | F | F | P | P | F |
| 3 | Defective | 0.3 | F | F | F | F | P | P |
| 4 | Defective | 0.4 | F | F | F | F | P | F |
| 5 | Good |   | P | P | P | P | P | P |
| 6 | Good |   | P | P | P | P | P | P |
| 7 | Defective | 0.4 | F | F | F | F | F | P |
| 8 | Defective | 0.2 | F | F | P | F | P | P |
| 9 | Good |   | P | P | F | P | P | P |
| 10 | Good |   | P | P | P | P | P | P |
| 11 | Good |   | P | P | P | P | P | P |
| 12 | Good |   | P | P | P | P | P | F |
| 13 | Good |   | P | P | P | P | P | P |
| 14 | Good |   | P | P | P | P | P | P |
| 15 | Good |   | P | F | P | P | P | P |
| 16 | Good |   | P | P | P | P | P | P |
| 17 | Good |   | P | P | P | P | P | P |
| 18 | Defective | 0.8 | F | P | F | F | F | F |
| 19 | Good |   | P | P | P | P | P | P |
| 20 | Defective | 0.3 | F | P | P | P | F | F |
| 21 | Defective | 0.2 | P | F | F | F | P | F |
| 22 | Defective | 0.4 | F | F | F | F | F | P |
| 23 | Good |   | P | P | P | P | P | P |
| 24 | Defective | 1 | F | F | F | F | F | F |
| 25 | Good |   | P | P | P | P | P | P |
| 26 | Defective | 1 | F | F | F | F | F | F |
| 27 | Good |   | P | P | P | P | P | P |
| 28 | Defective | 0.8 | F | F | F | P | F | F |
| 29 | Good |   | P | P | P | P | P | P |
| 30 | Defective | 0.4 | F | F | F | F | P | F |
| 31 | Defective | 0.2 | F | P | P | F | F | P |
| 32 | Defective | 0.4 | F | F | F | F | F | F |
| 33 | Good |   | P | P | P | P | P | P |
| 34 | Defective | 1 | F | F | F | F | F | F |
| 35 | Good |   | P | P | P | P | P | P |
| 36 | Good |   | P | P | P | P | P | P |
| 37 | Good |   | P | P | P | P | P | P |
| 38 | Defective | 1 | F | F | F | F | F | F |
| 39 | Good |   | P | P | P | P | P | P |
| 40 | Good |   | P | P | P | P | P | P |
| 41 | Good |   | P | P | P | P | P | P |
| 42 | Defective | 0.5 | F | F | F | P | F | F |
| 43 | Good |   | P | P | P | P | P | P |
| 44 | Defective | 0.4 | P | P | P | F | F | F |
| 45 | Defective | 0.4 | F | F | F | F | F | F |
| 46 | Good |   | P | P | P | P | P | P |
| 47 | Defective | 1.5 | F | F | F | F | F | F |
| 48 | Defective | 0.8 | F | F | F | F | F | F |
| 49 | Defective | 0.3 | P | F | P | F | F | F |
| 50 | Defective | 0.3 | F | F | F | F | F | F |
| 51 | Defective | 0.8 | F | F | F | F | F | F |
| 52 | Defective | 0.5 | F | F | F | F | F | P |
| 53 | Good |   | P | P | P | P | P | P |
| 54 | Good |   | P | P | P | P | P | P |
| 55 | Defective | 0.2 | F | F | F | P | F | P |
| 56 | Defective | 0.8 | F | F | F | F | F | F |

… (5 more rows in the original file)

## 12\_sterilization\_summary\_AIT-4107.pdf

[Open the file](inputs/12_sterilization_summary_AIT-4107.pdf) · PDF, 3 KB

```
SS-4107 Revision 4
Page 1
Sterilization summary SS-4107
AIT-4107 extension set, pouched, gamma irradiation
Robledo Medical Manufacturing, Inc. Revision 4, November 12, 2026 Prepared by Cynthia Rice, Sterilization
Coordinator
Process
Item
Value
Contract sterilizer
Trans-Pecos Irradiation Services, El Paso, Texas
Dose substantiation
VDmax25 method, completed February 2025
Sterilization dose
25 kGy minimum; maximum acceptable dose 50 kGy
Dose map
Qualified November 2024. Routine dosimeters at the reference position, two per carrier;
reference-to-minimum dose ratio 1.08
Load
One lot per run, cases as packed by Robledo
Shipment to sterilizer
Tuesday and Thursday, after Robledo QC signs the pre-sterilization release
Quarterly dose audit
Twenty sets are drawn from one routine lot: ten for bioburden and ten for the verification dose experiment.
Quarter
Drawn
Average bioburden, CFU per set
Verification dose result
2025 Q3
2025-07-16
41
10 of 10 no growth
2025 Q4
2025-10-15
36
10 of 10 no growth
2026 Q1
2026-01-14
44
10 of 10 no growth
2026 Q2
2026-04-15
39
10 of 10 no growth
2026 Q3
2026-07-15
47
10 of 10 no growth
2026 Q4
2026-10-14
42
10 of 10 no growth
Dose received
All 78 lots shipped since February 2025 received a calculated minimum dose between 25.9 and 28.4 kGy. Highest
calculated maximum was 41.7 kGy.
Product sterility tests
Robledo also tests 20 sets from each lot after irradiation. Lots tested: 78. Sets tested: 1,560. Growth: none.
Turnaround is 14 days from receipt, and the lot is held until the report arrives.
```
