# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LS2\_equipment\_and\_repair\_record\_2026.xlsx

[Open the file](output/LS2_equipment_and_repair_record_2026.xlsx) · Excel workbook, 84 KB

**Sheet: Start here**

| LS2 electrical equipment and repair record, 2026 |   |
|---|---|
| Life Support Plant 2, lineup LS2: pumps P-201A to P-204B, tank T-205 instruments, and spares. Stands as of December 4, 2026. Replaces the register of December 31, 2025. Prepared for Bernice Fontenot, for use by Otis Holmes, P.E. |   |
| What the record shows |   |
| Subject | Finding |
| Replace: P-201D motor | KD 418807. Insulation has fallen at every test, from 609 to 12 megohm at 40 C, and the drive tripped on ground fault on 11/24 and 12/02. Sheets: Insulation, Causes 4. |
| Do not replace: P-201C drive | The drive is good. One setting makes it trip each time the generator takes the load. Sheets: Causes 1, Drive settings. |
| Do not replace: P-203A motor or drive | Both have already been changed once without effect. The fault is in cable C-203A where it is spliced in floor box PB-7. Sheets: Causes 2, Insulation. |
| Act now: T-205 low-low trip | It did not stop the pumps on 08/27 or on 11/10. The April jumper is probably still in. Sheets: Causes 3, Open items 1 and 2. |
| No 40 hp spare | The storeroom shows one motor on hand. That motor is in P-201D. The spare drive was used in two parts. Sheet: Spares. |
| Wrong line fuses: P-201B | 80 A since the June storm. The drawing calls for 70 A, and six are in stock. Sheet: Open items 11. |
| Not settled by the record | Why the P-201B power unit failed (09/08), why the P-201A coupling failed (10/13), why module C-5523 died (02/24), and three smaller points. Sheet: Causes. |
| Drawings | Six field change notices still have to be drawn: FCN-26-03, 05, 07, 08, 10 and 11. The Revision 4 block says 05 was drawn. It was not. Four motor changes and the LT-205 supply change also need drawing. Sheet: Rev 5 changes. |
| Sheets |   |
| Sheet | What it holds |
| Installed | Motor, power unit, control module and line protection at each position. T-205 instruments. |
| Drive settings | Settings that affect the motor and trips, against the nameplate. |
| Spares | What is on the shelf, whether it can be used, and what was scrapped. |
| Movements | Each motor, power unit and control module through the year. |
| Insulation | Every motor, corrected so that tests can be compared. Chart. |
| Insulation data | The readings as recorded. |
| Failures | One line for each failure or trip. |
| Causes | The 15 problems behind those lines, with support and doubt. |
| Hours and material | By position, without PM. |
| Rev 5 changes | Sheet by sheet. Status of each field change notice. |
| Open items | Action, proposed owner, proposed date. |
| Conflicts | Where documents disagree and which was used. |
| Work order index | All 56 work orders and where each one went. |
| Material lines, Labor lines | Every charge behind the totals. |
| Terms used for causes |   |
| Standing | Meaning |
| Settled | Found by direct inspection or test, or the records together leave no other reasonable cause. |
| Supported | Two or more independent records point to it. A direct check is still to be made. |
| Not settled | The record does not show the cause. No guess is entered. |
| Source names |   |
| Name in this file | Document |
| WO-26-nnnn | CMMS\_work\_orders\_LSP2\_2026.xlsx |
| Shop log mm/dd | LSP2\_shop\_log\_2026.docx |
| Storeroom issue, receipt, on-hand | Storeroom\_LS2\_issues\_and\_spares\_2026.xlsx |
| 2025 register | LSP2\_equipment\_register\_2025-12-31.xlsx |
| Form E-120, Insulation test | Insulation\_tests\_E-120\_2025-2026.xlsx |
| Halsted 26-nnnn | Halsted\_motor\_shop\_reports\_2026.pdf |
| FCN-26-nn | Field\_change\_notices\_FCN-26-01\_to\_11.pdf |
| Drawing E-40n | Drawings\_E-401\_to\_E-404\_Rev4.pdf, Rev 4, 05/29/2026 |
| PLC log | PLC\_LS2\_event\_log\_2026.csv. Its times are UTC. Here they are Chicago time. |
| Drive upload | Drive\_upload\_LSP2\_2026-12-04.txt. Drive clocks are standard time all year. |
| Walkdown 12/04 | Walkdown\_sheet\_LSP2\_2026-12-04.pdf, J. Reynolds |
| Not seen, and assumptions |   |
| Subject | Note |
| Not seen on 12/04 | Power unit labels, line fuses, terminal blocks, panel LSC, the inside of PB-7, and the P-201D motor plate. Entries for these come from the record and are marked. |
| Insulation | Serial numbers were matched to each quarterly test from the dates of the motor changes. |
| Costs | Halsted charges are dated by shop report, since no invoices were supplied. Both modification orders are counted as non-PM work. |
| Dates after the holiday | January 4, 2027 is taken as the first day a pump can be stopped. The monthly generator test fell on the first Tuesday of every month in 2026, so the next is taken as January 5, 2027. |

**Sheet: Installed**

| Installed equipment by position, December 4, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every position, motor first and then the drive or starter. Pumps could not be stopped for the walkdown, so enclosure doors stayed shut. The "How confirmed" column says what was seen and what comes from the record. Amber = changed since the 2025 register. Red = not confirmed or not right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motors (all 460 V, 3 phase) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Service | Enclosure | Asset | Motor serial no. | Make | hp | rpm | Frame | Nameplate A | Service factor | Insul. class | In this position since | Change since 2025 register | How confirmed | Source |
| P-201A | Main filter pump | LS2-1 | M-0172 | KD 431950 | Kessler-Dane | 40 | not recorded | 324T | 46.9 | not recorded | not recorded | 10/14/2026 | CHANGED. Was KD 418806 | Nameplate read 12/04 | Walkdown 12/04; WO-26-0349; Storeroom issue 10/13; Shop log 10/14 |
| P-201B | Main filter pump | LS2-2 | M-0131 | TR 90-3077 | Tri-Rivers | 40 | 1775 | 324T | 50.4 | 1.15 | F | 04/21/2026 | CHANGED. Was KD 418807 | Nameplate read 12/04 | Walkdown 12/04; WO-26-0139; Storeroom issue 04/21; Shop log 04/21; 2025 register |
| P-201C | Main filter pump | LS2-3 | M-0119 | KD 418811 | Kessler-Dane | 40 | 1775 | 324T | 47.8 | 1.15 | F | 06/2019 | No change | Nameplate read 12/04 | Walkdown 12/04; 2025 register (rebuilt 2023, Halsted 23-0871) |
| P-201D | Main filter pump | LS2-4 | M-0118 | KD 418807 | Kessler-Dane | 40 | 1775 | 324T | 47.8 | 1.15 | F | 07/16/2026 | CHANGED. Was TR 90-2214 | NOT READ. Plate covered. Serial is from the record: the log says the motor "back from Halsted off the 40 skid" went in; only KD 418807 fits. Blue frame and no thermostat leads agree. | Shop log 05/12, 07/16; Halsted 26-1302; Storeroom receipt 05/12; Walkdown 12/04 |
| P-202A | Fractionator pump | LS2-5 | M-0140 | KD 402215 | Kessler-Dane | 25 | 1775 | 284T | 30.2 | 1.15 | F | 08/2018 | No change | Nameplate read 12/04 | Walkdown 12/04; 2025 register |
| P-202B | Fractionator pump | LS2-6 | M-0141 | KD 402216 | Kessler-Dane | 25 | 1775 | 284T | 30.2 | 1.15 | F | 08/2018 | No change | Nameplate read 12/04 | Walkdown 12/04; 2025 register |
| P-203A | Chilled water exchanger pump | LS2-7 | M-0155 | TR 90-1402 | Tri-Rivers | 15 | 1765 | 254T | 19.4 | 1.15 | F | 03/26/2026 | CHANGED. Was KD 397740 | Nameplate read 12/04 | Walkdown 12/04; WO-26-0104; Storeroom issue 03/26; 2025 register |
| P-203B | Chilled water exchanger pump | LS2-8 | M-0151 | KD 397741 | Kessler-Dane | 15 | 1765 | 254T | 18.6 | 1.15 | F | 05/2017 | No change | Nameplate read 12/04 | Walkdown 12/04; 2025 register |
| P-204A | Backwash pump | LS2-9 | M-0160 | KD 425090 | Kessler-Dane | 50 | 1775 | 326T | 59 | 1.15 | F | 09/2019 | No change | Nameplate read 12/04 | Walkdown 12/04; 2025 register |
| P-204B | Backwash pump | LS2-10 | M-0161 | KD 425091 | Kessler-Dane | 50 | 1775 | 326T | 59 | 1.15 | F | 09/2019 | No change | PARTLY READ. "KD 4250.." only, last two digits corroded. Register serial used; no document shows a change. | Walkdown 12/04; 2025 register |
| Motor KD 431950: rpm, service factor and insulation class were not written down from the plate. Drawing E-401 Note 1 says all motors are SF 1.15, class F. Read the plate at the next stop. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drives and soft starters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Type | Model | Power unit serial no. |   | Power unit: since, and change |   |   | Control module serial no. |   | Module: since, and change |   |   | Line protection, field and drawing | Other equipment and wiring | Source |
| P-201A | Drive | VX40 | VX40-1107 |   | No change |   |   | C-5521 |   | No change |   |   | Field: 70 A class J<br>E-401: 70 A J | Shaft ground ring and #6 bond lead to ground bus GB-2 (FCN-26-11) | 2025 register; Drive upload 12/04; FCN-26-11; Walkdown 12/04 |
| P-201B | Drive | VX40 | VX40-1121 |   | 09/09/2026. CHANGED. Was VX40-1108 |   |   | C-5522 |   | No change. Moved from VX40-1108 to VX40-1121 on 09/08 |   |   | Field: 80 A class J since 06/18 (70 A not refitted)<br>E-401: 70 A J | Motor has winding thermostats. They are not wired to the drive. | Shop log 06/18, 09/08, 09/09; Storeroom issues 06/18, 09/08, return 09/09; Drive upload 12/04 |
| P-201C | Drive | VX40 | VX40-1109 |   | No change |   |   | C-5544 |   | 02/24/2026. CHANGED. Was C-5523. C-5544 came out of spare VX40-1121 |   |   | Field: 70 A class J<br>E-401: 70 A J | Speed signal on AI2, TB2-5 and TB2-6 (FCN-26-03) | Shop log 02/24; WO-26-0068; Drive upload 12/04; FCN-26-03 |
| P-201D | Drive | VX40 | VX40-1115 |   | No change |   |   | C-5530 |   | No change |   |   | Field: 70 A class J<br>E-401: 70 A J | TB3-9 jumpered to TB3-10 in place of motor thermostat (FCN-26-07) | 2025 register; Drive upload 12/04; FCN-26-07 |
| P-202A | Drive | VX25 | VX25-0871 |   | No change |   |   | C-5402 |   | No change |   |   | Field: 50 A class J<br>E-401: 50 A J | No line reactor. Shared reset button PB-202R (FCN-26-10) | 2025 register; Drive upload 12/04; Shop log 01/22; FCN-26-10 |
| P-202B | Drive | VX25 | VX25-0872 |   | No change. New heatsink fan 07/15 |   |   | C-5403 |   | No change |   |   | Field: 50 A class J<br>E-401: 50 A J | Line reactor LR-202B, 3%, 35 A (FCN-26-01). Shared reset button PB-202R (FCN-26-10) | 2025 register; Drive upload 12/04; WO-26-0245; FCN-26-01, -10; Walkdown 12/04 |
| P-203A | Drive | VX15 | VX15-0702 |   | 08/05/2026. CHANGED. Was VX15-0640 |   |   | C-5561 |   | 08/05/2026. CHANGED. Was C-5310 |   |   | Field: 30 A class J (40 A from 06/11 to 08/05)<br>E-401: 30 A J | Run status on relay R2, terminals 14-15 (FCN-26-08) | Shop log 08/05; WO-26-0262; Storeroom receipt and issue 08/05; FCN-26-08, -09; Drive upload 12/04 |
| P-203B | Drive | VX15 | VX15-0641 |   | No change. New keypad 08/19 |   |   | C-5311 |   | No change |   |   | Field: 30 A class J<br>E-401: 30 A J |   | 2025 register; Drive upload 12/04; WO-26-0288 |
| P-204A | Soft starter | SS-60 | SS60-2231 |   | No change |   |   | None |   | Soft starter, no module |   |   | Field: 100 A breaker<br>E-401: 100 A CB | Bypass contactor K204A. Seal-in on 43-44, wire 2049 (FCN-26-05) | 2025 register; FCN-26-05; WO-26-0146 |
| P-204B | Soft starter | SS-60 | SS60-2232 |   | No change |   |   | None |   | Soft starter, no module |   |   | Field: 100 A breaker<br>E-401: 100 A CB | Bypass contactor K204B. Seal-in on 13-14, wire 2057. New E-stop block 11/25 | 2025 register; Drawing E-403; WO-26-0402 |
| Power unit labels and line fuses were behind closed doors on 12/04. Their entries come from the 2025 register, the shop log, the storeroom and the work orders. Control module serials were read through the keypad port on 12/04 (drive upload). Soft starters have no upload port. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-205 instruments and shared control |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | What it is |   |   |   | Condition on 12/04 |   |   |   |   |   |   |   | Installed | Source |   |
| LT-205 | Level transmitter, T-205, 0 to 2 m |   |   |   | Working. Fed from PS-2 terminals 3 and 4 since 03/17. Drawing E-403 still shows PS-1. No field change notice was written. |   |   |   |   |   |   |   | Serial not recorded | Shop log 03/17, 04/02; WO-26-0097; Drawing E-403 |   |
| LSLL-205 | Low-low float switch, opens at 0.60 m, stops all four P-201 pumps |   |   |   | NOT PROTECTING THE PUMPS. The level was below 0.60 m on 08/27 and 11/10 and the relay did not drop. The 04/09 jumper is probably still in. See Failures lines 35 and 44. |   |   |   |   |   |   |   | New float 05/20/2026. Serial not recorded | WO-26-0125, -0170; FCN-26-04; PLC log 08/27, 11/10 |   |
| CR-205 | Low-low relay, 24 V, fed from PS-2 |   |   |   | Energized without a break since 04/09 05:50:12 |   |   |   |   |   |   |   | Not recorded | Drawing E-402, E-403; PLC log tag LSLL205\_OK |   |
| PS-1 | 24 Vdc supply, 5 A |   |   |   | New, 24.1 V. Now feeds panel lights and spare loop only. |   |   |   |   |   |   |   | 04/02/2026 | WO-26-0118; Shop log 04/02 |   |
| PS-2 | 24 Vdc supply, 5 A |   |   |   | In service. Now feeds LT-205 as well as CR-205 and the drive module auxiliaries. Load not measured. |   |   |   |   |   |   |   | Not recorded | Shop log 03/17; Drawing E-403 |   |
| PB-202R | Fault reset button for P-202A and P-202B, gallery panel |   |   |   | In service |   |   |   |   |   |   |   | 09/15/2026 | FCN-26-10; WO-26-0317 |   |

