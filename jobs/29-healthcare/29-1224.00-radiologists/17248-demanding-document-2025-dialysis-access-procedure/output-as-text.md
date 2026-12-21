# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KVKC\_2025\_outcomes\_register.xlsx

[Open the file](output/KVKC_2025_outcomes_register.xlsx) · Excel workbook, 110 KB

**Sheet: Read me**

| 2025 outcomes register, Kuyahoora Valley Kidney Care accesses |   |
|---|---|
| Purpose | Register required by Exhibit C, C-7. Every figure in the 2025 outcomes report comes from this file. Follow-up closes 28 February 2026. |
| Sheets | Register: one row for each of the 68 accesses reported.<br>Adverse events: 11 events, with rates.<br>Success: anatomic and clinical success by group.<br>Patency: every patency figure in the report, then the step-by-step calculation.<br>Coated v plain: the balloon comparison.<br>2024 method: 2025 … |
| To trace an access | 1. Find its row in the Register.<br>2. Each source cites the log row (Excel row number in procedure\_log\_2025-01\_to\_2026-02.xlsx), the page of the signed note (procedure\_notes\_2025-01\_to\_2026-02.pdf), the record number in dialysis\_unit\_records.csv, or the page of hospital\_correspondence.pdf.<br>3. … |
| Record correction | Dialysis record 51530 is keyed under KV-141-A in the closed file. It belongs to KV-114-A and is used that way here. |
| Anatomic success | Residual narrowing under 30% of the reference diameter at every lesion treated; for a thrombosed access, flow restored as well. Residual = 1 - (final minimum lumen / reference diameter). |
| Clinical success | Thrombosed accesses only. At least one normal dialysis session through the access after the declot: full ordered time (within 5 min) at pump speed 350 mL/min or more, before any further thrombosis or repeat procedure. |
| Target lesion primary patency | Exhibit C wording. Ends at any further treatment of an index lesion, by anyone, or at thrombosis or loss of the access. A new lesion elsewhere does not end it. |
| Circuit primary patency | SIR post-intervention primary patency. Ends at thrombosis or any intervention anywhere in the access circuit. |
| Assisted primary patency | Ends at thrombosis, or at surgery that takes the treated lesion out of the circuit. Balloon or stent treatment of an open access does not end it. |
| Secondary patency | Ends at surgical declot or revision, or when the access is abandoned or removed. Percutaneous declotting does not end it. |
| Date of an endpoint | Thrombosis: the day the dialysis unit first recorded it. Repeat treatment or surgery: the day it was done. Abandonment: the day the decision was recorded. |
| End of follow-up without failure | 28 Feb 2026, or the last day the access is recorded as working before death, transplant, transfer or change to peritoneal dialysis. |
| Product-limit method | At each event day: patency = previous patency x (1 - events / accesses at risk). Standard error by Greenwood. Accesses at risk at day t are those followed, without the event, to day t or later. Where the standard error is above 10 percentage points the estimate is marked unreliable, and its curve … |
| Adverse events | Any event within 30 days of any procedure performed in 2025, whatever the cause, as the 2017 SIR classification asks. Cause is recorded separately. "Probable" corresponds to the classification's "unknown" category, with my opinion added. |
| SIR standards | The two SIR documents named in Exhibit C were not in the records supplied. The definitions above are the working definitions used: SIR reporting standards for percutaneous interventions in dialysis access, and the SIR adverse event classification of 2017. They are printed here so that they can be … |

**Sheet: Register**

