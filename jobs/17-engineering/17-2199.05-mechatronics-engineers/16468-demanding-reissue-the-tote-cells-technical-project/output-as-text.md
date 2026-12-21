# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TH3\_Issue4.xlsx

[Open the file](output/TH3_Issue4.xlsx) · Excel workbook, 45 KB

**Sheet: Issue**

| TH-3 Tote Handling Cell. Technical project file, Issue 4 |   |
|---|---|
| Whitehall Morningside Health System, Engineered Systems. Kept to EP-07 Rev 6. |   |
| Label | AS-FOUND (EP-07 section 8). The machine, the approved changes and the documents do not agree. |
| Issue date | 2026-12-14. Replaces Issue 3, 2026-06-30. Issued on approval by A. Robinson. |
| State of the machine | As of 2026-12-10. From the walkdown and controller upload of 2 and 3 December, plus later work orders: PE-11 replaced and its jumper removed (12-07), ZS-21 moved to R1DI.12 (12-09). Those two were not seen on the walkdown. |
| Read first | Open items OI-01, OI-02 and OI-03 are Priority A. EP-07 requires C. Spencer and G. Howard to be told the same day. |
| Program if the controller fails | TH3\_PLC\_v3.5.dxp, safety signature E27B-5D94. Only after the steps on sheet Software, part A. Not the SD card. Not 3.6. |
| What happened | On 2026-11-14 the controller died after a power dip. The spare loaded project 3.3 of September from the SD card. Programs 3.4 and 3.5 (ECN-031, 033, 034, 036 and the TSH-02 move) were lost. The weight check was then added on top of 3.3 and called 3.6. Proof in the upload: no 3.4 or 3.5 in the … |
| ECN status, 19 notices | In effect: 8; In effect, differs: 3; Part in effect: 4; Not in effect: 2; Superseded: 1; Open: 1 |
| Open items | 27. Priority A: 3, B: 15, C: 9 |
| Sheets |   |
| Register | Every document, its current revision, what has to be revised and to which revision. |
| IO list Rev G | TH3-IO-001 Rev G, 152 points, as wired. Coloured rows differ from Rev F. |
| IO revisions | Revision record of TH3-IO-001. |
| ECN status | ECN-021 to ECN-039 as the machine is, and the changes that have no ECN. |
| Software | A: if the controller fails. B: controller settings. C: drives. D: HMI and scanner. E: program files and which one is master. |
| Open items | 27 items with owner, interim action and what closes each. |
| Assumptions and limits |   |
| Controls owner | J. Friedman has moved. Controls items are proposed to D. Bell. A. Robinson to confirm (OI-17). |
| Files not opened | Only the two controller exports, the 11 marked electrical prints and the signed safety report were available to read. Other documents were checked by name and date in the folder listing of 2026-12-10. What to revise in them comes from the ECNs. |
| Revision letters | ASME Y14.35 skips I, O, Q, S, X and Z, so H goes to J and N goes to P. |
| Distance in OI-01 | An estimate from signed measurements and the settings in the machine, to ISO 13855:2010. It is not a measurement. C. Spencer decides. |
| After the outage | Moving SV-06, SV-07 and SV-14 back changes this issue. The file should then be reissued as Issue 5 with I/O list Rev H. |

**Sheet: Register**

