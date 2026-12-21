# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS-2107\_RevC\_VX-100\_Characteristics.xlsx

[Open the file](inputs/PS-2107_RevC_VX-100_Characteristics.xlsx) · Excel workbook, 10 KB

**Sheet: Characteristics**

| PS-2107  Rev C   VX-100 series 1 in electric valve: inspection characteristics |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Models: T = threaded; S = slip (solvent socket); TF = threaded with flow control.   Released 2026-03-27, Product Engineering |   |   |   |   |   |   |   |
| Code | Group (QP-10-04) | Characteristic | Models | Requirement | Method | Gage ID | Record |
| 101 | A | External leakage | All | No visible leak, body, bonnet, bleed or solenoid, at 150 psi water for 60 s, valve closed | Leak bench, 6 valves per load. Dry the outside first. Watch all six for the full 60 s | LB-06 | Pass/fail |
| 102 | A | Opens on signal | All | Full flow within 3 s of 24 VAC, at 20 psi and again at 150 psi | Leak bench, station switch. Open and close at 20 psi, then at 150 psi, then hold for 101 | LB-06 | Pass/fail |
| 103 | A | Shuts off | All | No flow at outlet 5 s after power is cut, at 20 psi and again at 150 psi | As 102. Watch the clear outlet tube | LB-06 | Pass/fail |
| 201 | B | Coil resistance | All | 24.0 to 30.0 ohm, valve at room temperature | Ohmmeter across the two leads, before any bench test (coil must be cold) | OHM-112 | Pass/fail; reading if outside |
| 202 | B | Bonnet screws | All | 6 screws present and seated; 0.005 in feeler does not enter under any head | Eye and feeler | FG-040 | Pass/fail |
| 203 | B | Manual bleed | All | Opens by hand one turn and closes hand tight; not cross-threaded | Hand | none | Pass/fail |
| 204 | B | Flow control stem | TF | Turns by hand through full travel, stop to stop | Hand | none | Pass/fail; N/A for T and S |
| 205 | B | Solenoid leads | All | Two leads, 18 in minimum, 1/2 in strip, no nicked strands | Eye, bench rule | none | Pass/fail |
| 206 | B | Molded marking | All | Flow arrow, model and date code present, right and legible | Eye | none | Pass/fail |
| 301 | C | Pipe thread, both ports | T, TF | 1 in NPT female (11-1/2 tpi), gage face flush within 1 turn either way | L1 plug gage, hand tight | TP-088 | Pass/fail; turns if outside |
| 302 | C | Solvent socket, both ports | S | Diameter 1.325 +/-0.005 in at entrance, 1.310 +/-0.005 in at bottom | Stepped plug gage (go/no-go). If the plug fails, measure with bore gage | SP-131; BG-017 | Pass/fail; reading if outside |
| 303 | C | Overall length | All | T and TF: 4.375 +/-0.030 in.  S: 4.500 +/-0.030 in | Caliper, across port faces | CA-052 | Reading for first 5 pieces; pass/fail for the rest, with reading if outside |
| 401 | D | Flash or sharp edge | All | Not over 0.015 in; none that can cut a hand | Eye and fingernail; compare board VX-B1 if in doubt | VX-B1 | Pass/fail |
| 402 | D | Surface | All | No sink, scratch or color change visible at 18 in under bench light | Eye | VX-B1 | Pass/fail |
| 403 | D | Tag and instruction sheet | All | Hang tag for the right model; one folded sheet per valve | Eye | none | Pass/fail |
| 404 | D | Carton and bar code label | All | Label straight, readable, right model; carton of 12 complete. Charge the defect to the piece drawn | Eye | none | Pass/fail |
| 501 | E | Burst | All | 600 psi minimum; raise pressure evenly so that 600 psi is reached in 60 to 70 s; continue to failure | Burst cabinet, one valve at a time, door locked, water only, air bled out | BC-02 | Burst pressure in psi, every piece |
| 502 | E | Solenoid lead pull | All | 15 lbf for 10 s, both leads, no slip or break. Done on the group E pieces before 501 | Hand force gage | FG-210 | Pass/fail |

**Sheet: Standard times**

| PS-2107  Rev C   Inspection standard times |   |   |   |
|---|---|---|---|
| Time study 2026-04-29 and 04-30, Line 4 inspection bench, two inspectors. Allowances included. |   |   |   |
| Group | Work covered | Std minutes per piece | Basis |
| A | 101, 102, 103 | 0.6 | 3.6 min per bench load of 6, part loads at the same rate per piece |
| B | 201 to 206 | 0.3 | All models; 204 is within the allowance |
| C | 301 to 303 | 1.2 | Both ports gaged |
| D | 401 to 404 | 0.2 | Done while the piece is in hand for group B |
| E | 501, 502 | 6 | One at a time, includes cabinet bleed and cut-up |
| per lot | Carton selection, drawing, repacking, form | 25 | Minutes per lot, not per piece |