| Register of accesses reported, 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per access, in order of index procedure. Blue heading groups show what each block records. Shaded cells are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Access |   |   |   | Index procedure |   |   |   |   |   |   |   |   |   | Anatomic success |   |
| Access no. | Unit | Access type | Balloon or declot before 2025 (no.) | Proc no. | Date | Source | Procedure as performed | Lesion(s) treated | Device | Balloon comparison | Fistula or graft | Thrombosed at index | Group | Reference, lesion 1 (mm) | Final lumen, lesion 1 (mm) |
| KV-118-A | New Hartford | Left brachiocephalic AVF | 4 | 25-0018 | 2025-01-08 | Log row 4; note p1 | Fistulogram + PTA | cephalic arch | PCB 8x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.5 | 6.7 |
| KV-105-A | New Hartford | Left upper-arm AV graft | 1 | 25-0026 | 2025-01-10 | Log row 5; note p1 | Declot + PTA | graft-vein anastomosis | HP 8x40 | Plain | Graft | Y | Graft, thrombosed | 7.5 | 6.5 |
| KV-127-A | Rome | Left radiocephalic AVF | 3 | 25-0035 | 2025-01-14 | Log row 6; note p1 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x80 | Plain | Fistula | N | Fistula, not thrombosed | 6.3 | 5.6 |
| KV-106-A | New Hartford | Left upper-arm AV graft | 2 | 25-0042 | 2025-01-16 | Log row 7; note p1 | Fistulogram + PTA | graft-vein anastomosis | HP 7x40 | Plain | Graft | N | Graft, not thrombosed | 6.6 | 5.5 |
| KV-141-A | New Hartford | Left brachiocephalic AVF | 2 | 25-0055 | 2025-01-21 | Log row 8; note p1 | Fistulogram + PTA | cephalic arch | PCB 8x40 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.2 | 6.5 |
| KV-134-A | New Hartford | Right upper-arm AV graft | 3 | 25-0060 | 2025-01-24 | Log row 9; note p1 | Declot + PTA + covered stent | graft-vein anastomosis | Covered stent 9x80 | Covered stent | Graft | Y | Graft, thrombosed | 7.7 | 6.6 |
| KV-109-A | Herkimer | Right brachiobasilic AVF (transposed) | 2 | 25-0068 | 2025-01-27 | Log row 10; note p2 | Fistulogram + PTA | basilic swing segment | HP 8x80 | Plain | Fistula | N | Fistula, not thrombosed | 7.7 | 7.1 |
| KV-102-A | New Hartford | Left brachiocephalic AVF | 5 | 25-0076 | 2025-01-30 | Log row 11; note p2 | Declot + PTA | cephalic arch | HP 8x60 | Plain | Fistula | Y | Fistula, thrombosed | 8.3 | 6.3 |
| KV-133-A | Rome | Right brachiocephalic AVF | 3 | 25-0089 | 2025-02-04 | Log row 12; note p2 | Fistulogram + PTA | mid-upper-arm cephalic vein | PCB 8x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.5 | 5.7 |
| KV-135-A | Herkimer | Left forearm loop AV graft | 0 | 25-0096 | 2025-02-06 | Log row 13; note p2 | Fistulogram + PTA | graft-vein anastomosis | HP 8x40 | Plain | Graft | N | Graft, not thrombosed | 7.7 | 6.2 |
| KV-152-A | New Hartford | Left radiocephalic AVF | 3 | 25-0106 | 2025-02-11 | Log row 14; note p2 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x60 | Plain | Fistula | N | Fistula, not thrombosed | 6.4 | 5.9 |
| KV-148-A | Rome | Right upper-arm AV graft | 2 | 25-0117 | 2025-02-13 | Log row 16; note p2 | Fistulogram + PTA + covered stent | graft-vein anastomosis | Covered stent 8x80 | Covered stent | Graft | N | Graft, not thrombosed | 7.3 | 6.8 |
| KV-104-A | New Hartford | Right radiocephalic AVF | 0 | 25-0128 | 2025-02-18 | Log row 18; note p3 | Fistulogram + PTA | mid-forearm cephalic vein | HP 6x40 | Plain | Fistula | N | Fistula, not thrombosed | 6.5 | 6 |
| KV-150-A | Rome | Left forearm loop AV graft | 4 | 25-0132 | 2025-02-20 | Log row 19; note p3 | Declot + PTA | graft-vein anastomosis | HP 8x60 | Plain | Graft | Y | Graft, thrombosed | 8 | 6.2 |
| KV-160-A | Rome | Left brachiocephalic AVF | 5 | 25-0145 | 2025-02-25 | Log row 20; note p3 | Fistulogram + PTA | cephalic arch | PCB 8x40 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.6 | 7.1 |
| KV-146-A | New Hartford | Left brachiobasilic AVF (transposed) | 4 | 25-0164 | 2025-03-05 | Log row 21; note p3 | Fistulogram + PTA | basilic swing segment | PCB 7x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.4 | 6.3 |
| KV-130-A | Herkimer | Left brachiobasilic AVF (transposed) | 1 | 25-0169 | 2025-03-06 | Log row 22; note p3 | Declot + PTA | basilic swing segment | HP 8x80 | Plain | Fistula | Y | Fistula, thrombosed | 8.2 | 7 |
| KV-121-A | Herkimer | Left brachiocephalic AVF | 3 | 25-0179 | 2025-03-11 | Log row 23; note p4 | Fistulogram + PTA | cephalic arch | HP 8x60 | Plain | Fistula | N | Fistula, not thrombosed | 8.2 | 5.3 |
| KV-117-A | New Hartford | Left upper-arm AV graft | 1 | 25-0187 | 2025-03-13 | Log row 24; note p4 | Declot + PTA | graft-vein anastomosis | HP 8x40 | Plain | Graft | Y | Graft, thrombosed | 7.9 | 6.7 |
| KV-138-A | Rome | Left radiocephalic AVF | 2 | 25-0204 | 2025-03-19 | Log row 27; note p4 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x80 | Plain | Fistula | N | Fistula, not thrombosed | 5.8 | Not measured |
| KV-161-A | New Hartford | Left upper-arm AV graft | 0 | 25-0209 | 2025-03-20 | Log row 28; note p4 | Fistulogram + PTA | graft-vein anastomosis | HP 7x60 | Plain | Graft | N | Graft, not thrombosed | 7.4 | 5.9 |
| KV-155-A | New Hartford | Right brachiocephalic AVF | 4 | 25-0221 | 2025-03-26 | Log row 29; note p5 | Fistulogram + PTA | cephalic arch | PCB 7x40 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.4 | 5.8 |
| KV-164-A | Herkimer | Left forearm loop AV graft | 2 | 25-0235 | 2025-04-01 | Log row 31; note p5 | Declot + PTA | graft-vein anastomosis | HP 7x40 | Plain | Graft | Y | Graft, thrombosed | 7 | 4.5 |
| KV-112-A | New Hartford | Left brachiocephalic AVF | 4 | 25-0240 | 2025-04-03 | Log row 33; note p5 | Fistulogram + PTA | cephalic arch | PCB 8x40 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.3 | 7.3 |
| KV-167-A | Rome | Left brachiobasilic AVF (transposed) | 0 | 25-0256 | 2025-04-09 | Log row 35; note p6 | Fistulogram + PTA | basilic swing segment | HP 8x40 (PCB 8x60 opened, discarded) | Plain | Fistula | N | Fistula, not thrombosed | 8 | 6.6 |
| KV-119-A | New Hartford | Left forearm loop AV graft | 2 | 25-0261 | 2025-04-10 | Log rows 36, 37; note p6 | Fistulogram + PTA | graft-vein anastomosis; intragraft | HP 7x40; HP 6x40 | Plain | Graft | N | Graft, not thrombosed | 7.1 | 6.1 |
| KV-129-A | New Hartford | Left radiocephalic AVF | 5 | 25-0273 | 2025-04-16 | Log row 38; note p6 | Fistulogram + PTA | juxta-anastomotic vein | PCB 6x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 5.7 | 4.8 |
| KV-147-A | Rome | Left radiocephalic AVF | 1 | 25-0278 | 2025-04-17 | Log row 39; note p6 | Declot + PTA (booked as fistulogram + PTA) | juxta-anastomotic vein | HP 6x80 | Plain | Fistula | Y | Fistula, thrombosed | 6.1 | 5.5 |
| KV-140-A | Rome | Left upper-arm AV graft | 3 | 25-0289 | 2025-04-22 | Log row 40; note p6 | Declot + PTA + covered stent | graft-vein anastomosis | Covered stent 8x50 | Covered stent | Graft | Y | Graft, thrombosed | 7.2 | 6.6 |
| KV-149-A | Herkimer | Right brachiocephalic AVF | 0 | 25-0296 | 2025-04-24 | Log row 41; note p6 | PTA + covered stent for rupture | cephalic arch | HP 9x40; Covered stent 10x60 | Covered stent | Fistula | N | Fistula, not thrombosed | 7.6 | 5.9 |
| KV-142-A | Rome | Left upper-arm AV graft | 0 | 25-0316 | 2025-05-01 | Log row 44; note p7 | Fistulogram + PTA + covered stent | graft-vein anastomosis | Covered stent 9x80 | Covered stent | Graft | N | Graft, not thrombosed | 7.9 | 6.3 |
| KV-103-A | Rome | Left brachiocephalic AVF | 1 | 25-0328 | 2025-05-06 | Log row 46; note p7 | Fistulogram + PTA | mid-upper-arm cephalic vein | PCB 8x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.1 | 6.8 |
| KV-123-A | Rome | Left forearm loop AV graft | 2 | 25-0333 | 2025-05-08 | Log row 47; note p7 | Declot + PTA attempted, failed | graft-vein anastomosis | HP 7x80 | Plain | Graft | Y | Graft, thrombosed | 6.6 | Not measured |
| KV-172-A | New Hartford | Left radiocephalic AVF | 3 | 25-0348 | 2025-05-13 | Log row 50; note p8 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x40 | Plain | Fistula | N | Fistula, not thrombosed | 6.4 | 5.5 |
| KV-159-A | New Hartford | Right brachiocephalic AVF | 3 | 25-0353 | 2025-05-15 | Log row 51; note p8 | Declot + PTA | cephalic arch | PCB 9x80 (paclitaxel) | Coated | Fistula | Y | Fistula, thrombosed | 9.1 | 8.1 |
| KV-136-A | New Hartford | Left brachiocephalic AVF | 4 | 25-0372 | 2025-05-21 | Log row 54; note p8 | Fistulogram + PTA | cephalic arch | PCB 9x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 9.2 | 8 |
| KV-158-A | Rome | Right brachiocephalic AVF | 2 | 25-0388 | 2025-05-28 | Log row 56; note p9 | Fistulogram + PTA + covered stent | cephalic arch | Covered stent 9x50 | Covered stent | Fistula | N | Fistula, not thrombosed | 8.1 | 6.3 |
| KV-128-A | New Hartford | Right upper-arm AV graft | 2 | 25-0395 | 2025-05-29 | Log row 57; note p9 | Fistulogram + PTA (booked as declot) | graft-vein anastomosis | HP 8x40 | Plain | Graft | N | Graft, not thrombosed | 7.6 | 6.6 |
| KV-156-A | New Hartford | Right upper-arm AV graft | 3 | 25-0411 | 2025-06-05 | Log row 60; note p9 | Declot + PTA | graft-vein anastomosis | HP 7x40 | Plain | Graft | Y | Graft, thrombosed | 6.8 | 5.6 |
| KV-114-A | New Hartford | Left brachiobasilic AVF (transposed) | 1 | 25-0418 | 2025-06-10 | Log row 61; note p10 | Fistulogram + PTA | basilic swing segment | PCB 8x80 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.1 | 7.1 |
| KV-122-A | New Hartford | Left radiocephalic AVF | 1 | 25-0428 | 2025-06-12 | Log row 63; note p10 | Declot + PTA attempted, failed | juxta-anastomotic vein | HP 5x40 | Plain | Fistula | Y | Fistula, thrombosed | 5.3 | Not measured |
| KV-125-A | Herkimer | Left radiocephalic AVF | 1 | 25-0438 | 2025-06-17 | Log row 65; note p10 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x80 | Plain | Fistula | N | Fistula, not thrombosed | 5.5 | 4.7 |
| KV-157-A | Herkimer | Left forearm loop AV graft | 1 | 25-0445 | 2025-06-19 | Log row 66; note p10 | Fistulogram + PTA | graft-vein anastomosis | PCB 8x80 (paclitaxel) | Coated | Graft | N | Graft, not thrombosed | 7.7 | 6.9 |
| KV-163-A | Rome | Left brachiocephalic AVF | 3 | 25-0459 | 2025-06-25 | Log rows 69, 70; note p11 | Fistulogram + PTA | cephalic arch; mid-upper-arm cephalic vein | PCB 8x80 (paclitaxel); PCB 8x80 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 7.5 | 7 |
| KV-110-A | Rome | Left upper-arm AV graft | 5 | 25-0461 | 2025-06-26 | Log rows 71, 72; note p11 | Declot + PTA + covered stent | graft-vein anastomosis; intragraft | Covered stent 8x80; Covered stent 7x50 | Covered stent | Graft | Y | Graft, thrombosed | 7.4 | 6.7 |
| KV-170-A | New Hartford | Right radiocephalic AVF | 2 | 25-0490 | 2025-07-08 | Log row 73; note p11 | Fistulogram + PTA | juxta-anastomotic vein | HP 6x40 | Plain | Fistula | N | Fistula, not thrombosed | 5.9 | 4.8 |
| KV-166-A | Rome | Left upper-arm AV graft | 2 | 25-0496 | 2025-07-10 | Log row 74; note p11 | Fistulogram + PTA | graft-vein anastomosis | HP 7x40 | Plain | Graft | N | Graft, not thrombosed | 7.3 | 5.6 |
| KV-107-A | New Hartford | Left brachiobasilic AVF (transposed) | 2 | 25-0512 | 2025-07-16 | Log row 75; note p11 | Fistulogram + PTA | basilic swing segment | PCB 8x80 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.2 | 7.2 |
| KV-171-A | New Hartford | Left upper-arm AV graft | 2 | 25-0515 | 2025-07-17 | Log row 76; note p12 | Declot + PTA | graft-vein anastomosis | HP 7x60 | Plain | Graft | Y | Graft, thrombosed | 6.7 | 6.1 |
| KV-168-A | Rome | Left brachiocephalic AVF | 4 | 25-0532 | 2025-07-24 | Log row 78; note p12 | Declot + PTA | cephalic arch | HP 9x60 | Plain | Fistula | Y | Fistula, thrombosed | 8.8 | 7.2 |
| KV-144-A | Rome | Left brachiocephalic AVF | 3 | 25-0561 | 2025-07-29 | Log row 82; note p13 | Fistulogram + PTA | mid-upper-arm cephalic vein | HP 8x80 | Plain | Fistula | N | Fistula, not thrombosed | 7 | 6.4 |
| KV-126-A | Herkimer | Right forearm loop AV graft | 2 | 25-0576 | 2025-08-05 | Log row 85; note p13 | Declot + PTA | graft-vein anastomosis | HP 7x60 | Plain | Graft | Y | Graft, thrombosed | 7.3 | 6.5 |
| KV-111-A | New Hartford | Left upper-arm AV graft | 1 | 25-0583 | 2025-08-07 | Log row 87; note p13 | Fistulogram + PTA + covered stent | graft-vein anastomosis | Covered stent 8x50 | Covered stent | Graft | N | Graft, not thrombosed | 7.1 | 6.3 |
| KV-131-A | New Hartford | Left radiocephalic AVF | 5 | 25-0590 | 2025-08-12 | Log row 89; note p14 | Fistulogram + PTA | mid-forearm cephalic vein | PCB 6x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 6.4 | 5.9 |
| KV-115-A | New Hartford | Right radiocephalic AVF | 1 | 25-0607 | 2025-08-21 | Log row 93; note p14 | Declot + PTA | mid-forearm cephalic vein | HP 7x40 | Plain | Fistula | Y | Fistula, thrombosed | 6.8 | 5.8 |
| KV-175-A | Herkimer | Left brachiocephalic AVF | 4 | 25-0623 | 2025-08-26 | Log row 97; note p15 | Fistulogram + PTA | cephalic arch | PCB 8x60 (paclitaxel) | Coated | Fistula | N | Fistula, not thrombosed | 8.4 | 6.4 |

… (12 more rows and more columns in the original file)

**Sheet: Adverse events**