| TH-3 technical project file register. Issue 4, As-found |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| State of the file 2026-12-14. "Revise" keeps the current revision until the new one is released. Current rev is the last approved release. Filter Status = Revise and Type = Drawing for the 14 drawings to redraw. |   |   |   |   |   |   |   |   |   |
| Document no. | Title | Type | Current rev | Rev date | Status | To be revised to | What has to be revised | Because of | Remarks |
| TH3-GA-001 | General arrangement | Drawing | C | 2026-06-26 | Released |   | Nothing now. Goes to Rev D when PX-01 is moved. | ECN-039 (open) | OI-18. Check at that time that ES-4 and gate 2 are shown. |
| TH3-M-010 | Gantry assembly | Drawing | D | 2026-06-26 | Revise | E | Gripper GR-2 (19.6 kg) in place of GR-1. | ECN-033 | OI-16 |
| TH3-M-014 | Gripper assembly GR-1 | Drawing | B | 2026-03-11 | Superseded |   | None. Replaced by TH3-M-022. | ECN-033 | GR-1 is no longer on the machine. |
| TH3-M-016 | Lift transfer assembly | Drawing | B | 2026-03-11 | Released |   | None. |   |   |
| TH3-M-018 | Decant station and guarding | Drawing | D | 2026-09-18 | Revise | E | Light curtain LC-1 is LG30-0900, 30 mm, on the original brackets. | ECN-036 | OI-16 |
| TH3-M-020 | Pneumatic schematic | Drawing | C | 2026-06-26 | Revise | D | Add PS-02 at FRL-3, 4.5 bar. Add SV-14 and nozzle at PE-09. | ECN-022, ECN-034 | OI-16 |
| TH3-M-022 | Gripper assembly GR-2 | Drawing | A | 2026-10-14 | Released |   | None. ADDED TO REGISTER. | ECN-033 | In the folder but was not in the register. Replaces TH3-M-014. M. Ross to confirm the copy is the signed one. |
| TH3-E-001 | One-line and panel marking | Drawing | D | 2026-06-26 | Revise | E | FU3 is Class J 20 A, not 25 A. Until the fuse block is back, C3 is on breaker MB-3020 and the 65 kA marking is not true. | ECN-024 (left off its list), WO-26040370 | OI-02, OI-16 |
| TH3-E-002 | 480 V power distribution | Drawing | F | 2026-06-26 | Revise | G | Branch C3: drive VF20-5, 8.0 A, Class J 20 A. As found the protection is breaker MB-3020. Red mark of 7/30 is out of date. | ECN-024, WO-26040370 | OI-02, OI-16 |
| TH3-E-003 | Safety circuits | Drawing | G | 2026-09-18 | Released |   | None found. |   | Not among the prints supplied. If it names the LC-1 model, it needs LG30-0900. |
| TH3-E-101 | Digital inputs, slot 1 | Drawing | H | 2026-06-26 | Revise | J | PS-02 on 14. TSH-02 moved from 12 to 15. Mark 12 do not use. | ECN-022, WO-26042551 | OI-16. Red mark shows PS-02 only. |
| TH3-E-102 | Digital inputs, slot 2 | Drawing | E | 2026-06-26 | Revise | F | PE-07 on 10. Mark 05 and 09 do not use. | ECN-021, WO-26038549 | OI-16. Draft Rev F (JF, 2026-10-30) is not released. Check it shows 10, not 09. |
| TH3-E-103 | Digital inputs, slot 3 | Drawing | E | 2026-06-26 | Revise | F | PE-16 (lane 2) on 07, PE-15 (lane 1) on 08. | WO-26039674, no ECN | OI-16, OI-21. Red mark is right. |
| TH3-E-104 | Analog inputs, slot 4 | Drawing | C | 2026-06-26 | Revise | D | WT-1 on 05. Point 04 stays spare. | ECN-038 | OI-16. Red mark shows 04, which is wrong. |
| TH3-E-105 | Digital outputs, slot 5 | Drawing | H | 2026-06-26 | Revise | J | Wire SV08 on 08 drives SV-09, lane 2 gate. Wire SV09 on 09 drives SV-08, lane 1 gate. 02 and 03 have no wires as found. | ECN-029, WO-26040501, WO-26043430 | OI-08, OI-16. Red mark (swap at VB-1) was never done. SV-06 and SV-07 go back to 02 and 03 in the outage. |
| TH3-E-106 | Digital outputs, slot 6 | Drawing | E | 2026-10-19 | Revise | F | As found: SV-06 on 11, SV-07 on 12, SV-14 disconnected. | WO-26043430 | OI-08, OI-16. If the wires are moved back before this is drawn, Rev E is right again and stays. |
| TH3-E-107 | Safety I/O, slots 7 and 8 | Drawing | G | 2026-09-18 | Revise | H | LC-1 model LG30-0900. | ECN-036 | OI-16. Red mark is right. |
| TH3-E-108 | Remote I/O R1, gantry | Drawing | C | 2026-06-26 | Revise | D | ZS-21 on 12. Mark 07 do not use. | WO-26045401, no ECN | OI-09, OI-16. LS-13 stays on 11; ignore the red note (OI-26). |
| TH3-E-109 | Remote I/O R2, C4 | Drawing | C | 2026-06-26 | Released |   | None. |   |   |
| TH3-E-120 | Panel MP-3 layout | Drawing | E | 2026-06-26 | Revise | F | VF20-5 in place of VF10-5. FU3 block as it ends up after OI-02. | ECN-024, WO-26040370 | OI-16 |
| TH3-IO-001 | I/O list | List | G | 2026-12-14 | Released |   | Done. Rev G is in this workbook. | All changes to 2026-12-10 | Goes to Rev H when SV-06, SV-07 and SV-14 are moved back (OI-08). |
| TH3-PL-001 | Parts list | List | N | 2026-06-26 | Revise | P | Add PS-02, BR-610, VF20-5, Class J 20 A, IK-2 for GS-2, GR-2, SV-14, LG30-0900, WT-050. Remove what they replaced. Leave ZS-12 and ZS-13 as RS-8M. | ECN-022, 023, 024, 027, 033, 034, 036, 038 | OI-24. N goes to P. ECN-028 is not in effect. |
| TH3-SP-001 | Spare parts list | List | E | 2026-06-26 | Revise | F | VF20-5, GR-2 and LG30-0900 parts. Class J block and 20 A fuses. CX-72S, CX-DO16 and CX-RIO2 stock levels. | ECN-024, 033, 036 | OI-15, OI-24 |
| TH3-NET-001 | Network and address list | List | D | 2026-07-24 | Released |   | None found. | ECN-023 | Issued before VFD-3 was changed. Address is unchanged. Check the model shown. |
| TH3-CAB-001 | Cable schedule | List | D | 2026-06-26 | Revise | E | Add cables for PS-02, GS-2, SV-14 and WT-1. New ends for PE-07, TSH-02, PE-15, PE-16 and ZS-21. | ECN-021, 022, 027, 034, 038 | OI-24 |
| TH3-SW-001 | Cell controller program | Software | 3.5 | 2026-10-28 | Revise | 3.7 | Build from 3.5. Add WeightCheck (ECN-038) and ZS\_21 on R1DI.12. | ECN-031, 033, 034, 036, 038 | MASTER is 3.5, signature E27B-5D94. Load only after sheet Software, part A. OI-03, OI-04. The register had 3.6 as master, which is wrong. |
| TH3-SW-002 | HMI application | Software | 2.4 | 2026-10-20 | Released |   | None. | ECN-030, ECN-035 | Master. 2.4 is in the panel and on the share. |
| TH3-SW-003 | Drive parameter files, VFD-1 to VFD-4 | Software | - | 2026-07-30 | Revise | New VFD-2 and VFD-3 files | Save from the drives. VFD-2 P1.05 2.5. VFD-3 P1.04 48.0 and P1.06 1.4. | ECN-032, ECN-037 | OI-11. VFD-1 and VFD-4 files of 2026-06-20 stay. |
| TH3-SW-004 | Scanner SCN-1 configuration | Software | 2 | 2026-07-24 | Released |   | None. | ECN-023 | Master. File r2 is on the share. |
| TH3-RA-001 | Risk assessment | Safety | B | 2026-06-22 | Revise | C | Gate 2, GR-2, LG30 curtain, weight check. Draft exists. | ECN-027, 033, 036 | OI-20. Rev C draft of 2026-10-27 is not signed. |
| TH3-SRS-001 | Safety requirements specification | Safety | C | 2026-09-18 | Released |   | None found. | ECN-027 | TH3-VR-01 Add. 1 and 2 were done to this revision. |
| TH3-SD-004 | Safety distance calculation, LC-1 | Safety | A | 2026-06-23 | Revise | B | LG30-0900 (30 mm), GR-2, SS1\_Decel 6.5, 10 ms safety task. | ECN-036 | OI-19. Rev B is named in Add. 2 but is MISSING from the folder. Rev A covers the old curtain only. |
| TH3-VR-01 | Safety validation report | Record | - | 2026-06-24 | Signed record |   | Never edited. |   | Configuration of June 2026. |
| TH3-VR-01 Add. 1 | Safety validation, gate 2 | Record | - | 2026-09-17 | Signed record |   | Never edited. | ECN-027 | Program 3.3, signature 91D3-0B5F, old curtain and GR-1. |
| TH3-VR-01 Add. 2 | Safety validation, light curtain LC-1 | Record | - | 2026-10-29 | Signed record |   | Never edited. New results go in an Addendum 3. | ECN-036 | DOES NOT COVER THE MACHINE AS IT RUNS NOW. Valid only with program 3.5 settings. OI-01. |
| TH3-FAT-01 | Factory acceptance record, Corliss Material Systems | Record | - | 2026-02-19 | Signed record |   |   |   |   |
| TH3-SAT-01 | Site acceptance record | Record | - | 2026-04-09 | Signed record |   |   |   |   |
| TH3-OM-001 | Operation and maintenance manual | Manual | D | 2026-10-21 | Revise | E | Overweight check. Fault and lane descriptions against I/O list Rev G. | ECN-038 | OI-24 |
| TH3-PM-001 | Preventive maintenance schedule | Procedure | D | 2026-06-26 | Revise | E | GR-2. SD card rewrite after every approved program change. Stop-time check for LC-1 if C. Spencer asks for it. | ECN-033, OI-12 | OI-24 |
| TH3-LOTO-001 | Energy isolation procedure | Procedure | C | 2026-09-17 | Released |   | None. |   | OI-27. Register showed Rev B. Signed Rev C is in the folder. Rev B superseded. |
| TH3-RP-001 | Controller recovery procedure (SD card) | Procedure | B | 2026-06-26 | Hold | C | Name the master. Take out loading from the present SD card. Add checks after loading. | OI-03, OI-12 | Do not use Rev B. It loads the SD card, which holds 3.3. |
| TH3-TR-001 | Operator training record form | Form | A | 2026-04-09 | Released |   | None. |   |   |
| TH3-V-01 | Manual, Dravik CX-72S controller | Vendor | - | 2025-10-01 | Reference |   |   |   |   |
| TH3-V-02 | Manual, Dravik SV-40 servo drives | Vendor | - | 2025-10-01 | Reference |   |   |   |   |
| TH3-V-03 | Manual, Norrland VF10 drives | Vendor | - | 2024-05-01 | Reference |   |   |   | Still needed for VFD-1, 2 and 4. |
| TH3-V-04 | Manual, Optiline LG14 light curtain | Vendor | - | 2023-11-01 | Superseded |   | None. Replaced by TH3-V-09. | ECN-036 | LG14 is no longer on the machine. |
| TH3-V-05 | Manual, HV-12 operator panel | Vendor | - | 2025-06-01 | Reference |   |   |   |   |
| TH3-V-06 | Manual, gate interlock IK-2 | Vendor | - | 2025-02-01 | Reference |   |   |   |   |
| TH3-V-07 | Manual, lift transfer LT-300 | Vendor | - | 2025-08-01 | Missing |   | Find or get a new copy. |   | OI-23. In the register, not in the folder. |
| TH3-V-08 | Manual, Norrland VF20 drives | Vendor | - | 2026-07-28 | Reference |   | ADDED TO REGISTER. | ECN-024 | In the folder, not in the register. Covers VFD-3. |
| TH3-V-09 | Manual, Optiline LG30 light curtain | Vendor | - | 2026-10-22 | Reference |   | ADDED TO REGISTER. | ECN-036 | In the folder, not in the register. Replaces TH3-V-04. |
| TH3-V-10 | Manual, weight transmitter (WT-1) | Vendor | - | 2026-11-24 | Reference |   | ADDED TO REGISTER. | ECN-038 | In the folder, not in the register. |
| The other controller program files (3.2, 3.3, 3.4, 3.6 and the SD card) are listed with their status on sheet Software, part E. The walkdown, upload and marked prints are still in folder 99 Incoming; M. Ross to file them as evidence for this issue. |   |   |   |   |   |   |   |   |   |

**Sheet: IO list Rev G**