**Sheet: Drive settings**

| Drive settings that affect the motor and trips |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read from each control module on 12/04/2026 through the keypad port. Red = wrong for the motor now fitted, or the cause of trips. Compare each row with the "Expected" line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Control module | P.042 motor current, A | Motor nameplate A | Setting minus nameplate, A | Difference | P.043 overload factor | P.044 overload class | P.184 power loss action | P.120 accel time, s | P.190 carrier, kHz | P.060 speed signal | P.112 thermostat input | Change to make | Why |
| Expected |   | Nameplate |   | 0 | 0% | 1.00 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off |   | Values on the drives that run without trouble |
| P-201A | C-5521 | 47.8 | 46.9 | 0.9 | 0.0192 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | P.042 to 46.9 A | Set for the old motor |
| P-201B | C-5522 | 47.8 | 50.4 | -2.6 | -0.0516 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | P.042 to 50.4 A. Decide whether to wire the motor thermostats and turn P.112 on | Set for the old motor. Reads low, so it can trip early but does not endanger the motor |
| P-201C | C-5544 | 52 | 47.8 | 4.2 | 0.0879 | 1 | 10 | 0 = Trip | 10 | 4 | AI2 | 0 Off | P.184 to 2. P.042 to 47.8 A. P.120 to 20 s. P.190: decide 4 or 8 kHz | P.184 is the cause of the F04 trips. Four settings were left at factory default when the module was swapped on 02/24 |
| P-201D | C-5530 | 50.4 | 47.8 | 2.6 | 0.0544 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 1 On | P.042 to 47.8 A. P.112 to 0 while the motor has no thermostat, then take the TB3 jumper out | Set for the old motor. Overload is loose and the thermostat input is jumpered |
| P-202A | C-5402 | 30.2 | 30.2 | 0 | 0 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | None |   |
| P-202B | C-5403 | 30.2 | 30.2 | 0 | 0 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | None |   |
| P-203A | C-5561 | 18.6 | 19.4 | -0.8 | -0.0412 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | P.042 to 19.4 A. Set the clock | Copied from P-203B on 08/05; this motor is a different make |
| P-203B | C-5311 | 18.6 | 18.6 | 0 | 0 | 1 | 10 | 2 = Ride through | 20 | 8 | AI1 | 0 Off | None |   |
| The same on all eight drives: P.040 = 460 V, P.041 = 60.0 Hz, P.070 minimum 18.0 Hz, P.071 maximum 60.0 Hz, P.201 auto reset attempts = 0. P.045 = 1775 rpm (1765 rpm on P-203A and P-203B). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P-201C: AI2 is correct for the way it is wired (FCN-26-03). AI1 on module C-5544 was reported to read wrongly on 02/24 and has not been checked since. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P-201B: the motor drew 41 A at full speed on 04/21, below the 47.8 A setting (shop log). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P-204A and P-204B soft starters have no upload port. Their settings are not recorded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spare drive VX15-0640 / C-5310: settings not uploaded, so not recorded. P.042 values to use with the spare motors are on the Spares sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive clocks are on standard time all year. The clock on C-5561 (P-203A) was never set. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Source: Drive upload 12/04/2026. Nameplates: Walkdown 12/04/2026; P-201D from the 2025 register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Spares**

| Spares on December 4, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| There is no complete 40 hp spare of any kind, motor or drive. Red = none available. Amber = needs work or a test first. |   |   |   |   |   |   |   |   |
| Item | Serial no. or quantity | Asset | Rating | Place | Condition | Ready to use? | Setting or note when fitted | Source |
| Motor, 40 hp | NONE IN THE CAGE |   |   | Cage, 40 skid | Skid empty 12/04. The storeroom still shows KD 418807 as 1 on hand. That motor went into P-201D on 07/16 and was never issued. | NO SPARE |   | Walkdown 12/04; Storeroom on-hand 11/30; Shop log 07/16, 10/14 |
| Motor, 40 hp | KD 418806 | M-0117 | Kessler-Dane, 324T, 47.8 A | Halsted shop, job 26-2240 | Windings good: 1,310 megohm at 22 C, surge test matched. Shaft keyway rolled. Repair quoted \$1,480 on 11/05, held for our approval. Lead time 8 working days. | AFTER REPAIR | P.042 = 47.8 A. No thermostats | Halsted 26-2240 |
| Motor, 25 hp | TR 90-1950 | M-0145 | Tri-Rivers, 284T, 31.5 A | Cage, rack 2 | Bench test 10/2025: 1,750 megohm at 20 C. No test found for 2026. | Retest before use | P.042 = 31.5 A (the P-202 motors are 30.2 A) | Walkdown 12/04; 2025 register; Storeroom on-hand 11/30 |
| Motor, 15 hp | KD 397740 | M-0150 | Kessler-Dane, 254T, 18.6 A | Cage, rack 2 | No fault found. 1,850 megohm at 23 C, surge matched, no-load run 1 hour. Bearings regreased. | YES | P.042 = 18.6 A | Halsted 26-1187; Storeroom receipt 05/05; Walkdown 12/04 |
| Motor, 50 hp | NONE |   |   |   | No 50 hp spare on the 2025 register or in the storeroom list. | NO SPARE |   | 2025 register; Storeroom on-hand 11/30 |
| Drive, 40 hp VX40 | NONE |   |   | Shelf E4 | Spare VX40-1121 was used in two parts: its module C-5544 went to P-201C on 02/24, its power unit to P-201B on 09/08. | NO SPARE |   | Shop log 02/24, 09/08; Storeroom on-hand 11/30; Walkdown 12/04 |
| Drive, 25 hp VX25; soft starter SS-60 | NONE |   |   |   | None on the 2025 register or in the storeroom list. | NO SPARE |   | 2025 register; Storeroom on-hand 11/30 |
| Drive, 15 hp VX15 | VX15-0640 with module C-5310 |   | 15 hp | Shelf E4 | Tagged BAD. No test shows a fault. It was pulled for F13 trips that carried on with the new drive. Settings and fault list not uploaded. | Bench test first | Run status is on R1 on this drive, on R2 on VX15-0702 | WO-26-0262; Storeroom receipt 08/05; Walkdown 12/04 |
| Keypad, VX series | 1 on hand |   |   | Shelf E4 | Seen 12/04 | YES |   | Storeroom on-hand 11/30; Walkdown 12/04 |
| Float switch for LSLL-205 | 0 on hand |   |   | Shelf E2 | The only one was used 05/20 | NO SPARE |   | Storeroom on-hand 11/30; Storeroom issue 05/20 |
| Fuses, class J | 30 A: 9.  40 A: 6.  50 A: 6.  70 A: 6.  80 A: 3 |   |   | Bin E11 | Book balance. Not counted on 12/04. The 70 A fuses that P-201B needs are in stock. | YES |   | Storeroom on-hand 11/30 (last physical count 06/30) |
| Equipment that left the plant in 2026 |   |   |   |   |   |   |   |   |
| Item | Serial no. | Asset | Last position |   | What happened |   |   | Source |
| Motor, 40 hp | TR 90-2214 | M-0126 | P-201D |   | Failed 07/16. Scrapped at Halsted 07/29, approved by K. Rose. |   |   | Halsted 26-1718 |
| Power unit, VX40 | VX40-1108 |   | P-201B |   | Output device shorted 09/08. Scrap bin 09/09. Not examined. |   |   | Shop log 09/08, 09/09 |
| Control module | C-5523 |   | P-201C |   | Dead 02/24. Sent to e-waste. Not examined. |   |   | Shop log 02/24 |

**Sheet: Movements**