| Adverse events within 30 days of a 2025 procedure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All events whatever the cause. Graded 1 to 5 on the SIR adverse event classification of 2017. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Access no. | Proc no. | Procedure date | Operator | Event date | Days after | Event | Treatment and outcome | Grade | Reason for grade | Cause | Reason for cause | In our log at the time | Source | Exhibit C action |
| 1 | KV-168-A | 25-0532 | 2025-07-24 | J. Myers MD | 2025-07-25 | 1 | Collapse 38 min into dialysis the morning after a declot; died the same morning. Probable pulmonary embolism. | CPR, intubation, epinephrine. Died 08:12 in the emergency department. No autopsy. | 5 | Patient death within 30 days of the procedure. | Probable | Two clot-filled aneurysms were broken up, some clot was left and fragments were not retrieved; SpO2 88% at sheath removal; sudden breathlessness, then pulseless electrical activity; right ventricle dilated with septum pushed left; K 4.9, no pericardial fluid, lines clear with no air. The hospital … | Remark only | Log row 78 (remarks); Note 25-0532, p12; Dialysis rec 51108; Dialysis rec 51136; Dialysis rec 51130; Hospital letter p5 | C-6 case review |
| 2 | KV-171-A | 25-0515 | 2025-07-17 | L. Robinson MD | 2025-07-22 | 5 | Infected graft with MSSA sepsis, 5 days after a declot. | Admitted 22 to 30 Jul. Cefazolin; graft removed 26 Jul; tunneled catheter. | 3 | Admission over 24 h and an operation. Not grade 4: pressure (92/50) recovered with fluids, no vasopressors, no organ failure recorded. | Probable | Graft tender over both needle and sheath sites. Graft was also needled on 19 Jul, so the source cannot be separated. | No | Note 25-0515, p12; Dialysis rec 51099; Dialysis rec 51113; Dialysis rec 51173; Hospital letter p4 | Counts toward C-6 3% test |
| 3 | KV-149-A | 25-0296 | 2025-04-24 | J. Myers MD | 2025-04-24 | 0 | Cephalic arch rupture during angioplasty, with arm hematoma. | Covered stent sealed the leak. Hospital observation 17.5 h; hemoglobin stable; no transfusion. | 2 | Unplanned stent and an overnight observation stay under 24 h. Outpatient status, so not grade 3. | Caused | Rupture seen on the run after balloon inflation. | Yes | Log row 41; Note 25-0296, p6; Dialysis rec 49836; Hospital letter p2 |   |
| 4 | KV-156-A | 25-0411 | 2025-06-05 | L. Robinson MD | 2025-06-05 | 0 | Embolus to the distal brachial artery during a declot; cool hand, no radial pulse. | Aspirated through the same access under sedation; extra heparin. Pulses back; home the same day. | 2 | Needed a further catheter procedure under moderate sedation. No admission and no lasting deficit. | Caused | Followed the arterial plug pull. | Yes | Log row 60; Note 25-0411, p9; Dialysis rec 50547 |   |
| 5 | KV-133-A | 25-0699 | 2025-09-24 | J. Myers MD | 2025-10-06 | 12 | Brachial artery pseudoaneurysm, 2 cm, at the puncture site; found on day 12. | Thrombin injection at Mohawk Highlands; home the same day. | 2 | Needed a second procedure. No admission. | Caused | At the site of our 24 Sep arterial puncture. | No | Note 25-0699, p17; Dialysis rec 52232 |   |
| 6 | KV-181-A | 25-0525 | 2025-07-22 | J. Myers MD | 2025-07-22 | 0 | Hives 10 min after contrast. | Diphenhydramine 25 mg by mouth. Discharged at the usual time. | 1 | One oral dose; no airway or pressure change; no added stay. | Caused | Began 10 min after contrast. | Yes | Log row 77; Note 25-0525, p12; Dialysis rec 51122 |   |
| 7 | KV-155-A | 25-0555 | 2025-07-28 | L. Robinson MD | 2025-07-28 | 0 | Small contained extravasation at the cephalic arch. | Balloon held 3 min; gone on the next run. No hematoma. | 1 | Minor measure within the same procedure; no added stay. | Caused | Seen after the first balloon inflation. | Yes | Log row 81; Note 25-0555, p12 |   |
| 8 | KV-169-T | 25-0693 | 2025-09-19 | L. Robinson MD | 2025-09-19 | 0 | Oozing at the catheter exit site. | Manual pressure 20 min and one suture. Discharged on time. | 1 | Minor bedside treatment; no added stay. | Caused | At the new exit site. | Yes | Log row 107; Note 25-0693, p16 |   |
| 9 | KV-170-A | 25-0490 | 2025-07-08 | L. Robinson MD | 2025-07-28 | 20 | Died in hospice after stopping dialysis. Metastatic lung cancer. | Last dialysis 22 Jul, fistula working. Death recorded 28 Jul; exact date not given (day 20 at the latest). | 5 | Patient death within 30 days. | Unrelated | Patient chose to stop dialysis; advanced cancer. | No | Note 25-0490, p11; Dialysis rec 51110; Dialysis rec 51145 | C-6 case review |
| 10 | KV-148-A | 25-0117 | 2025-02-13 | C. Clark MD | 2025-03-01 | 16 | Influenza A with low oxygen, 16 days after angioplasty. | Admitted 1 to 7 Mar. Graft used throughout. | 3 | Admission over 24 h. | Unrelated | Respiratory infection; blood cultures negative. | No | Note 25-0117, p2; Dialysis rec 49065; Dialysis rec 49383; Hospital letter p1 | Counts toward C-6 3% test |
| 11 | KV-172-A | 25-0348 | 2025-05-13 | C. Clark MD | 2025-05-24 | 11 | Hip fracture after a fall at home, 11 days after angioplasty. | Admitted 24 May to 2 Jun. Surgical nailing. | 3 | Admission over 24 h and an operation. | Unrelated | Tripped on a rug. | No | Note 25-0348, p8; Dialysis rec 50286; Hospital letter p3 | Counts toward C-6 3% test |
| Rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Measure |   |   |   | Events |   | Rate per procedure |   |   |   |   |   |   |   |   |
|   | Procedures performed, 2025 |   |   |   | 133 |   |   |   |   |   |   |   |   |   |   |
|   | All events |   |   |   | 11 |   | 0.0827 |   |   |   |   |   |   |   |   |
|   | Caused or probable |   |   |   | 8 |   | 0.0602 |   |   |   |   |   |   |   |   |
|   | Grade 1 |   |   |   | 3 |   | 0.0226 |   |   |   |   |   |   |   |   |
|   | Grade 2 |   |   |   | 3 |   | 0.0226 |   |   |   |   |   |   |   |   |
|   | Grade 3 |   |   |   | 3 |   | 0.0226 |   |   |   |   |   |   |   |   |
|   | Grade 4 |   |   |   | 0 |   | 0 |   |   |   |   |   |   |   |   |
|   | Grade 5 |   |   |   | 2 |   | 0.015 |   |   |   |   |   |   |   |   |
|   | Grade 3 or above, all causes (C-6 test: over 3%) |   |   |   | 5 |   | 0.0376 |   |   |   |   |   |   |   |   |
|   | Grade 3 or above, caused or probable |   |   |   | 2 |   | 0.015 |   |   |   |   |   |   |   |   |
|   | By the 2024 method: entered in our log at the time |   |   |   | 5 |   | 0.0376 |   |   |   |   |   |   |   |   |
| Considered and not counted |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Access no. |   |   |   |   |   | What happened | Why not counted |   |   |   |   |   | Source |   |
|   | KV-117-A, KV-150-A, KV-164-A, KV-169-A |   |   |   |   |   | Thrombosis of the treated access within 30 days (including the temporary femoral line for KV-117-A). | C-5 sends thrombosis and restenosis to C-4. Reported in the register. |   |   |   |   |   | Recs 49411, 49419, 49840, 51944 |   |
|   | KV-163-A |   |   |   |   |   | Needle infiltration at dialysis, iced, 12 days after angioplasty. | A cannulation event with no treatment beyond ice. Counting it would add one grade 1 event and change no grade 3+ figure. Bleeding-time and "BP soft" remarks on flow lines treated the same way. |   |   |   |   |   | Rec 51037 |   |
|   | KV-167-A |   |   |   |   |   | Coated balloon shaft kinked; discarded uninflated. | Device fault with no effect on the patient. |   |   |   |   |   | Proc 25-0256, note p6 |   |
|   | KV-114-T |   |   |   |   |   | Fistula ligated 17 Nov for skin breakdown, 5 days after a catheter was placed. | The fistula was already being given up when the catheter was requested. Counted as loss of access (C-4). |   |   |   |   |   | Proc 25-0822; rec 52633 |   |
|   | KV-104-A |   |   |   |   |   | Swollen arm, treated at Mohawk Highlands 10 Jun. | Day 112 after the last procedure here, outside 30 days. Ends patency (C-4). |   |   |   |   |   | Rec 50674 |   |
|   | KV-136-A |   |   |   |   |   | Died at home 18 Dec. | Day 211 after the last procedure, outside 30 days. |   |   |   |   |   | Rec 52994 |   |
|   | KV-143-A |   |   |   |   |   | Extravasation, balloon tamponade, 20 Jan 2026. | 2026 procedure. Belongs in next year's report. |   |   |   |   |   | Proc 26-0049 |   |

**Sheet: Success**

| Anatomic and clinical success |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counted from the Register sheet. |   |   |   |   |   |   |
| Group | Accesses | Anatomic success | Share | Not measured | Clinical success | Share |
| Fistula, not thrombosed | 32 | 29 | 0.9062 | 1 | n/a | n/a |
| Fistula, thrombosed | 9 | 8 | 0.8889 | 0 | 7 | 0.7778 |
| Graft, not thrombosed | 12 | 11 | 0.9167 | 0 | n/a | n/a |
| Graft, thrombosed | 15 | 13 | 0.8667 | 0 | 12 | 0.8 |
| All accesses | 68 | 61 | 0.8971 | 1 | n/a | n/a |

**Sheet: Patency**

