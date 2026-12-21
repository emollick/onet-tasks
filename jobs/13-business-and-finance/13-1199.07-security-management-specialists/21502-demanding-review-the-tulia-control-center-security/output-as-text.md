# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TBCC\_90pct\_Comment\_Log.xlsx

[Open the file](output/TBCC_90pct_Comment_Log.xlsx) · Excel workbook, 17 KB

**Sheet: 90 pct comments**

| TBCC Security Drawings: 90% Review Comment Log |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LWE W.O. 26-41873   SKE 2611-04   Set dated 12/04/2026   LWE comments issued 12/17/2026 |   |   |   |   |   |   |
| Numbers continue from the 60% log. Six 60% comments are still open on the next tab: 3, 8, 10, 12, 14 and 19. |   |   |   |   |   |   |
| No. | Sheet | Location | Comment | Action required | Severity | Basis |
| 21 | T-301, T-401, T-101, T-501, T-502 | Doors 101A, 101B, 112B | The maglocks let a person out only on a valid card. A-101 marks all three doors as exit path, so anyone without a working card is locked in. | Change the lock at 101A, 101B and 112B from EL-1 to EL-2 (ML-24FS). The inside lever opens the door at all times with no card, button or delay. Delete detail 1, extend detail 2 to these doors and rewrite the exit steps in Sequences B and C. Use the open REX inputs I6, I10 and I16. | A | 2021 IBC 1010.2; City of Tulia letter 11/12/2026, item 3; PSD-014 1.1, 4.1 |
| 22 | T-401 | Sequence B, vestibule interlock | The interlock keeps both doors locked while either one is open. With 101A open, nobody can leave the control room through 101B. | Apply the interlock to card entry only. State in Sequence B that the inside levers at 101A and 101B always open the door, whatever the other door is doing. Keep the guarded override at the console. | A | 2021 IBC 1010.2; City of Tulia letter, item 3 |
| 23 | T-301, T-401 | Fail state of 101A, 101B, 112B; Sequences F and G | The maglocks release on every fire alarm and when the PS-1 battery runs out. That leaves the PSP open to the corridor while the facility is in service. | Schedule 101A, 101B and 112B as fail-secure. Say in Sequences F and G that the outside lever stays locked without power and the inside lever stays free. | A | PSD-014 3.6, 4.2 |
| 24 | T-301, T-101, T-501 | Door 112A | 112A is a 45-minute fire door with an electric strike set fail-safe. When FA-1 drops lock power, the strike lets go and the fire door no longer latches. | Replace the EL-3 strike with the ML-24FL mortise lock shown as the companion lock on page 3 of the product data. It stays latched, and the outside lever is free on loss of power. Add it to the lock types table as a new type, and confirm its fire listing and its current. | A | A-601 Rev 2 (45 min); 2021 IBC 716.2.6.1; NFPA 80; City of Tulia letter, item 4; PSD-014 4.1 |
| 25 | T-101, T-301, T-401, T-502 | Door 112C, north wall of Room 112 | ASI-03 added a pair of exterior doors for equipment delivery. They open through the PSP, and they are not on the security plan or the door schedule. | Add 112C to T-101 and T-301: no reader, no exterior trim or outside cylinder, opened from inside only, with a door position switch on each leaf. Land the switches on spare inputs A10 and A11 and report a forced door as a PSP opening. Coordinate hardware set HW-5 and the frame preparation with Mesa … | A | A-101 and A-601 Rev 2; PSD-014 2.2, 3.4, 3.5 |
| 26 | T-601, T-100, T-101, T-501, T-602 | Camera at door 112C | No camera sees 112C at the Identify level. C-11 faces 112A, and at 112C it gives about 46 PPF against 76. | Add one camera aimed at 112C at the Identify level. An OV-8F-10 on the north wall, 30 ft from the door at 5.0 mm, gives 83 PPF, the same as C-04. Add it to T-501 and T-602. Recording becomes 69 Mbps and 67.1 TB, which still fits in 80 TB. | A | PSD-014 3.4, 5.1 |
| 27 | T-101 | South wall of Room 110 and the walls of Vestibule 101, above the ceiling | These PSP walls are type P3 on A-101. P3 stops 6 in. above the ceiling, and the space above is an open return plenum, so the PSP is open at the top. | Coordinate with Mesa Rim to change these walls to type P4, slab to deck. Where return air has to cross, fit welded bars or mesh at any opening over 96 sq in. with a smallest dimension over 6 in. Note on T-101 that the PSP runs to the deck. | A | A-101 and A-601 Rev 2 (wall types, ceiling note 1); PSD-014 3.2, 3.3 |
| 28 | T-101 | Wall between Rooms 112 and 114, 10 ft 2 in. above floor | A-101 keyed note 1 puts a 28 x 14 in. transfer opening through this wall. The wall is the PSP boundary, and the opening is 392 sq in. against a limit of 96. | Show the opening on T-101. Coordinate with Mesa Rim to fit welded bars or mesh that leave no gap over the PSD-014 limit and stay clear of the fire/smoke damper. | A | A-101 Rev 2, keyed note 1; PSD-014 3.2, 3.3 |
| 29 | T-301, T-101, T-401, T-501, T-502 | Door 126A, Security Closet | 126A has no door position switch, so a forced or held door raises no alarm at the room that houses the PACS. | Add a recessed door position switch at 126A on open input I25, and include its frame preparation on T-301. Report door forced at 126A to the SOC as priority 1. | A | CIP-006-6 R1, Parts 1.6 and 1.7 (monitoring and alarms for the PACS); PSD-014 3.5 |
| 30 | T-100, T-601, T-501 | Camera C-05, pole P-1 | T-601 gives 265 ft of Category 6. The conduit legs on T-100 alone add up to 320 ft (78 + 158 + 84). With the pole, the indoor run and the drops we get about 390 ft, over the 328 ft channel limit. | Serve C-05 by fiber as you did C-06: a pole box with a PoE switch at P-1, 6 SM fiber in the 2 in. conduit and 120 V in a separate 1 in. conduit. Give the box its own tag. Correct T-100, T-501 and T-601. | A | PSD-014 6.2; ANSI/TIA-568 |
| 31 | T-402 | Gate G1, opening travel | In the opening direction the only entrapment protection is the operator's inherent reversal. UL 325 calls for two independent means in each direction of travel. | Add a monitored external device for opening travel, an ES-5 edge or a PE-60M photo eye, covering the pinch area between the moving panel and the fence posts. Wire it to one of the operator's two monitored opening inputs. Update the plan and the safety device table. The operator and the gate panel … | A | PSD-014 7.1; UL 325; product data page 7 |
| 32 | T-402 | Push button PB-1 | PB-1 stands 3 ft 6 in. from the gate panel. A person at the button can reach the moving gate. | Move PB-1 and its bollard so the button is at least 6 ft from any moving part of the gate. Dimension it on the plan. | A | PSD-014 7.1; UL 325 and ASTM F2200 (6 ft to user controls) |
| 33 | T-301, T-101, T-501, T-502 | Readers out at 101A, 101B, 112B | The three readers out have no job once the inside lever is free. LWE does not require a card read to leave; see comment 4 on the 60% tab. | Delete the three R1 readers out on all four sheets. This frees ports 4, 6 and 9. | B | CIP-006-6 R1, Part 1.8 (log of entry); PSD-014 3.5, 4.4 |
| 34 | T-301 | Door 118A | 118A is a 45-minute door with hardware set HW-2, fire exit hardware. T-301 calls for a standard XR-24. | Schedule 118A as XR-24 with the fire exit hardware option (option F), and note the label. | B | A-601 Rev 2; City of Tulia letter, item 4; product data page 4 |
| 35 | T-301 | All reader-controlled doors | T-301 does not show a key override. It is missing from the exit devices at 100A, 118A and 130B and from gate G2. | Add a key override column to T-301 and show a cylinder on LWE key control at every door with a reader. | B | PSD-014 4.5 |
| 36 | T-502, T-401 | ACP-1 cabinet, panel note 1 | The factory cover switch on ACP-1 is left unwired, so nobody is told when the panel is opened. | Wire the cover switch to spare input A12. Add it to the alarm table on T-401, to the SOC, priority 1. | B | CIP-006-6 R1, Parts 1.6 and 1.7; PSD-014 3.5 |
| 37 | T-101 | Wall between Rooms 112 and 114, cable sleeves | Keep the PSP as drawn here, with Room 114 outside it. Owner cable will cross this wall, and the sheet shows no sleeves. | Show fire-stopped sleeves through the wall, each under the PSD-014 limit for openings. LWE will send the number and size by January 8. Equipment outlines in both rooms are by LWE and may change. | B | PSD-014 3.2, 3.3 |
| 38 | T-000, T-101 | Architectural background | The set is drawn on A-101 Rev 1 of October 9. The current issue is Rev 2 of November 20 (ASI-03). | Replace the background with A-101 Rev 2, update the project data on T-000, and check every sheet against ASI-03. | B | PSD-014 2.2 |
| 39 | T-101, T-301 | Door 100B, lobby side | A-101 shows a lit exit sign on the lobby side of 100B, but that side is locked and needs a card. The lobby has its own free exit at 100A. | Settle this with Mesa Rim. We expect the sign to come off and 100B to stay locked from the lobby. If it has to be an exit from the lobby, tell us before you change the lock. | B | A-101 Rev 2; 2021 IBC 1010.2 |
| 40 | T-100 | Gate G2 | The conduit stops at pole P-3. Nothing is shown from there to G2 for the reader, strike, door position switch and REX. | Show the conduit to G2, with size and length. | B | PSD-014 2.2 |
| 41 | T-601, T-100 | Cameras C-05 and C-06 | Both cameras aim at 180 ft, but the OV-8F-10 infrared reaches 150 ft. Site lighting is noted only at the gates. | Change both to OV-8F-29, which has 300 ft infrared. Set at 10.9 mm it gives 30 PPF at 180 ft and nearly the same width of view. | B | PSD-014 5.1; product data page 6 |
| 42 | T-402 | 4 in. clear, open panel to fence posts | The 4 in. gap looks wider than ASTM F2200 allows between a slide gate and the fixed post beside the drive. We read the limit as 2-1/4 in. | Check the gap against ASTM F2200. Close it or guard it, or cite the clause that allows it. | B | PSD-014 7.1; ASTM F2200 |
| 43 | T-000 | General note 13, product data booklet | The booklet has no data for ACP-1 and AUX-1, the readers, PS-1 and its batteries, NVR-1, SW-S1, the hardened switches or the exit device at 130A. | Send product data for these items with the 100% set. | B | T-000 general note 13 |
| 44 | T-402 | SW-G1 | The gate equipment table shows SW-G1 with no ports in use. | Say what SW-G1 serves, or delete it. | C | PSD-014 2.2 |
| Severity: A = resolve before the affected work is released, B = correct in the next submittal, C = editorial (PSD-014 section 8). |   |   |   |   |   |   |