| Where each motor, power unit and control module was in 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One row for each stay in one place. Filter on the serial number to follow one item. Blue = where it is now. Item on the 2025 register unless a start date is given. |   |   |   |   |   |   |   |
| Item | Serial no. | Asset | From | To | Place | What happened | Source |
| Motor | KD 418806 | M-0117 | On register 12/31/2025 | 2026-10-13 | P-201A | Coupling let go, shaft keyway damaged | 2025 register; WO-26-0349 |
| Motor | KD 418806 | M-0117 | 2026-10-13 | 2026-10-15 | Plant, waiting for Halsted | Removed. Storage place not recorded | Shop log 10/14 |
| Motor | KD 418806 | M-0117 | 2026-10-15 | To date | Halsted, job 26-2240 | Held. Waiting on our approval of \$1,480 | Halsted 26-2240 |
| Motor | KD 418807 | M-0118 | On register 12/31/2025 | 2026-04-21 | P-201B | Opposite drive end bearing noise | 2025 register; WO-26-0139 |
| Motor | KD 418807 | M-0118 | 2026-04-21 | 2026-04-22 | Plant, waiting for Halsted | Removed. Storage place not recorded | Shop log 04/21 |
| Motor | KD 418807 | M-0118 | 2026-04-22 | 2026-05-12 | Halsted, job 26-1302 | New bearings. Salt film on end turns, not cleaned | Halsted 26-1302 |
| Motor | KD 418807 | M-0118 | 2026-05-12 | 2026-07-16 | Cage, 40 skid | Returned to stock | Storeroom receipt 05/12; Shop log 05/12 |
| Motor | KD 418807 | M-0118 | 2026-07-16 | To date | P-201D | Fitted on night call-in. Never issued by the storeroom | Shop log 07/16. Plate not read 12/04 |
| Motor | KD 418811 | M-0119 | On register 12/31/2025 | To date | P-201C | Did not move | 2025 register; Walkdown 12/04 |
| Motor | TR 90-2214 | M-0126 | On register 12/31/2025 | 2026-07-16 | P-201D | Winding failed to ground | 2025 register; WO-26-0249 |
| Motor | TR 90-2214 | M-0126 | 2026-07-16 | 2026-07-17 | Plant, waiting for Halsted | Removed. Storage place not recorded | Shop log 07/16, 07/17 |
| Motor | TR 90-2214 | M-0126 | 2026-07-17 | 2026-07-29 | Halsted, job 26-1718 | Torn down. SCRAPPED 07/29 | Halsted 26-1718 |
| Motor | TR 90-3077 | M-0131 | On register 12/31/2025 | 2026-04-21 | Cage, 40 skid | Spare | 2025 register; Shop log 02/03 |
| Motor | TR 90-3077 | M-0131 | 2026-04-21 | To date | P-201B | Replaced KD 418807 | WO-26-0139; Storeroom issue 04/21; Walkdown 12/04 |
| Motor | KD 431950 | M-0172 | 2026-09-10 | 2026-10-14 | Cage, 40 skid | New, PO 62301. Issued 10/13 | Storeroom receipt 09/10 and issue 10/13; Shop log 09/10 |
| Motor | KD 431950 | M-0172 | 2026-10-14 | To date | P-201A | Replaced KD 418806 | WO-26-0349; Walkdown 12/04 |
| Motor | KD 402215 | M-0140 | On register 12/31/2025 | To date | P-202A | Did not move | 2025 register; Walkdown 12/04 |
| Motor | KD 402216 | M-0141 | On register 12/31/2025 | To date | P-202B | Did not move | 2025 register; Walkdown 12/04 |
| Motor | TR 90-1950 | M-0145 | On register 12/31/2025 | To date | Cage, rack 2 | Spare. Did not move | 2025 register; Walkdown 12/04 |
| Motor | KD 397740 | M-0150 | On register 12/31/2025 | 2026-03-26 | P-203A | Suspected grounded. Pump down from 03/23 | 2025 register; WO-26-0104 |
| Motor | KD 397740 | M-0150 | 2026-03-26 | 2026-03-30 | Plant, waiting for Halsted | Removed. Storage place not recorded | Shop log 03/26 |
| Motor | KD 397740 | M-0150 | 2026-03-30 | 2026-05-05 | Halsted, job 26-1187 | Tested. No fault found | Halsted 26-1187 |
| Motor | KD 397740 | M-0150 | 2026-05-05 | To date | Cage, rack 2 | Good spare | Storeroom receipt 05/05; Walkdown 12/04 |
| Motor | TR 90-1402 | M-0155 | On register 12/31/2025 | 2026-03-26 | Cage, rack 2 | Spare | 2025 register; Shop log 03/26 |
| Motor | TR 90-1402 | M-0155 | 2026-03-26 | To date | P-203A | Replaced KD 397740 | WO-26-0104; Storeroom issue 03/26; Walkdown 12/04 |
| Motor | KD 397741 | M-0151 | On register 12/31/2025 | To date | P-203B | Did not move | 2025 register; Walkdown 12/04 |
| Motor | KD 425090 | M-0160 | On register 12/31/2025 | To date | P-204A | Did not move | 2025 register; Walkdown 12/04 |
| Motor | KD 425091 | M-0161 | On register 12/31/2025 | To date | P-204B | Did not move. Last two digits not legible 12/04 | 2025 register; Walkdown 12/04 |
| Power unit | VX40-1107 |   | On register 12/31/2025 | To date | P-201A | Did not move | 2025 register. Label not seen |
| Power unit | VX40-1108 |   | On register 12/31/2025 | 2026-09-08 | P-201B | Output device shorted. SCRAPPED 09/09 | Shop log 09/08, 09/09 |
| Power unit | VX40-1109 |   | On register 12/31/2025 | To date | P-201C | Did not move. New DC bus capacitors 07/08 | 2025 register; Shop log 02/24; WO-26-0236. Label not seen |
| Power unit | VX40-1115 |   | On register 12/31/2025 | To date | P-201D | Did not move | 2025 register. Label not seen |
| Power unit | VX40-1121 |   | On register 12/31/2025 | 2026-09-08 | Shelf E4 | Complete spare until 02/24. After that, power unit only | 2025 register; Shop log 02/24 |
| Power unit | VX40-1121 |   | 2026-09-08 | To date | P-201B | Replaced VX40-1108. Running 09/09 | Shop log 09/08; Storeroom issue 09/08. Label not seen |
| Power unit | VX25-0871 |   | On register 12/31/2025 | To date | P-202A | Did not move | 2025 register. Label not seen |
| Power unit | VX25-0872 |   | On register 12/31/2025 | To date | P-202B | Did not move | 2025 register. Label not seen |
| Power unit | VX15-0640 |   | On register 12/31/2025 | 2026-08-05 | P-203A | Blamed for F13 trips and pulled | 2025 register; WO-26-0262 |
| Power unit | VX15-0640 |   | 2026-08-05 | To date | Shelf E4 | Tagged BAD. Not tested | Storeroom receipt 08/05; Walkdown 12/04 |
| Power unit | VX15-0702 |   | 2026-08-05 | To date | P-203A | New, PO 62266. Fitted the day it came | Storeroom receipt and issue 08/05; Shop log 08/05. Label not seen |
| Power unit | VX15-0641 |   | On register 12/31/2025 | To date | P-203B | Did not move | 2025 register. Label not seen |
| Soft starter | SS60-2231 |   | On register 12/31/2025 | To date | P-204A | Did not move | 2025 register. Label not seen |
| Soft starter | SS60-2232 |   | On register 12/31/2025 | To date | P-204B | Did not move | 2025 register. Label not seen |
| Control module | C-5521 |   | On register 12/31/2025 | To date | P-201A | Did not move | 2025 register; Drive upload 12/04 |
| Control module | C-5522 |   | On register 12/31/2025 | 2026-09-08 | P-201B, on VX40-1108 | Good. Kept when the power unit failed | 2025 register; Shop log 09/08 |
| Control module | C-5522 |   | 2026-09-08 | To date | P-201B, on VX40-1121 | Carried its settings and fault list across | Shop log 09/08; Drive upload 12/04 |
| Control module | C-5523 |   | On register 12/31/2025 | 2026-02-24 | P-201C | Dead. SCRAPPED (e-waste) | Shop log 02/24 |
| Control module | C-5544 |   | On register 12/31/2025 | 2026-02-24 | Shelf E4, in VX40-1121 | Spare | 2025 register |
| Control module | C-5544 |   | 2026-02-24 | To date | P-201C, on VX40-1109 | Replaced C-5523. No storeroom issue was made | Shop log 02/24; Drive upload 12/04 |
| Control module | C-5530 |   | On register 12/31/2025 | To date | P-201D | Did not move | 2025 register; Drive upload 12/04 |
| Control module | C-5402 |   | On register 12/31/2025 | To date | P-202A | Did not move | 2025 register; Drive upload 12/04 |
| Control module | C-5403 |   | On register 12/31/2025 | To date | P-202B | Did not move | 2025 register; Drive upload 12/04 |
| Control module | C-5310 |   | On register 12/31/2025 | 2026-08-05 | P-203A | Pulled with VX15-0640 | 2025 register; WO-26-0262 |
| Control module | C-5310 |   | 2026-08-05 | To date | Shelf E4, in VX15-0640 | Tagged BAD. Not tested | Storeroom receipt 08/05; Walkdown 12/04 |
| Control module | C-5561 |   | 2026-08-05 | To date | P-203A | New with VX15-0702. Clock never set | Storeroom receipt 08/05; Drive upload 12/04 |
| Control module | C-5311 |   | On register 12/31/2025 | To date | P-203B | Did not move | 2025 register; Drive upload 12/04 |

**Sheet: Insulation**

| Insulation history of every motor, corrected to 40 C |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw readings cannot be compared because the windings were tested anywhere from 10 C to 50 C. Each 1 minute reading is corrected to 40 C (halved for every 10 C below 40, doubled for every 10 C above). Index = 10 minute reading divided by 1 minute reading. Raw readings are on the Insulation data … |   |   |   |   |   |   |   |   |   |   |   |
| 1 minute insulation at 40 C, megohm, by motor serial number |   |   |   |   |   |   |   |   |   |   |   |
| Motor serial no. | Where it was | Sep 2025 | Bench Oct 2025 | Dec 2025 | Mar 2026 | Halsted spring 2026 | Jun 2026 | Sep 2026 | Halsted Jul to Nov 2026 | Nov 2026 | What the readings show |
| KD 431950 | P-201A since 10/14 |   |   |   |   |   |   |   |   | 639.961 | New motor. One test so far. This is its starting value. |
| KD 418806 | P-201A to 10/13, now Halsted | 420.021 |   | 405.046 | 397.5 |   | 409.243 | 402.044 | 376.199 |   | Steady, 397 to 420. Winding good. Only the shaft needs repair. |
| KD 418807 | P-201B to 04/21, P-201D since 07/16 | 609.318 |   | 365.504 | 170.976 | 88.3883 |   | 34.3072 |   | 12 | FALLING AT EVERY TEST. 609 to 12 in 14 months. Index now 1.1. Two F13 trips since the last test. Replace. |
| TR 90-3077 | Cage to 04/21, then P-201B |   | 475 |   |   |   | 329.877 | 322.104 |   | 335.465 | Steady in P-201B, 322 to 335. |
| KD 418811 | P-201C | 182.092 |   | 178.048 | 180.32 |   | 175.363 | 178.516 |   | 176 | Steady, 175 to 182. Motor is sound. |
| TR 90-2214 | P-201D to 07/16, scrapped | 197.043 |   | 172.534 | 191.692 |   | 169.76 |   | 0 |   | Steady, 170 to 197, then failed to ground 23 days after the June test. These tests gave no warning. |
| KD 402215 | P-202A | 265 |   | 257.672 | 262.036 |   | 270.499 | 254.718 |   | 259.862 | Steady, 255 to 271. |
| KD 402216 | P-202B | 122 |   | 120.136 | 118.029 |   | 122.049 | 121.007 |   | 120.96 | Steady, 118 to 122. The raw readings ran from 122 to 850 only because of temperature. |
| TR 90-1950 | Cage, spare |   | 437.5 |   |   |   |   |   |   |   | One reading, October 2025. No 2026 test found. |
| KD 397740 | P-203A to 03/26, now cage | 96.0602 |   | 60.9385 | 33.0047 | 569.404 |   |   |   |   | Motor alone 569 at Halsted. The low circuit readings were the cable, not this motor. |
| TR 90-1402 | Cage to 03/26, then P-203A |   | 562.681 |   |   |   | 20.9925 | 13 |   | 7.3947 | Motor alone 563 on the bench. The low circuit readings are the cable. |
| KD 397741 | P-203B | 240.078 |   | 236.881 | 244 |   | 237.584 | 240.81 |   | 235.124 | Steady, 235 to 244. |
| KD 425090 | P-204A | 310 |   | 303.822 | 312.616 |   | 300 | 305 |   | 305.136 | Steady, 300 to 313. |
| KD 425091 | P-204B | 290 |   | 296.066 | 288.35 |   | 292.058 | 284.02 |   | 288.642 | Steady, 284 to 296. |
| Amber = motor and cable C-203A measured together. The value belongs to the cable. All other Sep, Dec, Mar, Jun and Nov values are also motor and cable together, but those cables are overhead and dry. |   |   |   |   |   |   |   |   |   |   |   |
| The P-203A circuit, across two motors and two drives |   |   |   |   |   |   |   |   |   |   |   |
| Circuit | What was measured | Sep 2025 | Bench Oct 2025 | Dec 2025 | Mar 2026 | Halsted spring 2026 | Jun 2026 | Sep 2026 | Halsted Jul to Nov 2026 | Nov 2026 | What the readings show |
| P-203A circuit | Motor and cable C-203A | 96.0602 |   | 60.9385 | 33.0047 |   | 20.9925 | 13 |   | 7.3947 | FALLING AT EVERY TEST. The motor was changed on 03/26 and the line kept falling. Both motors read above 560 by themselves. What is left is the cable and its splice in PB-7. |
| Index |   | 1.7995 |   | 1.6 | 1.4007 |   | 1.2996 | 1.2 |   | 1.101 | Below 2 at every test. |
| Trend |   |   |   |   |   |   |   |   |   |   |   |
| Index (10 minute reading divided by 1 minute reading), by motor serial number |   |   |   |   |   |   |   |   |   |   |   |
| Motor serial no. | Where it was | Sep 2025 | Bench Oct 2025 | Dec 2025 | Mar 2026 | Halsted spring 2026 | Jun 2026 | Sep 2026 | Halsted Jul to Nov 2026 | Nov 2026 |   |
| KD 431950 | P-201A since 10/14 |   |   |   |   |   |   |   |   | 3.6082 |   |
| KD 418806 | P-201A to 10/13, now Halsted | 3.101 |   | 3 | 3.2013 |   | 3.1 | 3 | 3.0992 |   |   |
| KD 418807 | P-201B to 04/21, P-201D since 07/16 | 3.3085 |   | 2.8989 | 2.3014 | 1.9 |   | 1.5 |   | 1.1042 |   |
| TR 90-3077 | Cage to 04/21, then P-201B |   |   |   |   |   | 2.8 | 2.8986 |   | 2.7987 |   |
| KD 418811 | P-201C | 2.7029 |   | 2.6 | 2.7027 |   | 2.5968 | 2.7034 |   | 2.6023 |   |
| TR 90-2214 | P-201D to 07/16, scrapped | 2.9 |   | 2.8033 | 2.7966 |   | 2.6964 |   |   |   |   |
| KD 402215 | P-202A | 3 |   | 3.1029 | 2.9003 |   | 3 | 3 |   | 3.102 |   |
| KD 402216 | P-202B | 2.5 |   | 2.6014 | 2.5061 |   | 2.6 | 2.5036 |   | 2.4936 |   |
| TR 90-1950 | Cage, spare |   |   |   |   |   |   |   |   |   |   |
| KD 397740 | P-203A to 03/26, now cage | 1.7995 |   | 1.6 | 1.4007 | 2.8 |   |   |   |   |   |
| TR 90-1402 | Cage to 03/26, then P-203A |   |   |   |   |   | 1.2996 | 1.2 |   | 1.101 |   |
| KD 397741 | P-203B | 2.8995 |   | 3 | 2.7992 |   | 2.8974 | 2.8973 |   | 2.8016 |   |
| KD 425090 | P-204A | 3.1935 |   | 3.0946 | 3.2 |   | 3.2 | 3.0984 |   | 3.2 |   |
| KD 425091 | P-204B | 3 |   | 3.1001 | 3 |   | 3.0092 | 3.1038 |   | 3 |   |
| Why the correction can be trusted here: the seven motors that stayed steady (KD 418806, 418811, 402215, 402216, 397741, 425090, 425091) agree with their own average to within 3.5% once corrected. Their raw readings differed by up to 7 times. |   |   |   |   |   |   |   |   |   |   |   |
| Limits used for comparison: 5 megohm at 40 C and an index of at least 2.0, from IEEE Std 43 for motors of this size and class F insulation. The standard was not among the papers supplied. Check the edition before quoting it. |   |   |   |   |   |   |   |   |   |   |   |
| The PASS on Form E-120 compares the uncorrected reading with 5 megohm. On that rule KD 418807 passed on 11/18 at 96 megohm with the winding at 10 C. At 40 C that is 12 megohm. |   |   |   |   |   |   |   |   |   |   |   |
| Motor KD 418807 at each test: P-201B in Sep, Dec and Mar. Halsted in spring. P-201D in Sep and Nov 2026. TR 90-3077 from Jun 2026 is in P-201B. KD 431950 in Nov 2026 is in P-201A. |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Insulation data**