**Sheet: Endurance**

| PS-2107  Rev C   Reliability requirement and endurance test |   |
|---|---|
| Performed by the Test Lab on bench EB-12. |   |
| Item | Requirement |
| Requirement | At least 95 percent reliability at 5,000 cycles, shown with 90 percent confidence, for the VX-100 series as a whole, in every fiscal period |
| Why one series | All three models use the same solenoid, diaphragm, spring and bonnet |
| Cycle | Open 10 s, closed 10 s, 24 VAC, water at 100 psi, 70 to 80 F |
| Failure | Any of: does not open; does not shut off; outside leak; coil open or outside 24.0 to 30.0 ohm at the end |
| Checks | At start, 1,000, 2,500 and 5,000 cycles: run codes 101 to 103 at 100 psi on the bench. Record the counter. A failed valve is taken off and its cycle count recorded |
| Bench time per load | Cycling time plus 2.5 h for mounting, checks and removal |
| Sample source | Accepted lots from the last week before the load in which the series was built. Split the load among the models built that week in proportion to quantity, at least 1 of each |
| Interim loads | Loads EB-26-019 to EB-26-023 (weeks 16 to 20) were run at 8 valves for information. They are reported but are not held against the requirement. The first period judged is P6 |
| Fiscal calendar 2026 | P4 = weeks 14 to 17.  P5 = weeks 18 to 21.  P6 = weeks 22 to 26.  P7 = weeks 27 to 30.  P8 = weeks 31 to 34.  P9 = weeks 35 to 39.   A test week counts in the period in which the load finishes. Week 20 = May 11 to 17 |

## QF-21-094\_RevB\_DV-75\_Inspection\_Record.xlsx

[Open the file](inputs/QF-21-094_RevB_DV-75_Inspection_Record.xlsx) · Excel workbook, 7 KB

**Sheet: QF-21-094**

| VERDUGO VALVE &amp; IRRIGATION, INC. |   |   |   |   |   |   | FINAL INSPECTION RECORD  DV-75 SERIES |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot no. |   | Date |   |   |   |   | Shift |   |   | Lot qty |   |   |
| Inspector |   | Code ltr |   |   |   |   | Sample size |   |   | Ac / Re |   |   |
| See QP-10-04 for sample size. Tick each piece. Use more sheets as needed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Check | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | No. bad |
| 1 | Leak 150 psi |   |   |   |   |   |   |   |   |   |   |   |
| 2 | Open/close 24 V |   |   |   |   |   |   |   |   |   |   |   |
| 3 | Coil ohms |   |   |   |   |   |   |   |   |   |   |   |
| 4 | Screws |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Anti-siphon cap |   |   |   |   |   |   |   |   |   |   |   |
| 6 | Thread gage |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Length |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Flash |   |   |   |   |   |   |   |   |   |   |   |
| 9 | Appearance |   |   |   |   |   |   |   |   |   |   |   |
| 10 | Tag / sheet |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Burst (5 pcs) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Check | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | No. bad |
| 1 | Leak 150 psi |   |   |   |   |   |   |   |   |   |   |   |
| 2 | Open/close 24 V |   |   |   |   |   |   |   |   |   |   |   |
| 3 | Coil ohms |   |   |   |   |   |   |   |   |   |   |   |
| 4 | Screws |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Anti-siphon cap |   |   |   |   |   |   |   |   |   |   |   |
| 6 | Thread gage |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Length |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Flash |   |   |   |   |   |   |   |   |   |   |   |
| 9 | Appearance |   |   |   |   |   |   |   |   |   |   |   |
| 10 | Tag / sheet |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Burst (5 pcs) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Check | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | No. bad |
| 1 | Leak 150 psi |   |   |   |   |   |   |   |   |   |   |   |
| 2 | Open/close 24 V |   |   |   |   |   |   |   |   |   |   |   |
| 3 | Coil ohms |   |   |   |   |   |   |   |   |   |   |   |
| 4 | Screws |   |   |   |   |   |   |   |   |   |   |   |
| 5 | Anti-siphon cap |   |   |   |   |   |   |   |   |   |   |   |
| 6 | Thread gage |   |   |   |   |   |   |   |   |   |   |   |
| 7 | Length |   |   |   |   |   |   |   |   |   |   |   |
| 8 | Flash |   |   |   |   |   |   |   |   |   |   |   |
| 9 | Appearance |   |   |   |   |   |   |   |   |   |   |   |
| 10 | Tag / sheet |   |   |   |   |   |   |   |   |   |   |   |
| 11 | Burst (5 pcs) |   |   |   |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |   |   |   |   |
| Disposition | ACC  /  REJ | Signed |   |   |   |   |   |   |   |   |   |   |

## QP-10-04\_RevF\_Sampling\_Inspection.pdf

[Open the file](inputs/QP-10-04_RevF_Sampling_Inspection.pdf) · PDF, 14 KB