**Sheet: 60 pct backcheck**

| TBCC Security Drawings: 60% Review Comment Log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| LWE W.O. 26-41873   Set dated 10/02/2026   LWE comments issued 10/16/2026   Stroud Kessler responses 12/04/2026   LWE backcheck 12/17/2026 |   |   |   |   |   |   |   |   |   |   |
| Backcheck result: 13 closed, 6 open, 1 withdrawn. |   |   |   |   |   |   |   |   |   |   |
| No. | Sheet | LWE reviewer | Comment | Severity | Designer response (12/04/2026) | Designer status | LWE backcheck at 90% | Backcheck note | Action still required | Severity at 90% |
| 1 | T-000 | D. Patel | Legend does not define DPS, REX or tamper symbols. Add. | C | Added to legend and abbreviations. | Incorporated | Closed | DPS and REX are in the legend. Tamper is defined as TMP. |   |   |
| 2 | T-101 | N. Gray | Show the PSP boundary on the plan as a heavy dashed line, with a legend entry. | B | Boundary added around Rooms 110 and 112. | Incorporated | Closed | Boundary and legend entry are shown. Comments 25, 27 and 28 cover openings in it. |   |   |
| 3 | T-101 | D. Patel | 112B is a PSP access point. Show two different physical access controls. | A | 112B changed to R2, card + PIN. See T-101. | Incorporated | Open | T-101 shows R2 on the corridor side of 112B. T-301, T-501 and T-502 (port 8) still show R1, and Sequence C says only "valid read." | Change the 112B reader in to R2 (SR-40K) on T-301, T-501 and T-502. Have Sequence C call for card + PIN. | A |
| 4 | T-301 | N. Gray | Provide card-out at every PSP door. We have to log who leaves the PSP as well as who goes in. | A | R1 read-out added at 101A, 101B and 112B. Lock at all three changed from EL-2 to EL-1 so the door holds until a valid read. | Incorporated | Withdrawn | LWE withdraws this comment. CIP-006 requires a log of each authorized person's entry, not of the exit. The maglocks added in response keep people from leaving without a card. | None under this number. See comments 21 and 33. |   |
| 5 | T-301 | B. Foster | Staff park on the east side. 130B needs a reader. | B | R1 and EL-4 added at 130B. | Incorporated | Closed | R1 and EL-4 are at 130B on T-101, T-301 and T-502. |   |   |
| 6 | T-401 | D. Patel | Delayed egress at 110B: give the sequence, sign, reset and release conditions. | B | Added. See sequence D and detail 3. | Incorporated | Closed | Sequence D and detail 3 give the sequence, sign, reset and release. |   |   |
| 7 | T-401 | D. Patel | State the interlock logic for 101A/101B and how it is overridden. | B | Added. See sequence B. | Incorporated | Closed | Sequence B states the logic and the override. Comment 22 changes that logic. |   |   |
| 8 | T-501 | M. Duncan | Readers are to be OSDP Secure Channel, no Wiegand. | B | Changed to OSDP V2 Secure Channel. | Incorporated | Open | Riser note 1 calls for OSDP, but T-401 detail 4 still shows Wiegand terminals: Data 0, Data 1 and LED. | Redraw detail 4 for OSDP: +12 V, ground, RS-485 A and RS-485 B, with the shield grounded at the panel. This matches the 4-conductor cable in general note 5. | B |
| 9 | T-501 | M. Duncan | C-06 run to pole P-2 is over the limit for copper. Provide fiber. | B | Fiber and pole box PB-2 added at P-2. | Incorporated | Closed | Fiber and PB-2 are on T-100, T-501 and T-601. Comment 30 is the same problem at C-05. |   |   |
| 10 | T-502 | D. Patel | Show at least 15% spare reader ports. | B | 8 modules, 16 ports, 13 used, 3 spare (19%). | Incorporated | Open | T-502 shows 16 of 16 ports used and none spare. The response counts 13, which leaves out the three readers out. | Delete the readers out (comment 33). That leaves 13 of 16 used and 3 spare, 19%. Correct the capacity table. | B |
| 11 | T-502 | D. Patel | 130A has no door position switch. | B | Added on AUX-1 input A4. | Incorporated | Closed | Shown on T-101 and T-301, and on T-502 as input A4. |   |   |
| 12 | T-601 | D. Patel | C-01: confirm distance and pixel density at gate G1. | B | Confirmed. 65 ft, 77 PPF at 10 mm. | Incorporated | Open | T-100 puts the aim point at G1 78 ft west and 120 ft south of C-01. That is 143 ft, not 65 ft. At 10 mm it gives 35 PPF against 76. | Change C-01 to the OV-8F-29, same housing. At 25 mm it gives 87 PPF and a view 44 ft wide at the gate. Correct the distance on T-601. | A |
| 13 | T-601 | B. Foster | C-02 on the lobby canopy cannot see faces at gate G2. Move it closer. | B | Moved to new pole P-3, 20 ft from the gate. | Incorporated | Closed | P-3 is 20 ft from G2 on T-100. C-02 gives 98 PPF. |   |   |
| 14 | T-602 | D. Patel | Rerun the PS-1 battery calculation when door hardware is final. | B | Rerun. 5.35 Ah needed, 7 Ah provided. | Incorporated | Open | E-07 uses EL-2 at 101A, 101B and 112B. T-301 shows EL-1, which draws 0.50 A all the time. With the locks as drawn the load is 2.53 A and the battery needed is 12.7 Ah, against 7 Ah provided. | Rerun E-07 from the corrected T-301. With comments 21 and 24 made we get 1.07 A and 5.35 Ah, so 7 Ah is enough. We took 0.25 A continuous for the ML-24FL; please confirm it. | B |
| 15 | T-602 | D. Patel | Show storage for 90 days at the scheduled bit rates. | B | Added. 61.2 TB needed, 80 TB provided. | Incorporated | Closed | 63 Mbps for 90 days is 61.2 TB. Comment 26 adds one camera. |   |   |
| 16 | T-402 | D. Patel | Gate G1 needs a fire department key switch on the road side. | B | KS-1 added. | Incorporated | Closed | KS-1 is on the road side on T-402. |   |   |
| 17 | T-402 | B. Foster | Protect the reader pedestal from trucks. | C | Two bollards added at the island, one at PB-1. | Incorporated | Closed | Bollards are shown on T-402. Comment 32 moves the one at PB-1. |   |   |
| 18 | T-100 | B. Foster | People on foot need their own gate, easy to get out of. | B | G2 added with panic device on the compound side. | Incorporated | Closed | G2 and its panic device are on T-100 and T-301. |   |   |
| 19 | General | M. Duncan | Show Room 126 elevations and the RS-1 rack layout with clearances. | B | Added as sheet T-403. | Incorporated | Open | T-403 is in the sheet index but not in the set we received. | Send T-403 with the Room 126 elevations, the RS-1 layout and the working clearances at ACP-1, PS-1 and RS-1. | B |
| 20 | T-101 | N. Gray | Put a camera in the security closet. | B | C-13 added in Room 126. | Incorporated | Closed | C-13 is on T-101 and T-601. |   |   |
| Severity: A = resolve before release, B = correct in the next submittal, C = editorial (PSD-014 section 8). |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sheet dispositions**