| Insulation tests: readings as recorded, by motor |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500 V dc to ground, all phases tied. Sorted by motor, then by date. Columns J and K are calculated. Form E-120 readings are motor and cable together. Serial numbers were matched to each test from the Movements sheet; the form gives the circuit only. |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor serial no. | Test date | Where | What was measured | Off before test | Form quarter | Winding temp, C | 1 min, megohm | 10 min, megohm | 1 min at 40 C, megohm | Index | Tested by | Source |
| KD 431950 | 2026-11-18 | P-201A | Motor and cable | overnight | 2026 Q4 | 14 | 3880 | 14000 | 639.961 | 3.6082 | K. Rose | Form E-120, 2026 Q4 |
| KD 418806 | 2025-09-16 | P-201A | Motor and cable | 15 min | 2025 Q3 | 45 | 297 | 921 | 420.021 | 3.101 | K. Rose | Form E-120, 2025 Q3 |
| KD 418806 | 2025-12-09 | P-201A | Motor and cable | 15 min | 2025 Q4 | 43 | 329 | 987 | 405.046 | 3 | K. Rose | Form E-120, 2025 Q4 |
| KD 418806 | 2026-03-11 | P-201A | Motor and cable | overnight | 2026 Q1 | 20 | 1590 | 5090 | 397.5 | 3.2013 | K. Rose | Form E-120, 2026 Q1 |
| KD 418806 | 2026-06-23 | P-201A | Motor and cable | 10 min | 2026 Q2 | 46 | 270 | 837 | 409.243 | 3.1 | K. Rose | Form E-120, 2026 Q2 |
| KD 418806 | 2026-09-22 | P-201A | Motor and cable | 4 to 6 h | 2026 Q3 | 22 | 1400 | 4200 | 402.044 | 3 | K. Rose | Form E-120, 2026 Q3 |
| KD 418806 | 10/15 to 11/05/2026 | Halsted | Motor alone | Not given |   | 22 | 1310 | 4060 | 376.199 | 3.0992 | Halsted | Halsted 26-2240 |
| KD 418807 | 2025-09-16 | P-201B | Motor and cable | 10 min | 2025 Q3 | 46 | 402 | 1330 | 609.318 | 3.3085 | K. Rose | Form E-120, 2025 Q3 |
| KD 418807 | 2025-12-09 | P-201B | Motor and cable | 20 min | 2025 Q4 | 44 | 277 | 803 | 365.504 | 2.8989 | K. Rose | Form E-120, 2025 Q4 |
| KD 418807 | 2026-03-11 | P-201B | Motor and cable | 10 min | 2026 Q1 | 48 | 98.2 | 226 | 170.976 | 2.3014 | K. Rose | Form E-120, 2026 Q1 |
| KD 418807 | 04/22 to 05/08/2026 | Halsted | Motor alone, as received | Not given |   | 25 | 250 | 475 | 88.3883 | 1.9 | Halsted | Halsted 26-1302 |
| KD 418807 | 2026-09-22 | P-201D | Motor and cable | 4 to 6 h | 2026 Q3 | 24 | 104 | 156 | 34.3072 | 1.5 | K. Rose | Form E-120, 2026 Q3 |
| KD 418807 | 2026-11-18 | P-201D | Motor and cable | overnight | 2026 Q4 | 10 | 96 | 106 | 12 | 1.1042 | K. Rose | Form E-120, 2026 Q4 |
| TR 90-3077 | 10/2025 | Cage | Motor alone | Not given |   | 20 | 1900 |   | 475 |   | Not recorded | 2025 register note |
| TR 90-3077 | 2026-06-23 | P-201B | Motor and cable | 10 min | 2026 Q2 | 44 | 250 | 700 | 329.877 | 2.8 | K. Rose | Form E-120, 2026 Q2 |
| TR 90-3077 | 2026-09-22 | P-201B | Motor and cable | overnight | 2026 Q3 | 18 | 1480 | 4290 | 322.104 | 2.8986 | K. Rose | Form E-120, 2026 Q3 |
| TR 90-3077 | 2026-11-18 | P-201B | Motor and cable | 10 min | 2026 Q4 | 41 | 313 | 876 | 335.465 | 2.7987 | K. Rose | Form E-120, 2026 Q4 |
| KD 418811 | 2025-09-16 | P-201C | Motor and cable | 15 min | 2025 Q3 | 44 | 138 | 373 | 182.092 | 2.7029 | K. Rose | Form E-120, 2025 Q3 |
| KD 418811 | 2025-12-09 | P-201C | Motor and cable | 10 min | 2025 Q4 | 42 | 155 | 403 | 178.048 | 2.6 | K. Rose | Form E-120, 2025 Q4 |
| KD 418811 | 2026-03-11 | P-201C | Motor and cable | 10 min | 2026 Q1 | 47 | 111 | 300 | 180.32 | 2.7027 | K. Rose | Form E-120, 2026 Q1 |
| KD 418811 | 2026-06-23 | P-201C | Motor and cable | 20 min | 2026 Q2 | 45 | 124 | 322 | 175.363 | 2.5968 | K. Rose | Form E-120, 2026 Q2 |
| KD 418811 | 2026-09-22 | P-201C | Motor and cable | 10 min | 2026 Q3 | 43 | 145 | 392 | 178.516 | 2.7034 | K. Rose | Form E-120, 2026 Q3 |
| KD 418811 | 2026-11-18 | P-201C | Motor and cable | 20 min | 2026 Q4 | 50 | 88 | 229 | 176 | 2.6023 | K. Rose | Form E-120, 2026 Q4 |
| TR 90-2214 | 2025-09-16 | P-201D | Motor and cable | 20 min | 2025 Q3 | 46 | 130 | 377 | 197.043 | 2.9 | K. Rose | Form E-120, 2025 Q3 |
| TR 90-2214 | 2025-12-09 | P-201D | Motor and cable | 20 min | 2025 Q4 | 45 | 122 | 342 | 172.534 | 2.8033 | K. Rose | Form E-120, 2025 Q4 |
| TR 90-2214 | 2026-03-11 | P-201D | Motor and cable | 15 min | 2026 Q1 | 47 | 118 | 330 | 191.692 | 2.7966 | K. Rose | Form E-120, 2026 Q1 |
| TR 90-2214 | 2026-06-23 | P-201D | Motor and cable | 15 min | 2026 Q2 | 46 | 112 | 302 | 169.76 | 2.6964 | K. Rose | Form E-120, 2026 Q2 |
| TR 90-2214 | 07/17 to 07/29/2026 | Halsted | Motor alone, failed | Not given |   | 27 | 0 |   | 0 |   | Halsted | Halsted 26-1718 |
| KD 402215 | 2025-09-17 | P-202A | Motor and cable | 10 min | 2025 Q3 | 40 | 265 | 795 | 265 | 3 | F. Gomez | Form E-120, 2025 Q3 |
| KD 402215 | 2025-12-10 | P-202A | Motor and cable | overnight | 2025 Q4 | 16 | 1360 | 4220 | 257.672 | 3.1029 | J. Reynolds | Form E-120, 2025 Q4 |
| KD 402215 | 2026-03-12 | P-202A | Motor and cable | 15 min | 2026 Q1 | 38 | 301 | 873 | 262.036 | 2.9003 | F. Gomez | Form E-120, 2026 Q1 |
| KD 402215 | 2026-06-24 | P-202A | Motor and cable | overnight | 2026 Q2 | 14 | 1640 | 4920 | 270.499 | 3 | F. Gomez | Form E-120, 2026 Q2 |
| KD 402215 | 2026-09-23 | P-202A | Motor and cable | 20 min | 2026 Q3 | 39 | 273 | 819 | 254.718 | 3 | J. Reynolds | Form E-120, 2026 Q3 |
| KD 402215 | 2026-11-19 | P-202A | Motor and cable | overnight | 2026 Q4 | 15 | 1470 | 4560 | 259.862 | 3.102 | F. Gomez | Form E-120, 2026 Q4 |
| KD 402216 | 2025-09-17 | P-202B | Motor and cable | 10 min | 2025 Q3 | 40 | 122 | 305 | 122 | 2.5 | F. Gomez | Form E-120, 2025 Q3 |
| KD 402216 | 2025-12-10 | P-202B | Motor and cable | 10 min | 2025 Q4 | 38 | 138 | 359 | 120.136 | 2.6014 | J. Reynolds | Form E-120, 2025 Q4 |
| KD 402216 | 2026-03-12 | P-202B | Motor and cable | overnight | 2026 Q1 | 12 | 822 | 2060 | 118.029 | 2.5061 | F. Gomez | Form E-120, 2026 Q1 |
| KD 402216 | 2026-06-24 | P-202B | Motor and cable | overnight | 2026 Q2 | 12 | 850 | 2210 | 122.049 | 2.6 | F. Gomez | Form E-120, 2026 Q2 |
| KD 402216 | 2026-09-23 | P-202B | Motor and cable | 10 min | 2026 Q3 | 38 | 139 | 348 | 121.007 | 2.5036 | J. Reynolds | Form E-120, 2026 Q3 |
| KD 402216 | 2026-11-19 | P-202B | Motor and cable | overnight | 2026 Q4 | 13 | 786 | 1960 | 120.96 | 2.4936 | F. Gomez | Form E-120, 2026 Q4 |
| TR 90-1950 | 10/2025 | Cage | Motor alone | Not given |   | 20 | 1750 |   | 437.5 |   | Not recorded | 2025 register note |
| KD 397740 | 2025-09-17 | P-203A | Motor and cable | 20 min | 2025 Q3 | 44 | 72.8 | 131 | 96.0602 | 1.7995 | F. Gomez | Form E-120, 2025 Q3 |
| KD 397740 | 2025-12-10 | P-203A | Motor and cable | 2 h | 2025 Q4 | 28 | 140 | 224 | 60.9385 | 1.6 | J. Reynolds | Form E-120, 2025 Q4 |
| KD 397740 | 2026-03-12 | P-203A | Motor and cable | 4 to 6 h | 2026 Q1 | 26 | 87.1 | 122 | 33.0047 | 1.4007 | F. Gomez | Form E-120, 2026 Q1 |
| KD 397740 | 03/30 to 04/28/2026 | Halsted | Motor alone | Not given |   | 23 | 1850 | 5180 | 569.404 | 2.8 | Halsted | Halsted 26-1187 |
| TR 90-1402 | 10/2025 | Cage | Motor alone | Not given |   | 21 | 2100 |   | 562.681 |   | Not recorded | 2025 register note |
| TR 90-1402 | 2026-06-24 | P-203A | Motor and cable | 4 to 6 h | 2026 Q2 | 22 | 73.1 | 95 | 20.9925 | 1.2996 | F. Gomez | Form E-120, 2026 Q2 |
| TR 90-1402 | 2026-09-23 | P-203A | Motor and cable | overnight | 2026 Q3 | 20 | 52 | 62.4 | 13 | 1.2 | J. Reynolds | Form E-120, 2026 Q3 |
| TR 90-1402 | 2026-11-19 | P-203A | Motor and cable | overnight | 2026 Q4 | 12 | 51.5 | 56.7 | 7.3947 | 1.101 | F. Gomez | Form E-120, 2026 Q4 |
| KD 397741 | 2025-09-17 | P-203B | Motor and cable | 10 min | 2025 Q3 | 42 | 209 | 606 | 240.078 | 2.8995 | F. Gomez | Form E-120, 2025 Q3 |
| KD 397741 | 2025-12-10 | P-203B | Motor and cable | overnight | 2025 Q4 | 15 | 1340 | 4020 | 236.881 | 3 | J. Reynolds | Form E-120, 2025 Q4 |
| KD 397741 | 2026-03-12 | P-203B | Motor and cable | 10 min | 2026 Q1 | 40 | 244 | 683 | 244 | 2.7992 | F. Gomez | Form E-120, 2026 Q1 |
| KD 397741 | 2026-06-24 | P-203B | Motor and cable | overnight | 2026 Q2 | 17 | 1170 | 3390 | 237.584 | 2.8974 | F. Gomez | Form E-120, 2026 Q2 |
| KD 397741 | 2026-09-23 | P-203B | Motor and cable | overnight | 2026 Q3 | 14 | 1460 | 4230 | 240.81 | 2.8973 | J. Reynolds | Form E-120, 2026 Q3 |
| KD 397741 | 2026-11-19 | P-203B | Motor and cable | 20 min | 2026 Q4 | 39 | 252 | 706 | 235.124 | 2.8016 | F. Gomez | Form E-120, 2026 Q4 |
| KD 425090 | 2025-09-16 | P-204A | Motor and cable | 2 h | 2025 Q3 | 30 | 620 | 1980 | 310 | 3.1935 | K. Rose | Form E-120, 2025 Q3 |
| KD 425090 | 2025-12-09 | P-204A | Motor and cable | 2 h | 2025 Q4 | 28 | 698 | 2160 | 303.822 | 3.0946 | K. Rose | Form E-120, 2025 Q4 |