```
--- page 1 of 4 ---
VERDUGO VALVE & IRRIGATION, INC.
Quality Procedure: Sampling Inspection of Finished Product
Doc. no. QP-10-04     Rev. F
Effective 11 August 2025
Owner: Quality Engineering
Printed copies are uncontrolled unless stamped by Document Control.
Page 1
1. Purpose and scope
1.1  This procedure fixes how finished product is accepted by sampling at the Sun Valley plant. It applies to every line
and every product series. Each series has its own inspection instruction (QI-21-xxx) and forms (QF-21-xxx),
which carry this procedure to the bench.
1.2  The plans are single sampling plans by attributes, taken from ANSI/ASQ Z1.4. The extracts in Tables 2 to 4 are
the only tables to be used. Double and multiple sampling are not used. Reduced inspection is not used.
2. Terms
2.1  Nonconforming piece. A piece that fails one or more characteristics in a group. It is counted once in that group,
however many characteristics in the group it fails. Each defect found is also recorded by its three-digit code.
2.2  Original inspection. The first inspection of a lot. Resubmitted lot: a rejected lot presented again after sorting or
rework. It keeps its lot number with the suffix -R1 (then -R2).
3. Lots
3.1  A lot is one model, built on one line in one shift. A changeover during the shift closes one lot and opens another.
3.2  Lot number: line, year and day of year, shift, model. Example: V4-26131-2T is Line 4, day 131 of 2026, second
shift, model T.
3.3  A lot is not sampled until it is closed and all of its cartons are staged.
4. Drawing the sample
4.1  Cartons are numbered in build order. The sample is taken from not fewer than 25 cartons, spread at a constant
interval over the whole lot from a random start. If the lot has 25 cartons or fewer, every carton is opened.
4.2  The sample is shared as evenly as possible among the cartons opened. Pieces are taken without looking for
good or bad ones.
4.3  One set of pieces is drawn, large enough for the largest sample size in the plan. The same pieces serve every
group. The smaller samples are taken from across that set, not from the first cartons.
4.4  Destructive tests are done last, on pieces that have passed all other groups. Tested pieces are cut and scrapped.
The remaining good pieces are drained, dried and returned to their cartons.
4.5  A nonconforming piece never goes back into the lot, whether or not the lot is accepted.
4.6  A run of 150 pieces or fewer is not sampled on its own. It is held and added to the next lot of the same model,
and the combined lot takes the number of the later lot.
5. Sampling plans
5.1  Characteristics are placed in five groups. The group sets the inspection level and the AQL.
Table 1. Characteristic groups
Group
Kind of characteristic
Inspection level
AQL (% nonconforming)
A
Critical: function or safety
General II
0.10
B
Major: checked by eye, by hand or by simple meter
General II
1.0
C
Major: measured or gaged dimension
Special S-4
1.0
D
Minor: appearance and packing
General II
2.5
E
Destructive test
Special S-2
2.5

--- page 2 of 4 ---
VERDUGO VALVE & IRRIGATION, INC.
Quality Procedure: Sampling Inspection of Finished Product
Doc. no. QP-10-04     Rev. F
Effective 11 August 2025
Owner: Quality Engineering
Printed copies are uncontrolled unless stamped by Document Control.
Page 2
5.2  For each group: take the code letter from Table 2 for the lot size and level, then the plan from Table 3 (normal) or
Table 4 (tightened).
5.3  The lot is accepted only if every group is accepted. It is rejected if the number of nonconforming pieces in any
group is above the acceptance number. All groups are finished even after one has rejected the lot, except that
group E is not run on a lot already rejected, unless Quality Engineering asks for it.
5.4  Any group A failure is reported to the inspection supervisor at once, before the rest of the sample is finished.
Table 2. Sample size code letters
Lot size
S-1
S-2
S-3
S-4
I
II
III
2 to 8
A
A
A
A
A
A
B
9 to 15
A
A
A
A
A
B
C
16 to 25
A
A
B
B
B
C
D
26 to 50
A
B
B
C
C
D
E
51 to 90
B
B
C
C
C
E
F
91 to 150
B
B
C
D
D
F
G
151 to 280
B
C
D
E
E
G
H
281 to 500
B
C
D
E
F
H
J
501 to 1,200
C
C
E
F
G
J
K
1,201 to 3,200
C
D
E
G
H
K
L
3,201 to 10,000
C
D
F
G
J
L
M
Table 3. Normal inspection, acceptance numbers by AQL
Letter
Sample
0.10
0.15
0.25
0.40
0.65
1.0
1.5
2.5
4.0
A
2
down
down
down
down
down
down
down
down
down
B
3
down
down
down
down
down
down
down
down
0
C
5
down
down
down
down
down
down
down
0
up
D
8
down
down
down
down
down
down
0
up
down
E
13
down
down
down
down
down
0
up
down
1
F
20
down
down
down
down
0
up
down
1
2
G
32
down
down
down
0
up
down
1
2
3
H
50
down
down
0
up
down
1
2
3
5
J
80
down
0
up
down
1
2
3
5
7
K
125
0
up
down
1
2
3
5
7
10
L
200
up
down
1
2
3
5
7
10
14
M
315
down
1
2
3
5
7
10
14
21
Numbers are acceptance numbers (Ac). The rejection number is always Ac + 1. "down": use the first plan below in the same column.
"up": use the first plan above. In both cases use that plan's sample size as well as its acceptance number. If the sample is as large as
the lot or larger, inspect every piece.

--- page 3 of 4 ---
VERDUGO VALVE & IRRIGATION, INC.
Quality Procedure: Sampling Inspection of Finished Product
Doc. no. QP-10-04     Rev. F
Effective 11 August 2025
Owner: Quality Engineering
Printed copies are uncontrolled unless stamped by Document Control.
Page 3
Table 4. Tightened inspection, acceptance numbers by AQL
Letter
Sample
0.10
0.15
0.25
0.40
0.65
1.0
1.5
2.5
4.0
A
2
down
down
down
down
down
down
down
down
down
B
3
down
down
down
down
down
down
down
down
down
C
5
down
down
down
down
down
down
down
down
0
D
8
down
down
down
down
down
down
down
0
down
E
13
down
down
down
down
down
down
0
down
down
F
20
down
down
down
down
down
0
down
down
1
G
32
down
down
down
down
0
down
down
1
2
H
50
down
down
down
0
down
down
1
2
3
J
80
down
down
0
down
down
1
2
3
5
K
125
down
0
down
down
1
2
3
5
8
L
200
0
down
down
1
2
3
5
8
12
M
315
down
down
1
2
3
5
8
12
18
Read as Table 3.
6. Switching between normal and tightened
6.1  Switching is by model. All groups of a model switch together: a lot rejected on any one group counts as a rejected
lot. Only original inspections count. Lots are taken in the order they were built.
6.2  Normal to tightened: when 2 of any 5 or fewer consecutive lots have been rejected. Tightened inspection starts
with the next lot of that model.
6.3  Tightened to normal: when 5 consecutive lots have been accepted on tightened inspection.
6.4  Stop: when 5 lots in total have been rejected since tightened inspection began, shipment of the model is stopped
until Quality Engineering has approved corrective action.
6.5  Opening state of a new series. When a permanent instruction replaces an interim one, each model opens on
normal, unless 2 or more of its last 5 lots under the interim instruction were rejected. Then it opens on
tightened. The dispositions recorded at the time are used as they stand.
6.6  A resubmitted lot is inspected for all groups at the severity used for its original inspection.
7. Reliability demonstration
7.1  Where the product specification sets a reliability requirement, pieces are tested to the stated life and the result is
judged as pass or fail (binomial). The sample is the smallest number of pieces that demonstrates the
requirement at the stated confidence with no failures. No credit is taken for running past the stated life or for a
partly completed test.
7.2  The instruction also gives the total sample needed if one failure occurs. With two failures in a fiscal period the
requirement is treated as not demonstrated and an NCR is opened.
7.3  Pieces come only from accepted lots.
8. Forms and records
8.1  Forms are US Letter, one sheet, front and back if needed. They must read clearly on a black-and-white printer.
The form number, revision and page number go in the footer.

--- page 4 of 4 ---
VERDUGO VALVE & IRRIGATION, INC.
Quality Procedure: Sampling Inspection of Finished Product
Doc. no. QP-10-04     Rev. F
Effective 11 August 2025
Owner: Quality Engineering
Printed copies are uncontrolled unless stamped by Document Control.
Page 4
8.2  The sample sizes and acceptance numbers are printed on the form. The inspector does not look up tables or do
arithmetic beyond counting.
8.3  Every reject must be traceable to its carton number and defect code. Every entry that needs a reading has a
place for the reading and shows the limit and unit beside it.
8.4  No entry box is left empty: a check not made is marked N/A. Corrections are one line through, initialed and dated.
The form carries the signature of the inspector and, for a rejected lot, of the inspection supervisor.
8.5  Records are kept five years. Electronic logs are in Excel without macros.
9. Weekly quality and reliability report
9.1  One page per series, issued each Monday for the week before (Monday to Sunday). It shows, for each model
and for the series:
•  lots inspected, lots accepted and percent of lots accepted;
•  for each group, pieces inspected, nonconforming pieces and percent nonconforming;
•  the inspection severity in force at the end of the week;
9.2  It also shows, for the series: defects ranked by code, with the description; rejected lots, with NCR number and
present status; and endurance pieces completed and failures in the fiscal period to date, against the number
required.
9.3  All figures in 9.1 and the defect ranking are from original inspections only. Resubmitted lots appear only in the
status of the rejected lot.
10. Inspection instructions
10.1  Instructions are written for the inspector, on template QT-00-02, in not more than eight pages. One action to a
numbered step, with the gage, the setting and the limit in the step that uses them.
10.2  The instruction states the inspection time per lot and shows that the inspection crew can carry the load, or what
is done when it cannot.
Revision history
Rev.
Date
Change
By
D
2023-02-06
Reduced inspection withdrawn
N. Boudreaux
E
2024-06-17
Group E split from group C; S-2 assigned
N. Boudreaux
F
2025-08-11
Sections 6.5 and 7.2 added; carton rule in 4.1
N. Boudreaux
```