| TH3-IO-001  I/O list, TH-3 Tote Handling Cell |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Revision G   2026-12-14   Issue 4, As-found. Points as wired on 2026-12-10. Yellow rows differ from Rev F. Orange rows need care. |   |   |   |   |   |   |   |   |
| Address | Tag | Description | Signal | Normal state | Location | Wire label | Drawing | Remarks |
| DI1.00 | PB-01 | Cycle start pushbutton | 24 VDC in | NO | OP-3 | PB01 | TH3-E-101 |   |
| DI1.01 | PB-02 | Cycle stop pushbutton | 24 VDC in | NC | OP-3 | PB02 | TH3-E-101 |   |
| DI1.02 | PB-03 | Fault reset pushbutton | 24 VDC in | NO | OP-3 | PB03 | TH3-E-101 |   |
| DI1.03 | PB-04 | Lamp test pushbutton | 24 VDC in | NO | OP-3 | PB04 | TH3-E-101 |   |
| DI1.04 | SS-01A | Mode selector, Auto | 24 VDC in | NO | OP-3 | SS01A | TH3-E-101 |   |
| DI1.05 | SS-01M | Mode selector, Manual | 24 VDC in | NO | OP-3 | SS01M | TH3-E-101 |   |
| DI1.06 | PB-05 | Tote release, decant station | 24 VDC in | NO | OP-3D | PB05 | TH3-E-101 |   |
| DI1.07 | FS-01 | Foot switch, decant station | 24 VDC in | NO | OP-3D | FS01 | TH3-E-101 |   |
| DI1.08 | CR-MCR | Master control relay auxiliary | 24 VDC in | NO | MP-3 | CRMCR | TH3-E-101 |   |
| DI1.09 | PS-01 | Main air pressure OK, 5.5 bar | 24 VDC in | NO | FRL-3 | PS01 | TH3-E-101 |   |
| DI1.10 | PSU-1 | 24 VDC supply healthy | 24 VDC in | NO | MP-3 | PSU1 | TH3-E-101 |   |
| DI1.11 | TSH-01 | X carriage motor overtemperature | 24 VDC in | NO | Gantry X | TSH01 | TH3-E-101 | Closes on high temperature |
| DI1.12 | DO NOT USE | Damaged terminal, no wire | 24 VDC in |   |   |   | TH3-E-101 | Terminal loose. TSH-02 moved to DI1.15 on 2026-10-20. The running program still reads TSH-02 here (OI-05). |
| DI1.13 | SPD-1 | Surge protective device healthy | 24 VDC in | NC | MP-3 | SPD1 | TH3-E-101 |   |
| DI1.14 | PS-02 | Low air pressure trip, 4.5 bar falling | 24 VDC in | NC | FRL-3 | PS02 | TH3-E-101 | ON = low air. Cell fault 33 after 2 s. Contact type taken from the program, confirm (OI-25). A broken wire reads as good air. ECN-022 |
| DI1.15 | TSH-02 | Z hoist motor overtemperature | 24 VDC in | NO | Gantry Z | TSH02 | TH3-E-101 | Closes on high temperature. NOT WATCHED: running program reads DI1.12, so fault 32 cannot come up (OI-05). Program 3.5 reads this point |
| DI2.00 | PE-01 | C1 infeed, tote entering | 24 VDC in | Light on | C1-C3 | PE01 | TH3-E-102 |   |
| DI2.01 | PE-02 | C1 discharge | 24 VDC in | Light on | C1-C3 | PE02 | TH3-E-102 |   |
| DI2.02 | PE-03 | C2 zone 1 | 24 VDC in | Light on | C1-C3 | PE03 | TH3-E-102 |   |
| DI2.03 | PE-04 | C2 zone 2 | 24 VDC in | Light on | C1-C3 | PE04 | TH3-E-102 |   |
| DI2.04 | PE-05 | C2 discharge | 24 VDC in | Light on | C1-C3 | PE05 | TH3-E-102 |   |
| DI2.05 | DO NOT USE | Damaged terminal, no wire | 24 VDC in |   |   |   | TH3-E-102 | Terminal cracked, red tape. PE-07 moved to DI2.10. ECN-021 |
| DI2.06 | PE-06 | C2/C3 transfer clear | 24 VDC in | Light on | C1-C3 | PE06 | TH3-E-102 |   |
| DI2.07 | PE-08 | C3 zone 1 | 24 VDC in | Light on | C1-C3 | PE08 | TH3-E-102 |   |
| DI2.08 | PE-09 | C3 merge, jam detect | 24 VDC in | Dark on | C1-C3 | PE09 | TH3-E-102 |   |
| DI2.09 | DO NOT USE | Damaged terminal, no wire | 24 VDC in |   |   |   | TH3-E-102 | Screw stripped. ECN-021 names this point for PE-07, but it was landed on DI2.10 |
| DI2.10 | PE-07 | C3 infeed, tote present | 24 VDC in | Light on | C1-C3 | PE07 | TH3-E-102 | Moved from DI2.05, 2026-07-09. ECN-021 |
| DI2.11 | LS-01 | Lift transfer up | 24 VDC in | NO | Transfer | LS01 | TH3-E-102 |   |
| DI2.12 | LS-02 | Lift transfer down | 24 VDC in | NO | Transfer | LS02 | TH3-E-102 |   |
| DI2.13 | LS-03 | Transfer guard closed | 24 VDC in | NO | Transfer | LS03 | TH3-E-102 |   |
| DI2.14 | VFD-1F | C1 drive fault | 24 VDC in | NC | MP-3 | VFD1F | TH3-E-102 |   |
| DI2.15 | VFD-2F | C2 drive fault | 24 VDC in | NC | MP-3 | VFD2F | TH3-E-102 |   |
| DI3.00 | PE-10 | C3 discharge to gantry pick | 24 VDC in | Light on | Cell floor | PE10 | TH3-E-103 |   |
| DI3.01 | PE-12 | Pick position, tote squared | 24 VDC in | Light on | Cell floor | PE12 | TH3-E-103 |   |
| DI3.02 | PE-13 | Pick position, stack height high | 24 VDC in | Light on | Cell floor | PE13 | TH3-E-103 |   |
| DI3.03 | PE-14 | Pick position, stack height low | 24 VDC in | Light on | Cell floor | PE14 | TH3-E-103 |   |
| DI3.04 | PE-11 | C3 zone 2 | 24 VDC in | Light on | Cell floor | PE11 | TH3-E-103 | New sensor fitted 2026-12-07. The 24 V jumper of 2026-12-01 is out |
| DI3.05 | VFD-3F | C3 drive fault | 24 VDC in | NC | MP-3 | VFD3F | TH3-E-103 |   |
| DI3.06 | VFD-4F | C4 drive fault | 24 VDC in | NC | MP-3 | VFD4F | TH3-E-103 |   |
| DI3.07 | PE-16 | Decant lane 2, tote in position | 24 VDC in | Light on | Decant | PE16 | TH3-E-103 | Lane 2 is on this point. Swapped with DI3.08 against TH3-E-103 Rev E |
| DI3.08 | PE-15 | Decant lane 1, tote in position | 24 VDC in | Light on | Decant | PE15 | TH3-E-103 | Lane 1 is on this point. Swapped with DI3.07 against TH3-E-103 Rev E |
| DI3.09 | PX-01 | Reject lane gate closed | 24 VDC in | NO | Cell floor | PX01 | TH3-E-103 | Switch still outside the gate post. Same point after ECN-039 |
| DI3.10 | PX-02 | Reject lane full | 24 VDC in | NO | Cell floor | PX02 | TH3-E-103 |   |
| DI3.11 | PX-03 | Decant table raised | 24 VDC in | NO | Decant | PX03 | TH3-E-103 |   |
| DI3.12 | ZS-01 | Pallet stop extended | 24 VDC in | NO | Cell floor | ZS01 | TH3-E-103 |   |
| DI3.13 | ZS-02 | Pallet stop retracted | 24 VDC in | NO | Cell floor | ZS02 | TH3-E-103 |   |
| DI3.14 | SPARE | Spare | 24 VDC in |   |   |   | TH3-E-103 |   |
| DI3.15 | SPARE | Spare | 24 VDC in |   |   |   | TH3-E-103 |   |
| AI4.00 | PT-01 | Header air pressure | 4-20 mA in |   | FRL-3 | PT01 | TH3-E-104 |   |
| AI4.01 | PT-02 | Gripper air pressure | 4-20 mA in |   | Gantry Z | PT02 | TH3-E-104 |   |
| AI4.02 | TT-01 | Panel MP-3 temperature | 4-20 mA in |   | MP-3 | TT01 | TH3-E-104 |   |
| AI4.03 | IT-03 | C3 motor current | 4-20 mA in |   | MP-3 | IT03 | TH3-E-104 |   |
| AI4.04 | SPARE | Spare | 4-20 mA in |   |   |   | TH3-E-104 | Still spare. Red mark on TH3-E-104 showing WT-1 here is wrong |
| AI4.05 | WT-1 | Pick position tote weight | 4-20 mA in |   | Cell floor | WT1 | TH3-E-104 | 0 to 50 kg = 4 to 20 mA. Over 18.0 kg goes to reject. Shield at panel end. ECN-038 |
| AI4.06 | SPARE | Spare | 4-20 mA in |   |   |   | TH3-E-104 |   |
| AI4.07 | SPARE | Spare | 4-20 mA in |   |   |   | TH3-E-104 |   |
| DO5.00 | M1-RUN | C1 conveyor drive run | 24 VDC out |   | MP-3 | M1RUN | TH3-E-105 |   |