… (10 more rows in the original file)

**Sheet: Failures**

| Failures and trips of 2026, one line each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49 lines in date order. One line for each failure or trip, whether or not it had a work order. A single event that tripped several drives has one line per drive. Times are Chicago wall clock, from the PLC log where it recorded the stop. "Standing" says how firmly the record supports the cause; the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Position | Stopped or found | Back in service | Hours out | What happened | What was done | Work order | Cause code on the work order | Cause in this record | What supports it | Standing | Status on 12/04/2026 | Cause no. | Source |
| 1 | P-202A | 2026-01-14 08:40 | 2026-01-14 14:30 | 5.8333 | Mechanical seal let go. Salt water in motor conduit box | New seal. Box dried and resealed. Motor megged before start | WO-26-0019 | MECH-SEAL | Failed pump seal | Seal seen leaking 01/05, then failed. Insulation steady since | Settled | Closed. No repeat | 15 | WO-26-0019; Shop log 01/05, 01/14; PLC log |
| 2 | T-205 | 2026-01-20 14:12 | 2026-01-20 14:28 | 0.2694 | All four P-201 pumps stopped on low-low level | Drain valve shut, level restored | No WO |   | True low level. Trip worked as designed | Level 0.62 m at 14:10, 0.57 m at 14:15. Log: fractionator drain valve left open | Settled | Closed. This is the last proven operation of LSLL-205 | 15 | Shop log 01/20; PLC log |
| 3 | P-204A | 2026-01-30 | Not a stop |   | Bypass contactor did not seal in | Wire 2047 landed and tightened | WO-26-0040 | LOOSE-CONN | Loose wire on K204A auxiliary contact | Found by inspection | Settled | Closed. Same symptom again 04/29 | 12 | WO-26-0040; Shop log 01/30 |
| 4 | P-201B | 2026-02-10 13:10 | 2026-02-10 15:20 | 2.1667 | Hand-Off-Auto switch dropped out of Auto | New switch. Wires renumbered 2121, 2122, 2123 | WO-26-0053 | SWITCH | Worn selector switch | Found by inspection | Settled | Closed. Drawn at Rev 4 | 15 | WO-26-0053; FCN-26-02; PLC log |
| 5 | P-203A | 2026-02-11 09:31 | 2026-02-11 10:20 | 0.8044 | F13 ground fault | Reset | WO-26-0055 | UNKNOWN | Leakage in cable C-203A at PB-7 | 31 min into a P-204B backwash. Log: wet floor; PB-7 pumped 02/12, a foot of salt water | Supported | Open. Repeats | 2 | WO-26-0055; Shop log 02/11, 02/12; PLC log |
| 6 | P-201C | 2026-02-24 05:17 | 2026-02-24 12:25 | 7.1211 | Drive dead, no display | Module C-5523 replaced with C-5544 from the spare drive | WO-26-0068 | DRIVE | Control module C-5523 failed. Why it failed is not recorded | 480 V and 24 V were present and the drive ran on another module. C-5523 was scrapped | Not settled | Closed. The module swap led to the F04 trips below | 10 | WO-26-0068; Shop log 02/24; PLC log |
| 7 | P-201C | 2026-03-03 06:30 | 2026-03-03 06:58 | 0.4639 | F04 bus undervoltage | Reset | WO-26-0079 | UNKNOWN | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:09, trip 1 s later | Settled | Open. Repeats | 1 | WO-26-0079; PLC log; Drive upload |
| 8 | T-205 | 2026-03-17 10:52 | 2026-03-17 12:14 | 1.3739 | LT-205 level reading lost. Pumps kept running | Fuse replaced. Loop moved to PS-2. PS-1 replaced 04/02 | WO-26-0097, -0118 | FUSE; POWER-SUP | Supply PS-1 failed (3 V output) and the loop fuse blew. Which came first is not recorded | PS-1 measured at 3 V. New PS-1 reads 24.1 V | Not settled | Repaired. Loop still on PS-2, not on any drawing or notice | 11 | WO-26-0097, -0118; Shop log 03/17, 04/02; PLC log |
| 9 | P-203A | 2026-03-23 09:27 | 2026-03-26 14:10 | 76.7139 | F13, would not reset | Motor KD 397740 replaced with TR 90-1402 | WO-26-0104 | MOTOR | Leakage in cable C-203A at PB-7. Not the motor | 26 min into a P-204A backwash. Halsted found no fault in KD 397740 | Supported | Open. Repeats | 2 | WO-26-0104; Halsted 26-1187; PLC log |
| 10 | T-205 | 2026-04-01 10:14 | 2026-04-01 10:18 | 0.0611 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 4 s. Level 1.22 m (backwash draw) | Settled | Float replaced 05/20 | 5 | WO-26-0125; Shop log 04/06, 04/09; PLC log |
| 11 | T-205 | 2026-04-03 15:40 | 2026-04-03 15:44 | 0.0619 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 7 s. Level 1.44 m | Settled | Float replaced 05/20 | 5 | WO-26-0125; Shop log 04/06; PLC log |
| 12 | T-205 | 2026-04-06 06:20 | 2026-04-06 06:23 | 0.0608 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 3 s. Level 1.45 m | Settled | Float replaced 05/20 | 5 | WO-26-0125; Shop log 04/06; PLC log |
| 13 | T-205 | 2026-04-06 13:05 | 2026-04-06 13:09 | 0.0631 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 11 s. Level 1.45 m | Settled | Float replaced 05/20 | 5 | WO-26-0125; Shop log 04/06; PLC log |
| 14 | P-201C | 2026-04-07 06:30 | 2026-04-07 08:40 | 2.1622 | F04 bus undervoltage | Power lugs retorqued, reset | WO-26-0121 | LOOSE-CONN | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:15, trip 1 s later | Settled | Open. Repeats | 1 | WO-26-0121; PLC log; Drive upload |
| 15 | T-205 | 2026-04-07 22:10 | 2026-04-07 22:14 | 0.0614 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 5 s. Level 1.44 m | Settled | Float replaced 05/20 | 5 | WO-26-0125; PLC log |
| 16 | T-205 | 2026-04-08 16:31 | 2026-04-08 16:34 | 0.0617 | False low-low. All four P-201 pumps dropped | Restarted | WO-26-0125 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 6 s. Level 1.47 m | Settled | Float replaced 05/20 | 5 | WO-26-0125; PLC log |
| 17 | T-205 | 2026-04-09 05:50 | 2026-04-09 05:53 | 0.0625 | False low-low. All four P-201 pumps dropped | Float jumpered at TB5-11 to TB5-12 (FCN-26-04, temporary). New float fitted 05/20 | WO-26-0125, -0170 | INSTRUMENT | Old float LSLL-205 fouled and chattering | Relay open 9 s. Level 1.44 m. Log: float fouled, cable nicked | Settled | Float replaced 05/20. Jumper is probably still in: see 08/27 and 11/10 | 5 | WO-26-0125, -0170; FCN-26-04; Shop log 04/09, 05/20; PLC log |
| 18 | P-201B | 2026-04-21 07:50 | 2026-04-21 15:20 | 7.5 | Opposite drive end bearing noise | Motor KD 418807 replaced with TR 90-3077. Two new bearings at Halsted | WO-26-0139 | BEARING | Bearing outer race spalled. Why it spalled is not recorded | Found by Halsted | Settled | Closed for P-201B. Motor is now in P-201D, see 11/24 | 13 | WO-26-0139; Halsted 26-1302; PLC log |
| 19 | P-204A | 2026-04-29 | Not a stop |   | Bypass not sealing in, second time | New auxiliary block. Seal-in moved to 43-44, wire 2049 | WO-26-0146 | CONTACTOR | Worn auxiliary contact 13-14 on K204A | Found by inspection | Settled | Closed. Not drawn at Rev 4 | 12 | WO-26-0146; FCN-26-05; Shop log 04/29 |
| 20 | P-201C | 2026-05-05 06:30 | 2026-05-05 06:52 | 0.3656 | F04 bus undervoltage | Reset. Not written up | No WO |   | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:03, trip 1 s later | Settled | Open. Repeats | 1 | PLC log; Drive upload |
| 21 | P-201C | 2026-06-02 06:30 | 2026-06-02 08:20 | 1.8272 | F04 bus undervoltage | Control fuses replaced, reset | WO-26-0184 | FUSE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:21, trip 1 s later | Settled | Open. Repeats | 1 | WO-26-0184; PLC log; Drive upload |
| 22 | P-203A | 2026-06-08 09:38 | 2026-06-08 10:45 | 1.1161 | F13 ground fault | Reset after the floor dried | WO-26-0195 | FUSE | Leakage in cable C-203A at PB-7 | 34 min into a P-204B backwash. Cleared when backwash ended and floor dried | Supported | Open. Repeats | 2 | WO-26-0195; Shop log 06/08; PLC log |
| 23 | P-203A | 2026-06-11 13:00 | 2026-06-11 14:10 | 1.1667 | One line fuse found open. Pump had been running | Three 30 A fuses changed to 40 A. Put back to 30 A on 08/05, the drive book maximum | WO-26-0195 | FUSE | Not established | Log says only "one fuse was dark". No test recorded | Not settled | Closed. 30 A fitted | 14 | WO-26-0195; FCN-26-06, -09; Shop log 06/11, 08/05; PLC log |
| 24 | P-201A | 2026-06-18 16:42 | 2026-06-18 17:30 | 0.7911 | F05 bus overvoltage | Reset | WO-26-0207 | POWER-QUAL | Storm disturbance on the supply | Five drives tripped in the same second, 1 s after ATS-2 went to emergency. Monthly transfers do not trip this drive | Supported | Closed. No repeat | 6 | WO-26-0207; Shop log 06/18; PLC log; Drive upload |
| 25 | P-201B | 2026-06-18 16:42 | 2026-06-18 19:15 | 2.5411 | F05 bus overvoltage and all three line fuses open | Three 80 A fuses fitted, no 70 A in stock. Reset | WO-26-0208 | FUSE | Storm disturbance. Why only this drive opened its fuses is not recorded | Same second as four other drives | Not settled | 80 A fuses still in. Drawing calls for 70 A | 6 | WO-26-0208; Shop log 06/18, 09/08, 09/09; Storeroom issue 06/18; Drive upload |
| 26 | P-201C | 2026-06-18 16:42 | 2026-06-18 17:34 | 0.8578 | F04 bus undervoltage | Reset | WO-26-0209 (-0212 is a duplicate) | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 16:42:31, trip 1 s later. Other drives showed F05, this one F04 | Settled | Open. Repeats | 1 | WO-26-0209, -0212; PLC log; Drive upload |
| 27 | P-202A | 2026-06-18 16:42 | 2026-06-18 17:41 | 0.9744 | F05 bus overvoltage | Reset | WO-26-0210 | DRIVE | Storm disturbance on the supply | Tripped in the same second as four other drives. P-202B, with a line reactor, did not trip | Supported | Closed. No repeat | 6 | WO-26-0210; PLC log; Drive upload |
| 28 | P-203B | 2026-06-18 16:42 | 2026-06-18 17:46 | 1.0578 | F05 bus overvoltage | Reset | WO-26-0211 | UNKNOWN | Storm disturbance on the supply | Tripped in the same second as four other drives | Supported | Closed. No repeat | 6 | WO-26-0211; PLC log; Drive upload |
| 29 | P-201C | 2026-07-07 06:30 | 2026-07-08 10:40 | 28.1642 | F04 bus undervoltage | DC bus capacitor kit fitted | WO-26-0236 | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:08, trip 1 s later. Same trip came back 08/04 with new capacitors | Settled | Open. Repeats | 1 | WO-26-0236; Shop log 07/07, 07/08; PLC log; Drive upload |
| 30 | P-202B | 2026-07-14 14:20 | 2026-07-15 11:00 | 20.6617 | F08 heatsink overtemperature | New heatsink fan, fins cleaned | WO-26-0245 | FAN | Heatsink fan seized | Fan noted noisy at the 07/09 PM, found seized 07/14. 41 C after repair | Settled | Closed. No repeat | 15 | WO-26-0240, -0245; Shop log 07/14; PLC log; Drive upload |
| 31 | P-201D | 2026-07-16 00:48 | 2026-07-16 05:40 | 4.8575 | F13. Motor TR 90-2214 failed to ground | Motor replaced with KD 418807. New gland and sealant 07/17 | WO-26-0249 | MOTOR | Winding failed, phase B to ground in slot 14. Salt water entry at an unmade conduit gland is the likely reason | Halsted teardown. Log: salt water in box. Insulation was still 170 megohm at 40 C on 06/23, so the failure was sudden. Halsted gave no cause | Supported | Closed for TR 90-2214. Replacement motor is failing, see 11/24 | 7 | WO-26-0249; Halsted 26-1718; Shop log 07/16, 07/17; PLC log |
| 32 | P-203A | 2026-07-29 09:24 | 2026-08-05 14:05 | 172.673 | F13 ground fault | Drive VX15-0640 replaced with VX15-0702 | WO-26-0262 | DRIVE | Leakage in cable C-203A at PB-7. Not the drive | 21 min into a P-204B backwash. The new drive has tripped three times the same way | Supported | Open. Repeats | 2 | WO-26-0262; Shop log 07/29, 08/05; PLC log |
| 33 | P-201C | 2026-08-04 06:30 | 2026-08-04 07:12 | 0.6967 | F04 bus undervoltage | Reset. Bus steady for two hours | WO-26-0270 | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:11, trip 1 s later | Settled | Open. Repeats | 1 | WO-26-0270; PLC log; Drive upload |
| 34 | P-203B | 2026-08-19 13:25 | 2026-08-19 14:05 | 0.6667 | Keypad unreadable | New keypad | WO-26-0288 | DRIVE | Keypad failed | Found by inspection | Settled | Closed | 15 | WO-26-0288; PLC log |
| 35 | T-205 | 2026-08-27 18:40 | Did not stop |   | LOW-LOW TRIP DID NOT WORK. T-205 below 0.60 m for about 25 min, four P-201 pumps kept running | None. Not noticed | No WO |   | LSLL-205 bypassed. The 04/09 jumper is probably still in | Level 0.52 m. Relay CR-205 never dropped. Jumper removal line on FCN-26-04 is blank | Supported | OPEN. Pumps have no low-low protection | 3 | PLC log; Shop log 08/27; FCN-26-04 |
| 36 | P-201C | 2026-09-01 06:30 | 2026-09-01 07:35 | 1.0814 | F04 bus undervoltage | Reset | WO-26-0301 | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:06, trip 1 s later | Settled | Open. Repeats | 1 | WO-26-0301; PLC log; Drive upload |
| 37 | P-201B | 2026-09-08 11:05 | 2026-09-09 10:30 | 23.4161 | F12. Output device shorted | Power unit VX40-1108 replaced with VX40-1121. Module C-5522 kept | WO-26-0309 | DRIVE | Output device failed. Reason not established | Unit was scrapped without examination. It had been through the 06/18 storm event that opened its fuses. No document links the two | Not settled | Closed. No 40 hp spare left | 8 | WO-26-0309; Shop log 09/08, 09/09; PLC log; Drive upload |
| 38 | P-203A | 2026-09-30 09:33 | 2026-09-30 11:10 | 1.6111 | F13 ground fault | Reset | WO-26-0334 | UNKNOWN | Leakage in cable C-203A at PB-7 | 33 min into a P-204A backwash. New motor and new drive | Supported | Open. Repeats | 2 | WO-26-0334; Shop log 09/30; PLC log; Drive upload |
| 39 | P-201C | 2026-10-06 06:30 | 2026-10-06 06:54 | 0.395 | F04 bus undervoltage | Reset. Not written up | No WO |   | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:17, trip 1 s later | Settled | Open. Repeats | 1 | PLC log; Drive upload |
| 40 | P-201A | 2026-10-13 13:10 | 2026-10-14 15:45 | 26.5772 | Coupling let go. Motor shaft keyway rolled | New motor KD 431950, coupling, shaft ground ring | WO-26-0349 | MECH-CPLG | Not established | No alignment, fit or vibration record. Halsted reports the damage, not the reason. Drive logged no fault | Not settled | Closed. Alignment of the new set not recorded | 9 | WO-26-0349; Halsted 26-2240; Shop log 10/13, 10/14; PLC log |
| 41 | P-203A | 2026-10-23 09:29 | 2026-10-23 09:52 | 0.3692 | F13 ground fault | Reset. Not written up | No WO |   | Leakage in cable C-203A at PB-7 | 29 min into a P-204A backwash | Supported | Open. Repeats | 2 | PLC log; Drive upload |
| 42 | P-204B | 2026-10-28 | Not a stop |   | Soft starter SCR temperature alarm | Filters changed, heatsink vacuumed | WO-26-0363 | COOLING | Filters plugged with salt | Found by inspection. Alarm cleared | Settled | Closed | 15 | WO-26-0363; Shop log 10/28 |
| 43 | P-201C | 2026-11-03 06:30 | 2026-11-03 08:10 | 1.665 | F04 bus undervoltage | Phase monitor tried for two days, returned | WO-26-0372 | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:05, trip 1 s later. The monitor went on after the transfer, so it saw nothing | Settled | Open. Repeats | 1 | WO-26-0372; Shop log 11/03, 11/05; PLC log; Drive upload |
| 44 | T-205 | 2026-11-10 08:15 | Did not stop |   | LOW-LOW TRIP DID NOT WORK. T-205 below 0.60 m for about 3 h 40 min, four P-201 pumps kept running | None. Not noticed | No WO |   | LSLL-205 bypassed. The 04/09 jumper is probably still in | Level 0.42 m. Relay CR-205 never dropped. Log: "all four mains ran right through it" | Supported | OPEN. Pumps have no low-low protection | 3 | PLC log; Shop log 11/10; FCN-26-04 |
| 45 | P-203A | 2026-11-16 09:41 | 2026-11-16 15:30 | 5.8144 | F13. Would not reset until PB-7 was pumped out | PB-7 pumped, reset | WO-26-0389 | UNKNOWN | Leakage in cable C-203A at PB-7 | 39 min into a P-204A backwash. PB-7 full to the lid. Cleared when it was pumped | Supported | Open. Repeats | 2 | WO-26-0389; Shop log 11/16; PLC log; Drive upload |
| 46 | P-201D | 2026-11-24 05:52 | 2026-11-24 06:03 | 0.1789 | F13 ground fault, 11 s after start | Reset. Not written up | No WO |   | Motor KD 418807, low and falling insulation | Off since 16:30 the day before. Insulation 12 megohm at 40 C, index 1.1, on 11/18 | Supported | OPEN. Motor should be replaced | 4 | PLC log; Drive upload; Insulation test 11/18; Halsted 26-1302 |
| 47 | P-204B | 2026-11-25 | Not a stop |   | Would not start for backwash | New E-stop contact block. Stop and start proved | WO-26-0402 | SWITCH | Gallery E-stop contact block cracked | Found by inspection | Settled | Closed | 15 | WO-26-0402; Shop log 11/25; Walkdown 12/04 |
| 48 | P-201C | 2026-12-01 06:30 | 2026-12-01 07:08 | 0.6294 | F04 bus undervoltage | Reset | WO-26-0410 | DRIVE | Transfer to generator. Drive did not ride through | ATS-2 to emergency 06:30:13, trip 1 s later | Settled | OPEN. Setting still at 0 = Trip on 12/04 | 1 | WO-26-0410; PLC log; Drive upload |
| 49 | P-201D | 2026-12-02 05:47 | 2026-12-02 06:01 | 0.2225 | F13 ground fault, 11 s after start | Reset. Not written up | No WO |   | Motor KD 418807, low and falling insulation | Off since 17:05 the day before. Same pattern as 11/24 | Supported | OPEN. Motor should be replaced | 4 | PLC log; Drive upload; Insulation test 11/18 |