| Disposition of each sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Codes are from PSD-014 section 8.4. Please send corrected T-301 and T-401 ahead of the rest, by Tuesday, December 22, 2026. |   |   |   |   |   |
| Sheet | Title | Code | Disposition | Comments on this sheet | Note |
| T-000 | Cover, legend and notes | 2 | Proceed as noted | 19, 38, 43 | Update the background and the sheet index. |
| T-100 | Security site plan | 2 | Proceed as noted | 12, 26, 30, 40, 41 | The noted changes are the fiber service to P-1 and the conduit to G2. Pole P-1 takes a pole box like P-2. |
| T-101 | Security floor plan | 3 | Revise and resubmit | 21, 24, 25, 26, 27, 28, 29, 33, 37, 38, 39 | Door 112C, the transfer opening and the walls above the ceiling leave gaps in the PSP. |
| T-301 | Door and lock schedule | 3 | Revise and resubmit | 3, 21, 23, 24, 25, 29, 33, 34, 35, 39 | Needed early, with T-401, by Tuesday, December 22. |
| T-401 | Door details and sequence of operation | 3 | Revise and resubmit | 3, 8, 21, 22, 23, 25, 29, 36 | Needed early, with T-301, by Tuesday, December 22. |
| T-402 | Vehicle gate G1 details | 2 | Proceed as noted | 31, 32, 42, 44 | Covers the operator and the gate panel. Settle comments 31, 32 and 42 before the safety devices and pedestals are bought or set. |
| T-403 | Security closet 126 elevations and rack layout | 3 | Revise and resubmit | 19 | Not in the set, so not reviewed. |
| T-501 | System riser diagram | 3 | Revise and resubmit | 3, 21, 24, 26, 29, 30, 33 | Follows the door, reader, camera and switch changes. |
| T-502 | ACP-1 panel schedule | 3 | Revise and resubmit | 3, 10, 21, 25, 29, 33, 36 | Follows the reader and input changes. |
| T-601 | Camera schedule | 3 | Revise and resubmit | 12, 26, 30, 41 | Lens and camera count change. |
| T-602 | Power, battery and storage summary | 3 | Revise and resubmit | 14, 26 | The battery figures come from E-07, which does not match T-301. |
| Code 2, Proceed as noted: buy and build with the noted changes; corrected sheet follows.   Code 3, Revise and resubmit: do not buy or build from it. |   |   |   |   |   |

## TBCC\_90pct\_Drawings\_LWE\_Markup.pdf

[Open the file](output/TBCC_90pct_Drawings_LWE_Markup.pdf) · PDF, 361 KB