… (95 more rows in the original file)

**Sheet: IO revisions**

| TH3-IO-001 revision record |   |   |   |
|---|---|---|---|
| Revisions A to F copied from Rev F. |   |   |   |
| Rev | Date | By | Change |
| A | 2025-11-14 | J. Friedman | First issue for panel build |
| B | 2026-01-22 | J. Friedman | Remote I/O R2 added for C4 |
| C | 2026-03-30 | J. Friedman | Commissioning |
| D | 2026-04-20 | J. Friedman | FS-01, SV-10, PX-03 added |
| E | 2026-05-12 | J. Friedman | TSH-01, TSH-02 remarks. LS-21 added |
| F | 2026-06-26 | J. Friedman | Issue 3. Checked against program 3.2 |
| G | 2026-12-14 |   | Issue 4, As-found. ECN-021, 022, 025, 027, 029, 036, 038. Changes with no ECN: TSH-02, PE-15/PE-16, SV-06, SV-07, SV-14, ZS-21. Four damaged points marked do not use. Checked against the walkdown of 2026-12-03, the controller upload of 2026-12-03 and work orders to 2026-12-10. All aliases in the … |

**Sheet: ECN status**

| ECN-021 to ECN-039. State of the machine at Issue 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Status is what is in the machine, not what the log says (EP-07 section 5). "Closed" in the log does not mean done as approved. |   |   |   |   |   |   |   |
| ECN | Title | Log says | Status at Issue 4 | What is in the machine | Evidence | What is left | Open item |
| ECN-021 | Re-land PE-07 clear of damaged terminal | Closed | In effect, differs | PE-07 works, but is on DI2.10. The ECN says DI2.09. The screw on DI2.09 was stripped too, so both DI2.05 and DI2.09 are dead. | WO-26038549. Walkdown. Upload alias PE\_07 = DI2.10. | Draw PE-07 on DI2.10. The red mark on E-102 does not say which of points 09 and 10 is meant. | OI-16 |
| ECN-022 | Add low air pressure trip switch PS-02 | Closed | In effect | PS-02 at FRL-3, dial 4.5 bar, wired to DI1.14. 2 s delay and fault 33 in the running program. | WO-26038869. Walkdown. Upload AirLowTmr 2000 ms. | E-101, M-020, parts list and cable schedule not yet updated. | OI-16, OI-24 |
| ECN-023 | Replace infeed barcode scanner | Closed | In effect | BR-610 fitted, address 10.31.3.51, module profile in the running program. | WO-26039074. Walkdown. Upload module SCN1. | Parts list not yet updated. | OI-24 |
| ECN-024 | Replace C3 conveyor drive VFD-3 (obsolete VF10) | Closed | In effect, differs | VF20-5 is fitted and runs. FU3 Class J block is gone: a 20 A breaker MB-3020 has been in its place since 2026-09-03. The ECN calls for Class J 20 A fuses in the existing block. | WO-26039248, WO-26040370. Walkdown. | Put the Class J block and fuses back. E-001 also shows FU3 as 25 A and was left off the ECN. | OI-02 |
| ECN-025 | Relocate emergency stop ES-4 to decant station | Closed | In effect | ES-4 on the right-hand post of the decant station, 1,050 mm up. Stop string wiring unchanged. Tested. | WO-26039495. Walkdown. Monthly test 2026-12-04. | Test sheet ES-0807 is not in the folder. | OI-23 |
| ECN-026 | Raise C3 conveyor speed | Closed | Superseded | Replaced by ECN-032. 52 Hz is no longer set. | ECN-032. Walkdown VFD-3 P1.04 = 48.0. | None. |   |
| ECN-027 | Convert service gate 2 from bolted panel to interlocked gate | Closed | In effect | Gate hinged, GS-2 on SDI7.06 and SDI7.07. GS2\_OK is in K1, K2, SS1-Z and STO-XY in the running safety task, signature 91D3-0B5F. | WO-26040804, WO-26040910. Walkdown. Upload. TH3-VR-01 Add. 1. | Parts list and cable schedule not yet updated. The controller now has firmware 7.2.4; validation was on 7.2.1. | OI-01, OI-24 |
| ECN-028 | Replace gripper reed switches ZS-12 and ZS-13 | Closed | Not in effect | Old reeds RS-8M are still fitted. The CS-8E switches had the wrong plug (M12, ours are M8) and were returned for credit. | WO-26039987. Walkdown. | Order CS-8E with M8 plug and fit. Do not take CS-8E into the parts list until then. | OI-10 |
| ECN-029 | Correct decant lane gate valves SV-08 / SV-09 | Closed | In effect, differs | Lanes open correctly, but by program. The wires are still crossed inside the potted junction at VB-1. SV-09 (lane 2) is driven from DO5.08 and SV-08 (lane 1) from DO5.09. | WO-26040501. Walkdown. Upload aliases SV\_08 = DO5.09, SV\_09 = DO5.08. | The ECN says no drawing or program change. E-105 must change. Never swap the wires as well. Ignore the red mark on E-105. | OI-16 |
| ECN-030 | HMI alarm text and PS-02 alarm | Closed | In effect | Carried in HMI 2.4, which replaced 2.3. | Walkdown, About page 2.4. TH3-OM-001 Rev D. | None. |   |
| ECN-031 | C3 merge jam detection timing | Closed | Not in effect | PE-09 debounce is 20 ms (approved 60). C3 jam timer is 600 ms (approved 400). The approved values were in 3.4 and were lost on 2026-11-14. 600 was set by hand on 2026-11-20. ECN-031 gives 400 as the top of the useful range; over about 500 a second tote can ride up on a jammed one. | Upload. WO-26043430, WO-26044135. | Comes back with the next program. | OI-07 |
| ECN-032 | C3 conveyor speed, revised | Closed | In effect | VFD-3 P1.04 = 48.0 Hz, P1.06 = 1.4 s at the keypad. | WO-26041594. Walkdown. | Saved drive file is older than this change. | OI-11 |
| ECN-033 | Gripper GR-2 for deep totes | Closed | Part in effect | GR-2 is on the gantry (19.6 kg). The program still has the GR-1 mass, 14.2 kg, and the Z following error limit is 8.0 mm (ECN says it stays at 4.0). | WO-26041985, WO-26044271. Walkdown. Upload. | Program settings. M-010, parts and spares lists, PM schedule. GR-1 drawing M-014 is superseded by M-022. | OI-06, OI-16, OI-24 |
| ECN-034 | PE-09 lens blow-off | Closed | Part in effect | Valve SV-14 and nozzle are fitted with air on. The wire is off DO6.11 and taped back, and the routine is not in the running program, so it never pulses. | WO-26042106, WO-26043430. Walkdown. Upload has no BlowOff routine. | Wire back to DO6.11, and the routine, together. | OI-07, OI-08 |
| ECN-035 | HMI 2.4, blow-off counter | Closed | Part in effect | HMI 2.4 is loaded and the shift tote count reads. The blow-off count shows ##### because the running program has no such tag. | Walkdown. WO-26043724. Upload. | Nothing wrong with the HMI. Clears with the next program. | OI-07 |
| ECN-036 | Decant light curtain LC-1 replacement | Closed | Part in effect | LG30-0900 is fitted. The two settings that go with it are not in the machine: Z SS1\_Decel is 4.0 m/s² (approved 6.5) and the safety task is 20 ms (approved 10). Safety signature is 91D3-0B5F (approved E27B-5D94). | Walkdown. Upload. TH3-VR-01 Add. 2 section 1. | Restore the settings and re-measure. TH3-SD-004 Rev B is not in the folder. | OI-01, OI-19 |
| ECN-037 | C2 conveyor acceleration | Closed | In effect | VFD-2 P1.05 = 2.5 s at the keypad. | WO-26043419. Walkdown. | Saved drive file is older than this change. | OI-11 |
| ECN-038 | Overweight tote check at pick position | Closed | In effect | WT-1 on AI4.05, limit 18.0 kg, routine WeightCheck in the running program. The change was made on top of 3.3, not 3.5, and then numbered 3.6. | WO-26044433. Walkdown. Upload. | Routine has to be carried into a program built on 3.5. The red mark on E-104 shows the wrong point (04). | OI-04, OI-13, OI-16 |
| ECN-039 | Relocate reject lane gate switch PX-01 | Open | Open | Not done. PX-01 is still outside the gate post. Approved 2026-12-02, planned for the January shutdown. | Walkdown. | Move the switch, then GA-001 Rev D. | OI-18 |
| Changes in the machine with no ECN (EP-07 section 5: due within five working days, raised by the person who made the change) |   |   |   |   |   |   |   |
| Date | Change | Made by | Work order | In the machine now | ECN to be raised by | Recommended outcome | Open item |
| 2026-08-11 | PE-15 and PE-16 found crossed, swapped in program | T. Morris / J. Friedman | WO-26039674 | PE-16 on DI3.07, PE-15 on DI3.08. In program 3.3 and later. | T. Morris | Accept. | OI-21 |
| 2026-09-03 | FU3 fuse block replaced by breaker MB-3020 | G. Alvarado | WO-26040370 | Breaker on C3 branch. | G. Alvarado | Reject. Put Class J back. | OI-02 |
| 2026-10-20 | TSH-02 moved from DI1.12 to DI1.15 | T. Morris / J. Friedman | WO-26042551 | Wire moved. Alias was in 3.5, lost on 2026-11-14. | T. Morris | Accept. Restore the alias. | OI-05 |
| 2026-11-14 | Controller replaced, program 3.3 loaded from SD card, firmware 7.2.1 to 7.2.4. SV-06 and SV-07 moved to slot 6, SV-14 disconnected | G. Alvarado | WO-26043430 | All still so. The new slot 5 card was fitted 2026-11-30, the wires were left on slot 6. | G. Alvarado | Reject the moves and the program. C. Spencer decides on firmware. | OI-01, OI-08 |
| 2026-11-20 | C3 jam timer raised to 600 ms | G. Alvarado | WO-26044135 | 600 ms. | G. Alvarado | Reject. Back to 400. | OI-07 |
| 2026-11-22 | Z following error limit raised from 4 to 8 mm | G. Alvarado | WO-26044271 | 8.0 mm. | G. Alvarado | Reject. Back to 4.0 with the right mass. | OI-06 |
| 2026-12-09 | ZS-21 moved from R1DI.07 to R1DI.12 | G. Alvarado | WO-26045401 | On point 12. Not in the 12-03 upload. | G. Alvarado, by 12-16 | Accept, once the burnt pin is explained. | OI-09 |