| Patency by the product-limit method |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Estimates first, then the step-by-step calculation they are read from. All numbers are formulas on the Register sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Group | Accesses | Events | Patency, day 90 | SE | At risk | Patency, day 180 | SE | At risk | Patency, day 365 | SE | At risk |
| Target lesion primary patency | Fistula, not thrombosed | 32 | 14 | 0.9032 | 0.0531 | 27 | 0.6002 | 0.0947 | 14 | 0.4402 | 0.1055 | 3 |
| Target lesion primary patency | Fistula, thrombosed | 9 | 6 | 0.5079 | 0.1767 | 4 | 0.254 | 0.1547 | 1 | n/e | n/e | 0 |
| Target lesion primary patency | Graft, not thrombosed | 12 | 8 | 0.5 | 0.1443 | 6 | 0.3333 | 0.1361 | 3 | 0.3333 | 0.1361 | 1 |
| Target lesion primary patency | Graft, thrombosed | 15 | 12 | 0.3333 | 0.1217 | 5 | 0.1667 | 0.1032 | 2 | n/e | n/e | 0 |
| Circuit primary patency | Fistula, not thrombosed | 32 | 18 | 0.871 | 0.0602 | 26 | 0.4896 | 0.0976 | 11 | 0.2826 | 0.0978 | 1 |
| Circuit primary patency | Fistula, thrombosed | 9 | 6 | 0.5079 | 0.1767 | 4 | 0.254 | 0.1547 | 1 | n/e | n/e | 0 |
| Circuit primary patency | Graft, not thrombosed | 12 | 9 | 0.5 | 0.1443 | 6 | 0.2222 | 0.1283 | 2 | 0.2222 | 0.1283 | 1 |
| Circuit primary patency | Graft, thrombosed | 15 | 13 | 0.3333 | 0.1217 | 5 | 0.0833 | 0.0783 | 1 | n/e | n/e | 0 |
| Assisted primary patency | Fistula, not thrombosed | 32 | 4 | 0.9677 | 0.0317 | 29 | 0.9319 | 0.0466 | 22 | 0.8221 | 0.0847 | 6 |
| Assisted primary patency | Fistula, thrombosed | 9 | 3 | 0.6349 | 0.1692 | 5 | 0.6349 | 0.1692 | 4 | n/e | n/e | 0 |
| Assisted primary patency | Graft, not thrombosed | 12 | 5 | 0.75 | 0.125 | 9 | 0.6667 | 0.1361 | 6 | 0.5333 | 0.1615 | 1 |
| Assisted primary patency | Graft, thrombosed | 15 | 10 | 0.4 | 0.1265 | 6 | 0.32 | 0.1239 | 4 | 0.32 | 0.1239 | 1 |
| Secondary patency | Fistula, not thrombosed | 32 | 3 | 1 | 0 | 30 | 0.96 | 0.0392 | 23 | 0.8312 | 0.0953 | 6 |
| Secondary patency | Fistula, thrombosed | 9 | 2 | 0.7619 | 0.1479 | 6 | 0.7619 | 0.1479 | 5 | 0.7619 | 0.1479 | 1 |
| Secondary patency | Graft, not thrombosed | 12 | 3 | 0.8333 | 0.1076 | 10 | 0.8333 | 0.1076 | 8 | 0.7292 | 0.1355 | 2 |
| Secondary patency | Graft, thrombosed | 15 | 6 | 0.7333 | 0.1142 | 11 | 0.66 | 0.1241 | 8 | 0.5657 | 0.1376 | 2 |
| Target lesion primary patency | All accesses (board sentence and 2024 comparison only) | 68 | 40 | 0.6521 | 0.0587 | 42 | 0.4062 | 0.0638 | 20 | 0.3264 | 0.0659 | 4 |
| Circuit primary patency | All accesses (board sentence and 2024 comparison only) | 68 | 46 | 0.6369 | 0.0592 | 41 | 0.317 | 0.0616 | 15 | 0.217 | 0.0594 | 2 |
| Assisted primary patency | All accesses (board sentence and 2024 comparison only) | 68 | 22 | 0.759 | 0.0525 | 49 | 0.709 | 0.0565 | 36 | 0.6331 | 0.0656 | 8 |
| Secondary patency | All accesses (board sentence and 2024 comparison only) | 68 | 14 | 0.88 | 0.0398 | 57 | 0.8444 | 0.0455 | 44 | 0.7381 | 0.0667 | 11 |
| Red italic: standard error above 10 percentage points, unreliable. n/e: not estimable, no access at risk on that day. At risk: accesses followed without the event to that day or later. |   |   |   |   |   |   |   |   |   |   |   |   |
| Step-by-step calculation, one line per event day |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | Group | Event day | At risk | Events that day | Patency after | Greenwood sum | Standard error | Accesses with the event |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 48 | 31 | 1 | 0.9677 | 0.0011 | 0.0317 | KV-121-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 55 | 30 | 1 | 0.9355 | 0.0022 | 0.0441 | KV-153-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 71 | 29 | 1 | 0.9032 | 0.0035 | 0.0531 | KV-114-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 112 | 26 | 1 | 0.8685 | 0.005 | 0.0614 | KV-104-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 119 | 24 | 1 | 0.8323 | 0.0068 | 0.0687 | KV-109-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 124 | 23 | 1 | 0.7961 | 0.0088 | 0.0746 | KV-155-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 132 | 21 | 1 | 0.7582 | 0.0112 | 0.0801 | KV-125-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 133 | 20 | 1 | 0.7203 | 0.0138 | 0.0846 | KV-107-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 145 | 18 | 1 | 0.6803 | 0.0171 | 0.0889 | KV-118-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 152 | 17 | 1 | 0.6403 | 0.0207 | 0.0922 | KV-158-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 167 | 16 | 1 | 0.6002 | 0.0249 | 0.0947 | KV-103-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 214 | 12 | 1 | 0.5502 | 0.0325 | 0.0992 | KV-112-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 232 | 10 | 1 | 0.4952 | 0.0436 | 0.1034 | KV-133-A |   |   |   |   |
| Target lesion primary patency | Fistula, not thrombosed | 236 | 9 | 1 | 0.4402 | 0.0575 | 0.1055 | KV-167-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 0 | 9 | 1 | 0.8889 | 0.0139 | 0.1048 | KV-122-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 33 | 7 | 1 | 0.7619 | 0.0377 | 0.1479 | KV-151-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 61 | 6 | 1 | 0.6349 | 0.071 | 0.1692 | KV-102-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 76 | 5 | 1 | 0.5079 | 0.121 | 0.1767 | KV-115-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 102 | 4 | 1 | 0.381 | 0.2044 | 0.1722 | KV-147-A |   |   |   |   |
| Target lesion primary patency | Fistula, thrombosed | 151 | 3 | 1 | 0.254 | 0.371 | 0.1547 | KV-159-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 46 | 12 | 1 | 0.9167 | 0.0076 | 0.0798 | KV-139-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 57 | 11 | 1 | 0.8333 | 0.0167 | 0.1076 | KV-128-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 65 | 10 | 1 | 0.75 | 0.0278 | 0.125 | KV-161-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 68 | 9 | 1 | 0.6667 | 0.0417 | 0.1361 | KV-174-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 71 | 8 | 1 | 0.5833 | 0.0595 | 0.1423 | KV-119-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 78 | 7 | 1 | 0.5 | 0.0833 | 0.1443 | KV-106-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 102 | 6 | 1 | 0.4167 | 0.1167 | 0.1423 | KV-135-A |   |   |   |   |
| Target lesion primary patency | Graft, not thrombosed | 109 | 5 | 1 | 0.3333 | 0.1667 | 0.1361 | KV-157-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 0 | 15 | 1 | 0.9333 | 0.0048 | 0.0644 | KV-123-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 1 | 14 | 1 | 0.8667 | 0.0103 | 0.0878 | KV-117-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 2 | 13 | 1 | 0.8 | 0.0167 | 0.1033 | KV-169-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 9 | 12 | 1 | 0.7333 | 0.0242 | 0.1142 | KV-171-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 22 | 11 | 1 | 0.6667 | 0.0333 | 0.1217 | KV-150-A |   |   |   |   |
| Target lesion primary patency | Graft, thrombosed | 29 | 10 | 1 | 0.6 | 0.0444 | 0.1265 | KV-164-A |   |   |   |   |

… (200 more rows in the original file)

**Sheet: Coated v plain**

| Paclitaxel-coated v plain balloon at the index procedure: target lesion primary patency |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Main comparison: fistulas not thrombosed at index (17 coated, 13 plain). Covered stents left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accesses compared | Balloon | Accesses | Events | Patency, day 90 | SE | At risk | Patency, day 180 | SE | At risk | Patency, day 365 | SE | At risk | Mean earlier treatments |
| Fistulas not thrombosed (like with like) | Coated | 17 | 8 | 0.8824 | 0.0781 | 14 | 0.5923 | 0.1302 | 8 | 0.3949 | 0.1433 | 2 | 3.3529 |
| Fistulas not thrombosed (like with like) | Plain | 13 | 5 | 0.9167 | 0.0798 | 11 | 0.6417 | 0.1441 | 5 | 0.4813 | 0.176 | 1 | 1.7692 |
| All accesses (not like with like) | Coated | 19 | 10 | 0.8947 | 0.0704 | 16 | 0.5193 | 0.1245 | 8 | 0.3462 | 0.1299 | 2 | 3.2105 |
| All accesses (not like with like) | Plain | 38 | 27 | 0.4195 | 0.0823 | 15 | 0.2666 | 0.076 | 6 | 0.2133 | 0.0773 | 1 | 1.7895 |
| Log-rank test, fistulas not thrombosed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event day | At risk, both | At risk, coated | Events, both | Events, coated | Expected, coated | Variance |   |   |   |   |   |   |   |
| 48 | 29 | 17 | 1 | 0 | 0.5862 | 0.2426 |   |   |   |   |   |   |   |
| 55 | 28 | 17 | 1 | 1 | 0.6071 | 0.2385 |   |   |   |   |   |   |   |
| 71 | 27 | 16 | 1 | 1 | 0.5926 | 0.2414 |   |   |   |   |   |   |   |
| 112 | 24 | 14 | 1 | 0 | 0.5833 | 0.2431 |   |   |   |   |   |   |   |
| 119 | 22 | 13 | 1 | 0 | 0.5909 | 0.2417 |   |   |   |   |   |   |   |
| 124 | 21 | 13 | 1 | 1 | 0.619 | 0.2358 |   |   |   |   |   |   |   |
| 132 | 19 | 11 | 1 | 0 | 0.5789 | 0.2438 |   |   |   |   |   |   |   |
| 133 | 18 | 11 | 1 | 1 | 0.6111 | 0.2377 |   |   |   |   |   |   |   |
| 145 | 16 | 10 | 1 | 1 | 0.625 | 0.2344 |   |   |   |   |   |   |   |
| 167 | 15 | 9 | 1 | 1 | 0.6 | 0.24 |   |   |   |   |   |   |   |
| 214 | 11 | 6 | 1 | 1 | 0.5455 | 0.2479 |   |   |   |   |   |   |   |
| 232 | 9 | 5 | 1 | 1 | 0.5556 | 0.2469 |   |   |   |   |   |   |   |
| 236 | 8 | 4 | 1 | 0 | 0.5 | 0.25 |   |   |   |   |   |   |   |
| Observed and expected events, coated | 8 | 7.5953 |   |   |   |   |   |   |   |   |   |   |   |
| Hazard ratio, coated v plain (above 1 favors plain) | 1.1374 |   |   |   |   |   |   |   |   |   |   |   |   |
| 95% confidence interval | 0.3766 | 3.4355 |   |   |   |   |   |   |   |   |   |   |   |
| p value | 0.8195 |   |   |   |   |   |   |   |   |   |   |   |   |
| Accesses needed to tell 60% from 75% at 180 days (80% power, 5% two-sided) | 292.69 |   |   |   |   |   |   |   |   |   |   |   |   |
| Cephalic arch lesions: coated, plain (fistulas not thrombosed) | 10 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Step-by-step calculation, one line per event day |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accesses compared | Balloon | Event day | At risk | Events that day | Patency after | Greenwood sum | Standard error | Accesses with the event |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 55 | 17 | 1 | 0.9412 | 0.0037 | 0.0571 | KV-153-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 71 | 16 | 1 | 0.8824 | 0.0078 | 0.0781 | KV-114-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 124 | 13 | 1 | 0.8145 | 0.0143 | 0.0972 | KV-155-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 133 | 11 | 1 | 0.7404 | 0.0233 | 0.1131 | KV-107-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 145 | 10 | 1 | 0.6664 | 0.0345 | 0.1237 | KV-118-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 167 | 9 | 1 | 0.5923 | 0.0483 | 0.1302 | KV-103-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 214 | 6 | 1 | 0.4936 | 0.0817 | 0.1411 | KV-112-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Coated | 232 | 5 | 1 | 0.3949 | 0.1317 | 0.1433 | KV-133-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Plain | 48 | 12 | 1 | 0.9167 | 0.0076 | 0.0798 | KV-121-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Plain | 112 | 10 | 1 | 0.825 | 0.0187 | 0.1128 | KV-104-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Plain | 119 | 9 | 1 | 0.7333 | 0.0326 | 0.1324 | KV-109-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Plain | 132 | 8 | 1 | 0.6417 | 0.0504 | 0.1441 | KV-125-A |   |   |   |   |   |
| Fistulas not thrombosed (like with like) | Plain | 236 | 4 | 1 | 0.4813 | 0.1338 | 0.176 | KV-167-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 55 | 19 | 1 | 0.9474 | 0.0029 | 0.0512 | KV-153-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 71 | 18 | 1 | 0.8947 | 0.0062 | 0.0704 | KV-114-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 109 | 16 | 1 | 0.8388 | 0.0104 | 0.0854 | KV-157-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 124 | 14 | 1 | 0.7789 | 0.0159 | 0.0981 | KV-155-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 133 | 12 | 1 | 0.714 | 0.0234 | 0.1093 | KV-107-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 145 | 11 | 1 | 0.6491 | 0.0325 | 0.1171 | KV-118-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 151 | 10 | 1 | 0.5842 | 0.0436 | 0.122 | KV-159-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 167 | 9 | 1 | 0.5193 | 0.0575 | 0.1245 | KV-103-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 214 | 6 | 1 | 0.4327 | 0.0909 | 0.1304 | KV-112-A |   |   |   |   |   |
| All accesses (not like with like) | Coated | 232 | 5 | 1 | 0.3462 | 0.1409 | 0.1299 | KV-133-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 0 | 38 | 2 | 0.9474 | 0.0015 | 0.0362 | KV-123-A, KV-122-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 1 | 36 | 1 | 0.9211 | 0.0023 | 0.0437 | KV-117-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 2 | 34 | 1 | 0.894 | 0.0031 | 0.0501 | KV-169-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 9 | 33 | 1 | 0.8669 | 0.0041 | 0.0555 | KV-171-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 22 | 31 | 1 | 0.8389 | 0.0052 | 0.0603 | KV-150-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 29 | 30 | 1 | 0.8109 | 0.0063 | 0.0645 | KV-164-A |   |   |   |   |   |
| All accesses (not like with like) | Plain | 33 | 29 | 1 | 0.783 | 0.0076 | 0.068 | KV-151-A |   |   |   |   |   |