## QT-00-02\_RevC\_Instruction\_Template.docx

[Open the file](inputs/QT-00-02_RevC_Instruction_Template.docx) · Word document, 38 KB

#### 1. Scope

\[Product, line and lots covered. What this document replaces.\]

#### 2. References and forms

\[Procedures, specifications and form numbers used.\]

#### 3. Gages and equipment

\[Gage, ID, what it is used for, check before use.\]

#### 4. Lot and sample

\[How to take the sample from this product as it is packed and staged.\]

#### 5. Sampling plan

\[Sample sizes and acceptance numbers for the lot sizes this line builds. State the severity in force at issue.\]

#### 6. Inspection steps

\[Numbered steps in working order.\]

#### 7. Deciding the lot

\[Accept, reject, hold, resubmit, change of severity.\]

#### 8. Reliability test

\[If the specification requires one. Delete if not.\]

#### 9. Records and reports

\[Which form, who fills it, where it goes, when.\]

#### 10. Inspection time and staffing

\[See QP-10-04, 10.2.\]

#### Revision history

| **Rev.** | **Date** | **Change** | **By** |
|----------|----------|------------|--------|
|          |          |            |        |

## Ruiz\_floor\_notes\_2026-05-18.eml

[Open the file](inputs/Ruiz_floor_notes_2026-05-18.eml) · email, 3 KB