**Sheet: Software**

| Controller, drive and HMI software and settings. Approved against what is in the machine |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "In the machine" is the controller upload and keypad readings of 2 and 3 December 2026, plus work orders to 2026-12-10. |   |   |   |   |   |   |
| A. IF THE CONTROLLER FAILS |   |   |   |   |   |   |
| LOAD TH3\_PLC\_v3.5.dxp, safety signature E27B-5D94. On the share in 03 Software\\Controller. Not the SD card (3.3). Not 3.6. Do not load it before steps 1 to 3 are done. |   |   |   |   |   |   |
| 1.  Lock out to TH3-LOTO-001 Rev C. LOAD switch at OFF, SD card out of the slot. |   |   |   |   |   |   |
| 2.  Move three wires back to where 3.5 expects them: SV06 from DO6.11 to DO5.02. SV07 from DO6.12 to DO5.03. SV14 (taped back in the duct) to DO6.11. Skip only if the label on each point shows it is already done. |   |   |   |   |   |   |
| 3.  Check the file before loading: project 3.5, signature E27B-5D94 (OI-14). |   |   |   |   |   |   |
| 4.  Load 3.5. Change one alias: ZS\_21 to GantryIO:1:I.12, because ZS-21 is on point 12 now. Without it the gantry stops after gripping. This is standard program and does not change the safety signature. |   |   |   |   |   |   |
| 5.  Read back and compare with part B: signature E27B-5D94, safety task 10 ms, Z SS1\_Decel 6.5, mass 19.6, following error 4.0, debounce 60, C3 jam timer 400. The signature does not cover the Z settings, so read them too. |   |   |   |   |   |   |
| 6.  In Manual: jaws open and close, rotate, both lane gates. Then, gripper empty and nobody in the cell, turn the selector to Auto but do not press cycle start. Within 10 minutes SV-14 must blow at PE-09 and the jaws must not move. |   |   |   |   |   |   |
| 7.  Do not start the cycle until C. Spencer has released the light curtain. Firmware on the new controller may differ from the validated 7.2.1. |   |   |   |   |   |   |
| 8.  3.5 has no overweight check. Weigh suspect totes by hand, limit 18 kg, until 3.7 is released. |   |   |   |   |   |   |
| When 3.7 is released (OI-04) it becomes the master and steps 2, 4 and 8 fall away. |   |   |   |   |   |   |
| B. CONTROLLER TH3\_CELL |   |   |   |   |   |   |
| Item | Approved | Approved by | In the machine | Agrees? | What it means | Open item |
| Project | 3.5, plus the ECN-038 routine | ECN-036, ECN-038 | 3.6. Really 3.3 of September with later edits | NO | 3.4 and 3.5 are not in its revision history. | OI-04 |
| Firmware | 7.2.1 (as validated) | TH3-VR-01 Add. 2 | 7.2.4 | NO | Came with the spare controller. C. Spencer to accept or put back. | OI-01 |
| Safety signature | E27B-5D94 | ECN-036, Add. 2 | 91D3-0B5F (2026-09-15) | NO | This is the 3.3 safety task. Gate 2 is in it. The LG30 settings are not. | OI-01 |
| Safety task period | 10 ms | ECN-036 | 20 ms | NO | 62 ms through the controller, not 36. | OI-01 |
| Z\_Hoist SS1\_Decel | 6.5 m/s² | ECN-036 | 4.0 m/s² | NO | Longer stop when the curtain is broken. | OI-01 |
| Z\_Hoist EndEffectorMass | 19.6 kg | ECN-033 | 14.2 kg | NO | Mass of the old gripper. | OI-06 |
| Z\_Hoist FollowingErrorLimit | 4.0 mm | ECN-033 | 8.0 mm | NO | Opened by hand 2026-11-22. | OI-06 |
| PE09\_Debounce | 60 ms | ECN-031 | 20 ms | NO | Wrap tails get through as false jams. | OI-07 |
| JamTmr\_C3 | 400 ms | ECN-031 | 600 ms | NO | Raised by hand 2026-11-20. Over the top of the useful range. | OI-07 |
| Routine BlowOff (500 ms every 10 min) | In the program | ECN-034 | Not there | NO | Lens is not blown clean. HMI counter shows #####. | OI-07 |
| Routine WeightCheck, WT1\_Limit | In the program, 18.0 kg | ECN-038 | In the program, 18.0 kg | Yes | Not in 3.5. Carry into 3.7. | OI-04 |
| AirLowTmr, fault 33 | 2000 ms | ECN-022 | 2000 ms | Yes |   |   |
| Alias TSH\_02 | DI1.12 on Rev F. Wire is on DI1.15 (no ECN) | Alias DI1.15 in 3.5 | DI1.12 | NO | Program reads a point with no wire. | OI-05 |
| Alias SV\_06 / SV\_07 | DO5.02 / DO5.03 | I/O list Rev F, 3.5 | DO6.11 / DO6.12 | NO | Matches the wires as found, but not approved. | OI-08 |
| Alias SV\_14 | DO6.11 | ECN-034 | Not there | NO | Wire taped back. | OI-08 |
| Alias ZS\_21 | R1DI.07 | I/O list Rev F | R1DI.12 (work order; upload of 12-03 is older) | NO | Matches the wire as found. No ECN yet. | OI-09 |
| Alias PE\_07 | DI2.09 | ECN-021 | DI2.10 | NO | Works. Matches the wire. Keep. | OI-16 |
| Alias SV\_08 / SV\_09 | DO5.08 / DO5.09 with wires swapped at VB-1 | ECN-029 | DO5.09 / DO5.08, wires not swapped | NO | Works. Keep. Do not swap the wires as well. | OI-16 |
| Alias PE\_15 / PE\_16 | DI3.07 / DI3.08 on Rev F (no ECN) | Swapped in 3.3 and 3.5 | DI3.08 / DI3.07 | NO | Works. Matches the wires. Keep. | OI-21 |
| GS2\_OK in safety task | In K1, K2, SS1-Z, STO-XY | ECN-027 | In all four | Yes |   |   |
| X and Y axes, taught positions 1 to 7, home offsets, other timers | As 3.5 | 3.5 archive | Same as 3.5 | Yes | Compared value by value. Loading 3.5 does not change the taught positions. |   |
| SD card | Copy of the master | EP-07 section 7 | 3.3, written 2026-09-22 | NO | Take it out. | OI-03 |
| LOAD switch | No document sets it. OFF is recommended until a right card is made | - | CPU REPLACE | NO | Loads 3.3 by itself after a memory loss. | OI-03 |
| C. DRIVES (settings are kept in the drive, not in the controller) |   |   |   |   |   |   |
| Item | Approved | Approved by | In the machine | Agrees? | What it means | Open item |
| VFD-1 (C1) VF10-3, P1.04 / P1.05 / P1.06 | As file VFD1\_2026-06-20.prm | Issue 3 | 45.0 Hz / 1.0 s / 1.0 s | See note | No change notice since Issue 3. The saved file could not be read, so compare it with the keypad. | OI-11 |
| VFD-2 (C2) VF10-3, P1.04 / P1.06 | As file VFD2\_2026-06-20.prm | Issue 3 | 45.0 Hz / 1.0 s | See note | No change notice since Issue 3. The saved file could not be read, so compare it with the keypad. | OI-11 |
| VFD-2 P1.05 accel | 2.5 s | ECN-037 | 2.5 s | Yes | File VFD2\_2026-06-20.prm is older than this change. | OI-11 |
| VFD-3 (C3) VF20-5, P1.04 preset 1 | 48.0 Hz | ECN-032 | 48.0 Hz | Yes | File VFD3\_2026-07-30.prm is older than this change. | OI-11 |
| VFD-3 P1.06 decel | 1.4 s | ECN-032 | 1.4 s | Yes | File is older than this change. | OI-11 |
| VFD-3 P1.05 accel | As file VFD3\_2026-07-30.prm | ECN-024 | 1.0 s | See note | No change notice since the drive was fitted. Compare file with keypad. | OI-11 |
| VFD-3 branch protection | Class J 20 A, FU3 | ECN-024 | Breaker MB-3020 | NO | 14 kA breaker, 5 kA drive rating, 31.2 kA available. | OI-02 |
| VFD-4 (C4) VF10-3, P1.04 / P1.05 / P1.06 | As file VFD4\_2026-06-20.prm | Issue 3 | 40.0 Hz / 1.0 s / 1.0 s | See note | No change notice since Issue 3. The saved file could not be read, so compare it with the keypad. | OI-11 |
| Servo drives X, Y, Z (SV-40) | In the controller project |   | In the controller project | See note | No separate file. The controller sends the settings when it connects. A replaced servo drive gets whatever the controller holds. |   |
| D. HMI AND SCANNER |   |   |   |   |   |   |
| Item | Approved | Approved by | In the machine | Agrees? | What it means | Open item |
| HMI application, HV-12 panel OP-3 | 2.4 | ECN-035 | 2.4 | Yes | Right version. The ##### counter is a controller fault, not an HMI fault. | OI-07 |
| Scanner SCN-1, BR-610 | Configuration r2, 10.31.3.51 | ECN-023 | BR-610 at 10.31.3.51, r2 loaded 2026-07-22 | Yes | Configuration was not read back on the walkdown. |   |
| E. PROGRAM FILES. ONE MASTER FOR EACH DEVICE (EP-07 section 7) |   |   |   |   |   |   |
| Image | Where it is | What is in it | Safety signature | Status | Use | Open item |
| Controller 3.5, TH3\_PLC\_v3.5.dxp | Share, 03 Software\\Controller | All approved changes to 2026-10-28. No weight check. | E27B-5D94 | MASTER | The only program validated with the curtain and gripper on the machine. Load only as in part A. | OI-03, OI-14 |
| Controller 3.7 | Does not exist yet | 3.5 + WeightCheck + ZS\_21 on R1DI.12 | Must read E27B-5D94 | To be built | Becomes the master when released. Number 3.6 is used up. | OI-04 |
| Controller 3.6 (running) | In the machine only. Upload of 12-03 in 99 Incoming | 3.3 + SV-06/07 moves + jam timer 600 + following error 8 + WeightCheck. ZS\_21 move is later than the upload. | 91D3-0B5F | Hold | Do not load. Source for the WeightCheck routine only. Register had it as master. | OI-04 |
| SD card copy of 3.3 | In the controller, label "TH3 3.3 9/22 JF" | 3.3 as of 2026-09-22 | 91D3-0B5F | Hold | Take out and tag. Loads by itself. | OI-03 |
| Controller 3.4 | Not on the share | ECN-031, 033, 034 | Not known | Superseded | Contained in 3.5. No action. |   |