```
--- page 1 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
COVER, LEGEND
AND NOTES
SHEET NO.
T-000
90% SUBMITTAL
December 4, 2026
TULIA BACKUP CONTROL CENTER
ELECTRONIC SECURITY AND ACCESS CONTROL DRAWINGS
90% SUBMITTAL FOR OWNER REVIEW     DECEMBER 4, 2026
SHEET INDEX
SHEET
TITLE
REV
DATE
T-000
Cover, legend and notes
C
12/04/26
T-100
Security site plan
C
12/04/26
T-101
Security floor plan
C
12/04/26
T-301
Door and lock schedule
C
12/04/26
T-401
Door details and sequence of operation
C
12/04/26
T-402
Vehicle gate G1 details
C
12/04/26
T-403
Security closet 126 elevations and rack layout
C
12/04/26
T-501
System riser diagram
C
12/04/26
T-502
ACP-1 panel schedule
C
12/04/26
T-601
Camera schedule
C
12/04/26
T-602
Power, battery and storage summary
C
12/04/26
PROJECT DATA
ITEM
INFORMATION
Owner
Llano Western Energy Company
Facility use
Backup transmission control center. Staffed 24/7 once in service.
Construction
Conversion of an existing one-story masonry service building, 6,144 sq
ft, Group B
Adopted codes
2021 IBC, 2021 IFC, 2020 NEC as adopted by the City of Tulia
Fire protection
Automatic sprinklers throughout (NFPA 13); pre-action in Room 112.
Addressable fire alarm.
Architect
Mesa Rim Architects, Amarillo, TX (Ann Rice, AIA)
Security engineer
Stroud Kessler Engineers, Inc., Lubbock, TX (Jeffrey Clark, PE)
Architectural background
A-101 Rev 1, dated 10/09/2026
Owner standard
LWE PSD-014, Physical Security Design Standard, Control Centers,
Rev 5
ABBREVIATIONS
ABBR.
MEANING
ACP
Access control panel
AFF
Above finished floor
DPS
Door position switch
FO
Fiber optic, SM = single-mode
NVR
Network video recorder
OSDP
Open Supervised Device Protocol
PACS
Physical access control system
PoE
Power over Ethernet
PPF
Pixels per foot
PSP
Physical Security Perimeter
REX
Request to exit
SOC
Security Operations Center, Amarillo
SYMBOL LEGEND
R1
Card reader, prox/smart card only. SR-40
R2
Card reader with keypad, card + PIN. SR-40K
R3
Card reader with fingerprint, card + biometric. SR-40B
EL-1
Electromagnetic lock, 1,200 lb
EL-2
Electrified mortise lock
EL-3
Electric strike
EL-4
Exit device with electric latch retraction
EL-5
Delayed egress exit device, 15 second
D
Door position switch (DPS), recessed, balanced
X
Request-to-exit switch (REX), where separate from the lock
S
Local sounder at door
ACP-1
Access control panel
PS-1
Lock power supply
C-01
Fixed camera, with field of view, aim line and aim point
Physical Security Perimeter (PSP) boundary
Underground conduit, security
4
Keyed note. TMP = tamper switch. FO = fiber optic.
GENERAL NOTES
1.
Drawings show design intent. Field-verify conduit routes and mounting surfaces before rough-in.
2.
Mount readers with centerline 42 inches above finished floor or walk unless detailed otherwise.
3.
All PSP and PACS cable inside the building runs in EMT, 3/4 inch minimum, with set-screw fittings concealed
above ceilings. Exposed runs below 8 feet use compression fittings.
4.
Exterior conduit is Schedule 40 PVC, 24 inches minimum cover, with rigid steel elbows and risers. Seal every
entry into the building.
5.
Reader cable is 4-conductor 22 AWG shielded, RS-485. Lock power cable is 2-conductor 16 AWG inside the
building and 14 AWG to exterior devices.
6.
Camera cable is Category 6, unshielded, 23 AWG, plenum rated inside and outdoor rated in exterior conduit.
Terminate in patch panel PP-S in Room 126.
7.
Door frame and hardware preparation is by the door supplier from Sheet T-301 and the architectural door
schedule.
8.
Label each cable at both ends with the device tag shown on these drawings.
9.
Doors listed without security devices on T-301 carry mechanical hardware only; see the architectural door
schedule.
10. The building UPS in Room 116 feeds the receptacles in rack RS-1 and at PS-1 (circuits UP-14 and UP-16). The
standby generator picks up the building within 10 seconds. The PS-1 battery is sized without credit for either
one, as PSD-014 asks.
11. Gate operator, pedestals, loops and bollards are shown on T-402. Civil work is by the general contractor.
12. Existing windows in the north wall of Room 110 are infilled with grouted CMU under the architectural contract.
13. Submit product data and shop drawings for all electronic security equipment before purchase.
14. Commission each door against the sequence of operation on T-401, with the owner present.
Product basis: see Product Data booklet, SKE 2611-04-PD.
T-403 is listed here but is not in the set. Send it.
19
Background is out of date. Use A-101 Rev 2, November 20, 2026
(ASI-03).
38
No product data yet for ACP-1, readers, PS-1, NVR-1, the switches or the 130A
exit device.
43
LWE OWNER REVIEW, 12/17/2026
T-000: Code 2, Proceed as noted
Comments on this sheet: 19, 38, 43. Circle: new comment. Square: 60% comment still open. Actions are in the comment
log.

--- page 2 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
1" = 20'
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
SECURITY
SITE PLAN
SHEET NO.
T-100
90% SUBMITTAL
December 4, 2026
COUNTY ROAD 16
PARKING
20 SPACES
WALK
8'-0" SECURITY FENCE, 2" MESH, 1' TOP GUARD
LWE TULIA NORTH 230 kV SUBSTATION  (SEPARATE FENCE, NOT IN CONTRACT)
TULIA BACKUP
CONTROL CENTER
FF EL. 3503.50
126
GENERATOR
G1  24' SLIDE GATE
SEE T-402
G2  PEDESTRIAN GATE
R1
GC-1
HH-1
HH-2
HH-3
HH-4
(1) 2"C   84'
(1) 2"C   158'
(1) 2"C   78'
(1) 2"C   60'
6 SM FO IN 2"C
120 V IN SEPARATE 1"C
HH-3 TO P-2 SAME
158'
78'
(1) 1-1/2"C   104'
(2) 2"C TO GATE CABINET, 6 SM FO + POWER
R1
P-1
P-2  (POLE BOX PB-2)
P-3
C-01
C-02
C-03
C-04
C-05
C-06
C-07
420'-0"
320'-0"
150'-0"
120'-0"
96'-0"
64'-0"
72'-0" TO CL GATE
1
SECURITY SITE PLAN
SCALE: 1" = 20'-0"
N
0'
20'
40'
60'
80'
100'
SITE NOTES
1.
Plan north is true north. Dimensions to fence are to the centerline of fabric.
2.
Camera cable lengths are on T-601. Conduit leg lengths on this sheet are
horizontal, handhole to handhole.
3.
Poles P-1, P-2 and P-3 are 16 foot steel poles on drilled piers, hinged base,
with the camera at 14 feet.
4.
Pole box PB-2 at P-2 holds a hardened 4-port PoE switch on fiber with a 120
V supply. Gate cabinet GC-1 holds the matching switch SW-G1.
5.
C-01 is a wall bracket at 14 feet on the southwest corner of the building.
6.
Gate G2 has a panic device on the compound side, a mesh guard around it,
and a fail-secure strike released by the reader on the road side.
7.
Site lighting is by others and holds 2 foot-candles at both gates.
8.
Substation fence, gates and cameras are outside this contract.
On this plan gate G1 is 143 ft from C-01
(78 ft west, 120 ft south), not 65 ft. Use the
OV-8F-29.
12
Add a camera on this wall, aimed at new
door 112C.
26
Conduit is 320 ft before
the pole, indoor run and
drops. Use fiber and a
pole box at P-1.
30
Aim point is 180 ft, infrared reaches 150 ft. Use
the OV-8F-29.
41
41
Show the conduit from P-3 to gate G2.
40
LWE OWNER REVIEW, 12/17/2026
T-100: Code 2, Proceed as noted
Comments on this sheet: 12, 26, 30, 40, 41. Circle: new
comment. Square: 60% comment still open. Actions are in the
comment log.

--- page 3 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
1/4" = 1'-0"
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
SECURITY
FLOOR PLAN
SHEET NO.
T-101
90% SUBMITTAL
December 4, 2026
CONSOLE 1
CONSOLE 2
CONSOLE 3
CONSOLE 4
CONSOLE 5
CONSOLE 6
VIDEO WALL
ER-1
ER-2
ER-3
ER-4
TR-1
TR-2
TR-3
MDP  800A
C-08
C-09
C-10
C-11
C-12
C-13
C-14
LOBBY
100
CONTROL
VESTIBULE
101
CONTROL ROOM
110
EMS SERVER ROOM
112
TELECOM
114
UPS /
BATTERY
116
ELEC.
118
BREAK ROOM
120
MEN
121
WOMEN
122
OFFICE
123
TRAINING / CONFERENCE
124
STOR.
125
SECURITY
CLOSET
126
CORRIDOR
130
PSP BOUNDARY
100A
100B
101A
101B
110B
112A
112B
114A
116A
118A
120A
121A
122A
123A
124A
125A
126A
130A
130B
R1
EL-4
D
R1
EL-2
D
R2
R1
EL-1
D
R3
R1
EL-1
D
EL-5
D
S
R1
EL-3
D
R2
R1
EL-1
D
R1
EL-2
D
R1
EL-2
D
R1
EL-4
D
R1
EL-2
D
S
R1
EL-4
D
ACP-1
PS-1
RS-1
1
2
3
4
5
A
B
C
96'-0"
64'-0"
1
2
3
4
5
6
1
SECURITY FLOOR PLAN
SCALE: 1/4" = 1'-0"
N
0'
8'
16'
24'
32'
KEYED NOTES
1.
Control vestibule. Doors 101A and 101B interlocked. See
T-401.
2.
Delayed egress door, exit only. No exterior hardware. See
T-401 detail 3.
3.
Security closet: ACP-1, PS-1 and rack RS-1 (recorder,
PACS server, switch SW-S1, patch panel PP-S).
4.
Owner equipment racks, not in security contract.
5.
Telecom racks and carrier demarcation, not in security
contract.
6.
800 A main distribution panel. Door 118A has panic
hardware.
PLAN NOTES
1.
Background is architectural sheet A-101. Architectural items
are shown gray for reference.
2.
PSP boundary encloses Rooms 110 and 112.
3.
Devices are shown beside the door they serve. See T-301
for functions and T-502 for terminations.
4.
Camera cones show horizontal field of view at the
scheduled lens setting, drawn out to the aim point.
5.
Door 130A is exit only with a local sounder.
6.
A REX switch inside a lever or push bar is not shown as a
symbol. See the REX column on T-301.
The highlighted PSP walls stop 6 in. above the ceiling.
Take them to the deck (type P4).
27
101A, 101B, 112B: EL-2 in place of
EL-1. Inside lever always free.
21
21
Delete the readers out at 101A,
101B and 112B.
33
33
33
Rated door. Use ML-24FL so it stays
latched on fire alarm.
24
New double door 112C (ASI-03). Add it with a position
switch on each leaf.
25
Add a camera at Identify level for 112C.
26
Show the 28 x 14 in.
transfer opening.
Add bars or mesh.
28
Show sleeves for
owner cable.
37
No position switch at 126A. Add
one.
29
A-101 has an exit sign here.
Settle it with Mesa Rim.
39
Use A-101 Rev 2.
38
LWE OWNER REVIEW, 12/17/2026
T-101: Code 3, Revise and resubmit
Comments on this sheet: 21, 24, 25, 26, 27, 28, 29,
33, 37, 38, 39. Circle: new comment. Square: 60%
comment still open. Actions are in the comment log.

--- page 4 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
DOOR AND
LOCK SCHEDULE
SHEET NO.
T-301
90% SUBMITTAL
December 4, 2026
DOOR AND LOCK SCHEDULE
DOOR
FROM / TO
LEAF SIZE
PSP
LOCK
FAIL STATE
READER IN
READER
OUT
REX
DPS
SOUNDER
LOCK PWR
SEQ
DETAIL
REMARKS
100A
Exterior / Lobby 100
3'-6" x 7'-0"
N
EL-4
Secure
R1
—
Device
Yes
—
PS-1/1
A
—
Storefront door. Exit device free at all times from inside.
100B
Lobby 100 / Corridor 130
3'-6" x 7'-0"
N
EL-2
Secure
R1
—
Lever
Yes
—
PS-1/2
A
2/T-401
Remote release from the control room by PACS workstation.
101A
Corridor 130 / Vestibule 101
3'-6" x 7'-0"
N
EL-1
Safe
R2
R1
—
Yes
—
PS-1/3
B
1/T-401
Interlocked with 101B. Passage latchset.
101B
Vestibule 101 / Control Room 110
3'-6" x 7'-0"
Y
EL-1
Safe
R3
R1
—
Yes
—
PS-1/4
B
1/T-401
Interlocked with 101A. Passage latchset.
110B
Control Room 110 / Exterior
3'-6" x 7'-0"
Y
EL-5
Safe
—
—
Device
Yes
Yes
PS-1/5
D
3/T-401
Exit only. No exterior trim. 15 second delayed egress.
112A
Control Room 110 / EMS Server Room 112
3'-6" x 7'-0"
Int.
EL-3
Safe
R1
—
Lever
Yes
—
PS-1/6
A
—
Interior to the PSP. Strike set fail-safe so operators keep access to the racks on loss of power.
112B
Corridor 130 / EMS Server Room 112
3'-6" x 7'-0"
Y
EL-1
Safe
R1
R1
—
Yes
—
PS-1/7
C
1/T-401
Passage latchset. Equipment route.
114A
Corridor 130 / Telecom 114
3'-6" x 7'-0"
N
EL-2
Secure
R1
—
Lever
Yes
—
PS-1/8
A
2/T-401
Carrier demarcation.
116A
Corridor 130 / UPS-Battery 116
3'-6" x 7'-0"
N
EL-2
Secure
R1
—
Lever
Yes
—
PS-1/9
A
2/T-401
118A
Corridor 130 / Electrical 118
3'-6" x 7'-0"
N
EL-4
Secure
R1
—
Device
Yes
—
PS-1/10
A
—
Panic hardware, opens out. 800 A gear.
126A
Corridor 130 / Security Closet 126
3'-6" x 7'-0"
N
EL-2
Secure
R1
—
Lever
—
—
PS-1/11
A
2/T-401
130A
Corridor 130 W / Exterior
3'-6" x 7'-0"
N
—
—
—
—
Device
Yes
Yes
—
E
—
Exit only. Mechanical exit device, no exterior trim.
130B
Corridor 130 E / Exterior
3'-6" x 7'-0"
N
EL-4
Secure
R1
—
Device
Yes
—
PS-1/12
A
—
Staff entrance from parking.
G2
Pedestrian gate
4'-0" x 7'-0"
N
EL-3
Secure
R1
—
Device
Yes
—
PS-1/13
A
—
Weatherproof strike. Panic device with mesh guard.
Doors 120A, 121A, 122A, 123A, 124A and 125A carry no security devices.   PSP: Y = opening in the PSP boundary; Int. = door between two rooms inside the PSP; N = not on the boundary.   Gate G1 is on T-402.
LOCK TYPES
LOCK
DEVICE
BASIS OF DESIGN
FAIL STATE
CURRENT AT 24 VDC
NOTES
EL-1
Electromagnetic lock, 1,200 lb, with bond sensor
Halvorsen M1200
Safe
0.50 A continuous
Header-mounted. Used with passage latchset by door supplier.
EL-2
Electrified mortise lock, storeroom function
Halvorsen ML-24FS
Secure
0.25 A when released
Lever on the secure side always retracts the latch. REX switch in lever.
EL-3
Electric strike, field-set fail-safe or fail-secure
Brandt & Lowe 450 (450W exterior)
As scheduled
0.25 A
Used with mortise or rim latch.
EL-4
Rim exit device with electric latch retraction
Halvorsen XR-24
Secure
0.80 A when released
REX switch in push bar.
EL-5
Delayed egress exit device
Halvorsen XD-15
Safe
0.50 A continuous
15 second delay, voice and sounder, integral key reset.
SCHEDULE NOTES
1.
Reader types are on T-000. "In" is the reader on the less secure side; "Out" is the reader on the more secure side.
2.
Fire ratings, frame types and mechanical hardware are on the architectural door schedule.
3.
Lock circuits are 16 AWG inside the building. Longest interior run is 120 feet (door 110B), voltage drop 0.5 V at 0.50 A. Gate G2 is 14 AWG, 190 feet, voltage drop 0.2 V at 0.25 A.
4.
Door supplier to prepare doors and frames for the lock type scheduled here.
21
23
21
23
33
33
3
24
34
29
39
25
35
112B reader in: R2, card + PIN, as on T-101.
3
101A, 101B, 112B: EL-2. Inside lever always opens the door, no card.
21
101A, 101B, 112B: fail-secure.
23
112A: ML-24FL mortise lock in place of the fail-safe strike. Fire door stays latched.
24
Add a row for 112C: no reader, no exterior trim, position switch on each leaf.
25
126A: add a door position switch.
29
Delete the readers out at 101A, 101B and 112B.
33
118A: fire exit hardware option on the XR-24.
34
Add a key override column covering every door with a reader.
35
100B: settle the lobby exit sign with Mesa Rim before this lock is final.
39
LWE OWNER REVIEW, 12/17/2026
T-301: Code 3, Revise and resubmit
Comments on this sheet: 3, 21, 23, 24, 25, 29, 33, 34, 35, 39. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 5 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
AS NOTED
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
DOOR DETAILS AND
SEQUENCE
SHEET NO.
T-401
90% SUBMITTAL
December 4, 2026
CEILING 9'-0"
EL-1 MAGLOCK ON HEADER
SECURE SIDE, ARMATURE ON DOOR
READER IN, CORRIDOR OR
VESTIBULE SIDE (SOLID)
READER OUT,
SECURE SIDE
(DASHED)
DPS
PASSAGE
LATCHSET
42"
1
MAGLOCK DOOR 101A, 101B, 112B
SCALE: 1/2" = 1'-0"
CEILING 9'-0"
EL-2 ELECTRIFIED MORTISE
LOCK, REX IN LEVER
READER IN
DPS WHERE
SCHEDULED
ELECTRIC
TRANSFER
HINGE
42"
2
MORTISE LOCK DOOR
SCALE: 1/2" = 1'-0"
CEILING 9'-0"
PUSH UNTIL ALARM SOUNDS
DOOR CAN BE OPENED
IN 15 SECONDS
S
EXIT
EL-5 DELAYED EGRESS
DEVICE, MOUNTED 40" AFF
SIGN ON DOOR ABOVE
DEVICE, 1" LETTERS,
CONTRASTING
SOUNDER
DPS
LIT EXIT SIGN
3
DELAYED EGRESS DOOR 110B
SCALE: 1/2" = 1'-0"
ACP-1  READER
PORT (TYP.)
READER
(TYP.)
+12 V
RED
+12 V
GND
BLACK
GND
DATA 0
GREEN
DATA 0
DATA 1
WHITE
DATA 1
LED
BROWN
LED
SHIELD
DRAIN
ISOLATE
4
READER TERMINATION
SCALE: NONE
SEQUENCE OF OPERATION
SEQ
NAME
OPERATION
A
Card door
Valid read releases the lock for 5 seconds. DPS reports door forced and door held over 30 seconds. Turning the inside lever or pressing the exit device opens the door
without a card and shunts the DPS. The REX input does not energize the lock.
B
Control vestibule 101A / 101B
Entry: valid card + PIN at 101A releases 101A. Valid card + fingerprint at 101B releases 101B once 101A reports closed. Exit: valid card at the inside reader releases
101B, then 101A once 101B reports closed. Both doors stay locked when either one is open. The control room console has a guarded override for the interlock.
C
Server room 112B
Valid read at the corridor reader releases 112B for 5 seconds. Exit: valid card at the inside reader releases 112B for 5 seconds. Door held alarm is 60 seconds for
equipment moves.
D
Delayed egress 110B
Pressing the bar for 1 second starts an irreversible 15 second release with local voice and sounder, and reports to PACS. The door then opens freely. A force of 15
pounds or less starts the release. Loss of power or a fire alarm signal releases the door at once. Reset is manual by key at the door.
E
Exit-only 130A
Pressing the bar opens the door, sounds the local alarm and reports to PACS. Reset is by key.
F
Fire alarm
Fire alarm relay FA-1 in the fire alarm panel opens the PS-1 output on any waterflow, smoke or manual alarm. Every lock fed by PS-1 loses power and stays without
power until the fire alarm panel is reset.
G
Loss of normal power
Building UPS and generator carry PS-1. If both are lost, the PS-1 battery carries the locks. When the battery is exhausted each lock goes to the fail state on T-301.
H
Remote lockdown
The PACS workstation in Room 110 can disable card access at 100A, 100B and 130B. Exit is not affected.
PACS ALARM ASSIGNMENT
EVENT
ALARM AT
PRIORITY
Door forced, PSP opening
SOC and Room 110
1
Door held, PSP opening
SOC and Room 110
2
Door forced, other door
SOC
2
Door held, other door
SOC
3
110B delayed egress started
SOC and Room 110
1
Reader tamper
SOC
2
PS-1 AC fail or low battery
SOC
2
ACP-1 communication loss
SOC
1
DETAIL NOTES
1.
Detail 1 applies to doors 101A, 101B and 112B. Detail 2 applies to 100B, 114A, 116A and 126A.
2.
Interlock logic runs in ACP-1 and continues if the PACS server is off line.
3.
SOC is the LWE Security Operations Center in Amarillo. It is staffed around the clock.
4.
Emergency lighting at 110B is on the egress lighting circuit, 1 foot-candle at the floor on both sides.
21
8
22
3
21
23
25
29
36
Sequence C: call for card + PIN at 112B.
3
Detail 4 is a Wiegand termination. Redraw it for OSDP, RS-485 A and B.
8
Delete detail 1. 101A, 101B and 112B go to detail 2. Exit is by the inside lever at all times, with no card.
21
Interlock applies to card entry only. It never holds an inside lever.
22
Sequences F and G: outside levers of PSP doors stay locked without power. Inside levers stay free.
23
Include 112C in the PSP openings.
25
Add door forced at 126A, to the SOC, priority 1.
29
Add the ACP-1 cover switch, to the SOC, priority 1.
36
LWE OWNER REVIEW, 12/17/2026
T-401: Code 3, Revise and resubmit
Comments on this sheet: 3, 8, 21, 22, 23, 25, 29, 36. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 6 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
AS NOTED
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
VEHICLE GATE G1
DETAILS
SHEET NO.
T-402
90% SUBMITTAL
December 4, 2026
GATE PANEL (CLOSED)
GATE PANEL (OPEN)
GO-1
GC-1
VL-1  ENTRY LOOP
VL-2  SAFETY/CLOSE LOOP
VL-3  SAFETY/CLOSE LOOP
VL-4  FREE EXIT LOOP
PE-1  PHOTO EYE BEAM, 24" ABOVE GRADE
RD-G1  READER R1 ON
GOOSENECK PEDESTAL
6" BOLLARD, TYP.
20'-0"
KS-1  FIRE DEPT
KEY SWITCH
PB-1  EXIT PUSH BUTTON
ON PEDESTAL
3'-6"
24'-0" CLEAR
4" CLEAR, OPEN PANEL TO FENCE POSTS
GATE OPERATOR, SEE SCHEDULE
GATE CABINET: SW-G1, OPERATOR CONTROL,
LOOP DETECTORS, FIBER TERMINATION
TO COUNTY ROAD 16
COMPOUND (SECURE SIDE)
1
GATE G1 PLAN
SCALE: 1/4" = 1'-0"
N
GO-1
WARNING: MOVING GATE
BOTH FACES
8'-0"
CANTILEVER COUNTERBALANCE, ROLLERS COVERED
2" x 2" FABRIC FULL HEIGHT, NO OPENING OVER 2-1/4"
2
GATE G1 ELEVATION FROM COMPOUND
SCALE: NOT TO SCALE
GATE EQUIPMENT
TAG
ITEM
BASIS OF DESIGN
REMARKS
GO-1
Slide gate operator, 1 hp
Plainsgate SL-1000, UL 325 Class III
120 V, 20 A from panel LP-1
PE-1
Photo eye pair, monitored
Plainsgate PE-60M
Closing direction
VL-1 to 4
Loop detectors, 4 channel
Plainsgate LD-4
In GC-1
RD-G1
Reader R1
SR-40, weather kit
OSDP to ACP-1, 18 in. to driver window
PB-1
Push button, momentary
Plainsgate PB-1S
Opens gate if loop fails
KS-1
Key switch
By Tulia Fire Dept
Opens and holds gate
SW-G1
Hardened switch, 4 PoE ports, 60 W
Fieldline HS-4P
0 ports used
GATE SAFETY DEVICES
GATE TRAVEL
ENTRAPMENT PROTECTION PROVIDED
Closing
Operator inherent reversal; photo eye PE-1
Opening
Operator inherent reversal
GATE NOTES
1.
Pedestrians use gate G2. G1 is for vehicles only.
2.
Gate closes 10 seconds after the last vehicle clears VL-2 and VL-3.
3.
G1 stays closed on loss of power. Manual release is by key at GO-1; a release key is kept in the fire department key box at KS-1.
Opening travel has only the inherent reversal. Add a monitored
edge or photo eye covering this pinch area.
31
31
Check this gap against ASTM F2200. We read the limit as
2-1/4 in.
42
3 ft 6 in. is within reach of the moving gate. Move PB-1 to
6 ft or more from it.
32
44
No ports used. Say what SW-G1 serves, or delete it.
44
LWE OWNER REVIEW, 12/17/2026
T-402: Code 2, Proceed as noted
Comments on this sheet: 31, 32, 42, 44. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 7 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
SYSTEM RISER
DIAGRAM
SHEET NO.
T-501
90% SUBMITTAL
December 4, 2026
ROOM 126  SECURITY CLOSET
BUILDING DOORS
CAMERAS
GATES AND POLES
ACP-1
ACCESS CONTROL
PANEL
8 READER
MODULES
M1 TO M8
PS-1
24 VDC, 6 A
LOCK POWER
BATTERY
2 x 12 V, 7 Ah
IN SERIES
PACS-1
PACS SERVER (RS-1)
SW-S1
24-PORT PoE SWITCH
370 W (RS-1)
NVR-1
RECORDER, 80 TB USABLE
PP-S  PATCH PANEL
UPS RECEPTACLE
UP-14 / UP-16
FIRE ALARM PANEL
RELAY FA-1
CAT 6
LOCK RELAYS
120 V
OPENS PS-1
OUTPUT
100A
READER: R1
LOCK: EL-4     DPS
100B
READER: R1
LOCK: EL-2     DPS
101A
READER: R2 IN / R1 OUT
LOCK: EL-1     DPS
101B
READER: R3 IN / R1 OUT
LOCK: EL-1     DPS
110B
READER: —
LOCK: EL-5     DPS
112A
READER: R1
LOCK: EL-3     DPS
112B
READER: R1 IN / R1 OUT
LOCK: EL-1     DPS
114A
READER: R1
LOCK: EL-2     DPS
116A
READER: R1
LOCK: EL-2     DPS
118A
READER: R1
LOCK: EL-4     DPS
126A
READER: R1
LOCK: EL-2
130A
READER: —
LOCK: —     DPS
130B
READER: R1
LOCK: EL-4     DPS
READERS:
RS-485, OSDP V2
SECURE CHANNEL
LOCK POWER 24 VDC, 16 AWG
C-01
Bldg SW corner
C-02
Pole P-3
C-03
Bldg SE corner
C-04
Bldg W wall
C-05
Pole P-1
C-07
Bldg NE corner
C-08
Lobby 100
C-09
Corridor 130 W
C-10
Vestibule 101
C-11
EMS Server Room 112
C-12
Corridor 130 E
C-13
Security Closet 126
C-14
Corridor 130
CAT 6 HOME RUNS FROM SW-S1 THROUGH PP-S, 13 CAMERAS
GATE CABINET GC-1
SW-G1, LOOP DETECTORS, GO-1
GATE G1 READER RD-G1 (R1)
OSDP, 340 FT
POLE BOX PB-2 AT P-2
HARDENED PoE SWITCH
C-06
POLE P-2, CAT 6 PATCH
GATE G2
R1, EL-3 FAIL-SECURE, DPS
GATE G1 OPEN COMMAND
DRY CONTACT FROM ACP-1
6 SM FO
RISER NOTES
1.
All readers report to ACP-1 by OSDP V2 Secure Channel. Reader keys are loaded by LWE PACS administration at commissioning.
2.
PACS-1 replicates to the Amarillo PACS server over the LWE corporate WAN. ACP-1 holds 90 days of events if the link is down.
3.
Camera C-06 is on fiber. All other cameras are Category 6 home runs to SW-S1.
4.
Terminations are on T-502. Battery sizing is on T-602.
5.
PACS workstation WS-1 is at the control room console, on Category 6 from SW-S1.
21
33
21
33
24
3
21
33
29
30
26
112B reader in: R2.
3
101A, 101B, 112B: EL-2.
21
112A: ML-24FL.
24
Add the camera for 112C.
26
Add the 126A position switch.
29
C-05 on fiber, with its own pole box.
30
Delete the readers out at 101A, 101B and 112B.
33
LWE OWNER REVIEW, 12/17/2026
T-501: Code 3, Revise and resubmit
Comments on this sheet: 3, 21, 24, 26, 29, 30, 33. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 8 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
ACP-1
PANEL SCHEDULE
SHEET NO.
T-502
90% SUBMITTAL
December 4, 2026
ACP-1 READER MODULES
MODULE
PORT
DOOR / SIDE
READER
MODEL
RELAY AND LOCK CIRCUIT
DPS INPUT
REX INPUT
M1
1
100A
R1
SR-40
K1  PS-1/1
I1
I2
M1
2
100B
R1
SR-40
K2  PS-1/2
I3
I4
M2
3
101A IN
R2
SR-40K
K3  PS-1/3
I5
—
M2
4
101A OUT
R1
SR-40
(K3)
—
—
M3
5
101B IN
R3
SR-40B
K5  PS-1/4
I9
—
M3
6
101B OUT
R1
SR-40
(K5)
—
—
M4
7
112A
R1
SR-40
K7  PS-1/6
I13
I14
M4
8
112B IN
R1
SR-40
K8  PS-1/7
I15
—
M5
9
112B OUT
R1
SR-40
(K8)
—
—
M5
10
114A
R1
SR-40
K10  PS-1/8
I19
I20
M6
11
116A
R1
SR-40
K11  PS-1/9
I21
I22
M6
12
118A
R1
SR-40
K12  PS-1/10
I23
I24
M7
13
126A
R1
SR-40
K13  PS-1/11
—
I26
M7
14
130B
R1
SR-40
K14  PS-1/12
I27
I28
M8
15
G2
R1
SR-40
K15  PS-1/13
I29
I30
M8
16
G1
R1
SR-40
K16  GATE OPEN
—
—
CAPACITY
DESCRIPTION
INSTALLED
USED
OPEN
Reader ports (8 modules x 2)
16
16
0
Auxiliary inputs (AUX-1)
16
9
7
Auxiliary relays (AUX-1)
8
3
5
AUXILIARY INPUTS, BOARD AUX-1
POINT
DEVICE
LOCATION
REPORTS AS
A1
110B door position switch
Door 110B
Forced / held
A2
110B delayed egress started
EL-5 device
Alarm, priority 1
A3
110B device trouble
EL-5 device
Trouble
A4
130A door position switch
Door 130A
Forced / open
A5
PS-1 AC fail
PS-1
Trouble
A6
PS-1 low battery
PS-1
Trouble
A7
Fire alarm relay FA-1 status
Fire alarm panel
Information
A8
G1 gate position
GC-1
Open / closed
A9
Interlock override switch
Control room console
Information
A10
Spare
—
—
A11
Spare
—
—
A12
Spare
—
—
A13
Spare
—
—
A14
Spare
—
—
A15
Spare
—
—
A16
Spare
—
—
AUXILIARY RELAYS, BOARD AUX-1
RELAY
FUNCTION
DESTINATION
X1
Local sounder 130A
Door 130A
X2
Door forced annunciation
Control room console
X3
110B remote bypass (timed, for drills)
EL-5 device
X4 to
X8
Spare
—
PANEL NOTES
1.
ACP-1 is a wall cabinet, 36 x 48 x 8 inches, keyed lock, in Room 126. The cabinet has a factory cover switch, left unwired.
2.
Inputs are supervised with end-of-line resistors at the device.
3.
Reader firmware and panel firmware are brought to the LWE baseline before turnover.
4.
Relays in parentheses are shared with the port above.
5.
DPS input "—" means no switch is connected at that port.
33
33
33
21
21
3
21
29
10
25
36
36
Port 8: R2, SR-40K.
3
After comment 33: 13 of 16 ports used, 3 spare, 19%.
10
Land the lever REX switches for 101A, 101B and 112B on I6, I10 and I16.
21
112C position switches on A10 and A11.
25
Land the 126A position switch on I25.
29
Delete the readers out on ports 4, 6 and 9.
33
Wire the cabinet cover switch to A12.
36
LWE OWNER REVIEW, 12/17/2026
T-502: Code 3, Revise and resubmit
Comments on this sheet: 3, 10, 21, 25, 29, 33, 36. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 9 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
CAMERA
SCHEDULE
SHEET NO.
T-601
90% SUBMITTAL
December 4, 2026
CAMERA SCHEDULE
CAMERA
LOCATION AND VIEW
MODEL
PIXELS
LENS SET
(mm)
DISTANCE TO
AIM POINT (ft)
PURPOSE
(PSD-014)
REQ. PPF
CALC.
PPF
MOUNT
HEIGHT
MEDIA
CABLE
LENGTH (ft)
SWITCH / PORT
PoE LOAD
(W)
FRAMES /
SEC
BIT RATE
(Mbps)
C-01
Bldg SW corner, to gate G1
OV-8F-10
3840 x 2160
10.0
65
Identify
76
77
14'-0"
Cat 6
104
SW-S1/1
22
15
6
C-02
Pole P-3, to pedestrian gate G2
OV-8F-10
3840 x 2160
3.9
20
Identify
76
98
14'-0"
Cat 6
166
SW-S1/2
22
15
6
C-03
Bldg SE corner, to parking
OV-8F-10
3840 x 2160
5.0
90
Observe
19
28
14'-0"
Cat 6
82
SW-S1/3
22
15
6
C-04
Bldg W wall, to door 110B
OV-8F-10
3840 x 2160
5.0
30
Identify
76
83
14'-0"
Cat 6
88
SW-S1/4
22
15
6
C-05
Pole P-1, NE corner, east fence
OV-8F-10
3840 x 2160
10.0
180
Detect
8
28
14'-0"
Cat 6
265
SW-S1/5
22
15
6
C-06
Pole P-2, NW corner, north fence
OV-8F-10
3840 x 2160
10.0
180
Detect
8
28
14'-0"
Fiber to PB-2
Patch
PB-2
22
15
6
C-07
Bldg NE corner, to generator
OV-8F-10
3840 x 2160
5.0
60
Observe
19
42
14'-0"
Cat 6
106
SW-S1/6
22
15
6
C-08
Lobby 100, to door 100A
ID-4D
2688 x 1520
3.6
22
Identify
76
82
8'-9"
Cat 6
44
SW-S1/7
10
15
3
C-09
Corridor 130 W, to door 101A
ID-4D
2688 x 1520
3.6
20
Identify
76
90
8'-9"
Cat 6
46
SW-S1/8
10
15
3
C-10
Vestibule 101, to door 101B
ID-4D
2688 x 1520
2.8
8
Identify
76
175
8'-9"
Cat 6
66
SW-S1/9
10
15
3
C-11
EMS Server Room 112
ID-4D
2688 x 1520
2.8
28
Observe
19
50
8'-9"
Cat 6
42
SW-S1/10
10
15
3
C-12
Corridor 130 E, to door 130B
ID-4D
2688 x 1520
3.6
20
Identify
76
90
8'-9"
Cat 6
44
SW-S1/11
10
15
3
C-13
Security Closet 126, to door 126A
ID-4D
2688 x 1520
2.8
13
Identify
76
108
8'-9"
Cat 6
26
SW-S1/12
10
15
3
C-14
Corridor 130, to door 112B
ID-4D
2688 x 1520
3.6
18
Identify
76
100
8'-9"
Cat 6
42
SW-S1/13
10
15
3
CAMERA NOTES
1. Calculated pixels per foot (PPF) = horizontal pixels ÷ width of view at the aim point, where width of view = sensor width × distance ÷ focal length.
2. Sensor width is 7.68 mm for OV-8F models and 5.376 mm for ID-4D models. With these sensors PPF = 500 × focal length (mm) ÷ distance (ft) for both models.
3. Cable length includes vertical drops and slack at both ends.
4. Set focus and lens at the aim point during commissioning and record a still from each camera.
5. Exterior cameras have a built-in heater and infrared to 150 feet. Interior cameras have infrared to 65 feet.
6. PoE: exterior 6 at 22 W and interior 7 at 10 W on SW-S1, 202 W total of 370 W. C-06 is fed by PB-2.
PURPOSE KEY, FROM PSD-014 SECTION 5
PURPOSE
LEAST PPF
USED FOR
Identify
76
Every gate and every opening in the PSP; building doors with a reader
Recognize
38
Corridors and lobbies
Observe
19
Parking, equipment yards, equipment rooms
Detect
8
Fence lines
12
30
41
26
C-01 is 143 ft from gate G1. At 10 mm that is 35 PPF. The OV-8F-29 at 25 mm gives 87.
12
Add a row: one camera at door 112C, Identify level.
26
C-05: the route is about 390 ft, not 265. Use fiber.
30
C-05 and C-06: OV-8F-29 at 10.9 mm, for 300 ft infrared.
41
LWE OWNER REVIEW, 12/17/2026
T-601: Code 3, Revise and resubmit
Comments on this sheet: 12, 26, 30, 41. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.

--- page 10 of 10 ---
STROUD KESSLER
ENGINEERS, INC.
Security · Low Voltage · Controls
1712 Avenue Q, Suite 300, Lubbock, TX 79401
OWNER
LLANO WESTERN
ENERGY COMPANY
Corporate Security · Transmission Capital Projects
Amarillo, Texas
PROJECT
TULIA BACKUP
CONTROL CENTER
Building conversion and security
4100 County Road 16, Tulia, TX 79088
LWE W.O. 26-41873   SKE 2611-04
SEAL
INTERIM REVIEW DOCUMENT
Released for owner review under the
authority of the engineer of record. Not
for regulatory approval, permit or
construction.
REVISIONS
NO.
DATE
DESCRIPTION
A
08/14/26
30% concept
B
10/02/26
60% review
C
12/04/26
90% review
DRAWN
T. Okafor
DESIGNED
J. Clark
CHECKED
J. Clark
SCALE
NONE
PLOT SIZE
ARCH D  24 x 36
SHEET TITLE
POWER, BATTERY
AND STORAGE
SHEET NO.
T-602
90% SUBMITTAL
December 4, 2026
PS-1 BATTERY SUMMARY
ITEM
VALUE
SOURCE
PS-1 average standby load
1.07 A
SKE calculation, PS-1 workbook
Standby time
4 h
PSD-014 section 6
Battery allowance (aging and spare)
1.25
PSD-014 section 6
Battery required at 24 V
5.35 Ah
1.07 A x 4 h x 1.25
Battery provided at 24 V
7 Ah
2 x 12 V, 7 Ah, in series
Result
OK
76% of provided capacity
PS-1 CIRCUITS
PS-1 CIRCUIT
DOOR
WIRE
LENGTH (ft)
FUSE (A)
1
100A
16 AWG
46
2.0
2
100B
16 AWG
38
1.0
3
101A
16 AWG
70
1.0
4
101B
16 AWG
80
1.0
5
110B
16 AWG
120
1.0
6
112A
16 AWG
74
1.0
7
112B
16 AWG
36
1.0
8
114A
16 AWG
42
1.0
9
116A
16 AWG
50
1.0
10
118A
16 AWG
60
2.0
11
126A
16 AWG
22
1.0
12
130B
16 AWG
64
2.0
13
G2
14 AWG
190
1.0
VIDEO STORAGE SUMMARY
STORAGE ITEM
VALUE
BASIS
Exterior cameras
7 x 6 Mbps = 42 Mbps
T-601
Interior cameras
7 x 3 Mbps = 21 Mbps
T-601
Total recording rate
63 Mbps
Continuous, 15 frames per second
Retention
90 days
PSD-014 section 5
Storage required
61.2 TB
63 Mbps x 86,400 s x 90 d ÷ 8
Storage provided (NVR-1)
80 TB
Usable, after RAID 6
Result
OK
77% of provided capacity
UPS-FED SECURITY LOADS
RS-1 EQUIPMENT
LOAD (W)
CIRCUIT
SW-S1 switch with PoE load
290
UP-14
NVR-1 recorder
420
UP-14
PACS-1 server
250
UP-16
Workstation and KVM
120
UP-16
ACP-1
60
UP-16
PS-1, charger and full lock load
200
UP-16
Total
1,340
Two 20 A circuits
POWER NOTES
1.
Lock currents are from the lock types table on T-301.
2.
PS-1 is rated 6 A continuous at 24 VDC, with 13 individually fused outputs. Simultaneous release of several locks is within the 10 A, one second
surge rating.
3.
Replace PS-1 batteries every four years.
4.
Storage is stated in decimal terabytes.
14
14
26
26
Locks as drawn on T-301 need 12.7 Ah. After comments 21 and 24 we get 5.35 Ah, so 7 Ah is enough. Rerun E-07.
14
With the added camera: 69 Mbps, 67.1 TB needed. 80 TB is still enough.
26
LWE OWNER REVIEW, 12/17/2026
T-602: Code 3, Revise and resubmit
Comments on this sheet: 14, 26. Circle: new comment. Square: 60% comment still open. Actions are in the comment log.
```