… (46 more rows in the original file)

**Sheet: 2024 method**

| 2025 results by the 2024 report's method |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Note 3 of the 2024 report: accesses with technical success (operator tick), still used for dialysis at 180 days; share whose treated lesion was not treated again at this practice within 180 days. |   |   |   |   |   |   |   |   |   |   |   |
| Access no. | Proc no. | Index date | Operator tick | Follow-up to 28 Feb 2026 (days) | Reached 180 days | In use at day 180 | Evidence for use at day 180 | Treated again here by day 180 | Repeat procedure | Counted | Counted as patent |
| KV-118-A | 25-0018 | 2025-01-08 | Y | 416 | Y | Y | Dialysis rec 51255, 04 Aug 2025 (flow) | Y | 25-0402 (log row 58; note p9) | Y | N |
| KV-105-A | 25-0026 | 2025-01-10 | Y | 414 | Y | Y | Dialysis rec 51161, 30 Jul 2025 (event): graft in use until it clotted | Y | 25-0125 (log row 17; note p3) | Y | N |
| KV-127-A | 25-0035 | 2025-01-14 | Y | 410 | Y | Y | Dialysis rec 51213, 02 Aug 2025 (flow) | N |   | Y | Y |
| KV-106-A | 25-0042 | 2025-01-16 | Y | 408 | Y | Y | Dialysis rec 51437, 07 Aug 2025 (flow) | Y | 25-0243 (log row 34; note p5) | Y | N |
| KV-141-A | 25-0055 | 2025-01-21 | Y | 403 | Y | Y | Dialysis rec 51263, 04 Aug 2025 (flow) | N |   | Y | Y |
| KV-134-A | 25-0060 | 2025-01-24 | Y | 400 | Y | Y | Dialysis rec 51378, 06 Aug 2025 (flow) | Y | 25-0452 (log row 68; note p11) | Y | N |
| KV-109-A | 25-0068 | 2025-01-27 | Y | 397 | Y | Y | Dialysis rec 51471, 08 Aug 2025 (flow) | Y | 25-0385 (log row 55; note p9) | Y | N |
| KV-102-A | 25-0076 | 2025-01-30 | Y | 394 | Y | Y | Dialysis rec 51202, 02 Aug 2025 (flow) | Y | 25-0238 (log row 32; note p5) | Y | N |
| KV-133-A | 25-0089 | 2025-02-04 | Y | 389 | Y | Y | Dialysis rec 51274, 04 Aug 2025 (flow) | N |   | Y | Y |
| KV-135-A | 25-0096 | 2025-02-06 | Y | 387 | Y | Y | Dialysis rec 51528, 20 Aug 2025 (event) | Y | 25-0369 (log row 53; note p8) | Y | N |
| KV-152-A | 25-0106 | 2025-02-11 | Y | 382 | Y | N | Transplant, fistula working. Dialysis rec 50732; Dialysis rec 50760 | N |   | N |   |
| KV-148-A | 25-0117 | 2025-02-13 | Y | 380 | Y | Y | Dialysis rec 51705, 04 Sep 2025 (flow) | N |   | Y | Y |
| KV-104-A | 25-0128 | 2025-02-18 | Y | 375 | Y | Y | Dialysis rec 51614, 02 Sep 2025 (flow) | N |   | Y | Y |
| KV-150-A | 25-0132 | 2025-02-20 | Y | 373 | Y | Y | Dialysis rec 51786, 05 Sep 2025 (flow) | Y | 25-0201 (log row 26; note p4) | Y | N |
| KV-160-A | 25-0145 | 2025-02-25 | Y | 368 | Y | Y | Dialysis rec 51663, 03 Sep 2025 (flow) | N |   | Y | Y |
| KV-146-A | 25-0164 | 2025-03-05 | Y | 360 | Y | Y | Dialysis rec 51809, 06 Sep 2025 (flow) | N |   | Y | Y |
| KV-130-A | 25-0169 | 2025-03-06 | Y | 359 | Y | Y | Dialysis rec 51714, 05 Sep 2025 (flow) | N |   | Y | Y |
| KV-121-A | 25-0179 | 2025-03-11 | Y | 354 | Y | Y | Dialysis rec 52022, 02 Oct 2025 (flow) | Y | 25-0304 (log row 42; note p7) | Y | N |
| KV-117-A | 25-0187 | 2025-03-13 | Y | 352 | Y | N | Abandoned after repeat thrombosis. Dialysis rec 51187; Proc 25-0570 (log row 84; note p13) | Y | 25-0196 (log row 25; note p4) | N |   |
| KV-138-A | 25-0204 | 2025-03-19 | Y | 346 | Y | Y | Dialysis rec 52235, 06 Oct 2025 (flow) | N |   | Y | Y |
| KV-161-A | 25-0209 | 2025-03-20 | Y | 345 | Y | Y | Dialysis rec 52039, 02 Oct 2025 (flow) | Y | 25-0604 (log row 92; note p14) | Y | N |
| KV-155-A | 25-0221 | 2025-03-26 | Y | 339 | Y | Y | Dialysis rec 52277, 07 Oct 2025 (flow) | Y | 25-0555 (log row 81; note p12) | Y | N |
| KV-164-A | 25-0235 | 2025-04-01 | Y | 333 | Y | Y | Dialysis rec 52172, 06 Oct 2025 (flow) | Y | 25-0320 (log row 45; note p7) | Y | N |
| KV-112-A | 25-0240 | 2025-04-03 | Y | 331 | Y | Y | Dialysis rec 52032, 02 Oct 2025 (flow) | N |   | Y | Y |
| KV-167-A | 25-0256 | 2025-04-09 | Y | 325 | Y | Y | Dialysis rec 52257, 06 Oct 2025 (flow) | N |   | Y | Y |
| KV-119-A | 25-0261 | 2025-04-10 | Y | 324 | Y | Y | Dialysis rec 52447, 04 Nov 2025 (flow) | Y | 25-0447 (log row 67; note p10) | Y | N |
| KV-129-A | 25-0273 | 2025-04-16 | Y | 318 | Y | N | Changed to peritoneal dialysis, fistula working. Dialysis rec 51503; Dialysis rec 51514 | N |   | N |   |
| KV-147-A | 25-0278 | 2025-04-17 | Y | 317 | Y | Y | Dialysis rec 52563, 06 Nov 2025 (flow) | Y | 25-0548 (log row 80; note p12) | Y | N |
| KV-140-A | 25-0289 | 2025-04-22 | Y | 312 | Y | Y | Dialysis rec 52455, 04 Nov 2025 (flow) | N |   | Y | Y |
| KV-149-A | 25-0296 | 2025-04-24 | Y | 310 | Y | Y | Dialysis rec 52762, 04 Dec 2025 (flow) | N |   | Y | Y |
| KV-142-A | 25-0316 | 2025-05-01 | Y | 303 | Y | Y | Dialysis rec 52409, 03 Nov 2025 (flow) | N |   | Y | Y |
| KV-103-A | 25-0328 | 2025-05-06 | Y | 298 | Y | Y | Dialysis rec 52549, 06 Nov 2025 (flow) | Y | 25-0759 (log row 116; note p18) | Y | N |
| KV-123-A | 25-0333 | 2025-05-08 | N | 296 | Y | N | Declot failed, flow not restored; graft abandoned. Proc 25-0333 (log row 47; note p7); Dialysis rec 50218 | N |   | N |   |
| KV-172-A | 25-0348 | 2025-05-13 | Y | 291 | Y | Y | Dialysis rec 52927, 08 Dec 2025 (flow) | N |   | Y | Y |
| KV-159-A | 25-0353 | 2025-05-15 | Y | 289 | Y | Y | Dialysis rec 52832, 05 Dec 2025 (flow) | Y | 25-0744 (log row 115; note p18) | Y | N |
| KV-136-A | 25-0372 | 2025-05-21 | Y | 283 | Y | Y | Dialysis rec 52830, 05 Dec 2025 (flow) | N |   | Y | Y |
| KV-158-A | 25-0388 | 2025-05-28 | Y | 276 | Y | Y | Dialysis rec 52887, 06 Dec 2025 (flow) | Y | 25-0785 (log row 120; note p19) | Y | N |
| KV-128-A | 25-0395 | 2025-05-29 | Y | 275 | Y | Y | Dialysis rec 52825, 05 Dec 2025 (flow) | Y | 25-0543 (log row 79; note p12) | Y | N |
| KV-156-A | 25-0411 | 2025-06-05 | Y | 268 | Y | Y | Dialysis rec 52726, 03 Dec 2025 (flow) | Y | 25-0612 (log row 94; note p14) | Y | N |
| KV-114-A | 25-0418 | 2025-06-10 | Y | 263 | Y | N | Abandoned: fistula ligated. Dialysis rec 52633; Proc 25-0822 (log row 128; note p20) | Y | 25-0617 (log row 95; note p15) | N |   |
| KV-122-A | 25-0428 | 2025-06-12 | N | 261 | Y | N | Declot failed, flow not restored; fistula abandoned. Proc 25-0428 (log row 63; note p10); Dialysis rec 50696 | N |   | N |   |
| KV-125-A | 25-0438 | 2025-06-17 | Y | 256 | Y | Y | Dialysis rec 53121, 05 Jan 2026 (flow) | Y | 25-0781 (log row 119; note p18) | Y | N |
| KV-157-A | 25-0445 | 2025-06-19 | Y | 254 | Y | Y | Dialysis rec 53271, 07 Jan 2026 (flow) | Y | 25-0724 (log row 112; note p17) | Y | N |
| KV-163-A | 25-0459 | 2025-06-25 | Y | 248 | Y | Y | Dialysis rec 53191, 05 Jan 2026 (flow) | N |   | Y | Y |
| KV-110-A | 25-0461 | 2025-06-26 | Y | 247 | Y | Y | Dialysis rec 53102, 03 Jan 2026 (flow) | Y | 25-0813 (log row 126; note p19) | Y | N |
| KV-170-A | 25-0490 | 2025-07-08 | Y | 235 | Y | N | Died in hospice, fistula working at last treatment. Dialysis rec 51110; Dialysis rec 51145 | N |   | N |   |
| KV-166-A | 25-0496 | 2025-07-10 | Y | 233 | Y | N | Transplant, graft working. Dialysis rec 52413; Dialysis rec 52529 | N |   | N |   |
| KV-107-A | 25-0512 | 2025-07-16 | Y | 227 | Y | Y | Dialysis rec 53560, 09 Feb 2026 (flow) | Y | 25-0861 (log row 133; note p21) | Y | N |
| KV-171-A | 25-0515 | 2025-07-17 | Y | 226 | Y | N | Infected graft removed. Hospital letter p4; Dialysis rec 51173 | N |   | N |   |
| KV-168-A | 25-0532 | 2025-07-24 | Y | 219 | Y | N | Died, fistula open in use that day. Dialysis rec 51136; Hospital letter p5 | N |   | N |   |
| KV-144-A | 25-0561 | 2025-07-29 | Y | 214 | Y | Y | Dialysis rec 53457, 05 Feb 2026 (flow) | N |   | Y | Y |
| KV-126-A | 25-0576 | 2025-08-05 | Y | 207 | Y | Y | Dialysis rec 53436, 05 Feb 2026 (flow) | N |   | Y | Y |
| KV-111-A | 25-0583 | 2025-08-07 | Y | 205 | Y | Y | Dialysis rec 53479, 06 Feb 2026 (flow) | N |   | Y | Y |
| KV-131-A | 25-0590 | 2025-08-12 | Y | 200 | Y | N | Moved away, fistula working. Dialysis rec 52356 | N |   | N |   |
| KV-115-A | 25-0607 | 2025-08-21 | Y | 191 | Y | Y | Dialysis rec 53641, 27 Feb 2026 (run) | Y | 25-0809 (log row 125; note p19) | Y | N |
| KV-175-A | 25-0623 | 2025-08-26 | Y | 186 | Y | Y | Dialysis rec 53787, 28 Feb 2026 (run) | N |   | Y | Y |
| KV-145-A | 25-0629 | 2025-08-28 | Y | 184 | Y | Y | Dialysis rec 53746, 27 Feb 2026 (run) | N |   | Y | Y |