… (7 more rows in the original file)

**Sheet: Open items**

| Open items at Issue 4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Priority A: could hurt someone. B: machine could be damaged, stopped or wrongly repaired. C: paperwork only. "Outage" is the one planned stop needed before January 4. |   |   |   |   |   |   |   |
| No. | Priority | What is wrong | Where the evidence is | Until it is closed | Owner | What closes it | Needed by |
| OI-01 | A | LIGHT CURTAIN LC-1 IS TOO CLOSE FOR THE WAY THE Z HOIST NOW STOPS.<br>On 2026-11-14 the spare controller loaded 3.3 from the SD card and the light-curtain settings of ECN-036 were lost. The LG30 curtain is fitted but the hoist stops at the old, slower rate.<br>Estimate: 9 ms curtain + 62 ms … | Upload 12-03: SS1\_Decel 4.0, task 20 ms, signature 91D3-0B5F. TH3-VR-01 section 5 and Add. 2 section 2. Walkdown 518 mm. WO-26043430, WO-26045026. | Stop Auto running at TH-3 until C. Spencer has agreed in writing how the decant opening is protected. Tell C. Spencer and G. Howard today. | C. Spencer | Approved program in the machine with SS1\_Decel 6.5, safety task 10 ms, signature E27B-5D94. The signature does not cover SS1\_Decel, so check both. C. Spencer accepts firmware 7.2.4 (validated on 7.2.1), re-measures stop time with GR-2, and signs a new TH3-VR-01 Addendum 3. | Today, then before restart |
| OI-02 | A | C3 DRIVE IS ON A BREAKER THAT IS NOT RATED FOR THIS PANEL.<br>FU3 (Class J) was replaced by breaker MB-3020. It can interrupt 14 kA. 31.2 kA is available at MP-3. Without Class J or CC fuses, drive VF20-5 is rated 5 kA. The 65 kA on the panel door is not true while the breaker is there. A short … | WO-26040370 (2026-09-03). Walkdown. TH3-E-001 fault current. Component data, VF series and MB series. | Keep the MP-3 door shut. If the C3 breaker trips, do not reset it: lock out and call. No Class J block was in stores on 09-03, so order block and fuses now. | T. Morris | Class J 3-pole fuse block and three Class J 20 A fuses fitted as FU3, breaker removed, checked against TH3-E-001. C. Spencer decides whether C3 may run until the block arrives. | Order today. Fit in the outage |
| OI-03 | A | LOADING A PROGRAM TODAY CAN MAKE THE MACHINE WORSE.<br>The SD card in the controller holds 3.3 and LOAD is at CPU REPLACE. If memory is lost again, or the controller is changed, 3.3 comes back by itself with the old light-curtain settings.<br>3.5 is the right program but not on the wiring of today: … | Walkdown, controller and card. WO-26041213, WO-26043430. 3.5 archive: SV\_14 = DO6.11, routine BlowOff. Component data, CX-72S. | Set LOAD to OFF. Take the card out, tag it "3.3, do not use", give it to M. Ross. If memory is lost the cell then stays down, which is the safe result. Load nothing until the wires are moved (sheet Software, part A). | T. Morris | SV06, SV07 and SV14 wires back as approved (OI-08), approved program loaded, and a new card written and read back from that program. | Today |
| OI-04 | B | NO SAVED PROGRAM MATCHES THE APPROVED MACHINE.<br>3.5 has all approved changes to October but not the weight check. The running 3.6 has the weight check but was built on 3.3. The running program is not saved: 3.6 is not on the share, and ZS\_21 was re-pointed after the 12-03 upload. | Upload and 3.5 archive compared line by line. Folder listing 12-10. WO-26045401. | Take a fresh upload now and save it as a record. Do not name it master. | D. Bell (proposed) | Project 3.7 made from 3.5, plus routine WeightCheck and its tags, plus ZS\_21 on R1DI.12. Own ECN. Safety signature still E27B-5D94. Approved, loaded, saved to the share. Then 3.7 becomes the master. | Built and reviewed before the outage |
| OI-05 | B | Z HOIST MOTOR OVERTEMPERATURE IS NOT BEING WATCHED.<br>The thermostat is wired to DI1.15. The running program looks at DI1.12, which has no wire. Fault 32 cannot come up. It has been like this since 2026-11-14. | WO-26042551. Walkdown DI1.12 and DI1.15. Upload alias TSH\_02 = DI1.12. | Check hoist motor temperature by hand every shift while the cell runs. | D. Bell (proposed) | TSH\_02 points to DI1.15 (already so in 3.5). Thermostat heated, fault 32 seen. | In the outage. Can be done sooner |
| OI-06 | B | Z HOIST IS TUNED FOR THE WRONG GRIPPER.<br>GR-2 is 19.6 kg, the program has 14.2. That is the likely cause of the three following error trips on 2026-11-22, when the limit was opened from 4 to 8 mm. | Upload. ECN-033. WO-26044271. Walkdown, gripper plate. | Do not open the limit any further. If it trips again, stop and call. | D. Bell (proposed) | EndEffectorMass 19.6 and FollowingErrorLimit 4.0 in the machine, no trips in one full shift. | In the outage |
| OI-07 | B | C3 JAM DETECTION IS OUT OF RANGE AND THE LENS BLOW-OFF IS DEAD.<br>Jam timer 600 ms (approved 400), debounce 20 ms (approved 60), and SV-14 never pulses. False jams come from the dusty lens. At 600 ms a second tote can ride up on a jammed one. The HMI blow-off counter shows #####. | Upload. ECN-031 attachment A. WO-26044135, WO-26044618. Walkdown. | Wipe the PE-09 lens every shift. Do not raise the timer. | D. Bell (proposed) | Debounce 60, jam timer 400, BlowOff routine running, SV-14 seen to pulse, HMI counter counting. | In the outage |
| OI-08 | B | GRIPPER VALVES ARE ON THE WRONG OUTPUT CARD POINTS.<br>SV-06 is on DO6.11 and SV-07 on DO6.12 since the 2026-11-14 repair. SV-14 was taken off DO6.11. The slot 5 card was replaced on 2026-11-30 and all 16 points work, so there is no reason to stay there. | WO-26043430, WO-26044796. Walkdown. | Leave the wires alone while 3.6 is running. They move only together with the program change. | T. Morris | Locked out: SV06 to DO5.02, SV07 to DO5.03, SV14 to DO6.11. Then load the program, then test jaws, rotate and blow-off. I/O list goes to Rev H. | In the outage |
| OI-09 | B | GANTRY I/O BLOCK R1, PIN 7 IS BURNT.<br>ZS-21 was moved to point 12. The cause was not looked for. An input draws about 6 mA and should not burn a pin. The Z upper limit and X overtravel switches are on the same block. | Walkdown (warm, discoloured). WO-26045401. | Do not use R1DI.07. Look at the connector each week. | T. Morris | Cause found, block and connector inspected and replaced if damaged, ZS-21 proved over 20 totes. ECN raised. | Inspect in the outage |
| OI-10 | B | GRIPPER JAW SWITCHES ZS-12 AND ZS-13 ARE STILL THE REEDS THAT STICK CLOSED. ECN-028 was closed but not done. | WO-26039987. Walkdown. | If a "jaw closed" signal stays on with jaws open, suspect the reed. | T. Morris | CS-8E with M8 plug ordered, fitted and tested. | Order now |
| OI-11 | B | SAVED DRIVE FILES FOR VFD-2 AND VFD-3 ARE OUT OF DATE.<br>VFD-2 file is older than ECN-037, VFD-3 file older than ECN-032. Parameters live in the drive, so a replacement drive loaded from these files gets the wrong speed and ramps. | Folder listing. ECN-032, ECN-037. Walkdown keypad readings. | After any drive change set the values on sheet Software, part C, by hand. | D. Bell (proposed) | New files saved from VFD-2 and VFD-3 and put on the share. VFD-1 and VFD-4 files compared with the keypads. | 2026-12-30 |
| OI-12 | B | RECOVERY PROCEDURE TH3-RP-001 POINTS TO THE SD CARD, WHICH HOLDS THE WRONG PROGRAM. The card was last written 2026-09-22 and the next write is only due in December. Versions 3.4, 3.5 and 3.6 came after it. | Walkdown. WO-26041213. Register. | Do not use RP-001 Rev B. | D. Bell (proposed) | RP-001 Rev C: names the master, says where it is, lists the checks after loading, and says the card is rewritten after every approved program change. Tried once by a night technician. | Before 2027-01-04 |
| OI-13 | B | WEIGHT CHECK NEEDS PROVING IN NORMAL RUNNING.<br>In the exported program nothing clears RejectReq, lane requests rank ahead of reject at gantry step 40, and the weight is only read at gantry step 0. It may be handled by a system outside the export. | Upload, routines WeightCheck, Gantry, Decant. WO-26044433. | None needed. Watch for overweight totes at the decant table. | D. Bell (proposed) | 18.5 kg tote with a lane request live goes to reject, and the next light tote does not. Done when 3.7 is checked. | In the outage |
| OI-14 | B | CHECK THAT THE 3.5 FILE ON THE SHARE IS THE VALIDATED ONE. TH3\_PLC\_v3.5.dxp is stamped 13:05 on 2026-10-28. The safety signature was made at 16:40 that day. | Folder listing. 3.5 archive, SignatureDate. | Do not load it until this is done. | D. Bell (proposed) | File opened offline: project 3.5, signature E27B-5D94, safety task 10 ms, SS1\_Decel 6.5. If not, J. Friedman supplies the final file. | Today |
| OI-15 | B | SPARES ARE USED UP. Spare CX-72S fitted 2026-11-14. No Class J block in stores on 09-03. Last three Class J 20 A fuses were used on TH-2 on 08-02. No spare output card was in stores on 11-14. | WO-26043430, WO-26040370, WO-26039274, WO-26044796. | Check stores today. | T. Morris | CX-72S, CX-DO16, CX-RIO2, Class J block and 20 A fuses, VF20-5 and LG30-0900 in stores or on order with dates. | Order this week |
| OI-16 | B | 14 DRAWINGS DO NOT SHOW THE MACHINE (status Revise on sheet Register). Four red marks are wrong or out of date. E-104: WT-1 is on 05, not 04. E-105: the VB-1 swap was never done. E-002: fuses were later replaced by a breaker. E-102: PE-07 is on 10, the arrow is unclear. | Marked prints compared with walkdown, upload and work orders. | Use I/O list Rev G, not the drawings or red marks, for any point where they differ. | D. Bell (proposed) | 14 drawings redrawn, checked against the machine and released. Draw after the outage so each is drawn once. E-101 to E-108 first. | 2027-01-22, electrical first |
| OI-17 | B | NOBODY OWNS TH-3 CONTROLS. J. Friedman has moved to another project and EP-07 still names him. | A. Robinson e-mail. EP-07 section 10. | Controls items here are put on D. Bell as a proposal. | A. Robinson | Named Controls owner, and a named person nights can call after January 4. | Before the outage |
| OI-18 | B | PX-01 IS STILL WHERE PALLET JACKS HIT IT. ECN-039 is approved but not done. | ECN-039. Walkdown. | If reject stops working, look at PX-01 first. | T. Morris | Switch moved inside the post, DI3.09 tested, GA-001 Rev D. | January shutdown, or in the outage |
| OI-19 | C | TH3-SD-004 REV B IS MISSING. TH3-VR-01 Add. 2 relies on it. Only Rev A, for the old curtain, is in the folder. | Folder listing. Add. 2 section 2. ECN-036. | The 500 mm in Add. 2 has been re-worked from its own figures and is right for the validated settings. | C. Spencer | Signed Rev B in the folder, Rev A superseded. | Before Addendum 3 |
| OI-20 | C | RISK ASSESSMENT REV C IS NOT SIGNED. Signed Rev B is older than gate 2, GR-2 and the LG30 curtain. | Folder listing: RevC\_unsigned, 2026-10-27. | None. | C. Spencer | Rev C reviewed against this issue and signed. | Before 2027-01-04 |
| OI-21 | C | CHANGES WERE MADE WITHOUT AN ECN. Seven are listed at the foot of sheet ECN status. | Work orders named there. | None. | G. Alvarado | ECNs raised by the people who made the changes: G. Alvarado for five, T. Morris for two. Approved, or the change reversed. | 2026-12-18 (latest one due 12-16) |
| OI-22 | C | ECN LOG SAYS CLOSED FOR NINE ECNs THAT ARE NOT IN THE MACHINE AS APPROVED: 021, 024, 028, 029, 031, 033, 034, 035, 036. | Sheet ECN status. | None. | M. Ross | Log shows Issue 4 status. ECN-028, 031, 033, 034, 035 and 036 reopened until done. ECN-021, 024 and 029 amended. | 2026-12-18 |
| OI-23 | C | RECORDS THAT CANNOT BE FOUND: V-07 lift transfer manual (in the register, not in the folder) and e-stop test sheet ES-0807 (named in ECN-025, in neither). | Folder listing compared with register. | None. | M. Ross | Both found and filed, or replaced from the vendor / re-tested. | 2027-01-29 |
| OI-24 | C | LISTS AND MANUALS BEHIND THE MACHINE: parts list, spare parts list, cable schedule, O&amp;M manual, PM schedule. | Sheet Register, status Revise. | None. | D. Bell (proposed) | Each revised as listed on sheet Register. Revise after the outage. | 2027-01-22 |
| OI-25 | C | CONTACT TYPES TO CONFIRM. PS-02 contact was never written down. VFD-1F to VFD-4F are listed NC, but the program treats ON as a drive fault. | Upload, routines Inputs and Conveyors. Marked print E-101. | For troubleshooting: PS-02 ON means low air, VFD-xF ON means fault. | T. Morris | Checked with a meter, I/O list corrected if needed. | In the outage |
| OI-26 | C | OLD NOTE ON E-108, "LS-13 move to pt 13? HOLD, see me", was never answered. LS-13 is still on point 11. | Marked print E-108. Walkdown. Upload. | None. Do not move LS-13. | G. Alvarado | Says why it was written. Cancelled, or a new ECN. | 2026-12-18 |
| OI-27 | C | REGISTER STILL SHOWED LOTO REV B. Signed Rev C (2026-09-17) is in the folder. | Folder listing compared with register. | Use Rev C for all lockouts. | M. Ross | Rev C at the machine and with both shifts, Rev B withdrawn. | Before the outage |
| Owners marked "proposed": J. Friedman has moved to another project. A. Robinson to confirm the Controls owner (OI-17). |   |   |   |   |   |   |   |