## TBCC\_Release\_Memo\_INTERNAL.docx

[Open the file](output/TBCC_Release_Memo_INTERNAL.docx) · Word document, 41 KB

**LWE INTERNAL. CONTAINS BCSI. DO NOT SEND OUTSIDE LWE.**

**To:** Curtis Yazzie, Project Manager; Diana Patel, Manager, Physical Security Engineering  
**From:** Physical Security Engineering, design review  
**Date:** December 17, 2026  
**Subject:** Tulia Backup Control Center: what to release on December 18

**Release two of the nine lines on Friday: the gate (line 3) and the camera poles (line 4), both with noted changes. Hold the rest.** April 12 still works if the door frames are ordered by Wednesday, December 23. There are no spare days in that date.

The doors are the reason for the hold. As drawn, people need a card to get out of the control room vestibule and the server room. The City’s November 12 letter says a door that breaks the exit rules will not pass final inspection, and that it cannot waive this for security. If we order the frames now and correct them later, the ten-week lead time starts over.

##### What to release and what to hold

| **Line** | **Item**              | **Friday**      | **Order by** | **What it waits for**                                                                                            |
|----------|-----------------------|-----------------|--------------|------------------------------------------------------------------------------------------------------------------|
| 1        | Frames and doors      | **Hold** (3)    | **Dec 23**   | Corrected T-301 and T-401. Confirm that the 19 openings include the new double door, 112C.                       |
| 2        | Locks                 | **Hold** (3)    | Jan 13       | The same two sheets, then the City’s first read. Still 13 locks, but a different mix. Returns cost 35%.          |
| 3        | Gate and operator     | **Release** (2) | Dec 23       | Buy the operator and gate now. The safety devices and pedestals need changes; they are stock items, two weeks.   |
| 4        | Camera poles          | **Release** (2) | Dec 28       | Order P-1 with a pole box like P-2. Its camera is too far away for copper cable.                                 |
| 5        | Access panel, readers | **Hold** (3)    | Jan 22       | 100% set. The panel has no spare reader ports; our changes give back three.                                      |
| 6        | Lock power, batteries | **Hold** (3)    | Feb 12       | New battery calculation. The locks as drawn need 12.7 Ah and 7 Ah is provided. With our changes, 7 Ah is enough. |
| 7        | Cameras               | **Hold** (3)    | Feb 8        | The main gate camera needs a longer lens: the gate is 143 ft away, not 65. Door 112C needs a 15th camera.        |
| 8        | Recorder, switches    | **Hold** (3)    | Jan 25       | Product data, and one more switch for P-1.                                                                       |
| 9        | Conduit               | Not due         | Jan 18       | Keep the January 11 order, as noted (2): add fiber and power to P-1, and a run to gate G2.                       |