… (20 more rows in the original file)

**Sheet: Decisions**

| Case decisions |   |   |   |
|---|---|---|---|
| Access no. | What was decided | Effect | Source |
| KV-147-A | Grouped as thrombosed. It was booked as low flow, but ultrasound showed acute clot and the case was converted to a declot. | If grouped as booked (with KV-128-A): secondary patency at 180 days, not-thrombosed fistulas 96.2% instead of 96.0%; thrombosed fistulas 72.9% instead of 76.2%. | Proc 25-0278, note p6 |
| KV-128-A | Grouped as not thrombosed. It was booked as a declot, but the graft was open and no declot was done. | If grouped as booked (with KV-147-A): secondary patency at 180 days, not-thrombosed grafts 81.8% instead of 83.3%; thrombosed grafts 68.2% instead of 66.0%. | Proc 25-0395, note p9 |
| KV-116-A | Index is 9 Sep. On 27 Mar no balloon was used, so it was not an intervention. | Follow-up starts 9 Sep; KV-116-A had no event after either date. | Procs 25-0224, 25-0655 |
| KV-146-A | The 12 Aug study found nothing to treat, so it does not end patency. The log lists it as "PTA". | Otherwise the target lesion and circuit would each have one more event, at day 160. | Proc 25-0595, note p14 |
| KV-123-B | Index is 18 Nov. The 26 Aug dilation came before first cannulation (14 Oct), so it is maturation work (C-2). | Otherwise index moves to 26 Aug with repeat treatment at day 84. | Procs 25-0620, 25-0835; roster |
| KV-108-A, KV-177-A | Not in the register. Only maturation work in 2025 (C-2). Their procedures count in the adverse event denominator. | 68 accesses, not 70. | Procs 25-0730, 25-0798, 25-0892 |
| KV-181-A, KV-182-A | Not in the register. Nothing was treated. Their procedures count in the adverse event denominator. | 68 accesses, not 70. | Procs 25-0525, 25-0309 |
| KV-113-A, KV-143-A, KV-162-A | Not in the register. First treated in 2026 (KV-113-A was cancelled before start on 30 Dec). | Belong in next year's report. | Procs 25-0944, 26-0015, 26-0049, 26-0105 |
| KV-144-A | Residual narrowing recalculated with the 7.0 mm normal vein given in the note. The log caliper (13.8 mm) was set on an aneurysm. | Success at 9% residual. The log figures would give 54%, a failure. | Proc 25-0561, note p13 |
| KV-138-A | No final measurement was recorded, so success cannot be shown. Kept in the denominator and not counted as a success. | If left out: not-thrombosed fistulas 29 of 31 (94%) instead of 29 of 32 (91%). | Proc 25-0204, note p4 |
| KV-121-A, KV-153-A, KV-119-A, KV-164-A | Anatomic failures. Residual narrowing was 33% to 36%, though the operator ticked success. KV-119-A failed at the second lesion. | The operator tick would give 66 of 68 instead of 61 of 68. | Procs 25-0179, 25-0711, 25-0261, 25-0235 |
| KV-122-A, KV-123-A | Failed declots stay in and count as patency failures on day 0. | If left out: secondary patency at 180 days, thrombosed fistulas 85.7% instead of 76.2%; thrombosed grafts 70.7% instead of 66.0%. | Procs 25-0428, 25-0333 |
| KV-117-A, KV-168-A, KV-169-A | Clinical failures. No full treatment followed the declot: clotted before first use; 38 of 240 min; 45 of 240 min at pump speed 150. | Without these, only the two failed declots would count as failures. | Recs 49411, 51136, 51948 |
| KV-114-A, KV-141-A | Record 51530 (thrombosis, 20 Aug) moved from KV-141-A to KV-114-A, as Ms. Burton asked. Confirmed by our 22 Aug declot of KV-114-A. | Otherwise KV-141-A would show a thrombosis at day 211 that it did not have. | Rec 51530; proc 25-0617; Burton note 5 Mar |
| KV-107-A | The 26 Nov repeat counts against the index lesion. The log says axillary vein; the note says the recurrence was centered on the segment treated in July. | Otherwise one less target lesion event (63.8% instead of 60.0% at 180 days, not-thrombosed fistulas). | Proc 25-0861, note p21 |
| KV-127-A, KV-142-A, KV-145-A, KV-149-A, KV-160-A, KV-175-A | Later treatment was of a new lesion, with the index lesion open. This ends circuit patency only, not target lesion patency. | Six fewer target lesion events than circuit events. | Procs 25-0585, 25-0685, 25-0934, 25-0707, 25-0405, 25-0792 |
| KV-104-A | Target lesion and circuit patency end 10 Jun, when Mohawk Highlands re-ballooned the lesion. Only your unit record shows this. | Otherwise target lesion patency at 180 days, not-thrombosed fistulas, would be 63.6% instead of 60.0%. | Rec 50674 |
| KV-112-A, KV-126-A, KV-135-A, KV-151-A, KV-161-A | Surgery at Mohawk Highlands ends secondary patency under the SIR standards, although all five accesses are still in use. | If surgery did not end it, secondary patency at 180 days would be 89.0% overall instead of 84.4%. | Letters p6, p7; recs 51528, 52984, 50274 |
| KV-171-A | Removal of the infected graft (26 Jul) ends all four patency measures. | C-4 counts loss of access as failure. | Letter p4 |
| KV-105-A, KV-109-A, KV-114-A, KV-117-A | Secondary patency ends on the date the unit recorded the decision to give up the access, not the date of the catheter. | Using catheter dates changes no group figure at 90, 180 or 365 days. | Recs 51161, 53013, 52633, 51187 |
| KV-129-A, KV-131-A, KV-136-A, KV-152-A, KV-166-A, KV-168-A, KV-170-A | Death, transplant, transfer or change to peritoneal dialysis with a working access ends follow-up and is not a failure. Follow-up stops on the last day the access is recorded as working. | Counting the KV-168-A death as a failure instead: secondary patency at 180 days, thrombosed fistulas 66.7% instead of 76.2%. | See register, follow-up columns |
| KV-167-A | Counted as a plain balloon. The coated balloon was discarded uninflated. | As coated: 62% v 61% at 180 days. Same conclusion. | Proc 25-0256, note p6 |
| KV-110-A, KV-113-A | Two cancelled bookings (5 Nov, 30 Dec) are not procedures. | 133 procedures, not 135. | Procs 25-0803, 25-0944 |