```
From: Kyle Ruiz <kruiz@verdugovalve.com>
To: Nicole Boudreaux <nboudreaux@verdugovalve.com>
Cc: Raul Abernathy <rabernathy@verdugovalve.com>, Julie Long <jlong@verdugovalve.com>
Date: Mon, 18 May 2026 07:42:00 -0700
Subject: VX-100 inspection: how it runs on the floor, for IE

Nicole,

You asked for the floor side for the VX-100 write-up. Raul and Julie have read this and agree with it.

CREW. One inspector per shift on Line 4: Eric McCoy on first, Christine Gonzalez on second. Each inspects the lots the shift before them built, so the lots are closed and staged when they start. Each has 440 working minutes in the shift after breaks and cleanup. The line can build at most 1,850 valves in a shift. We see one lot a shift, or two if there is a changeover. Never three.

SCHEDULE. Line 4 goes over to DV-75 for weeks 21 and 22, so the lots in the log through Friday are the last VX-100 until Monday June 1. From then on it is VX-100 every week.

EXTRA HELP. If I know by the start of the shift I can lend the roving inspector from the DV line for up to 180 minutes. No more than that. Resubmitted lots go to the Saturday crew and don't come out of these hours.

HOW LOTS ARRIVE. 12 valves to a carton, 40 cartons to a pallet. Cartons are numbered from 1 in build order, number on the end label. The last carton may be short. Pallets are staged side by side, so any carton can be reached.

THE FORM. It gets filled in at the bench with wet gloves, on a clipboard, with a pen. Then Julie keys it in the next morning. What people hate about the old DV form (attached for you, QF-21-094):
- ten ticks to a row and thirty to a page. A lot of 1,500 takes five sheets, and nobody uses the ticks afterward. We only need the bad ones written down.
- boxes are too small for a glove.
- they have to look up the sample size and work out accept or reject themselves.
- nowhere to write the carton a bad piece came from, or the burst pressures.
- Julie can't tell a check that passed from a check that was skipped.
- it doesn't say if the model is on normal or tightened.
Julie would like the form in the same order as the log, so she can key straight down it.

ENDURANCE BENCH. Raul says stations 9 to 12 were signed off Friday, so from now on EB-12 takes 12 valves at a time. We have it from Monday 07:00 to Wednesday 07:00 each week. The rest of the week belongs to the DV and rotor lines. If he is told by Tuesday noon, he can also give us Thursday 07:00 to Saturday 07:00 that same week.

WEEK 20. My hand count from the sheets, so there is something to check against: 12 lots, 10 accepted. Nonconforming pieces: A 1, B 8, C 0, D 17, E 0. That leaves out the Saturday resubmit.

Open rejects as of this morning: only V4-26135-2S. MRB looks at it tomorrow. The other four were sorted, resubmitted and accepted.

Kyle Ruiz
Inspection Supervisor, Line 4 and DV
Verdugo Valve & Irrigation, Sun Valley
```

## VX-100\_interim\_lot\_log\_wk15-20.xlsx

[Open the file](inputs/VX-100_interim_lot_log_wk15-20.xlsx) · Excel workbook, 18 KB