Codes are from PSD-014 section 8.4: 2, proceed as noted; 3, revise and resubmit. “Order by” is the needed-on-site date less the lead time on Curtis’s list.

##### What has to change

- **Doors 101A, 101B and 112B.** Replace the magnets with mortise locks. The inside lever always opens the door. The outside stays locked when power fails or the fire alarm sounds; the magnets would have let go and left the Physical Security Perimeter (PSP) open.

- **Door 112A, control room to server room.** It is a fire door, and the strike shown would unlatch it in a fire. A different mortise lock keeps it latched.

- **Gaps in the PSP.** Door 112C is missing from the security drawings. The control room’s corridor and vestibule walls stop 6 inches above the ceiling, and there is a 28 x 14 inch opening from the server room to Telecom 114. Mesa Rim has to take the walls to the deck and bar the opening. Neither change affects the frames.

- **Telecom 114.** Yuki’s list puts high-impact equipment in racks TR-2 and TR-3. CIP-006 requires it inside a PSP, and Room 114 is outside. **Move the equipment in those two racks to Room 112 and leave 114 to the carriers.** It needs 32U, and the four racks in 112 have 71U open. Nothing has been installed yet. Yuki needs to confirm rack placement, power and cooling.

- **Gate G1.** The opening direction has only one protection against trapping a person, where UL 325 asks for two, and the push button is within reach of the moving gate. Both fixes use stock parts and leave the operator as ordered.