**Sheet: Causes**

| What caused the failures and trips, by problem |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 problems behind the 49 lines on the Failures sheet. Hours and material come from the work orders in each group, with the one misposted storeroom charge corrected. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cause no. | Problem | Position | Work orders | Cause codes on those orders | Cause in this record | What supports it | What is not proved | Standing | Lines on Failures | Hours | Material, \$ | What to do |
| 1 | P-201C trips F04 at every transfer to the generator | P-201C | WO-26-0079, -0121, -0184, -0209, -0236, -0270, -0301, -0372, -0410 | UNKNOWN, LOOSE-CONN, FUSE, DRIVE | Setting P.184 (power loss action) is 0 = Trip. It should be 2 = Ride through, as on the other seven VX drives. Module C-5544 was fitted on 02/24 with this setting left at factory default. | 11 transfers of ATS-2 since 02/24 and 11 trips, each 1 s after the transfer. With the old module the drive rode through both transfers before that date, 01/06 and 02/03. The other VX drives ride through the monthly transfers. Retorquing, control fuses, a capacitor kit and a phase monitor changed … | The setting has not been changed yet. The generator test of Tuesday 01/05/2027 at 6:30 AM will prove it. | Settled | 11 | 18.5 | 874.2 | Change the settings on 01/04. Keep the drive. |
| 2 | P-203A trips F13 ground fault during backwash | P-203A | WO-26-0055, -0104, -0195, -0262, -0334, -0389 | UNKNOWN, MOTOR, FUSE, DRIVE | Cable C-203A leaks to ground where it is spliced in floor box PB-7, beside the backwash trench. The box fills with salt water. The motor and the drive are not the cause. | All 7 trips came 21 to 39 min into a backwash. Backwash ran for only 1.5% of the hours P-203A ran. Trips continued after the motor was changed (03/26) and after the drive was changed (08/05). Halsted found nothing wrong with the old motor. On 11/16 the trip cleared only when PB-7 was pumped out. … | The cable has not been tested by itself and nobody has recorded the condition of the splice. | Supported | 7 | 35.5 | 4373.7 | Test the cable alone. Replace it on an overhead route. Keep the motor and drive. |
| 3 | T-205 low-low trip does not stop the pumps | T-205, P-201A to D | None. See WO-26-0125, -0170 |   | LSLL-205 is bypassed. The jumper fitted on 04/09 between TB5-11 and TB5-12 is probably still there. | Level was below 0.60 m for about 25 min on 08/27 and about 3 h 40 min on 11/10. Relay CR-205 did not drop and no pump stopped. WO-26-0170 says the pump trip was tested on 05/20, but the PLC shows no relay or pump change that day and the log says no pumps were stopped. The removal line on FCN-26-04 … | Panel LSC was not opened on 12/04. A new float that is stuck or wrongly set would look the same. | Supported | 2 | 0 | 0 | Open panel LSC and look. Remove the jumper. Prove the trip. |
| 4 | P-201D motor KD 418807 has low and falling insulation | P-201D | None |   | Salt contamination of the winding. The motor was built up with new bearings in May but not cleaned. | Corrected to 40 C it read 609, 366, 171, 88, 34 and 12 megohm, in P-201B, at Halsted, then in P-201D. The fall follows the motor, not the position. Polarization index fell from 3.3 to 1.1. Halsted saw salt film on the end turns. The drive tripped F13 on 11/24 and 12/02, each time 11 s after a start … | The motor serial was not read on 12/04. Motor and cable have not been tested apart in this position. The conduit box took water on 07/16. | Supported | 2 | 0 | 0 | Replace the motor at the first stop in January. |
| 5 | False low-low trips of all four P-201 pumps | T-205 | WO-26-0125, -0170 | INSTRUMENT | Old float LSLL-205 was fouled and chattering. Its cable was nicked. | Seven drops from 04/01 to 04/09 with the tank at 1.22 to 1.47 m. The relay was open 3 to 11 s each time. | Nothing further needed. | Settled | 7 | 5 | 230.1 | Float replaced. See cause 3 for what was left behind. |
| 6 | Storm of 06/18. Five drives tripped in the same second | P-201A, P-201B, P-202A, P-203B (P-201C is under cause 1) | WO-26-0207, -0208, -0210, -0211 | POWER-QUAL, FUSE, DRIVE, UNKNOWN | Supply disturbance during the storm. Four drives logged F05 overvoltage. | Same second on the PLC and in each drive. P-201D, P-202B and P-203A did not trip. P-202B has the line reactor and P-202A does not. One event is not proof that the reactor made the difference. P-201D, P-202A and P-202B also hold an F05 from 08/19/2025, before the reactor was fitted. | No power recorder was on the bus. Why P-201B alone opened its line fuses is not known. | Supported | 4 | 3.5 | 82.5 | Put 70 A fuses back in P-201B. No reactors on this evidence alone. |
| 7 | P-201D motor TR 90-2214 failed | P-201D | WO-26-0249 | MOTOR | Winding failed to ground in slot 14. Salt water entering at a conduit gland that was never made up is the likely reason. | Halsted teardown. Shop log 07/16 found salt water in the box. Insulation was steady at 170 to 197 megohm up to 06/23. | Halsted reported the failure, not its reason. | Supported | 1 | 12.5 | 321.4 | Check that the gland and box are dry when the motor is next changed. |
| 8 | P-201B power unit VX40-1108 failed, F12 | P-201B | WO-26-0309 | DRIVE | NOT SETTLED. An output device shorted. The record does not show why. | Shop log 09/08, F12 in the drive. The same unit tripped and opened its line fuses in the 06/18 storm, 12 weeks earlier. It then ran on 80 A fuses. | The unit was scrapped without examination, so this cannot now be settled. | Not settled | 1 | 12 | 3950 | Keep the next failed power unit for examination. |
| 9 | P-201A coupling failed | P-201A | WO-26-0349 | MECH-CPLG | NOT SETTLED. The record shows the damage only. | Coupling let go, keyway rolled, 0.004 in runout. No drive fault. Insulation of the motor was steady. | No alignment, fit, coupling or vibration record was found. | Not settled | 1 | 13 | 3604 | Check alignment of the new set at the first stop. |
| 10 | P-201C control module C-5523 died | P-201C | WO-26-0068 | DRIVE | NOT SETTLED. Module failed. The record does not show why. | Drive had 480 V and 24 V and no display. It ran when another module was fitted. | Module went to e-waste. | Not settled | 1 | 7 | 9.8 | None. |
| 11 | LT-205 level reading lost | T-205 | WO-26-0097, -0118 | FUSE, POWER-SUP | NOT SETTLED which came first. PS-1 was down to 3 V and the loop fuse was open. | Shop log 03/17. | Not examined. | Not settled | 1 | 3.5 | 157.75 | Return the loop to PS-1 or draw it on PS-2. |
| 12 | P-204A bypass did not seal in, twice | P-204A | WO-26-0040, -0146 | LOOSE-CONN, CONTACTOR | Loose wire 2047 in January. Worn contact 13-14 in April. | Found by inspection both times. | Nothing further needed. | Settled | 2 | 5 | 38.6 | Correct drawing E-403. |
| 13 | P-201B motor bearing noise | P-201B | WO-26-0139 | BEARING | Opposite drive end bearing, outer race spalled. | Halsted 26-1302. | The reason it spalled was not reported. | Settled | 1 | 15 | 4019 | None for P-201B. |
| 14 | P-203A line fuse found open | P-203A | WO-26-0195 | FUSE | NOT SETTLED. | Found dark on 06/11, three days after an F13. The pump had been running. | No test or fuse examination recorded. | Not settled | 1 | 0 | 0 | None. 30 A is right for this drive. |
| 15 | Single events with a plain cause | P-201B, P-202A, P-202B, P-203B, P-204B, T-205 | WO-26-0019, -0053, -0245, -0288, -0363, -0402 | MECH-SEAL, SWITCH, FAN, DRIVE, COOLING, SWITCH | Pump seal 01/14; true low level 01/20; selector switch 02/10; heatsink fan 07/14; keypad 08/19; plugged filters 10/28; E-stop block 11/25. | Each found by inspection. | Nothing further needed. | Settled | 7 | 16 | 794.2 | Watch salt on filters and fans. |
| Total. With the two modification orders, WO-26-0031 and -0317 (11.5 hours, \$526.35), this equals the total on Hours and material. |   |   |   |   |   |   |   |   | 49 | 146.5 | 18455.2 |   |
| WO-26-0195 covers both cause 2 and cause 14. Its 3 hours and \$59.40 are counted under cause 2. The motor fitted to P-201D on 07/16 was never issued, so cause 7 has no motor cost. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hours and material**