## TH3\_Issue4\_cover\_memo.docx

[Open the file](output/TH3_Issue4_cover_memo.docx) · Word document, 39 KB

**MEMO**

**To** Tim West, Maintenance; Graciela Howard, CSC Operations

**Copy** Ama Robinson

**From** Engineered Systems \[name\]

**Date** December 14, 2026

**Subject** TH-3 technical file, Issue 4 (As-found)

**TH-3 is not running the program that was approved, and it should not run in Auto until its light curtain has been made safe.** When the controller died on November 14, the spare loaded a September program from its SD card. That undid the October changes, including the settings that make the new light curtain safe. Of the 18 ECNs marked closed, nine are not in the machine as approved. Graciela, you asked if no downtime is a problem. It is: one planned stop is needed before January 4.

##### Act on these today

1.  **Light curtain at the decant station.** The hoist now stops more slowly than the curtain was approved for. We estimate it needs at least 619 mm between curtain and hoist. It has 518 mm. A person reaching in could be hit. The monthly rod test still passes because it shows that the hoist stops, not how fast. We recommend stopping Auto until C. Spencer (Machine Safety) agrees other protection in writing. EP-07 requires C. Spencer to be told today.

2.  **C3 drive breaker.** A standard breaker has stood in for the burnt fuse block since September 3. It can interrupt 14 kA, the drive is rated 5 kA without the right fuses, and 31.2 kA is available. Keep the MP-3 door shut. If that breaker trips, lock out and do not reset it. C. Spencer should decide whether C3 may run until the fuse block is back.