**Sheet: Lots**

| VX-100 interim lot log, Line 4, weeks 15 to 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Interim sheet IN-26-011: A 80/0, B 80/2, C 13/0, D 80/5, E 5/0 (pieces/acceptance number), all lot sizes, all groups completed.   Keyed by J. Long. Exported 2026-05-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week | Built | Shift | Lot no. | Model | Lot qty | Cartons | A insp | A nonconf | B insp | B nonconf | C insp | C nonconf | D insp | D nonconf | E insp |
| 15 | 2026-04-06 | 1 | V4-26096-1T | T | 864 | 72 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 15 | 2026-04-07 | 1 | V4-26097-1T | T | 936 | 78 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 4 | 5 |
| 15 | 2026-04-08 | 1 | V4-26098-1S | S | 900 | 75 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 15 | 2026-04-09 | 1 | V4-26099-1S | S | 480 | 40 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 2 | 5 |
| 15 | 2026-04-09 | 1 | V4-26099-1T | T | 444 | 37 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 2 | 5 |
| 15 | 2026-04-10 | 1 | V4-26100-1TF | TF | 792 | 66 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 0 | 5 |
| 16 | 2026-04-13 | 1 | V4-26103-1T | T | 1080 | 90 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 16 | 2026-04-14 | 1 | V4-26104-1T | T | 1140 | 95 | 80 | 1 | 80 | 1 | 13 | 0 | 80 | 1 | 5 |
| 16 | 2026-04-15 | 1 | V4-26105-1S | S | 1044 | 87 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 16 | 2026-04-16 | 1 | V4-26106-1TF | TF | 1008 | 84 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 1 | 5 |
| 16 | 2026-04-17 | 1 | V4-26107-1T | T | 636 | 53 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 0 | 5 |
| 16 | 2026-04-17 | 1 | V4-26107-1S | S | 432 | 36 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 16 | 2026-04-18 | Sat | V4-26104-1T-R1 | T | 1139 | 95 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 17 | 2026-04-20 | 1 | V4-26110-1T | T | 1296 | 108 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 4 | 5 |
| 17 | 2026-04-20 | 2 | V4-26110-2T | T | 1188 | 99 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 17 | 2026-04-21 | 1 | V4-26111-1T | T | 1380 | 115 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 17 | 2026-04-21 | 2 | V4-26111-2S | S | 1248 | 104 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 17 | 2026-04-22 | 1 | V4-26112-1S | S | 1332 | 111 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 4 | 5 |
| 17 | 2026-04-22 | 2 | V4-26112-2TF | TF | 1224 | 102 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 17 | 2026-04-23 | 1 | V4-26113-1TF | TF | 1284 | 107 | 80 | 0 | 80 | 3 | 13 | 0 | 80 | 3 | 5 |
| 17 | 2026-04-23 | 2 | V4-26113-2T | T | 1356 | 113 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 17 | 2026-04-24 | 1 | V4-26114-1T | T | 720 | 60 | 80 | 0 | 80 | 2 | 13 | 0 | 80 | 1 | 5 |
| 17 | 2026-04-24 | 1 | V4-26114-1S | S | 648 | 54 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 3 | 5 |
| 17 | 2026-04-24 | 2 | V4-26114-2TF | TF | 1116 | 93 | 80 | 0 | 80 | 2 | 13 | 0 | 80 | 3 | 5 |
| 17 | 2026-04-25 | Sat | V4-26113-1TF-R1 | TF | 1260 | 105 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 18 | 2026-04-27 | 1 | V4-26117-1T | T | 1512 | 126 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 3 | 5 |
| 18 | 2026-04-27 | 2 | V4-26117-2T | T | 1464 | 122 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 0 | 5 |
| 18 | 2026-04-28 | 1 | V4-26118-1S | S | 1488 | 124 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 18 | 2026-04-28 | 2 | V4-26118-2S | S | 912 | 76 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 18 | 2026-04-28 | 2 | V4-26118-2TF | TF | 516 | 43 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 3 | 5 |
| 18 | 2026-04-29 | 1 | V4-26119-1TF | TF | 1440 | 120 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 18 | 2026-04-29 | 2 | V4-26119-2T | T | 1536 | 128 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 18 | 2026-04-30 | 1 | V4-26120-1T | T | 1584 | 132 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 18 | 2026-04-30 | 2 | V4-26120-2S | S | 1452 | 121 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 18 | 2026-05-01 | 1 | V4-26121-1TF | TF | 1500 | 125 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 2 | 5 |
| 18 | 2026-05-01 | 2 | V4-26121-2T | T | 984 | 82 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 1 | 5 |
| 18 | 2026-05-01 | 2 | V4-26121-2TF | TF | 468 | 39 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 2 | 5 |
| 19 | 2026-05-04 | 1 | V4-26124-1T | T | 1668 | 139 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 19 | 2026-05-04 | 2 | V4-26124-2T | T | 1596 | 133 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 19 | 2026-05-05 | 1 | V4-26125-1S | S | 1632 | 136 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 4 | 5 |
| 19 | 2026-05-05 | 2 | V4-26125-2TF | TF | 1548 | 129 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 19 | 2026-05-06 | 1 | V4-26126-1TF | TF | 840 | 70 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 0 | 5 |
| 19 | 2026-05-06 | 1 | V4-26126-1S | S | 804 | 67 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 2 | 5 |
| 19 | 2026-05-06 | 2 | V4-26126-2T | T | 1620 | 135 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 3 | 5 |
| 19 | 2026-05-07 | 1 | V4-26127-1T | T | 1704 | 142 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 4 | 5 |
| 19 | 2026-05-07 | 2 | V4-26127-2S | S | 1584 | 132 | 80 | 0 | 80 | 1 | 13 | 1 | 80 | 0 | 5 |
| 19 | 2026-05-08 | 1 | V4-26128-1S | S | 276 | 23 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 3 | 5 |
| 19 | 2026-05-08 | 1 | V4-26128-1T | T | 1356 | 113 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 19 | 2026-05-08 | 2 | V4-26128-2TF | TF | 1572 | 131 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 0 | 5 |
| 19 | 2026-05-09 | Sat | V4-26127-2S-R1 | S | 1524 | 127 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 20 | 2026-05-11 | 1 | V4-26131-1T | T | 1752 | 146 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 0 | 5 |
| 20 | 2026-05-11 | 2 | V4-26131-2T | T | 1680 | 140 | 80 | 0 | 80 | 2 | 13 | 0 | 80 | 0 | 5 |
| 20 | 2026-05-12 | 1 | V4-26132-1S | S | 1728 | 144 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 1 | 5 |
| 20 | 2026-05-12 | 2 | V4-26132-2TF | TF | 1644 | 137 | 80 | 0 | 80 | 0 | 13 | 0 | 80 | 2 | 5 |
| 20 | 2026-05-13 | 1 | V4-26133-1T | T | 1776 | 148 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 6 | 5 |
| 20 | 2026-05-13 | 2 | V4-26133-2T | T | 996 | 83 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 1 | 5 |
| 20 | 2026-05-13 | 2 | V4-26133-2S | S | 756 | 63 | 80 | 0 | 80 | 1 | 13 | 0 | 80 | 4 | 5 |