| Hours and material by position, 2026, without PM |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Material is storeroom issues less returns, plus Halsted invoices. All twelve monthly PMs, four insulation tests and the thermography PM are left out. Two modification orders are included. One storeroom charge was posted to the wrong pump, so material is shown as posted and as corrected. Use the … |   |   |   |   |   |   |   |
| Position | Hours | Storeroom issues less returns, \$ | Halsted invoices, \$ | Material as posted, \$ | Correction, \$ | Material corrected, \$ | What it was spent on, and what is missing |
| P-201A | 13.5 | 3604 | 0 | 3604 | 0 | 3604 | New motor \$3,140, coupling, shaft ground ring. Halsted quote of \$1,480 for KD 418806 is not invoiced and not included. |
| P-201B | 31.5 | 7080.4 | 1045 | 8125.4 | 0 | 8125.4 | Motor TR 90-3077 \$2,900. Drive VX40-1121 \$3,950, issued 09/08 as a complete drive, though its module had gone to P-201C in February. Halsted \$1,045 for KD 418807, which is now in P-201D. |
| P-201C | 25.5 | 884 | 0 | 884 | 0 | 884 | 18.5 hours and \$874.20 of this went on the F04 trips. Module C-5544 was never issued, so it shows no cost here. |
| P-201D | 12.5 | 31.4 | 290 | 321.4 | 0 | 321.4 | UNDERSTATED. Motor KD 418807 was fitted on 07/16 and never issued. The storeroom carries that stock item at \$2,900. |
| P-202A | 9 | 374.15 | 0 | 374.15 | 0 | 374.15 | Includes the shared reset button, WO-26-0317, 3.5 hours and \$62.15. It serves P-202B too. |
| P-202B | 12 | 3130.2 | 0 | 3130.2 | -2480 | 650.2 | Includes line reactor, WO-26-0031, 8 hours and \$464.20. The \$2,480 posted here on WO-26-0245 is the P-203A drive. |
| P-203A | 35.5 | 1508.7 | 385 | 1893.7 | 2480 | 4373.7 | All of it went on the F13 trips: a motor, a drive, fuses and a Halsted inspection. None of it was the cause. |
| P-203B | 1.5 | 164 | 0 | 164 | 0 | 164 | Keypad. |
| P-204A | 5 | 38.6 | 0 | 38.6 | 0 | 38.6 | Contact block. |
| P-204B | 3.5 | 58.3 | 0 | 58.3 | 0 | 58.3 | Filters and E-stop block. |
| T-205 | 8.5 | 387.85 | 0 | 387.85 | 0 | 387.85 | Fuses, PS-1, jumper bar, float switch. |
| Total | 158 | 17261.6 | 1720 | 18981.6 | 0 | 18981.6 | Every line is on Material lines and Labor lines. |
| Used but not in the totals |   |   |   |   |   |   |   |
| Position | Amount |   | What |   |   |   |   |
| P-201D | \$2,900.00 |   | Motor KD 418807, taken from the cage on 07/16 without an issue. The amount is the storeroom unit cost of the stock item, not an invoice. |   |   |   |   |
| P-201C | No separate price |   | Control module C-5544, taken from spare VX40-1121 on 02/24 without an issue. It is inside the \$3,950.00 charged to P-201B. |   |   |   |   |
| Not placed | \$1,480.00 (quote) |   | Halsted 26-2240, repair of the shaft of KD 418806. Waiting on approval. |   |   |   |   |
| Labor is in hours only. No labor rate was supplied. |   |   |   |   |   |   |   |

**Sheet: Rev 5 changes**

