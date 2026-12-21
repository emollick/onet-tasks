# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-107\_PCB\_Layout\_Rules\_RevF.pdf

[Open the file](inputs/DS-107_PCB_Layout_Rules_RevF.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DS-107 Rev F   02/27/2026
Page 1
DS-107   PCB LAYOUT RULES
Elden Ridge Lighting Manufacturing, Inc.   Design Standard   Rev F   02/27/2026   Owner: Thuy Coleman
1. Scope
All two-layer control boards fitted in our luminaires and wall boxes. Dimensions in millimeters. Where a board project file and
this standard disagree, this standard governs and the project file is updated at the next revision.
2. Board construction
FR-4, 1.6 mm, 1 oz finished copper both sides, green LPI mask, white legend, lead-free HASL. Panels are V-scored (Rev
F).
3. Net classes
Class
Nets
Track width
Clearance
Via dia. / drill
Default
All nets not listed below
0.25
0.20
0.60 / 0.30
PWR_5V
+5V
0.50
0.20
0.80 / 0.40
PWR_12V
+12V, +12V_IN
0.80
0.20
0.80 / 0.40
MAINS
L_IN, L_SW
3.00
3.00 (see 5)
No vias
Widths are nominal for the class and run pad to pad. 12 V tracks are not necked down.
4. Board constraints
Constraint
Value
Project file key
Minimum clearance
0.20
min_clearance
Minimum track width
0.20
min_track_width
Minimum via annular ring
0.15
min_via_annular_width
Minimum via diameter
0.50
min_via_diameter
Minimum drilled hole
0.30
min_through_hole_diameter
Copper to board edge, all layers incl. planes
0.50
min_copper_edge_clearance
Copper to hole
0.25
min_hole_clearance
Hole to hole
0.25
min_hole_to_hole
5. Line voltage
Line nets to any SELV copper, including the ground plane and tracks on either layer: 8.0 minimum (reinforced, 277 V). Line
to line across the relay contacts: 3.0 minimum. The 8.0 rule is carried as a custom rule in the .kicad_dru file; it is not a net
class value. No SELV parts, tracks or planes on the line side of the dashed legend line.
6. Ground plane
B.Cu on the SELV side is a solid GND plane: zone clearance 0.30, minimum width 0.25, thermal relief gap 0.30 with 0.50
spokes. Route on F.Cu. Use B.Cu for short crossings only, and keep them from cutting the plane into strips. Each
surface-mount GND pad gets its own via. Refill the zone after any change and before every check or plot.
7. Placement and legend
Courtyards do not overlap. Legend text 0.8 high, 0.12 stroke unless space forces 0.7. No legend on exposed pads. Every
reference is readable and sits next to its own part. Connector pins carry function legends.
8. Revisions by ECO
Change what the ECO and this standard call for and leave the rest of the routing where it is. Remove dead track and vias
left by a changed net. File names carry the rev letter: name_REV.kicad_pcb, .kicad_pro and .kicad_dru with the same stem.
Old revisions are never overwritten. Rev letter, date and ECO number are updated in the title block.

--- page 2 of 2 ---
DS-107 Rev F   02/27/2026
Page 2
9. Checks before release to engineering review
9.1 Design rule check on the whole board with the rules above entered. No errors. No unrouted connections.
9.2 Pin-by-pin comparison of the board against the released netlist: every reference, value, footprint and net.
9.3 Check report, one document: board file and rev, date, rule values the check was run with, tool used, counts by check,
smallest line-to-SELV distance found, netlist comparison result, and any warning left standing with the reason.
9.4 Check plot, PDF, 2:1 on letter: sheet 1 F.Cu, sheet 2 B.Cu with plane filled, sheet 3 F.SilkS with pad openings, sheet 4
F.Fab with references and values. Title block on each sheet.
9.5 Gerber and drill files are made only after engineering signs the check plot.
Revision history
Rev
Date
Change
D
08/14/2023
Added KiCad project file keys to section 4. Relay contact spacing to 3.0.
E
01/22/2025
Added 8.0 custom rule file. Ground plane section rewritten.
F
02/27/2026
12 V track width 0.50 to 0.80. Copper to board edge 0.30 to 0.50 for V-score. Via annular ring 0.10 to 0.15.
Section 9 report contents listed.
```

## ECO\_26-014.pdf

[Open the file](inputs/ECO_26-014.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ECO 26-014   41-0220 LCN-200   Form QF-31 Rev B
Page 1
ENGINEERING CHANGE ORDER
Elden Ridge Lighting Manufacturing, Inc.   Flagstaff, AZ
ECO no.
26-014
Date opened
03/03/2026
Assembly
41-0220 LCN-200 Luminaire Control Node
Date released
03/11/2026
Drawing
41-0220-PCB
Rev from / to
C / D
Originator
Thuy Coleman, Electrical Engineering
Class
Form/fit/function change
Effectivity
First 400 pc lot of Rev D. Rev C boards on hand (62 pc) go
to service stock, old sensor only.
Schematic
LCN-200 Rev D released
03/10/2026, netlist LCN-200_D.net
1. Reason for change
a) The 5 V occupancy head (22-0107) is end of life. Its replacement, 22-0131, runs on 12 V, has an open-collector output,
and comes with a different harness pinout (harness 41-0388).
b) Field complaints of visible stepping at the bottom of the dimming range. Firmware 3.2 moves the dimming PWM to the
12-bit timer output on PA6. Photocell input moves to PB1 in exchange.
c) Board house is now V-scoring our panels instead of tab routing. Layout rules were reissued for this and for the higher 12
V load: DS-107 Rev F.
2. Pin function changes
Item
Pin
Rev C function (net)
Rev D function (net)
J3 SENSOR
1
+5V
+12V
J3 SENSOR
2
OCC_SIG
GND
J3 SENSOR
3
GND
OCC_SIG
J3 SENSOR
4
+5V
+5V (no change)
J3 SENSOR
5
PHOTO_SIG
PHOTO_SIG (no change)
J3 SENSOR
6
GND
GND (no change)
U2 ATTINY1614
4 (PA6)
PHOTO_AIN
DIM_PWM
U2 ATTINY1614
8 (PB1)
DIM_PWM
PHOTO_AIN
J3 pin 1 is fed from +12V (after D2), not +12V_IN. TP4 stays on DIM_PWM.
3. Parts added
Ref
Value
Part no.
Footprint
Connect
Placement
R11
10k 1% 1/10 W
10-1003
R_0603_1608Metric (as R5)
1: OCC_SIG
2: +5V
SELV side, near R7 / J3
C8
100nF 16V X7R
12-1041
C_0603_1608Metric (as C4)
1: GND
2: OCC_IN
Within 5 mm of U2 pin 7
No parts deleted. No value changes to existing parts.
4. Layout rules
Enter the DS-107 Rev F net class and board values in the project file and bring the layout into line with them. This covers
the whole board, not only the nets in section 2. Rev C was laid out to DS-107 Rev E.
5. Marking and drawing
J3 silkscreen legend to read, pin 1 to pin 6: +12V, GND, OCC, +5V, PHOTO, GND. Board rev letter to D on both silkscreen
sides. Title block to Rev D with this ECO number.
6. Not to change
Board outline, mounting holes, connectors, K1 and test point locations are fixed by the enclosure and the test fixture. Line
voltage copper (L_IN, L_SW) stays exactly as it is. Other existing parts stay put, except that R9 and C7 may be moved
closer to U2 pin 8 if it helps the route.

--- page 2 of 2 ---
ECO 26-014   41-0220 LCN-200   Form QF-31 Rev B
Page 2
7. Approvals
Function
Name
Date
Disposition
Electrical Engineering
Thuy Coleman
03/10/2026
Approved
Firmware
Ravi Greene
03/10/2026
Approved, FW 3.2 only with Rev D boards
Manufacturing
Luis Hollis
03/11/2026
Approved. New stencil required.
Quality
Carmen Flores
03/11/2026
Approved
Drafting
```

## LCN-200\_C.kicad\_dru

[Open the file](inputs/LCN-200_C.kicad_dru) · KICAD_DRU file, 1 KB

```
(version 1)

# ERL DS-107 sec 5: line voltage to SELV, reinforced, 277 V
(rule "mains_to_selv"
  (constraint clearance (min 8.0mm))
  (condition "A.NetClass == 'MAINS' && B.NetClass != 'MAINS'"))
```

## LCN-200\_C.kicad\_pcb

[Open the file](inputs/LCN-200_C.kicad_pcb) · KICAD_PCB file, 188 KB

```
(kicad_pcb
	(version 20240108)
	(generator "pcbnew")
	(generator_version "8.0")
	(general
		(thickness 1.6)
		(legacy_teardrops no)
	)
	(paper "USLetter")
	(title_block
		(title "LCN-200 LUMINAIRE CONTROL NODE - PCB LAYOUT")
		(date "2025-06-18")
		(rev "C")
		(company "Elden Ridge Lighting Manufacturing, Inc.")
		(comment 1 "DWG NO. 41-0220-PCB")
		(comment 2 "DRAWN: N. KHOURY   CHECKED: T. COLEMAN")
		(comment 3 "ECO 25-031")
		(comment 4 "2 LAYER, 1.6 MM FR-4, 1 OZ CU, LEAD-FREE HASL")
	)
	(layers
		(0 "F.Cu" signal)
		(31 "B.Cu" signal)
		(34 "B.Paste" user)
		(35 "F.Paste" user)
		(36 "B.SilkS" user "B.Silkscreen")
		(37 "F.SilkS" user "F.Silkscreen")
		(38 "B.Mask" user)
		(39 "F.Mask" user)
		(40 "Dwgs.User" user "User.Drawings")
		(41 "Cmts.User" user "User.Comments")
		(44 "Edge.Cuts" user)
		(45 "Margin" user)
		(46 "B.CrtYd" user "B.Courtyard")
		(47 "F.CrtYd" user "F.Courtyard")
		(48 "B.Fab" user)
		(49 "F.Fab" user)
	)
	(setup
		(pad_to_mask_clearance 0.05)
		(allow_soldermask_bridges_in_footprints no)
		(aux_axis_origin 90 132)
		(grid_origin 90 132)
	)
	(net 0 "")
	(net 1 "+12V")
	(net 2 "+12V_IN")
	(net 3 "+5V")
	(net 4 "DIM_DRV")
	(net 5 "DIM_FB")
	(net 6 "DIM_FLT")
	(net 7 "DIM_OUT")
	(net 8 "DIM_PWM")
	(net 9 "GND")
	(net 10 "LED_A")
	(net 11 "LED_ST")
	(net 12 "L_IN")
	(net 13 "L_SW")
	(net 14 "OCC_IN")
	(net 15 "OCC_SIG")
	(net 16 "OPB_OUT")
	(net 17 "PHOTO_AIN")
	(net 18 "PHOTO_SIG")
	(net 19 "RLY_BASE")
	(net 20 "RLY_CTL")
	(net 21 "RLY_DRV")
	(net 22 "UPDI")
	(net 23 "unconnected-(U2-PA1-Pad11)")
	(net 24 "unconnected-(U2-PA2-Pad12)")
	(net 25 "unconnected-(U2-PA3-Pad13)")
	(net 26 "unconnected-(U2-PA7-Pad5)")
	(net 27 "unconnected-(U2-PB0-Pad9)")
	(net 28 "unconnected-(U2-PB3-Pad6)")
	(footprint "ERL_Connectors:TB_1x02_P7.62mm_Horizontal"
		(layer "F.Cu")
		(uuid "2ee4c538-2eed-4e22-8a5c-bfee6d1d30ff")
		(at 99 97.2 270)
		(descr "Terminal block, 2 pole, 7.62 mm, 300 V 15 A")
		(property "Reference" "J1"
			(at -5.2 0 0)
			(layer "F.SilkS")
			(uuid "fdec65fe-7212-4737-b222-d7283ab5a383")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "LINE/SW LINE"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "d4d49510-4513-49a4-9354-8b905e5c7474")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "ERL_Connectors:TB_1x02_P7.62mm_Horizontal"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "0a3bf4d9-c097-4e13-89a5-b1d8560d8297")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/95600f38-cf5a-4434-a440-6f3f266274c2")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr through_hole)
		(fp_line
			(start -3.92 -4.11)
			(end 11.54 -4.11)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "ab00ca3e-e989-4e77-b218-d06eec35bea1")
		)
		(fp_line
			(start 11.54 -4.11)
			(end 11.54 5.11)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "99fb6ec6-63bc-45c1-8c1a-87369f4b56d2")
		)
		(fp_line
			(start 11.54 5.11)
			(end -3.92 5.11)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "1eefb5c0-fe3f-4f14-a06f-c89649f9b43a")
		)
		(fp_line
			(start -3.92 5.11)
			(end -3.92 -4.11)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "13f6a1e7-b124-4c1b-9d3f-578cede15ff1")
		)
		(fp_line
			(start -3.92 3.4)
			(end 11.54 3.4)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "db589bdd-1a84-4f0d-9549-49efe35fed0d")
		)
		(fp_line
			(start -3.81 -4)
			(end 11.43 -4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "e99662ad-eefe-4237-be07-33f5bd72f56d")
		)
		(fp_line
			(start 11.43 -4)
			(end 11.43 5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "93a9ba74-a4ae-4b71-9637-d8f2005075e8")
		)
		(fp_line
			(start 11.43 5)
			(end -3.81 5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "447364c8-959f-452e-8983-b11756980427")
		)
		(fp_line
			(start -3.81 5)
			(end -3.81 -4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "def04b77-aa83-43f6-a177-39631b6ebfdd")
		)
		(fp_line
			(start -4.31 -4.5)
			(end 11.93 -4.5)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "2027d9dd-804b-4962-8fef-c8ef35ae2cd6")
		)
		(fp_line
			(start 11.93 -4.5)
			(end 11.93 5.5)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "6a3dfe43-d27b-420e-8fae-3e63d07da479")
		)
		(fp_line
			(start 11.93 5.5)
			(end -4.31 5.5)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "591e8c23-08bb-4028-8d8d-4c489635f071")
		)
		(fp_line
			(start -4.31 5.5)
			(end -4.31 -4.5)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "86a09d76-939d-412c-a5d6-e1559c10c03b")
		)
		(pad "1" thru_hole rect
			(at 0 0 270)
			(size 3 3)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 12 "L_IN")
			(uuid "a96e030a-8be1-4eab-8bee-b02e138b7d01")
		)
		(pad "2" thru_hole circle
			(at 7.62 0 270)
			(size 3 3)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 13 "L_SW")
			(uuid "b0a52a49-c661-4000-9e6d-73444660ac57")
		)
	)
	(footprint "ERL_Relays:Relay_SPST-NO_12V_P20.0mm"
		(layer "F.Cu")
		(uuid "c838f074-bfa1-4b54-b37b-56cc03bc5118")
		(at 132 97.25)
		(descr "Power relay, SPST-NO, 12 VDC coil, 16 A, reinforced insulation")
		(property "Reference" "K1"
			(at 0 -3.6 0)
			(layer "F.SilkS")
			(uuid "73465a40-8c5e-4086-9821-63037f058744")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "SPST-NO 12V 16A"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "41a81490-706c-48fc-82cb-40cd2b05600a")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "ERL_Relays:Relay_SPST-NO_12V_P20.0mm"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "621e1360-907f-4085-a8f5-fe2337ddb564")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/a90df341-2307-4e75-8ab4-cf5e86fdd17e")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr through_hole)
		(fp_line
			(start -23.11 -2.71)
			(end 3.11 -2.71)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "cfbba094-2d90-4e01-a06c-035116a50459")
		)
		(fp_line
			(start 3.11 -2.71)
			(end 3.11 10.21)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "10583deb-bedd-4e4a-baec-65c2f393401c")
		)
		(fp_line
			(start 3.11 10.21)
			(end -23.11 10.21)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "8f9275f3-e2e6-4b7d-a4c5-0c5689443a87")
		)
		(fp_line
			(start -23.11 10.21)
			(end -23.11 -2.71)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "3010b8c2-4e70-4f85-91ec-f0e4ee4defae")
		)
		(fp_line
			(start -23 -2.6)
			(end 3 -2.6)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "2c31775a-fdd6-4a04-9835-89e9fc81e999")
		)
		(fp_line
			(start 3 -2.6)
			(end 3 10.1)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "9504eb52-d57f-4697-8df3-17b61fb70e89")
		)
		(fp_line
			(start 3 10.1)
			(end -23 10.1)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "78a4d89f-f9ed-41e9-8198-9e7108a8e869")
		)
		(fp_line
			(start -23 10.1)
			(end -23 -2.6)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "a5b063e5-43c3-4538-a1e3-545b9628371e")
		)
		(fp_line
			(start -23.25 -2.85)
			(end 3.25 -2.85)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "2b2336c1-02bc-4fd6-9385-17c1445f9d7f")
		)
		(fp_line
			(start 3.25 -2.85)
			(end 3.25 10.35)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "e76d8153-cda9-45ff-9eb5-9167b2d30d16")
		)
		(fp_line
			(start 3.25 10.35)
			(end -23.25 10.35)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1ff39dc8-62b9-4685-bf5b-2384a46be223")
		)
		(fp_line
			(start -23.25 10.35)
			(end -23.25 -2.85)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "d111122f-7f6c-4171-a9b8-1f92a759ee5b")
		)
		(pad "A1" thru_hole rect
			(at 0 0)
			(size 2.2 2.2)
			(drill 1.1)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 1 "+12V")
			(uuid "71e1bdc4-6624-4e43-ac1c-040a67eea237")
		)
		(pad "A2" thru_hole circle
			(at 0 7.5)
			(size 2.2 2.2)
			(drill 1.1)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 21 "RLY_DRV")
			(uuid "a3f82949-ad99-460e-96e7-8e4257d99977")
		)
		(pad "11" thru_hole circle
			(at -20 0)
			(size 2.8 2.8)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 12 "L_IN")
			(uuid "ad113eb4-5b4d-4c1e-8cb2-be9fa0c21aa2")
		)
		(pad "11" thru_hole circle
			(at -20 7.5)
			(size 2.8 2.8)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 12 "L_IN")
			(uuid "0d7801a7-8191-4dff-9ae3-5f008a9fe779")
		)
		(pad "14" thru_hole circle
			(at -12.5 0)
			(size 2.8 2.8)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 13 "L_SW")
			(uuid "e2a7eb3e-0dab-4490-8e64-52db9c47f4ee")
		)
		(pad "14" thru_hole circle
			(at -12.5 7.5)
			(size 2.8 2.8)
			(drill 1.5)
			(layers "*.Cu" "*.Mask")
			(remove_unused_layers no)
			(net 13 "L_SW")
			(uuid "e661b021-495a-41c9-9fb5-95f2d2501595")
		)
	)
	(footprint "Diode_SMD:D_SOD-123"
		(layer "F.Cu")
		(uuid "64ae3bf6-b694-4be9-9193-bbc5dc5035e8")
		(at 139 101 90)
		(property "Reference" "D1"
			(at 3.1 0 0)
			(layer "F.SilkS")
			(uuid "82907826-ee88-423a-95af-e54494ded5df")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "1N4148W"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "adb140c2-268f-4ffa-af1b-be68b27f4d56")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Diode_SMD:D_SOD-123"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "7d7a4f47-a941-4d93-b422-ffbf4994ea6a")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/70fd3e59-1195-4fdd-b8a2-185b4984775e")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr smd)
		(fp_line
			(start -2.36 -1)
			(end 1.65 -1)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "d570c5e3-e7fe-466b-a8a5-2c6daf53638f")
		)
		(fp_line
			(start -2.36 1)
			(end 1.65 1)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "dce664ef-0340-4121-a54e-b28deb8799e7")
		)
		(fp_line
			(start -2.36 -1)
			(end -2.36 1)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "84372531-5bb2-439b-bd2b-583247f688a0")
		)
		(fp_line
			(start -1.4 -0.9)
			(end 1.4 -0.9)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "2352ec64-2888-4826-ba63-81d6a39f0089")
		)
		(fp_line
			(start 1.4 -0.9)
			(end 1.4 0.9)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "488b4a11-ebc8-4f45-94ac-ce32531c65aa")
		)
		(fp_line
			(start 1.4 0.9)
			(end -1.4 0.9)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "28166f6f-6d28-4d41-8d1f-c406444ac763")
		)
		(fp_line
			(start -1.4 0.9)
			(end -1.4 -0.9)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "71c6563f-97bf-4d48-8e9e-e0a2e64ffb15")
		)
		(fp_line
			(start -2.35 -1.15)
			(end 2.35 -1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "7625ee2c-1628-4bf8-aafd-a1b991887351")
		)
		(fp_line
			(start 2.35 -1.15)
			(end 2.35 1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "56d821cf-1252-4172-85f3-4db0fe76cc16")
		)
		(fp_line
			(start 2.35 1.15)
			(end -2.35 1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "aab8999e-edc4-4b88-a2f5-b39c18efb83b")
		)
		(fp_line
			(start -2.35 1.15)
			(end -2.35 -1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "9d1852a7-3380-45f4-bebb-09d89a1b929e")
		)
		(pad "1" smd roundrect
			(at -1.65 0 90)
			(size 0.9 1.2)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 1 "+12V")
			(uuid "1b0cb0ed-de07-4eae-a48e-8c66216647fa")
		)
		(pad "2" smd roundrect
			(at 1.65 0 90)
			(size 0.9 1.2)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 21 "RLY_DRV")
			(uuid "a98d5a41-7676-4b47-8bfe-95fe9a49e13d")
		)
	)
	(footprint "Package_TO_SOT_SMD:SOT-23"
		(layer "F.Cu")
		(uuid "e6c085fe-9169-4964-a54c-49b5e72ec949")
		(at 139 107.5 180)
		(property "Reference" "Q1"
			(at 0 2.4 0)
			(layer "F.SilkS")
			(uuid "ae1837ad-8a0e-4dfb-aec7-52569069aef3")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "MMBT2222A"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "0a91f45e-6035-43e9-89ea-4cb0bdfc88d7")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Package_TO_SOT_SMD:SOT-23"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "59193081-e9cb-44cd-b300-bf0602d68d71")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/0a757f75-4926-4e1f-86b2-8eb2116830c2")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr smd)
		(fp_line
			(start -0.65 -1.56)
			(end 0.65 -1.56)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "6d9819cf-2a4b-479f-a1b0-a38e24284f82")
		)
		(fp_line
			(start -0.65 1.56)
			(end 0.65 1.56)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "c8103165-5c63-4cb2-beba-3e2f7f30c0c9")
		)
		(fp_line
			(start -0.65 -1.45)
			(end 0.65 -1.45)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "0fa63fe0-cb9b-4a5a-ad27-fd9f45ae8040")
		)
		(fp_line
			(start 0.65 -1.45)
			(end 0.65 1.45)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "6a5492f9-a786-4b36-bb1a-cc1ed308af72")
		)
		(fp_line
			(start 0.65 1.45)
			(end -0.65 1.45)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "54a95add-1063-4eb3-8029-e0fc780702df")
		)
		(fp_line
			(start -0.65 1.45)
			(end -0.65 -1.45)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "af5fc889-4701-4e26-a3f0-02d10f547158")
		)
		(fp_line
			(start -1.92 -1.7)
			(end 1.92 -1.7)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "20ab54dd-0736-428a-846e-b572df1673ce")
		)
		(fp_line
			(start 1.92 -1.7)
			(end 1.92 1.7)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "cacf2c95-11ca-436d-9dfc-34c89d5bc427")
		)
		(fp_line
			(start 1.92 1.7)
			(end -1.92 1.7)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "2deda794-9425-4fd3-ad08-599017f15aa1")
		)
		(fp_line
			(start -1.92 1.7)
			(end -1.92 -1.7)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "ed3e5b82-e883-4fd5-906a-8c2fa8fb51a7")
		)
		(pad "1" smd roundrect
			(at -0.9375 -0.95 180)
			(size 1.475 0.6)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 19 "RLY_BASE")
			(uuid "482c88aa-313b-45c4-8f26-573b7d8497c0")
		)
		(pad "2" smd roundrect
			(at -0.9375 0.95 180)
			(size 1.475 0.6)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 9 "GND")
			(uuid "b2cd0810-e3d0-47c4-8ef0-0e3b7f64a182")
		)
		(pad "3" smd roundrect
			(at 0.9375 0 180)
			(size 1.475 0.6)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 21 "RLY_DRV")
			(uuid "ea43e4ff-53c6-4a26-8ab5-337d8c14ca3d")
		)
	)
	(footprint "Resistor_SMD:R_0603_1608Metric"
		(layer "F.Cu")
		(uuid "16c92d83-e7d2-4361-a821-32bfa2ac2de0")
		(at 144 106.5 90)
		(property "Reference" "R1"
			(at 0 1.5 90)
			(layer "F.SilkS")
			(uuid "c4369fe3-db2c-4852-993f-ba5e342dc900")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "1k"
			(at 0 0 90)
			(layer "F.Fab")
			(uuid "74aab5dc-dc51-4e17-9db9-60ede844a6c1")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Resistor_SMD:R_0603_1608Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "94dc1188-e61a-456e-84e6-4c583fc49c0f")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/bb392134-eb63-42b0-a277-67aafb5f0b82")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr smd)
		(fp_line
			(start -0.24 -0.52)
			(end 0.24 -0.52)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "a2810bea-aab1-4a92-ba7b-331a62f57a0e")
		)
		(fp_line
			(start -0.24 0.52)
			(end 0.24 0.52)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "45865349-dfb3-4daa-8940-6b3a375248f0")
		)
		(fp_line
			(start -0.8 -0.41)
			(end 0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "407ab646-fdd5-4ffc-a0a6-e4b961acf8a5")
		)
		(fp_line
			(start 0.8 -0.41)
			(end 0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "6da5ed1f-4a8c-4566-a323-e1ab799fccf9")
		)
		(fp_line
			(start 0.8 0.41)
			(end -0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "0328380e-0594-4bb3-a435-7f963737353d")
		)
		(fp_line
			(start -0.8 0.41)
			(end -0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "f9f5aa22-87e8-4cdc-a3df-283e3e6fd29f")
		)
		(fp_line
			(start -1.48 -0.73)
			(end 1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "806d56cc-6780-4730-bbbb-82942962db40")
		)
		(fp_line
			(start 1.48 -0.73)
			(end 1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "7aa1e647-71a0-4dd3-916e-b1ec6511ac99")
		)
		(fp_line
			(start 1.48 0.73)
			(end -1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "44f45bef-bfab-46db-822b-dd5559bb22f1")
		)
		(fp_line
			(start -1.48 0.73)
			(end -1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "7eda1fca-69a3-49a5-8f6a-a4b93364aad3")
		)
		(pad "1" smd roundrect
			(at -0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 20 "RLY_CTL")
			(uuid "8856924d-c636-488a-b2bd-e070d539818d")
		)
		(pad "2" smd roundrect
			(at 0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 19 "RLY_BASE")
			(uuid "c2ed1bfc-74be-4106-aadd-74beb3af779d")
		)
	)
	(footprint "Resistor_SMD:R_0603_1608Metric"
		(layer "F.Cu")
		(uuid "4b6a0af1-8377-4dda-a6aa-7ceccfcc42d3")
		(at 144 110.5 90)
		(property "Reference" "R2"
			(at 0 1.5 90)
			(layer "F.SilkS")
			(uuid "286e6a8a-9fb6-4b7d-8387-89d60bc4a844")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "10k"
			(at 0 0 90)
			(layer "F.Fab")
			(uuid "49f4cf10-45f3-4bb2-acb3-7ee6a36dc05a")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Resistor_SMD:R_0603_1608Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "64d990f5-efbf-424c-b521-86f2bdf7fefc")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/5830d9d5-5b0b-4890-8f0f-b960b419a8e3")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr smd)
		(fp_line
			(start -0.24 -0.52)

… (the rest is in the original file)
```

## LCN-200\_C.kicad\_pro

[Open the file](inputs/LCN-200_C.kicad_pro) · KICAD_PRO file, 6 KB

```
{
  "board": {
    "3dviewports": [],
    "design_settings": {
      "defaults": {
        "board_outline_line_width": 0.1,
        "copper_line_width": 0.2,
        "copper_text_size_h": 1.5,
        "copper_text_size_v": 1.5,
        "copper_text_thickness": 0.3,
        "courtyard_line_width": 0.05,
        "fab_line_width": 0.1,
        "fab_text_size_h": 0.5,
        "fab_text_size_v": 0.5,
        "fab_text_thickness": 0.08,
        "silk_line_width": 0.12,
        "silk_text_size_h": 0.8,
        "silk_text_size_v": 0.8,
        "silk_text_thickness": 0.12,
        "zones": {
          "min_clearance": 0.3
        }
      },
      "diff_pair_dimensions": [],
      "drc_exclusions": [],
      "meta": {
        "version": 2
      },
      "rule_severities": {
        "annular_width": "error",
        "clearance": "error",
        "connection_width": "warning",
        "copper_edge_clearance": "error",
        "courtyards_overlap": "error",
        "drill_out_of_range": "error",
        "duplicate_footprints": "warning",
        "extra_footprint": "warning",
        "footprint_type_mismatch": "ignore",
        "hole_clearance": "error",
        "hole_near_hole": "error",
        "isolated_copper": "warning",
        "lib_footprint_issues": "ignore",
        "lib_footprint_mismatch": "ignore",
        "missing_courtyard": "ignore",
        "missing_footprint": "warning",
        "net_conflict": "warning",
        "npth_inside_courtyard": "ignore",
        "pth_inside_courtyard": "ignore",
        "shorting_items": "error",
        "silk_edge_clearance": "warning",
        "silk_over_copper": "warning",
        "silk_overlap": "warning",
        "solder_mask_bridge": "error",
        "starved_thermal": "error",
        "text_height": "warning",
        "text_thickness": "warning",
        "track_dangling": "warning",
        "track_width": "error",
        "tracks_crossing": "error",
        "unconnected_items": "error",
        "via_dangling": "warning",
        "zones_intersect": "error"
      },
      "rules": {
        "max_error": 0.005,
        "min_clearance": 0.2,
        "min_connection": 0.0,
        "min_copper_edge_clearance": 0.3,
        "min_hole_clearance": 0.25,
        "min_hole_to_hole": 0.25,
        "min_microvia_diameter": 0.2,
        "min_microvia_drill": 0.1,
        "min_resolved_spokes": 2,
        "min_silk_clearance": 0.0,
        "min_text_height": 0.5,
        "min_text_thickness": 0.08,
        "min_through_hole_diameter": 0.3,
        "min_track_width": 0.2,
        "min_via_annular_width": 0.1,
        "min_via_diameter": 0.5,
        "solder_mask_to_copper_clearance": 0.0,
        "use_height_for_length_calcs": true
      },
      "track_widths": [
        0.0,
        0.25,
        0.5,
        3.0
      ],
      "via_dimensions": [
        {
          "diameter": 0.0,
          "drill": 0.0
        },
        {
          "diameter": 0.6,
          "drill": 0.3
        },
        {
          "diameter": 0.8,
          "drill": 0.4
        }
      ],
      "zones_allow_external_fillets": false
    },
    "layer_presets": [],
    "viewports": []
  },
  "boards": [],
  "cvpcb": {
    "equivalence_files": []
  },
  "libraries": {
    "pinned_footprint_libs": [],
    "pinned_symbol_libs": []
  },
  "meta": {
    "filename": "LCN-200_C.kicad_pro",
    "version": 1
  },
  "net_settings": {
    "classes": [
      {
        "bus_width": 12,
        "clearance": 0.2,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "Default",
        "pcb_color": "rgba(0, 0, 0, 0.000)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 0.25,
        "via_diameter": 0.6,
        "via_drill": 0.3,
        "wire_width": 6
      },
      {
        "bus_width": 12,
        "clearance": 3.0,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "MAINS",
        "pcb_color": "rgb(200, 30, 30)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 3.0,
        "via_diameter": 0.8,
        "via_drill": 0.4,
        "wire_width": 6
      },
      {
        "bus_width": 12,
        "clearance": 0.2,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "PWR_12V",
        "pcb_color": "rgb(230, 130, 0)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 0.5,
        "via_diameter": 0.8,
        "via_drill": 0.4,
        "wire_width": 6
      },
      {
        "bus_width": 12,
        "clearance": 0.2,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "PWR_5V",
        "pcb_color": "rgb(200, 170, 0)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 0.5,
        "via_diameter": 0.8,
        "via_drill": 0.4,
        "wire_width": 6
      }
    ],
    "meta": {
      "version": 3
    },
    "net_colors": null,
    "netclass_assignments": null,
    "netclass_patterns": [
      {
        "netclass": "MAINS",
        "pattern": "L_IN"
      },
      {
        "netclass": "MAINS",
        "pattern": "L_SW"
      },
      {
        "netclass": "PWR_12V",
        "pattern": "+12V"
      },
      {
        "netclass": "PWR_12V",
        "pattern": "+12V_IN"
      },
      {
        "netclass": "PWR_5V",
        "pattern": "+5V"
      }
    ]
  },
  "pcbnew": {
    "last_paths": {
      "gencad": "",
      "idf": "",
      "netlist": "LCN-200_C.net",
      "plot": "plots/",
      "pos_files": "",
      "specctra_dsn": "",
      "step": "",
      "svg": "",
      "vrml": ""
    },
    "page_layout_descr_file": ""
  },
  "schematic": {
    "legacy_lib_dir": "",
    "legacy_lib_list": []
  },
  "sheets": [],
  "text_variables": {}
}
```

## LCN-200\_C\_DRC.rpt

[Open the file](inputs/LCN-200_C_DRC.rpt) · RPT file, 1 KB

```
** Drc report for LCN-200_C.kicad_pcb **
** Created on 2025-06-18T14:22:07-0700 **

** Found 0 DRC violations **

** Found 0 unconnected pads **

** Found 0 Footprint errors **

** End of Report **
```

## LCN-200\_C\_checkplot.pdf

[Open the file](inputs/LCN-200_C_checkplot.pdf) · PDF, 484 KB

```
--- page 1 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV C
DRN NK  CHK TC  06/18/25
ECO 25-031   SCALE 2:1
SHEET 1 OF 4
F.CU  TOP COPPER
Viewed from top side.
Plated holes shown open.
J1
K1
J2
U1
U3
U2
J3
J4

--- page 2 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV C
DRN NK  CHK TC  06/18/25
ECO 25-031   SCALE 2:1
SHEET 2 OF 4
B.CU  BOTTOM COPPER
Viewed through board from top side.
Plated holes shown open.

--- page 3 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV C
DRN NK  CHK TC  06/18/25
ECO 25-031   SCALE 2:1
SHEET 3 OF 4
F.SILKS + PAD OPENINGS
Board 100.00 x 62.00 mm, 1.6 mm FR-4.
Drill/place origin: lower left corner.
B.SilkS text shown mirrored along bottom edge.
J1
K1
D1
Q1
R1
R2
J2
D2
C1
U1
C3
C2
U3
R3
C5
R4
R5
R6
C6
U2
C4
R7
R8
R9
C7
J3
J4
R10
LED1
TP1
TP2
TP3
TP4
ELDEN RIDGE LIGHTING
LCN-200 CONTROL NODE
PN 41-0220  REV C
120-277V~
LOAD 3A MAX
LINE
SW
DANGER: LINE VOLTAGE
SELV
LINE
LCN-200 REV C  B.CU
+5V
OCC
GND
+5V
PHOTO
GND
+12V
GND
DIM+
DIM-
5V
UPDI GND

--- page 4 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV C
DRN NK  CHK TC  06/18/25
ECO 25-031   SCALE 2:1
SHEET 4 OF 4
F.FAB  COMPONENT VALUES
Component bodies with reference and value.
All parts on top side.
J1 LINE/SW LINE
K1
SPST-NO 12V 16A
D1 1N4148W
Q1 MMBT2222A
R1 1k
R2 10k
J2
DRIVER
D2 SS14
C1 10uF 25V
U1
AMS1117-5.0
C3 10uF 16V
C2 100nF 50V
U3
LM358DR
R3 10k
C5 1uF 16V
R4 10k
R5 10k
R6 100
C6 10nF 50V
U2
ATTINY1614-SSN
C4 100nF 16V
R7 1k
R8 10k
R9 1k
C7 100nF 16V
J3 SENSOR
J4 UPDI
R10 1k
LED1 GREEN
TP1 +12V
TP2 +5V
TP3 GND
TP4 DIM_PWM
H1
H2
H3
H4
```

## LCN-200\_D.net

[Open the file](inputs/LCN-200_D.net) · NET file, 9 KB

```
(export (version "E")
  (design
    (source "LCN-200.kicad_sch")
    (date "2026-03-10T16:21:37-0700")
    (tool "Eeschema 8.0.4")
    (sheet (number "1") (name "/") (tstamps "/")
      (title_block
        (title "LCN-200 LUMINAIRE CONTROL NODE")
        (company "Elden Ridge Lighting Manufacturing, Inc.")
        (rev "D")
        (date "2026-03-10")
        (source "LCN-200.kicad_sch"))))
  (components
    (comp (ref "C1")
      (value "10uF 25V")
      (footprint "Capacitor_SMD:C_1206_3216Metric"))
    (comp (ref "C2")
      (value "100nF 50V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "C3")
      (value "10uF 16V")
      (footprint "Capacitor_SMD:C_1206_3216Metric"))
    (comp (ref "C4")
      (value "100nF 16V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "C5")
      (value "1uF 16V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "C6")
      (value "10nF 50V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "C7")
      (value "100nF 16V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "C8")
      (value "100nF 16V")
      (footprint "Capacitor_SMD:C_0603_1608Metric"))
    (comp (ref "D1")
      (value "1N4148W")
      (footprint "Diode_SMD:D_SOD-123"))
    (comp (ref "D2")
      (value "SS14")
      (footprint "Diode_SMD:D_SMA"))
    (comp (ref "H1")
      (value "M3")
      (footprint "MountingHole:MountingHole_3.2mm_M3"))
    (comp (ref "H2")
      (value "M3")
      (footprint "MountingHole:MountingHole_3.2mm_M3"))
    (comp (ref "H3")
      (value "M3")
      (footprint "MountingHole:MountingHole_3.2mm_M3"))
    (comp (ref "H4")
      (value "M3")
      (footprint "MountingHole:MountingHole_3.2mm_M3"))
    (comp (ref "J1")
      (value "LINE/SW LINE")
      (footprint "ERL_Connectors:TB_1x02_P7.62mm_Horizontal"))
    (comp (ref "J2")
      (value "DRIVER")
      (footprint "ERL_Connectors:TB_1x04_P3.50mm_Horizontal"))
    (comp (ref "J3")
      (value "SENSOR")
      (footprint "Connector_JST:JST_XH_B6B-XH-A_1x06_P2.50mm_Vertical"))
    (comp (ref "J4")
      (value "UPDI")
      (footprint "Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical"))
    (comp (ref "K1")
      (value "SPST-NO 12V 16A")
      (footprint "ERL_Relays:Relay_SPST-NO_12V_P20.0mm"))
    (comp (ref "LED1")
      (value "GREEN")
      (footprint "LED_SMD:LED_0805_2012Metric"))
    (comp (ref "Q1")
      (value "MMBT2222A")
      (footprint "Package_TO_SOT_SMD:SOT-23"))
    (comp (ref "R1")
      (value "1k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R2")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R3")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R4")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R5")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R6")
      (value "100")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R7")
      (value "1k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R8")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R9")
      (value "1k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R10")
      (value "1k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "R11")
      (value "10k")
      (footprint "Resistor_SMD:R_0603_1608Metric"))
    (comp (ref "TP1")
      (value "+12V")
      (footprint "TestPoint:TestPoint_Pad_D1.5mm"))
    (comp (ref "TP2")
      (value "+5V")
      (footprint "TestPoint:TestPoint_Pad_D1.5mm"))
    (comp (ref "TP3")
      (value "GND")
      (footprint "TestPoint:TestPoint_Pad_D1.5mm"))
    (comp (ref "TP4")
      (value "DIM_PWM")
      (footprint "TestPoint:TestPoint_Pad_D1.5mm"))
    (comp (ref "U1")
      (value "AMS1117-5.0")
      (footprint "Package_TO_SOT_SMD:SOT-223-3_TabPin2"))
    (comp (ref "U2")
      (value "ATTINY1614-SSN")
      (footprint "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm"))
    (comp (ref "U3")
      (value "LM358DR")
      (footprint "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm")))
  (nets
    (net (code "1") (name "+12V")
      (node (ref "C1") (pin "1"))
      (node (ref "C2") (pin "1"))
      (node (ref "D1") (pin "1"))
      (node (ref "D2") (pin "1"))
      (node (ref "J3") (pin "1"))
      (node (ref "K1") (pin "A1"))
      (node (ref "TP1") (pin "1"))
      (node (ref "U1") (pin "3"))
      (node (ref "U3") (pin "8") (pinfunction "V+")))
    (net (code "2") (name "+12V_IN")
      (node (ref "D2") (pin "2"))
      (node (ref "J2") (pin "1")))
    (net (code "3") (name "+5V")
      (node (ref "C3") (pin "1"))
      (node (ref "C4") (pin "1"))
      (node (ref "J3") (pin "4"))
      (node (ref "J4") (pin "1"))
      (node (ref "R11") (pin "2"))
      (node (ref "TP2") (pin "1"))
      (node (ref "U1") (pin "2"))
      (node (ref "U2") (pin "1") (pinfunction "VDD")))
    (net (code "4") (name "DIM_DRV")
      (node (ref "R5") (pin "2"))
      (node (ref "R6") (pin "1"))
      (node (ref "U3") (pin "1") (pinfunction "OUTA")))
    (net (code "5") (name "DIM_FB")
      (node (ref "R4") (pin "2"))
      (node (ref "R5") (pin "1"))
      (node (ref "U3") (pin "2") (pinfunction "-INA")))
    (net (code "6") (name "DIM_FLT")
      (node (ref "C5") (pin "2"))
      (node (ref "R3") (pin "2"))
      (node (ref "U3") (pin "3") (pinfunction "+INA")))
    (net (code "7") (name "DIM_OUT")
      (node (ref "C6") (pin "1"))
      (node (ref "J2") (pin "3"))
      (node (ref "R6") (pin "2")))
    (net (code "8") (name "DIM_PWM")
      (node (ref "R3") (pin "1"))
      (node (ref "TP4") (pin "1"))
      (node (ref "U2") (pin "4") (pinfunction "PA6")))
    (net (code "9") (name "GND")
      (node (ref "C1") (pin "2"))
      (node (ref "C2") (pin "2"))
      (node (ref "C3") (pin "2"))
      (node (ref "C4") (pin "2"))
      (node (ref "C5") (pin "1"))
      (node (ref "C6") (pin "2"))
      (node (ref "C7") (pin "1"))
      (node (ref "C8") (pin "1"))
      (node (ref "J2") (pin "2"))
      (node (ref "J2") (pin "4"))
      (node (ref "J3") (pin "2"))
      (node (ref "J3") (pin "6"))
      (node (ref "J4") (pin "3"))
      (node (ref "LED1") (pin "1"))
      (node (ref "Q1") (pin "2"))
      (node (ref "R2") (pin "2"))
      (node (ref "R4") (pin "1"))
      (node (ref "R8") (pin "1"))
      (node (ref "TP3") (pin "1"))
      (node (ref "U1") (pin "1"))
      (node (ref "U2") (pin "14") (pinfunction "GND"))
      (node (ref "U3") (pin "4") (pinfunction "V-"))
      (node (ref "U3") (pin "5") (pinfunction "+INB")))
    (net (code "10") (name "LED_A")
      (node (ref "LED1") (pin "2"))
      (node (ref "R10") (pin "1")))
    (net (code "11") (name "LED_ST")
      (node (ref "R10") (pin "2"))
      (node (ref "U2") (pin "3") (pinfunction "PA5")))
    (net (code "12") (name "L_IN")
      (node (ref "J1") (pin "1"))
      (node (ref "K1") (pin "11")))
    (net (code "13") (name "L_SW")
      (node (ref "J1") (pin "2"))
      (node (ref "K1") (pin "14")))
    (net (code "14") (name "OCC_IN")
      (node (ref "C8") (pin "2"))
      (node (ref "R7") (pin "1"))
      (node (ref "U2") (pin "7") (pinfunction "PB2")))
    (net (code "15") (name "OCC_SIG")
      (node (ref "J3") (pin "3"))
      (node (ref "R7") (pin "2"))
      (node (ref "R11") (pin "1")))
    (net (code "16") (name "OPB_OUT")
      (node (ref "U3") (pin "6") (pinfunction "-INB"))
      (node (ref "U3") (pin "7") (pinfunction "OUTB")))
    (net (code "17") (name "PHOTO_AIN")
      (node (ref "C7") (pin "2"))
      (node (ref "R9") (pin "1"))
      (node (ref "U2") (pin "8") (pinfunction "PB1")))
    (net (code "18") (name "PHOTO_SIG")
      (node (ref "J3") (pin "5"))
      (node (ref "R8") (pin "2"))
      (node (ref "R9") (pin "2")))
    (net (code "19") (name "RLY_BASE")
      (node (ref "Q1") (pin "1"))
      (node (ref "R1") (pin "2"))
      (node (ref "R2") (pin "1")))
    (net (code "20") (name "RLY_CTL")
      (node (ref "R1") (pin "1"))
      (node (ref "U2") (pin "2") (pinfunction "PA4")))
    (net (code "21") (name "RLY_DRV")
      (node (ref "D1") (pin "2"))
      (node (ref "K1") (pin "A2"))
      (node (ref "Q1") (pin "3")))
    (net (code "22") (name "UPDI")
      (node (ref "J4") (pin "2"))
      (node (ref "U2") (pin "10") (pinfunction "PA0/UPDI")))
    (net (code "23") (name "unconnected-(U2-PA1-Pad11)")
      (node (ref "U2") (pin "11") (pinfunction "PA1")))
    (net (code "24") (name "unconnected-(U2-PA2-Pad12)")
      (node (ref "U2") (pin "12") (pinfunction "PA2")))
    (net (code "25") (name "unconnected-(U2-PA3-Pad13)")
      (node (ref "U2") (pin "13") (pinfunction "PA3")))
    (net (code "26") (name "unconnected-(U2-PA7-Pad5)")
      (node (ref "U2") (pin "5") (pinfunction "PA7")))
    (net (code "27") (name "unconnected-(U2-PB0-Pad9)")
      (node (ref "U2") (pin "9") (pinfunction "PB0")))
    (net (code "28") (name "unconnected-(U2-PB3-Pad6)")
      (node (ref "U2") (pin "6") (pinfunction "PB3")))))
```