3.  **SD card in the controller.** It still holds the September program and will load it again after a memory loss. Take it out, tag it, and set the LOAD switch to OFF.

##### If the controller fails, load 3.5

The program is **TH3_PLC_v3.5.dxp, safety signature E27B-5D94**, on the share under 03 Software\Controller. Do not load the SD card (3.3) or 3.6, the program running now.

**Do not load 3.5 until three wires are moved:** SV06 to DO5.02, SV07 to DO5.03, SV14 to DO6.11. On today’s wiring, 3.5 would open the gripper jaws every 10 minutes in Auto. One input address (ZS-21) also has to be changed after loading. The steps are on the Software sheet, part A. The cell then stays out of Auto until C. Spencer releases it. If nobody is there who can do this, leave it locked out. A new version, 3.7, will replace 3.5 and remove these steps.

##### What Issue 4 is

It is the workbook TH3_Issue4.xlsx: document register, I/O list Rev G, ECN status, software and settings, and 27 open items with owners. It describes the machine as it stood on December 10. It is labelled As-found because machine, approved changes and documents do not agree yet.

| **You can rely on**                                                                                                                                                    | **You cannot rely on**                                                                                                                                              |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **I/O list Rev G**, all 152 points as wired. ZS-21 is from a work order; everything else was seen on the walkdown or checked after it.                                 | **14 drawings**: E-001, E-002, E-101 to E-108, E-120, M-010, M-018, M-020. Some red marks on the prints are wrong too. Where they differ, use Rev G.                |
| **Wire labels, with one exception.** Labels SV08 and SV09 are crossed: SV08 opens lane 2 and SV09 opens lane 1. Do not swap them.                                      | **“Closed” in the ECN log.** Use the ECN status sheet.                                                                                                              |
| **HMI 2.4, and the drive settings** on the Software sheet, as read at the keypads.                                                                                     | **The saved files for VFD-2 and VFD-3.** They are older than the last changes.                                                                                      |
| **E-stops and gate interlocks.** They are in the running program and the e-stops were tested December 4. C. Spencer still has to accept the new controller’s firmware. | **The light curtain report of October 29, the 65 kA plate on the panel door, and the Z hoist overtemperature alarm.** The alarm is looking at a point with no wire. |
| **Lockout procedure Rev C**, signed.                                                                                                                                   | **Recovery procedure RP-001 Rev B.** It loads the SD card.                                                                                                          |

##### What has to happen before January 4

| **What**                                                                                                                                                                                                                                            | **Who**                                                   | **When**         |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|------------------|
| Decide on Auto running and on C3. Pull the card. Check the 3.5 file opens with the right signature.                                                                                                                                                 | C. Spencer, G. Howard, T. Morris, D. Bell\*               | Today            |
| Order the fuse block, 20 A Class J fuses, gripper switches, and spares. The spare controller has been used.                                                                                                                                         | T. Morris                                                 | This week        |
| Build and approve 3.7: 3.5 plus the overweight check and the ZS-21 address. Raise the seven missing ECNs.                                                                                                                                           | D. Bell\*, G. Alvarado, T. Morris                         | Before the stop  |
| **One planned stop. Allow about 33 hours**, the time the October curtain change took (5:00 AM to 2:00 PM next day). Move the wires, refit the fuses, look at the burnt pin on the gantry I/O block, load 3.7, test, re-measure the hoist stop time. | G. Howard sets the date. T. Morris, D. Bell\*, C. Spencer | Before January 4 |
| Sign validation Addendum 3. Write and check a new SD card. Issue recovery procedure Rev C and try it with nights.                                                                                                                                   | C. Spencer, D. Bell\*                                     | End of the stop  |
| Name who owns TH-3 controls now Jonathan has moved, and who nights can call.                                                                                                                                                                        | A. Robinson                                               | Before the stop  |

\* Proposed. Ama to confirm. **If the stop does not happen by January 4, Tim should not take the cell over for Auto running.** After it, the file goes out again as Issue 5 and the drawings are redrawn once, with a target of January 22.