Stroud Kessler reported all 20 of our 60% comments as done. I found 13 closed and 6 still open, and I withdrew one. The log has 24 new comments, 12 of them severity A.

##### What has to happen, and by when

| **When**        | **Who**              | **What**                                                                                                                      |
|-----------------|----------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Thu, Dec 17     | Diana                | Send Jeffrey the log and markup. Ask for T-301 and T-401 by Tuesday, December 22.                                             |
| Fri, Dec 18     | Curtis               | Release lines 3 and 4. Ask Mesa Rim for the wall, opening and 112C hardware changes.                                          |
| **Wed, Dec 23** | Curtis               | **Order the frames**, once we have checked the two sheets. Ask Ann Rice to send them to the City.                             |
| Fri, Jan 8      | Yuki, Marcus, Nicole | Confirm the rack move, the cable sleeves from 114 to 112, and the exit reader choice below.                                   |
| Jan 11 to 13    | Curtis               | Order conduit on January 11 and locks by January 13, after the City’s first read.                                             |
| Fri, Jan 15     | Stroud Kessler       | 100% set. We check it, then order lines 5, 8, 7 and 6 by their dates. The sealed set goes to the City for its ten-day review. |
| Week of Feb 15  | Yuki                 | Racks arrive before the doors (March 3) and locks (March 10). Keep them in locked storage or behind temporary locks.          |
| Before Apr 12   | All                  | Test every door against the corrected sequence. Close the PSP before the center goes into service.                            |