| What Revision 5 of E-401 to E-404 must show |   |   |   |   |   |
|---|---|---|---|---|---|
| Sheet by sheet, against Revision 4 of 05/29/2026. Changes with no field change notice are included. Terminal blocks and fuses were not seen on 12/04: confirm them with the doors open before issue. |   |   |   |   |   |
| Sheet | Where on the sheet | Rev 4 shows | Rev 5 must show | Action | Source |
| E-401 | Motor schedule, P-201A | Kessler-Dane, 47.8 A | Kessler-Dane, 46.9 A (KD 431950) | DRAW | Walkdown 12/04; WO-26-0349 |
| E-401 | Motor schedule, P-201B | Kessler-Dane, 47.8 A | Tri-Rivers, 50.4 A (TR 90-3077) | DRAW | Walkdown 12/04; WO-26-0139 |
| E-401 | Motor schedule, P-201D | Tri-Rivers, 50.4 A | Kessler-Dane, 47.8 A (KD 418807). The same entry holds if KD 418806 is fitted in January. | DRAW | Shop log 07/16; Halsted 26-1302; 2025 register |
| E-401 | Motor schedule, P-203A | Kessler-Dane, 18.6 A | Tri-Rivers, 19.4 A (TR 90-1402) | DRAW | Walkdown 12/04; WO-26-0104 |
| E-401 | One-line, P-201A. Note 3 "Equipment grounds not shown" | No ring, no bond lead | Shaft ground ring at the drive end. #6 bond lead, motor frame to ground bus GB-2. Make an exception to Note 3. | DRAW | FCN-26-11; Walkdown 12/04 |
| E-401 | P-203A line fuses | 30 A J | 30 A J. No change. FCN-26-06 (40 A) was reversed by FCN-26-09. | NO CHANGE | FCN-26-06, -09; Shop log 08/05 |
| E-401 | P-201B line fuses | 70 A J | 70 A J. The field has had 80 A since 06/18. Correct the field, not the drawing. | CORRECT FIELD | Shop log 06/18, 09/08, 09/09; Storeroom issue 06/18 |
| E-402 | Rung 5 and terminal table, P-201C | Speed signal on AI1, TB2-3 and TB2-4, "all four pumps". AI2 spare. | P-201C: speed signal on AI2, TB2-5 and TB2-6. AI1 open. P-201A, B, D stay on AI1. Dated before Rev 4 and missed. | DRAW | FCN-26-03; Drive upload 12/04 (P.060 = AI2) |
| E-402 | Rung 4, P-201D | Motor thermostat P1/P2 between TB3-9 and TB3-10 | Jumper TB3-9 to TB3-10. Motor leads capped. If P.112 is set to 0 and the jumper removed first, delete rung 4 for P-201D instead. | DRAW AFTER DECISION | FCN-26-07; Walkdown 12/04; Drive upload 12/04 (P.112 = 1) |
| E-402 | Rung 4 and DI4 row, P-201B | "P-201D only. Not used on A, B, C" | P-201B now has the motor with thermostats. Show them as not connected, or wire them to TB3-9 and TB3-10 and show that. | DRAW AFTER DECISION | 2025 register header note; Drive upload 12/04 (P.112 = 0); Walkdown 12/04 |
| E-402 | Rung 1, LSLL-205 | Float contact between TB5-11 and TB5-12 | No change. The FCN-26-04 jumper is temporary. Do not draw it. Find it, remove it, sign the notice. | CORRECT FIELD | FCN-26-04; WO-26-0170; PLC log 08/27, 11/10 |
| E-402 | Title "Typical of four" | Four pumps the same | Add the exceptions above for P-201B, C and D. | DRAW | Entries above |
| E-403 | Detail A, P-204A | Seal-in on K204A 13-14, wire 2047 | Seal-in on K204A 43-44, wire 2049. 13-14 not used. The Rev 4 block and the notice both say this was done. It was not. | DRAW | FCN-26-05; Drawing E-403 Rev 4 |
| E-403 | Detail A heading, "P-204B same" | P-204B the same as P-204A | P-204B still seals in on K204B 13-14, wire 2057. Show the two separately. | DRAW | FCN-26-05 covers P-204A only |
| E-403 | Detail B, P-203A run status, "P-203B same" | Relay R1, terminals 11-12 | P-203A: relay R2, terminals 14-15, to the same TB4-1 and TB4-2. P-203B stays on R1. | DRAW | FCN-26-08; Shop log 08/05 |
| E-403 | Note 2, "R1 setting 1 = run on all VX drives" | All VX drives | Except VX15-0702 (P-203A), where R1 is fault only. | DRAW | FCN-26-08 |
| E-403 | Detail C, fault reset | Keypad reset only. DI3 not connected. | Button PB-202R on the gallery panel, two NO contacts, one to DI3 of each drive, wires 2025 and 2026. | DRAW | FCN-26-10; WO-26-0317 |
| E-403 | Detail D, LT-205 loop | Fed from PS-1 terminals 3 and 4 | Fed from PS-2 terminals 3 and 4, unless the loop is moved back first. No notice was written. | DRAW AFTER DECISION | Shop log 03/17, 04/02 |
| E-403 | Detail E, supply loads | PS-1: LT-205, panel lights, spare loop. PS-2: drive module auxiliaries, CR-205. | PS-1: panel lights, spare loop. PS-2: add LT-205. Follows the decision above. | DRAW AFTER DECISION | Shop log 04/02 |
| E-404 | Cable schedule, PB-202R wiring | Not shown | Add the conductors for PB-202R. The storeroom issued 80 ft of #16. No document gives the cable or route. Check C-GP1 in the field first. | CHECK FIELD FIRST | FCN-26-10; Storeroom issue 09/15 |
| E-404 | C-203A and PB-7 | Under floor via PB-7, 210 ft, splice in PB-7 | No change today. When the cable is replaced overhead: new route and length, no splice, PB-7 abandoned. | HOLD FOR CABLE WORK | Drawing E-404; Open item 8 |
| E-404 | Bond lead, P-201A to GB-2 | Not shown. GB-2 is not on any sheet. | Add if E-404 is to carry ground conductors. Location of GB-2 is not recorded. | CHECK FIELD FIRST | FCN-26-11 |
| All four | Revision block | Rev 4: "FCN-26-01, 02, 05 incorporated" | Rev 5 entry: FCN-26-03, 05, 07, 08, 10, 11 and the items with no notice. FCN-26-01 and -02 are correctly drawn. | DRAW | Drawings E-401 to E-404 Rev 4 |
| Field change notices of 2026, checked against the Revision 4 drawings |   |   |   |   |   |
| Notice | Equipment | Change | Standing | Type |   |
| FCN-26-01 | P-202B | Line reactor LR-202B | Drawn at Rev 4. Checked. | Permanent |   |
| FCN-26-02 | P-201B | Selector wires 2121, 2122, 2123 | Drawn at Rev 4. Checked. | Permanent |   |
| FCN-26-03 | P-201C | Speed signal to AI2 | NOT DRAWN. Draw at Rev 5. | Permanent |   |
| FCN-26-04 | T-205 | LSLL-205 jumper | NOT CLOSED. Removal not signed. Do not draw. | TEMPORARY |   |
| FCN-26-05 | P-204A | Seal-in to 43-44, wire 2049 | Marked as drawn at Rev 4, BUT NOT DRAWN. Draw at Rev 5. | Permanent |   |
| FCN-26-06 | P-203A | Fuses 30 A to 40 A | Reversed by FCN-26-09. Nothing to draw. | Permanent |   |
| FCN-26-07 | P-201D | Thermostat jumper | NOT DRAWN. Decide, then draw at Rev 5. | Permanent |   |
| FCN-26-08 | P-203A | Run status to R2 | NOT DRAWN. Draw at Rev 5. | Permanent |   |
| FCN-26-09 | P-203A | Fuses back to 30 A | Matches the drawing. Nothing to draw. | Permanent |   |
| FCN-26-10 | P-202A, P-202B | Reset button PB-202R | NOT DRAWN. Draw at Rev 5. | Permanent |   |
| FCN-26-11 | P-201A | Shaft ground ring and bond lead | NOT DRAWN. Draw at Rev 5. | Permanent |   |
| Field changes found with no notice |   |   |   |   |   |
| Equipment |   | Change | What to do |   |   |
| T-205 |   | LT-205 loop moved to PS-2 terminals 3 and 4, 03/17 | Write a notice, or move the loop back |   |   |
| P-201B |   | 80 A line fuses in place of 70 A, 06/18 | Fit 70 A. No notice needed |   |   |
| P-201A, B, D, P-203A |   | Motor make or rating changed | Draw from the walkdown and this record |   |   |

**Sheet: Open items**

| Open items on December 4, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Owners and dates are proposals. They need the agreement of the people named. Work that needs a pump stop is placed after the holiday, from Monday, January 4, 2027. |   |   |   |   |   |   |
| No. | When | Position or subject | What has to be done | Proposed owner | Proposed date | See |
| 1 | 1. Now | T-205, P-201A to D | Open panel LSC and look for the jumper at TB5-11 to TB5-12. Check that the float contact is closed BEFORE the jumper comes out, or all four pumps will drop. Sign the removal line on FCN-26-04. This does not need a pump stop. | J. Reynolds | 2026-12-17 | Causes 3; FCN-26-04 |

… (the rest is in the original file)

## Memo\_to\_Holmes\_LS2\_FY2027\_replacements.docx

[Open the file](output/Memo_to_Holmes_LS2_FY2027_replacements.docx) · Word document, 40 KB

**BURNHAM SHORE AQUARIUM, FACILITIES ENGINEERING**

**MEMORANDUM**

**To:** Otis Holmes, P.E., Senior Electrical Engineer

**From:** Bernice Fontenot, Director of Facilities Engineering

**Date:** December 16, 2026

**Subject:** LS2 lineup: what the 2026 record supports replacing in FY2027

The record supports replacing one motor, the 40 hp motor in P-201D. It does not support the P-201C drive or the P-203A motor you are carrying. Work order counts point to those two because each has one problem that was written up again and again under different causes.

One matter cannot wait for January. **The low-low level trip on T-205, which protects all four P-201 pumps, is not working.** See “Remaining problems.” The workbook that goes with this memorandum gives the source for each statement. It stands as of December 4.

| **Item**                        | **FY2027**                                                            | **Reason**                                                       |
|---------------------------------|-----------------------------------------------------------------------|------------------------------------------------------------------|
| P-201D motor, 40 hp (KD 418807) | **Replace.** \$3,140, the October price. Requote.                     | Insulation is failing. Two ground fault trips since November 24. |
| P-201C drive, \$6,850           | **Do not replace**                                                    | The drive is good. One setting causes the trips.                 |
| P-203A motor, \$1,425           | **Do not replace**                                                    | The motor is good, and so is the spare. The cable is leaking.    |
| P-203A cable C-203A             | **Add,** once a January test confirms it. No price in the record yet. | It is spliced in a floor box that floods with salt water.        |

##### P-201D: replace the motor

This is the motor that came out of P-201B in April. Corrected to 40 °C, its insulation has fallen at every test since September 2025: 609, 366, 171, 88, 34 and, on November 18, 12 megohm. At that rate it reaches the 5 megohm minimum at about the next quarterly test. The fall followed the motor from one position to the other. Halsted saw salt on the windings in the spring, but cleaning was not in the order. On November 24 and December 2 the drive tripped on ground fault 11 seconds after a start from cold. Neither trip has a work order. Form E-120 shows PASS throughout because it does not correct for temperature.

It should not wait for FY2027. There is no 40 hp spare: the one the storeroom lists is this motor. Halsted holds the old P-201A motor, KD 418806, with good windings and a damaged shaft. Their \$1,480 repair takes 8 working days. I propose to fit that motor in January and to keep the new FY2027 motor as the spare. The P-201D nameplate was covered on December 4, so the serial number comes from the shop log and must be read when the motor comes out.

##### P-201C: keep the drive

The drive tripped on undervoltage (F04) 11 times, each time one second after the plant transferred to the generator. Ten were monthly tests and one was the June 18 storm. A replacement control module was fitted on February 24 with its power loss setting, P.184, left at “Trip.” The other seven drives are set to “Ride through.” Before the change, this drive rode through the January and February tests. Correct P.184 on January 4, and the generator test on January 5 will show whether that is the cure. You will have the result before the committee meets and before the quote ends on January 15.

##### P-203A: keep the motor and the drive, replace the cable

All seven ground fault trips came 21 to 39 minutes into a backwash. They continued after a new motor in March and a new drive in August. Halsted found no fault in the old motor. The circuit’s insulation fell from 96 to 7.4 megohm straight through the motor change. What remains is cable C-203A and its splice in floor box PB-7, beside the backwash trench. On November 16 the drive would not reset until the box was pumped out. Test the cable alone to confirm, then run a new one overhead as for P-203B. This problem took 35.5 hours and \$4,373.70 in 2026.

##### Remaining problems

- **T-205 low-low trip.** The float was jumpered on April 9. The May 20 work order says the jumper was removed and the trip tested, but the PLC shows no trip that day. The level then went below the 0.60 m trip point on August 27 and on November 10, the second time for over three and a half hours, and the pumps kept running. The jumper is probably still in, though a stuck float would look the same. Panel LSC must be opened to see. That needs no pump stop.

- **PB-7 is a hazard.** It holds a 480 V splice and fills with salt water. I recommend locking out P-203A and running on P-203B, as was done for three days in March and a week from July 29, if Life Support agrees.

- **P-201D until the motor is changed.** If the drive trips on ground fault again, do not reset it. Leave the pump off and test the motor. Avoid leaving it off overnight, since both trips came on a cold start.

- **P-201B line fuses** have been 80 A since June 18. The drawing calls for 70 A, and six are in stock.

- **Motor current settings** do not match the motors now in P-201A, B, C, D and P-203A. C and D are set 9% and 5% high, which loosens their overload protection.

- **No spare 40 hp drive.** Parts of the only one went to P-201C and P-201B. A shelf spare is worth considering, but as a separate request. The P-201C trips are not a reason for it.

- **Not settled by the record:** why the P-201B power unit failed on September 8 and why the P-201A coupling failed on October 13. The power unit was scrapped without examination. I would not base a purchase on either.

- **Revision 5** must draw six field change notices: FCN-26-03, 05, 07, 08, 10 and 11. Revision 4 says 05 was drawn, but E-403 does not show it. Four motor entries and the LT-205 supply also change.

##### Proposed dates

| **By** | **Action**                                                                                                                   | **Owner**                               |
|--------|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| Dec 17 | Open panel LSC and find the jumper. No drawdown of T-205 below 0.70 m unless someone stands by the pumps.                    | J. Reynolds, Life Support               |
| Dec 18 | Approve Halsted’s \$1,480. Decide on locking out P-203A.                                                                     | B. Fontenot                             |
| Jan 4  | Correct the P-201C settings. Watch the January 5 generator test.                                                             | K. Rose                                 |
| Jan 8  | Change the P-201D motor. Prove the low-low trip. Fit 70 A fuses in P-201B. Test C-203A and price the new cable.              | K. Rose, F. Gomez, J. Reynolds, K. Zhou |
| Jan 11 | **Name one 40 hp motor for P-201D. Strike the P-201C drive and the P-203A motor. Add cable C-203A if the test confirms it.** | O. Holmes                               |