… (6 more rows and more columns in the original file)

**Sheet: Defects**

| Defects by lot and code |   |   |   |   |
|---|---|---|---|---|
| One line per lot and code. No piece in this period had two defects in the same group. |   |   |   |   |
| Week | Lot no. | Code | Characteristic | Pieces |
| 15 | V4-26096-1T | 404 | Carton and bar code label | 2 |
| 15 | V4-26097-1T | 401 | Flash or sharp edge | 1 |
| 15 | V4-26097-1T | 402 | Surface | 1 |
| 15 | V4-26097-1T | 403 | Tag and instruction sheet | 2 |
| 15 | V4-26098-1S | 401 | Flash or sharp edge | 1 |
| 15 | V4-26098-1S | 404 | Carton and bar code label | 1 |
| 15 | V4-26099-1S | 202 | Bonnet screws | 1 |
| 15 | V4-26099-1S | 401 | Flash or sharp edge | 1 |
| 15 | V4-26099-1S | 402 | Surface | 1 |
| 15 | V4-26099-1T | 201 | Coil resistance | 1 |
| 15 | V4-26099-1T | 403 | Tag and instruction sheet | 2 |
| 15 | V4-26100-1TF | 202 | Bonnet screws | 1 |
| 16 | V4-26104-1T | 101 | External leakage | 1 |
| 16 | V4-26104-1T | 202 | Bonnet screws | 1 |
| 16 | V4-26104-1T | 402 | Surface | 1 |
| 16 | V4-26106-1TF | 201 | Coil resistance | 1 |
| 16 | V4-26106-1TF | 402 | Surface | 1 |
| 16 | V4-26107-1T | 206 | Molded marking | 1 |
| 16 | V4-26104-1T-R1 | 401 | Flash or sharp edge | 1 |
| 17 | V4-26110-1T | 401 | Flash or sharp edge | 2 |
| 17 | V4-26110-1T | 404 | Carton and bar code label | 2 |
| 17 | V4-26110-2T | 401 | Flash or sharp edge | 1 |
| 17 | V4-26111-1T | 402 | Surface | 1 |
| 17 | V4-26111-1T | 403 | Tag and instruction sheet | 1 |
| 17 | V4-26111-2S | 401 | Flash or sharp edge | 2 |
| 17 | V4-26112-1S | 401 | Flash or sharp edge | 1 |
| 17 | V4-26112-1S | 402 | Surface | 2 |
| 17 | V4-26112-1S | 403 | Tag and instruction sheet | 1 |
| 17 | V4-26112-2TF | 401 | Flash or sharp edge | 1 |
| 17 | V4-26112-2TF | 402 | Surface | 1 |
| 17 | V4-26113-1TF | 204 | Flow control stem | 3 |
| 17 | V4-26113-1TF | 401 | Flash or sharp edge | 1 |
| 17 | V4-26113-1TF | 403 | Tag and instruction sheet | 2 |
| 17 | V4-26114-1T | 206 | Molded marking | 2 |
| 17 | V4-26114-1T | 404 | Carton and bar code label | 1 |
| 17 | V4-26114-1S | 401 | Flash or sharp edge | 2 |
| 17 | V4-26114-1S | 402 | Surface | 1 |
| 17 | V4-26114-2TF | 201 | Coil resistance | 1 |
| 17 | V4-26114-2TF | 206 | Molded marking | 1 |
| 17 | V4-26114-2TF | 401 | Flash or sharp edge | 1 |
| 17 | V4-26114-2TF | 402 | Surface | 1 |
| 17 | V4-26114-2TF | 404 | Carton and bar code label | 1 |
| 17 | V4-26113-1TF-R1 | 401 | Flash or sharp edge | 1 |
| 18 | V4-26117-1T | 401 | Flash or sharp edge | 1 |
| 18 | V4-26117-1T | 402 | Surface | 1 |
| 18 | V4-26117-1T | 403 | Tag and instruction sheet | 1 |
| 18 | V4-26117-2T | 205 | Solenoid leads | 1 |
| 18 | V4-26118-1S | 401 | Flash or sharp edge | 1 |
| 18 | V4-26118-2TF | 203 | Manual bleed | 1 |
| 18 | V4-26118-2TF | 401 | Flash or sharp edge | 1 |
| 18 | V4-26118-2TF | 402 | Surface | 1 |
| 18 | V4-26118-2TF | 403 | Tag and instruction sheet | 1 |
| 18 | V4-26119-2T | 401 | Flash or sharp edge | 1 |
| 18 | V4-26120-1T | 401 | Flash or sharp edge | 1 |
| 18 | V4-26120-2S | 401 | Flash or sharp edge | 1 |
| 18 | V4-26120-2S | 404 | Carton and bar code label | 1 |
| 18 | V4-26121-1TF | 205 | Solenoid leads | 1 |