**If December 23 slips,** Stroud Kessler is closed until January 4, and frames ordered that day arrive March 15 instead of March 3. If the sheets are late on December 22, I will write out the lock and preparation for each opening. Jeffrey would confirm it in writing, and Diana would need to approve ordering from it.

**A risk I accept:** we order frames before the City has reviewed them. The new locks open by lever with no card, so they need no special permission. The one delayed exit, 110B, is allowed in a sprinklered office building, and its details look right.

##### How this treats Beverly, Nicole and Marcus

**Beverly.** Nobody gets trapped: every door on the way out opens from inside without a card. 110B can take 15 seconds, but opens at once on fire alarm or power loss. Operators keep the server room, because 112A unlocks from the control room side when power fails. I do not recommend that every lock let go, because that would open the PSP. Those doors stay locked from outside, with four hours of battery behind the UPS and generator. The shift lead should hold an override key.

**Nicole.** CIP-006 asks for a record of each authorized person’s entry, not exit, so I withdrew 60% comment 4 and took out the exit readers. They were the reason for the magnets. You keep named entries, a time for each door opened from inside, 90 days of video at PSP doors, and the visitor log, which must show the last exit. That does not give a named exit report. If you want one, readers that record but never hold the door can go back at 101B and 112B. They need one more panel module; tell me by January 8.

**Marcus.** The carriers keep 114 at any hour with the loaner card and no escort, but only if the two racks move. Limit the loaner card to the gates, 100A, 100B and 114A. If the racks stay, 114 joins the PSP: card and PIN, a camera, and an LWE escort on every carrier visit. Door 114A takes the same lock either way, so this does not hold up the frames.

##### What I assumed

CIP-006-6 is the version in force; Nicole, please confirm. The UL 325, ASTM F2200 and building code points are from my knowledge of those documents, which are not in the folder. Stroud Kessler has to confirm the current and fire listing of the 112A lock. Jeffrey’s log leaves out the reason for the Room 114 change, because it is BCSI.

**One question for Diana:** no camera covers the west or south fence line. PSD-014 sets a pixel density for fence lines but does not say every one needs a camera, so I left this out of the log. If you want them covered, tell Jeffrey before the cameras are ordered.