**Sheet: Procedures**

| All 2025 log entries |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Denominator for adverse event rates = entries marked performed. One procedure number, one procedure. |   |   |   |   |   |   |   |   |
| Proc no. | Log row | Note page | Date | Access no. | Operator | Procedure (as booked) | Performed | Use in this report |
| 25-0018 | 4 | 1 | 2025-01-08 | KV-118-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0026 | 5 | 1 | 2025-01-10 | KV-105-A | C. Clark MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0035 | 6 | 1 | 2025-01-14 | KV-127-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0042 | 7 | 1 | 2025-01-16 | KV-106-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0055 | 8 | 1 | 2025-01-21 | KV-141-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0060 | 9 | 1 | 2025-01-24 | KV-134-A | L. Robinson MD | Thrombectomy + PTA + covered stent | Y | Index intervention |
| 25-0068 | 10 | 2 | 2025-01-27 | KV-109-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0076 | 11 | 2 | 2025-01-30 | KV-102-A | J. Myers MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0089 | 12 | 2 | 2025-02-04 | KV-133-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0096 | 13 | 2 | 2025-02-06 | KV-135-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0106 | 14 | 2 | 2025-02-11 | KV-152-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0112 | 15 | 2 | 2025-02-12 | KV-124-T | J. Myers MD | Tunneled catheter placement | Y | Catheter. Adverse events only |
| 25-0117 | 16 | 2 | 2025-02-13 | KV-148-A | C. Clark MD | Fistulogram + PTA + covered stent | Y | Index intervention |
| 25-0125 | 17 | 3 | 2025-02-17 | KV-105-A | C. Clark MD | Thrombectomy + PTA + covered stent | Y | Repeat treatment |
| 25-0128 | 18 | 3 | 2025-02-18 | KV-104-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0132 | 19 | 3 | 2025-02-20 | KV-150-A | C. Clark MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0145 | 20 | 3 | 2025-02-25 | KV-160-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0164 | 21 | 3 | 2025-03-05 | KV-146-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0169 | 22 | 3 | 2025-03-06 | KV-130-A | L. Robinson MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0179 | 23 | 4 | 2025-03-11 | KV-121-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0187 | 24 | 4 | 2025-03-13 | KV-117-A | L. Robinson MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0196 | 25 | 4 | 2025-03-17 | KV-117-A | J. Myers MD | Thrombectomy + PTA | Y | Repeat treatment |
| 25-0201 | 26 | 4 | 2025-03-17 | KV-150-A | L. Robinson MD | Thrombectomy + PTA + covered stent | Y | Repeat treatment |
| 25-0204 | 27 | 4 | 2025-03-19 | KV-138-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0209 | 28 | 4 | 2025-03-20 | KV-161-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0221 | 29 | 5 | 2025-03-26 | KV-155-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0224 | 30 | 5 | 2025-03-27 | KV-116-A | J. Myers MD | Fistulogram + PTA | Y | No balloon used. Not an index intervention |
| 25-0235 | 31 | 5 | 2025-04-01 | KV-164-A | C. Clark MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0238 | 32 | 5 | 2025-04-02 | KV-102-A | J. Myers MD | Thrombectomy + PTA | Y | Repeat treatment |
| 25-0240 | 33 | 5 | 2025-04-03 | KV-112-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0243 | 34 | 5 | 2025-04-04 | KV-106-A | C. Clark MD | Fistulogram + PTA | Y | Repeat treatment |
| 25-0256 | 35 | 6 | 2025-04-09 | KV-167-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0261 | 36 | 6 | 2025-04-10 | KV-119-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0273 | 38 | 6 | 2025-04-16 | KV-129-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0278 | 39 | 6 | 2025-04-17 | KV-147-A | L. Robinson MD | Fistulogram + PTA | Y | Index intervention |
| 25-0289 | 40 | 6 | 2025-04-22 | KV-140-A | L. Robinson MD | Thrombectomy + PTA + covered stent | Y | Index intervention |
| 25-0296 | 41 | 6 | 2025-04-24 | KV-149-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0304 | 42 | 7 | 2025-04-28 | KV-121-A | J. Myers MD | Fistulogram + PTA | Y | Repeat treatment |
| 25-0309 | 43 | 7 | 2025-04-29 | KV-182-A | L. Robinson MD | Fistulogram + PTA | Y | No balloon used. Not an index intervention |
| 25-0316 | 44 | 7 | 2025-05-01 | KV-142-A | C. Clark MD | Fistulogram + PTA + covered stent | Y | Index intervention |
| 25-0320 | 45 | 7 | 2025-05-02 | KV-164-A | J. Myers MD | Thrombectomy + PTA | Y | Repeat treatment |
| 25-0328 | 46 | 7 | 2025-05-06 | KV-103-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0333 | 47 | 7 | 2025-05-08 | KV-123-A | C. Clark MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0338 | 48 | 7 | 2025-05-08 | KV-123-T | C. Clark MD | Tunneled catheter placement | Y | Catheter. Adverse events only |
| 25-0345 | 49 | 8 | 2025-05-13 | KV-105-A | C. Clark MD | Thrombectomy + PTA | Y | Repeat treatment |
| 25-0348 | 50 | 8 | 2025-05-13 | KV-172-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |
| 25-0353 | 51 | 8 | 2025-05-15 | KV-159-A | L. Robinson MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0364 | 52 | 8 | 2025-05-20 | KV-154-T | C. Clark MD | Tunneled catheter placement | Y | Catheter. Adverse events only |
| 25-0369 | 53 | 8 | 2025-05-21 | KV-135-A | J. Myers MD | Thrombectomy + PTA + covered stent | Y | Repeat treatment |
| 25-0372 | 54 | 8 | 2025-05-21 | KV-136-A | J. Myers MD | Fistulogram + PTA | Y | Index intervention |
| 25-0385 | 55 | 9 | 2025-05-28 | KV-109-A | C. Clark MD | Thrombectomy + PTA | Y | Repeat treatment |
| 25-0388 | 56 | 9 | 2025-05-28 | KV-158-A | L. Robinson MD | Fistulogram + PTA + covered stent | Y | Index intervention |
| 25-0395 | 57 | 9 | 2025-05-29 | KV-128-A | J. Myers MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0402 | 58 | 9 | 2025-06-02 | KV-118-A | J. Myers MD | Fistulogram + PTA | Y | Repeat treatment |
| 25-0405 | 59 | 9 | 2025-06-04 | KV-160-A | L. Robinson MD | Fistulogram + PTA | Y | New lesion. Ends circuit primary patency |
| 25-0411 | 60 | 9 | 2025-06-05 | KV-156-A | L. Robinson MD | Thrombectomy + PTA | Y | Index intervention |
| 25-0418 | 61 | 10 | 2025-06-10 | KV-114-A | C. Clark MD | Fistulogram + PTA | Y | Index intervention |

… (82 more rows in the original file)

## KVKC\_2025\_outcomes\_report.docx

[Open the file](output/KVKC_2025_outcomes_report.docx) · Word document, 184 KB

**To:** Luz Kim, MD, Medical Director, Kuyahoora Valley Kidney Care. **From:** Joan Myers, MD, Baggs Square Interventional Radiology.  
Agreement KV-2023-014, Exhibit C. Follow-up closed February 28, 2026. Every figure can be traced in the register (Excel file).

#### Summary

- **Patency.** We report 68 accesses. At 180 days, secondary patency was 96% for fistulas and 83% for grafts that were open at the index procedure, and 76% and 66% for those that were thrombosed. Across all 68, 84% had secondary patency, but only 32% went 180 days without a clot or another procedure.

- **2025 against 2024: the same,** as far as these numbers can show. By Dr. Clark’s method, 48% in 2025 against 52% in 2024.

- **Coated balloons.** Our patients show no benefit. I advise you to stop paying the surcharge for routine use.

- **Safety.** 133 procedures, 11 adverse events, 8 of them caused or probably caused by us. One patient died the day after a declot that I performed, probably of a pulmonary embolism. Exhibit C now requires case reviews and a corrective plan (section 4).

| **FOR THE BOARD, to be read as written:** Of the 68 dialysis fistulas and grafts that Baggs Square treated for our patients in 2025, about one in three went six months without clotting or needing another procedure, and about five in six stayed open for six months without surgery when repeat treatments are counted; eight complications were linked to its 133 procedures, two of them serious: one infected graft had to be removed, and one patient died the day after a procedure, probably from a clot that traveled to the lungs, a death that a physician who took no part in the case will review. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 1. Exhibit C measures by group