… (51 more rows in the original file)

**Sheet: Endurance**

| Endurance bench EB-12, interim loads |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 8 valves per load (stations 1 to 8). Each load finished in the week it started. Test Lab, R. Abernathy |   |   |   |   |   |   |   |   |
| Load | Week | Started | Station | Model | Lot no. | Cycles | Result | Failure |
| EB-26-019 | 16 | 2026-04-13 | 1 | T | V4-26097-1T | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 2 | T | V4-26099-1T | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 3 | T | V4-26097-1T | 3212 | FAIL | Did not shut off. Diaphragm torn at outer bead |
| EB-26-019 | 16 | 2026-04-13 | 4 | T | V4-26097-1T | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 5 | T | V4-26096-1T | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 6 | S | V4-26098-1S | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 7 | S | V4-26098-1S | 5000 | PASS |   |
| EB-26-019 | 16 | 2026-04-13 | 8 | TF | V4-26100-1TF | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 1 | T | V4-26107-1T | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 2 | T | V4-26103-1T | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 3 | T | V4-26107-1T | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 4 | S | V4-26105-1S | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 5 | S | V4-26107-1S | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 6 | S | V4-26105-1S | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 7 | TF | V4-26106-1TF | 5000 | PASS |   |
| EB-26-020 | 17 | 2026-04-20 | 8 | TF | V4-26106-1TF | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 1 | T | V4-26110-2T | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 2 | T | V4-26110-2T | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 3 | T | V4-26110-2T | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 4 | T | V4-26110-1T | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 5 | S | V4-26111-2S | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 6 | S | V4-26111-2S | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 7 | TF | V4-26112-2TF | 5000 | PASS |   |
| EB-26-021 | 18 | 2026-04-27 | 8 | TF | V4-26114-2TF | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 1 | T | V4-26117-1T | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 2 | T | V4-26119-2T | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 3 | T | V4-26117-2T | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 4 | T | V4-26117-2T | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 5 | S | V4-26120-2S | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 6 | S | V4-26118-2S | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 7 | TF | V4-26118-2TF | 5000 | PASS |   |
| EB-26-022 | 19 | 2026-05-04 | 8 | TF | V4-26121-1TF | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 1 | T | V4-26124-2T | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 2 | T | V4-26127-1T | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 3 | T | V4-26126-2T | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 4 | T | V4-26126-2T | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 5 | T | V4-26124-1T | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 6 | S | V4-26125-1S | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 7 | TF | V4-26128-2TF | 5000 | PASS |   |
| EB-26-023 | 20 | 2026-05-11 | 8 | TF | V4-26125-2TF | 5000 | PASS |   |