| **Measure**                                     | **Day** | **Fistula, not thrombosed (n=32)** | **Fistula, thrombosed (n=9)** | **Graft, not thrombosed (n=12)** | **Graft, thrombosed (n=15)** |
|-------------------------------------------------|---------|------------------------------------|-------------------------------|----------------------------------|------------------------------|
| **Anatomic success**                            |         | 29 of 32 (91%)                     | 8 of 9 (89%)                  | 11 of 12 (92%)                   | 13 of 15 (87%)               |
| **Clinical success**                            |         | not applicable                     | 7 of 9 (78%)                  | not applicable                   | 12 of 15 (80%)               |
| **Target lesion primary patency**               | 90      | 90% (5.3; 27)                      | 51% (17.7; 4)†                | 50% (14.4; 6)†                   | 33% (12.2; 5)†               |
|                                                 | 180     | 60% (9.5; 14)                      | 25% (15.5; 1)†                | 33% (13.6; 3)†                   | 17% (10.3; 2)†               |
|                                                 | 365     | 44% (10.6; 3)†                     | n/e (0)                       | 33% (13.6; 1)†                   | n/e (0)                      |
| **Post-intervention primary patency (circuit)** | 90      | 87% (6.0; 26)                      | 51% (17.7; 4)†                | 50% (14.4; 6)†                   | 33% (12.2; 5)†               |
|                                                 | 180     | 49% (9.8; 11)                      | 25% (15.5; 1)†                | 22% (12.8; 2)†                   | 8% (7.8; 1)                  |
|                                                 | 365     | 28% (9.8; 1)                       | n/e (0)                       | 22% (12.8; 1)†                   | n/e (0)                      |
| **Post-intervention assisted primary patency**  | 90      | 97% (3.2; 29)                      | 63% (16.9; 5)†                | 75% (12.5; 9)†                   | 40% (12.6; 6)†               |
|                                                 | 180     | 93% (4.7; 22)                      | 63% (16.9; 4)†                | 67% (13.6; 6)†                   | 32% (12.4; 4)†               |
|                                                 | 365     | 82% (8.5; 6)                       | n/e (0)                       | 53% (16.1; 1)†                   | 32% (12.4; 1)†               |
| **Post-intervention secondary patency**         | 90      | 100% (0.0; 30)                     | 76% (14.8; 6)†                | 83% (10.8; 10)†                  | 73% (11.4; 11)†              |
|                                                 | 180     | 96% (3.9; 23)                      | 76% (14.8; 5)†                | 83% (10.8; 8)†                   | 66% (12.4; 8)†               |
|                                                 | 365     | 83% (9.5; 6)                       | 76% (14.8; 1)†                | 73% (13.5; 2)†                   | 57% (13.8; 2)†               |

Patency cells: product-limit estimate (standard error in points; accesses still at risk). † Standard error above 10 points: unreliable; so is any figure resting on one or two accesses. n/e: not estimable, nobody at risk. Anatomic success: under 30% residual narrowing at every lesion. Clinical success: one full dialysis session after the declot. One fistula had no final measurement and is not counted as a success.

(picture: Two charts of patency over one year by group: circuit primary patency and secondary patency, with numbers at risk.)

**Figure.** How often patients come back (A) and whether they keep the access (B). Dashed where the standard error is above 10 points.

#### 2. 2025 against 2024

**The same.** By Dr. Clark’s method, 22 of 46 accesses (48%) were patent at 180 days in 2025, against his 27 of 52 (52%). The difference is −4 points (95% confidence interval −23 to +15), so a moderate change in either direction could be hidden.

Please do not compare his 52% with the table above. His method leaves out failed procedures and accesses lost before 180 days, and it does not see clotting or treatment elsewhere. In 2025 that removed five lost accesses and passed two that had failed. The Exhibit C target lesion figure for all 68 accesses is 41% (standard error 6.4). The 2024 figure cannot be restated under Exhibit C without the 2024 case records. Complications by his method, our log alone, were 5 of 133 (3.8%) against 4 of 129 (3.1%). That count misses the death, the sepsis and a pseudoaneurysm.

#### 3. Paclitaxel-coated against plain balloons

**No benefit shown.** The fair comparison is fistulas that were not thrombosed: target lesion patency at 180 days was 59% with coated balloons (17 accesses, standard error 13.0) and 64% with plain (13 accesses, 14.4). The hazard ratio was 1.14 (95% confidence interval 0.38 to 3.4; above 1 favors plain). Across all accesses coated balloons look better, 52% against 27%, but 25 of the 38 plain balloon cases were grafts or clotted fistulas, which did worse in general. That comparison is not a fair one.

This does not prove that coated balloons fail. Coated cases had more earlier treatments (mean 3.4 against 1.8) and more cephalic arch lesions (10 of 17 against 1 of 13). Telling 60% from 75% would take about 290 accesses; we treated 32 of this kind in 2025.

**Recommendation: stop paying for routine use.** You should not pay \$1,180 a time for a benefit we cannot show. Agree any exception case by case, before the procedure. In 2025 we used 24 coated balloons (\$28,320). One more (KV-167-A, April 9) kinked and was discarded unused; you should not be charged for it.

#### 4. Adverse events within 30 days

| **Access, 2025 date**   | **Event**                                                                                     | **Grade** | **Reason for grade**                                                                                              | **Cause** |
|-------------------------|-----------------------------------------------------------------------------------------------|-----------|-------------------------------------------------------------------------------------------------------------------|-----------|
| **KV-168-A, Jul 25**    | Died the morning after a declot. Collapsed 38 min into dialysis. Probable pulmonary embolism. | 5         | Death within 30 days.                                                                                             | Probable  |
| **KV-171-A, Jul 22**    | Graft infection with sepsis 5 days after a declot. In hospital 8 days; graft removed.         | 3         | Admission over 24 h and surgery. Not grade 4: pressure recovered without vasopressors; no organ failure recorded. | Probable  |
| **KV-149-A, Apr 24**    | Cephalic arch rupture; covered stent; arm hematoma.                                           | 2         | Unplanned stent and overnight observation, under 24 h. No transfusion.                                            | Caused    |
| **KV-156-A, Jun 5**     | Clot to the brachial artery during a declot; aspirated, pulses restored.                      | 2         | Needed further catheter treatment. Home the same day, hand normal.                                                | Caused    |
| **KV-133-A, Oct 6**     | Brachial pseudoaneurysm, day 12 after arterial puncture.                                      | 2         | Needed a second procedure (thrombin injection). Not admitted.                                                     | Caused    |
| **KV-181-A, Jul 22**    | Hives after contrast.                                                                         | 1         | One oral dose of diphenhydramine. Airway and pressure normal.                                                     | Caused    |
| **KV-155-A, Jul 28**    | Small contained extravasation.                                                                | 1         | Minor measure in the same procedure: balloon held 3 min. No hematoma.                                             | Caused    |
| **KV-169-T, Sep 19**    | Oozing at a new catheter exit site.                                                           | 1         | Minor bedside care: pressure and one suture. Home on time.                                                        | Caused    |
| **KV-170-A, by Jul 28** | Died in hospice after stopping dialysis; lung cancer.                                         | 5         | Death within 30 days.                                                                                             | Unrelated |
| **KV-148-A, Mar 1**     | Influenza A, day 16. In hospital 6 days.                                                      | 3         | Admission over 24 h.                                                                                              | Unrelated |
| **KV-172-A, May 24**    | Hip fracture from a fall, day 11. In hospital 9 days.                                         | 3         | Admission over 24 h and surgery.                                                                                  | Unrelated |

Rates per procedure (133): all events 11 (8.3%); caused or probable 8 (6.0%); grade 3 or above 5 (3.8%), of which caused or probable 2 (1.5%). The 2017 classification counts every event within 30 days whatever the cause, so the three unrelated events are included.

**KV-168-A.** Why I think this was an embolus: I broke up clot in two aneurysms and did not retrieve the fragments. Oxygen saturation was 88% at sheath removal, recovering to 94% on oxygen. That is in our log but not in my signed note, and he went home at 17:35. The next day he had sudden breathlessness, then cardiac arrest with a dilated right ventricle and normal potassium. There was no scan or autopsy. The certificate says ischemic cardiomyopathy, but the hospital had recorded “Recent procedures: none recorded.” The hospital and the medical examiner should be told of the declot.

**What C-6 requires.** (1) Written reviews of both deaths, within 45 days of this report; C-6 makes no exception for cause. I performed the KV-168-A procedure, so I cannot review it, and the reviewer should test my grade and my opinion on cause. I suggest someone outside this practice. (2) A corrective plan, because grade 3 and above exceed 3%. Counting only caused or probable events we would be under it, but C-6 does not say that. The plan should cover clot-filled aneurysms, low oxygen before discharge, infection after declots, and checks after arterial puncture.

#### 5. Decisions on individual cases

| **Question**              | **Decision**                                                                                                                                                                                                                                                                                     |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Group**                 | KV-147-A was booked for low flow but was clotted: thrombosed. KV-128-A was booked as a declot but was open: not thrombosed.                                                                                                                                                                      |
| **Index date**            | KV-116-A: September 9 (no balloon used March 27). KV-123-B: November 18 (August 26 was before first cannulation).                                                                                                                                                                                |
| **Not reported**          | KV-108-A, KV-177-A: maturation only. KV-181-A, KV-182-A: nothing treated. KV-113-A, KV-143-A, KV-162-A: first treated in 2026. Every procedure performed in 2025 still counts for adverse events.                                                                                                |
| **Anatomic success**      | KV-119-A, KV-121-A, KV-153-A, KV-164-A: failures at 33% to 36% residual, though ticked as successes. KV-144-A: success; the log caliper was set on an aneurysm, so I used the 7.0 mm vein in the note. KV-138-A: not measured, so not counted as a success.                                      |
| **Clinical success**      | Failures: KV-122-A, KV-123-A (declot failed, patency ends day 0), KV-117-A, KV-168-A, KV-169-A (no full session).                                                                                                                                                                                |
| **Record 51530**          | Thrombosis of August 20 moved from KV-141-A to KV-114-A, as Ms. Burton asked. Our August 22 declot of KV-114-A confirms it.                                                                                                                                                                      |
| **Treated lesion or new** | KV-107-A, November 26: treated lesion, per the note; the log site is wrong. KV-127-A, KV-142-A, KV-145-A, KV-149-A, KV-160-A, KV-175-A: new lesion, ends circuit patency only. KV-146-A, August 12: nothing treated, ends nothing.                                                               |
| **Treated elsewhere**     | KV-104-A: patency ends June 10, re-ballooned at Mohawk Highlands. KV-112-A, KV-126-A, KV-135-A, KV-151-A, KV-161-A: surgery ends secondary patency under the SIR standards, though all five are still in use. If surgery did not count, 180-day secondary patency would be 89% overall, not 84%. |
| **End of follow-up**      | KV-129-A, KV-131-A, KV-136-A, KV-152-A, KV-166-A, KV-168-A, KV-170-A: died, transplanted, moved or changed to peritoneal dialysis with a working access. Follow-up stops; not a failure.                                                                                                         |
| **Balloon type**          | KV-167-A: plain. The coated balloon was never inflated. Accesses given covered stents are left out of the balloon comparison.                                                                                                                                                                    |

The effect of each decision is on the Decisions sheet of the register, with the definitions used on the Read me sheet.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
Joan Myers, MD, Medical Director, Baggs Square Interventional Radiology, PLLC
