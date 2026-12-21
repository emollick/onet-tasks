# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECO-2631\_OB-440.docx

[Open the file](inputs/ECO-2631_OB-440.docx) · Word document, 38 KB

#### Engineering Change Order ECO-2631

Meramec Oven Control Rebuilders, LLC, St. Louis, Missouri  
Board: OB-440 deck oven controller, Rev C to Rev D  
Prepared by: Douglas Stone Date: November 11, 2026  
Customer: Tower Grove Baking Company, purchase order TG-20877, eleven ovens

##### 1. Reason for change

The customer is replacing the boiler steam supply on its deck ovens with an electric steam generator in each oven, adding a hand-held core probe and a proof-chamber humidity sensor, and moving the oven controls to the side console. The customer’s letter of October 19 describes the installation. Circuits not named below are unchanged.

##### 2. Changes

1.  Steam output. K3 no longer drives a solenoid valve. It switches the steam generator element directly. K3 becomes RT16-12 (land pattern supplied) and J2 becomes the 20 A terminal block. Loads are in section 3.

2.  Second thermocouple. Add U5, J7, C13 and R13, a copy of the TC1 circuit, on the existing SPI bus with its own chip select TC2_CS.

3.  Humidity input. Add J8, R14 and C14. J8 supplies 5 V to the sensor and returns 0 to 5 V, filtered to HUM_AIN.

4.  Vent blower speed. Add J9, Q1, R15 and R16. Q1 is an open-drain output to the blower’s control input, driven by VENT_PWM.

5.  Fault lamp. Delete D3 and R9. The fault is now shown on the display.

6.  Controller pins. Rev C has two pins unused (19 and 22) and deleting LED_FAULT opens a third (26), which matches the three new signals. Ms. Park’s signal list is enclosed. Layout is to settle the pins, and she will write the firmware to the table returned.

7.  Mounting. A fifth fixing, H5, is added to stiffen the board in the console. Connector and fixing positions are on drawing SK-440-D.

8.  Copper. I have entered 2 oz on the bill of material to carry the steam current. Layout is to confirm the copper weight against the board house’s capability sheet and the size of the conductors. I have no objection to 1 oz if the conductors are sized for it.

##### 3. Loads at 240 V, 60 Hz, single phase

| Output     | Net  | Relay | Rev C load                        | Rev D load                       | Continuous current, Rev D |
|------------|------|-------|-----------------------------------|----------------------------------|---------------------------|
| J2-2 Steam | OUT3 | K3    | Solenoid valve, 1.2 A             | Steam generator element, 2.88 kW | 12.0 A                    |
| J2-3 Fan   | OUT2 | K2    | Convection fan, 2.0 A             | Unchanged                        | 2.0 A                     |
| J2-4 Deck  | OUT1 | K1    | Contactor coil, 0.4 A             | Unchanged                        | 0.4 A                     |
| (on board) | L1_F | \-    | PS1 and door sensing, under 0.1 A | Unchanged                        | under 0.1 A               |

J2-1 is the common return for the three loads. The line supply to the console is a 30 A two-pole branch circuit, and the steam element has its own thermal cut-out in the generator.

##### 4. Documents with this order

- OB-440_revD_netlist.csv: full Rev D connection list. Pins that layout is to assign are shown TBD.

- OB-440_revD_BOM.xlsx: pre-release bill of material.

- SK-440-D_mechanical.dxf: console mounting drawing.

- RT16-12_land_pattern.kicad_mod: new relay pattern. All other new parts use patterns already on the Rev C board.

D. Stone

## LS-07\_layout\_standard.pdf

[Open the file](inputs/LS-07_layout_standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
LS-07 Issue 5
Page 1
LS-07 Printed Board Layout Standard
Meramec Oven Control Rebuilders, LLC. Issue 5, February 2024. Approved: J. Begay
1 Scope
1.1 This standard applies to every replacement board laid out by the company for commercial baking and
proofing equipment. Drawings and records made to earlier issues stay valid for the installation they were made
for.
1.2 Boards are laid out in KiCad 8. The design rules are kept in a custom rules file beside the board file, under
the same name.
2 Circuit groups
2.1 Mains group. Any net connected to the supply line directly, or through a fuse, relay contact, resistor or
varistor.
2.2 Low-voltage group. Everything on the secondary side of the supply module, the optocouplers and the
relay coils. Keypads, displays, probes and low-voltage terminals are handled by people, so the whole group is
treated as touchable.
2.3 Earthed metal. The chassis and anything bolted to it.
3 Pollution degree
3.1 The layout designer assigns the pollution degree from the place the board will be installed and records the
reason in the layout test record.
Degree
Conditions at the board
1
No pollution, or only dry, non-conductive pollution. Sealed or potted assemblies.
2
Only non-conductive pollution occurs, except that a temporary conductivity caused by condensation is
occasionally to be expected.
3
Conductive pollution occurs, or dry non-conductive pollution occurs which becomes conductive because of
condensation which is to be expected.
3.2 A board coated to LS-12, and kept coated for its service life, may be assigned one degree lower than its
surroundings.
4 Spacing
4.1 Table 1 gives the least spacing, in millimetres, along the board surface between bare or solder-masked
conductors. The laminate is ordinary FR-4 (material group IIIa). Solder mask earns no reduction. Spacing
through air is never the larger requirement at these voltages and altitudes, so one figure is used for both.
Table 1
Working voltage
Pollution
degree
Mains net to a different
mains net (functional)
Mains to earthed metal
(basic)
Mains to low-voltage
group (reinforced)
over 50 to 125 V
2
1.4
1.5
3.0
over 50 to 125 V
3
2.2
2.4
4.8
over 125 to 250 V
2
2.0
2.5
5.0
over 125 to 250 V
3
3.2
4.0
8.0

--- page 2 of 2 ---
LS-07 Issue 5
Page 2
4.2 The reinforced spacing is held in plan view. Copper of one group must not come within the Table 1 distance
of copper of the other group as seen from above, whichever layers the two are on. Planes and pours are
included. The functional spacing applies layer by layer.
4.3 Earthed metal is measured from its true outline, including screw heads, washers and standoffs, and not
from the edge of the hole. No copper of any group may lie under a screw head.
4.4 A slot through the board may be used to lengthen a surface path. The path is then measured over the
surface by its shortest route, following the usual measuring practice for the pollution degree in force.
4.5 Where a component’s own pins stand closer together than the functional spacing, the component’s
approval governs between those pins, and for conductors within 4 mm of the centre of the pin they serve.
There is no such allowance for the basic or the reinforced spacing.
5 Conductors
5.1 Conductors carrying load current are sized by IPC-2221, for the finished copper weight ordered, at a
temperature rise of no more than 20 °C. Oven consoles run hot and this limit is not to be relaxed. A conductor
may be narrower within 3 mm of a pad it enters.
5.2 No mains conductor is narrower than 0.8 mm.
5.3 Low-voltage tracks and gaps are 0.2 mm or more. 5 V and 12 V supplies are 0.5 mm or more, except within
4 mm of a pin too small to take it.
5.4 Copper stays 0.5 mm or more from the board edge and from any slot.
6 Placement and routing
6.1 Each integrated circuit has a 100 nF capacitor within 6 mm of a supply pin.
6.2 The two conductors of a thermocouple input run side by side on one layer from terminal to converter,
without vias, and away from load conductors.
6.3 The low-voltage area has an unbroken ground plane on the bottom layer as far as routing allows. All ground
pins connect to it.
6.4 On a revision, parts and tracks not touched by the change stay where they are, unless a rule in this
standard requires them to move.
7 Rules file
7.1 The rules file carries every Table 1 spacing that applies to the board. The measured result comes from the
rules, so a wrong rule gives a worthless test.
7.2 Where one component needs an exception, the rule names that component and the reason. A general rule
is never relaxed to clear an error at one place.
8 Test of the final layout
8.1 The finished file, as issued, is tested for (a) spacing and width under the rules file, (b) connection against
the engineer’s netlist, with no opens and no shorts, and (c) any requirement of this standard the program does
not check by itself, which is measured by hand or by script.
8.2 The layout test record gives the pollution degree and reason, the rule values used, the least spacing
actually measured for each rule and where it occurs, the required and actual size of each load conductor, the
connection result, the final pin table of any programmable part, and any matter that engineering must settle
before release. Check plots of each copper layer and of the component side are bound with it.
```

## MVC\_capability\_sheet\_PC-2.pdf

[Open the file](inputs/MVC_capability_sheet_PC-2.pdf) · PDF, 3 KB

```
Mississippi Valley Circuits, Inc.  PC-2
Page 1
Mississippi Valley Circuits, Inc.
Overland, Missouri. Standard process capability, rigid two-layer boards. Sheet PC-2, October 2026.
To: Mr. Douglas Stone, Meramec Oven Control Rebuilders, LLC
From: Beatriz Soto, Front-End Engineering
Date: November 9, 2026
Reference: your inquiry for OB-440, 25 pieces
The limits below are for standard processing. We do not accept files that go under them, and our front-end
department does not edit customers’ copper.
Item
1 oz finished (35 µm)
2 oz finished (70 µm)
Minimum track
0.15 mm
0.25 mm
Minimum gap, copper to copper, including pads
0.15 mm
0.25 mm
Minimum solder mask web between pads
0.10 mm
0.15 mm
Minimum annular ring, plated holes
0.13 mm
0.20 mm
Smallest finished hole
0.25 mm
0.30 mm
Copper to routed edge or slot
0.30 mm
0.40 mm
Smallest routed slot, unplated
1.0 mm wide
1.0 mm wide
Board thickness
1.6 mm ± 10%
1.6 mm ± 10%
Price, 25 pieces, 150 x 100 mm
$11.40 each
$17.85 each
Lead time
8 working days
12 working days
Slots are to be drawn as closed outlines on the board-edge layer. There is no charge for up to four slots on a
board. 2 oz copper is available on both layers only. We do not offer different weights on one board.
We load KiCad board files directly and make our own plots from them. Please fill all copper pours before
sending the file.
B. Soto
```

## OB-440\_revC.kicad\_dru

[Open the file](inputs/OB-440_revC.kicad_dru) · KICAD_DRU file, 2 KB

```
(version 1)
# OB-440 Rev C custom rules    M.O.C.R.  2021-03-16   KiCad: Board Setup > Custom Rules
# LS-07 table 1, pollution degree 2, 240 V
# later rules take priority over earlier ones

(rule "lv_minimum"
   (constraint clearance (min 0.2mm))
   (constraint track_width (min 0.2mm)))

(rule "mains_track"
   (condition "A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A'")
   (constraint track_width (min 0.8mm)))

(rule "mains_to_mains"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 2.0mm)))

(rule "mains_to_low_voltage"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && !(B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 5.0mm)))

# OK1 pins 1 and 2 are on 2.54 mm pitch, LS-07 para 4.5
(rule "OK1_input_pins"
   (condition "A.intersectsCourtyard('OK1') && B.intersectsCourtyard('OK1') && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 0.9mm)))
```

## OB-440\_revC.kicad\_pcb

[Open the file](inputs/OB-440_revC.kicad_pcb) · KICAD_PCB file, 241 KB

```
(kicad_pcb
	(version 20240108)
	(generator "pcbnew")
	(generator_version "8.0")
	(general
		(thickness 1.6)
		(legacy_teardrops no)
	)
	(paper "A4")
	(title_block
		(title "OB-440 DECK OVEN CONTROLLER")
		(date "2021-03-16")
		(rev "C")
		(company "Meramec Oven Control Rebuilders, LLC")
		(comment 1 "Replacement for OEM board 7114-302, bakery deck oven")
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
		(stackup
			(layer "F.SilkS" (type "Top Silk Screen") (color "White"))
			(layer "F.Mask" (type "Top Solder Mask") (color "Green") (thickness 0.01))
			(layer "F.Cu" (type "copper") (thickness 0.035))
			(layer "dielectric 1" (type "core") (thickness 1.51) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
			(layer "B.Cu" (type "copper") (thickness 0.035))
			(layer "B.Mask" (type "Bottom Solder Mask") (color "Green") (thickness 0.01))
			(copper_finish "HAL lead-free")
			(dielectric_constraints no)
		)
		(pad_to_mask_clearance 0.05)
		(allow_soldermask_bridges_in_footprints no)
		(aux_axis_origin 50 150)
		(grid_origin 50 150)
	)
	(net 0 "")
	(net 1 "AREF")
	(net 2 "BL_G")
	(net 3 "BUZZ")
	(net 4 "BUZZ_N")
	(net 5 "DISP_BL")
	(net 6 "DISP_BLN")
	(net 7 "DISP_CS")
	(net 8 "DISP_DC")
	(net 9 "DOOR")
	(net 10 "DOOR_N")
	(net 11 "DOOR_R")
	(net 12 "EE_SCL")
	(net 13 "EE_SDA")
	(net 14 "GND")
	(net 15 "K1_COIL")
	(net 16 "K1_DRV")
	(net 17 "K2_COIL")
	(net 18 "K2_DRV")
	(net 19 "K3_COIL")
	(net 20 "K3_DRV")
	(net 21 "KEY_A")
	(net 22 "L1")
	(net 23 "L1_F")
	(net 24 "L2")
	(net 25 "LEDF_A")
	(net 26 "LEDP_A")
	(net 27 "LEDR_A")
	(net 28 "LED_FAULT")
	(net 29 "LED_RUN")
	(net 30 "MISO")
	(net 31 "MOSI")
	(net 32 "OPTO_A")
	(net 33 "OUT1")
	(net 34 "OUT2")
	(net 35 "OUT3")
	(net 36 "P12V")
	(net 37 "P5V")
	(net 38 "RESET_N")
	(net 39 "SCK")
	(net 40 "SETPOT")
	(net 41 "SVC_RX")
	(net 42 "SVC_TX")
	(net 43 "TC1N")
	(net 44 "TC1P")
	(net 45 "TC1_CS")
	(net 46 "XTAL1")
	(net 47 "XTAL2")
	(footprint "MOCR:TB_7.62_2P"
		(layer "F.Cu")
		(uuid "c8702f24-5706-4080-bf1b-aaed2f4bc13c")
		(at 66 58)
		(property "Reference" "J3"
			(at 3.81 -7.1 0)
			(layer "F.SilkS")
			(uuid "6197eb18-c9e6-41a8-b742-f91be3edf99b")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "DOOR SW 240V"
			(at 3.81 7.1 0)
			(layer "F.Fab")
			(uuid "1dfd9c1c-3652-473c-b1cf-109dcdc87772")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -3.3 -6) (end 10.92 6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "288bae54-da90-4b54-8eb1-2813e5bd4449"))
		(fp_rect (start -3.3 -6) (end 10.92 6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "501b61f4-10c4-4039-81ac-4b6d1c219e22"))
		(fp_rect (start -3.55 -6.25) (end 11.17 6.25) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "595b0b79-0e1b-4285-a3bb-743d3748659c"))
		(pad "1" thru_hole rect (at 0 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 9 "DOOR") (uuid "9ac827f3-3c09-483e-b696-d324d3e78919"))
		(pad "2" thru_hole circle (at 7.62 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 23 "L1_F") (uuid "70bc12cc-9741-4886-8f05-9cf7fa242106"))
	)
	(footprint "MOCR:TB_7.62_2P"
		(layer "F.Cu")
		(uuid "1fc6e9c3-194c-4e30-8da6-5d76eb965407")
		(at 94 58)
		(property "Reference" "J1"
			(at 3.81 -7.1 0)
			(layer "F.SilkS")
			(uuid "b6fe7bae-829d-408e-b087-32fbdacce628")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "LINE IN"
			(at 3.81 7.1 0)
			(layer "F.Fab")
			(uuid "f8cf922d-a3a5-4e98-9137-2ac7befe65f5")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -3.3 -6) (end 10.92 6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "e9e40243-aa6e-4729-b497-b14f116c044e"))
		(fp_rect (start -3.3 -6) (end 10.92 6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "e1fb31a5-c2a8-46a4-8105-9a64cdac1a12"))
		(fp_rect (start -3.55 -6.25) (end 11.17 6.25) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "699e4a86-bcc7-45ea-8536-dd448e6c8642"))
		(pad "1" thru_hole rect (at 0 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 22 "L1") (uuid "e407dfab-1e08-4b52-b2f7-69679c8def65"))
		(pad "2" thru_hole circle (at 7.62 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 24 "L2") (uuid "8c8ac849-c681-4950-bcf5-6f4070c9717c"))
	)
	(footprint "MOCR:TB_7.62_4P"
		(layer "F.Cu")
		(uuid "305f56c8-a608-467e-9035-814b06424c6a")
		(at 124 58)
		(property "Reference" "J2"
			(at 11.43 -7.1 0)
			(layer "F.SilkS")
			(uuid "17f3339e-0a1f-4533-9d3f-2d54b6c8311f")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "LOADS"
			(at 11.43 7.1 0)
			(layer "F.Fab")
			(uuid "affb932d-fd7f-4e9b-bdc8-8b1630c443ed")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -3.3 -6) (end 26.16 6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "56c5e89f-a3f3-406f-bc2a-bf2f002be463"))
		(fp_rect (start -3.3 -6) (end 26.16 6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "5c3b55fa-ff68-469e-8666-0592fdf49213"))
		(fp_rect (start -3.55 -6.25) (end 26.41 6.25) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "fb96399c-d0e2-483f-ac1c-b031384b9c28"))
		(pad "1" thru_hole rect (at 0 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 24 "L2") (uuid "54dfb324-9146-4a54-b1e8-3ede3f1966da"))
		(pad "2" thru_hole circle (at 7.62 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 35 "OUT3") (uuid "a3335a28-cbbf-4ce0-a059-0a932257ff86"))
		(pad "3" thru_hole circle (at 15.24 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 34 "OUT2") (uuid "82960aa8-0c08-48a3-817d-43cf2587edfe"))
		(pad "4" thru_hole circle (at 22.86 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 33 "OUT1") (uuid "6ad3fcf3-6e35-469f-b647-df0227282f15"))
	)
	(footprint "MOCR:FUSE_TR5_P5.08"
		(layer "F.Cu")
		(uuid "ffb4c954-f7cb-4d7c-ab48-e4926929f6d3")
		(at 84 60)
		(property "Reference" "F1"
			(at -2.54 -5.2 0)
			(layer "F.SilkS")
			(uuid "5836f04f-b9bd-45b4-ba1a-0771546bff67")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "T500mA"
			(at -2.54 5.2 0)
			(layer "F.Fab")
			(uuid "d7a60a38-1ec5-4dbe-b74a-6b0ca8e1314c")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -6.6 -4.1) (end 1.52 4.1) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "891a03c6-06f2-4d8e-bbd5-fe9ebb6d1dd7"))
		(fp_rect (start -6.6 -4.1) (end 1.52 4.1) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "612fedb4-a054-48c4-8b67-cd3821e83af6"))
		(fp_rect (start -6.85 -4.35) (end 1.77 4.35) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "c401a11d-d7dc-47b1-b052-b7e60e4bd45e"))
		(pad "1" thru_hole circle (at 0 0) (size 1.8 1.8) (drill 1) (layers "*.Cu" "*.Mask") (net 22 "L1") (uuid "21433ff2-cb4d-41db-a3ac-65a4f577d49f"))
		(pad "2" thru_hole circle (at -5.08 0) (size 1.8 1.8) (drill 1) (layers "*.Cu" "*.Mask") (net 23 "L1_F") (uuid "4b1953cd-a0e7-49e8-ad8d-5c7240227543"))
	)
	(footprint "MOCR:MOV_10D_P7.50"
		(layer "F.Cu")
		(uuid "6cecb3db-adce-4546-88de-a9f91b9ecf2a")
		(at 73.62 71)
		(property "Reference" "RV1"
			(at 3.75 -3.7 0)
			(layer "F.SilkS")
			(uuid "1487bea9-3f76-4ff1-871e-f31a9ce21f6f")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "10D431K"
			(at 3.75 3.7 0)
			(layer "F.Fab")
			(uuid "4ef5bedb-a3d4-4b94-93ae-d4a96b7f707f")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -2 -2.6) (end 9.5 2.6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "16a3b79f-1045-4ee8-b0ee-ea692586091e"))
		(fp_rect (start -2 -2.6) (end 9.5 2.6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "a999cec0-7a4c-493e-aa1c-95dc5fce088f"))
		(fp_rect (start -2.25 -2.85) (end 9.75 2.85) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "bd6a694d-3ffc-4495-b27b-cfe9eafebc13"))
		(pad "1" thru_hole circle (at 0 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 23 "L1_F") (uuid "a4a65fd4-b2ad-4b97-aaf7-e2deff801df6"))
		(pad "2" thru_hole circle (at 7.5 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 24 "L2") (uuid "5b5e0eb3-949d-4dfc-b6bf-70b3bacc35ed"))
	)
	(footprint "MOCR:PSM10_45.7x25.4"
		(layer "F.Cu")
		(uuid "27865eb6-a262-459c-8496-abbde207a589")
		(at 70 81)
		(property "Reference" "PS1"
			(at -4 -4.9 0)
			(layer "F.SilkS")
			(uuid "77314323-4911-4832-ae61-d81862712cdf")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "PSM10-12"
			(at -4 43 0)
			(layer "F.Fab")
			(uuid "2f79c9db-7088-4603-a6ea-4d0637c0f934")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -16.7 -3.8) (end 8.7 41.9) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "94def533-063f-4648-bdfe-b89859d30de1"))
		(fp_rect (start -16.7 -3.8) (end 8.7 41.9) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "72f99cb3-1216-4b58-bd9d-d307420f6d91"))
		(fp_rect (start -16.95 -4.05) (end 8.95 42.15) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "1cfe7a76-49fc-4d81-8b6f-c1a3446e9db4"))
		(pad "1" thru_hole rect (at 0 0) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 23 "L1_F") (pinfunction "AC/L") (uuid "a4213d06-fa0c-4d86-8f47-2dee48156d9b"))
		(pad "2" thru_hole circle (at -8 0) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 24 "L2") (pinfunction "AC/N") (uuid "d4ddec7d-dda4-4f77-9570-f57ed6a61743"))
		(pad "3" thru_hole circle (at -8 38.1) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 14 "GND") (pinfunction "-VO") (uuid "c00c3084-508b-4791-ae65-cb80c0c88a3e"))
		(pad "4" thru_hole circle (at 0 38.1) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 36 "P12V") (pinfunction "+VO") (uuid "2b67fd17-aa5b-48f9-a226-d0f56fdc1947"))
	)
	(footprint "MOCR:R_AXIAL_P10.16"
		(layer "F.Cu")
		(uuid "6b29ee92-c4d8-473e-b535-551e3dd7f262")
		(at 85 65.5)
		(property "Reference" "R1"
			(at 0 0.5 0)
			(layer "F.SilkS")
			(uuid "a8cab338-8e2b-4c48-9cf5-a4d4d849fd05")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "47k 1W"
			(at 0 9.7 0)
			(layer "F.Fab")
			(uuid "fb23eb2f-09b3-46c2-bdd4-5ad02186b1e5")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -1.3 1.6) (end 1.3 8.6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "ee276d83-0fd2-49fd-b763-d8dec6427ab7"))
		(fp_rect (start -1.3 1.6) (end 1.3 8.6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "d15fc3a3-9a06-450c-9009-095b65230052"))
		(fp_rect (start -1.55 -1.05) (end 1.55 11.21) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "e185efea-f1ab-4359-9091-f3633b14e40a"))
		(pad "1" thru_hole circle (at 0 0) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 9 "DOOR") (uuid "35132828-4333-4330-bb3d-5e26603ca045"))
		(pad "2" thru_hole circle (at 0 10.16) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 11 "DOOR_R") (uuid "0f4c29fd-c60f-4267-ae1e-760f6cd35422"))
	)
	(footprint "MOCR:R_AXIAL_P10.16"
		(layer "F.Cu")
		(uuid "d18b03b5-a80c-4232-988b-7c678d0dd5d1")
		(at 85 79.5)
		(property "Reference" "R2"
			(at 0 0.5 0)
			(layer "F.SilkS")
			(uuid "67069c9f-3517-434e-89d8-5d1df6fc9b3e")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "47k 1W"
			(at 0 9.7 0)
			(layer "F.Fab")
			(uuid "1ff13ca6-ac47-4c7f-9f42-c32178c06ce8")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -1.3 1.6) (end 1.3 8.6) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "4b380e24-3642-4b8f-b4c2-b2817cedb098"))
		(fp_rect (start -1.3 1.6) (end 1.3 8.6) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "4b2f62ce-6cdb-4759-9ef2-875fdc068bee"))
		(fp_rect (start -1.55 -1.05) (end 1.55 11.21) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "1f9ec52d-5a88-4dfb-aa5c-72819c3596a9"))
		(pad "1" thru_hole circle (at 0 0) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 11 "DOOR_R") (uuid "21958057-6633-49f5-a482-3a24df4f3219"))
		(pad "2" thru_hole circle (at 0 10.16) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 32 "OPTO_A") (uuid "2d3a76ec-dbbb-43b6-8b46-6dba246f7001"))
	)
	(footprint "MOCR:DIP-4_W7.62"
		(layer "F.Cu")
		(uuid "28bd9f0a-932b-4a1b-90a1-e981d6d56ad1")
		(at 85 94)
		(property "Reference" "OK1"
			(at 1.27 -0.5 0)
			(layer "F.SilkS")
			(uuid "fd476f28-19a5-4d4a-92ee-e59a7712305c")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "PC814 TYPE"
			(at 1.27 8.12 0)
			(layer "F.Fab")
			(uuid "6f60a028-a094-439c-86e2-6451aea3690b")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -1.1 0.6) (end 3.64 7.02) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "6e57fcd2-c409-463e-9ead-98cf746e1cad"))
		(fp_rect (start -1.1 0.6) (end 3.64 7.02) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "515fb238-4ec7-4f70-a734-40bfc9fbaecf"))
		(fp_rect (start -1.35 -1.05) (end 3.89 8.67) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "3a4f32de-e67c-4931-b63b-d9dd84cde010"))
		(pad "1" thru_hole rect (at 0 0) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 32 "OPTO_A") (pinfunction "A/K") (uuid "45ae4596-9f53-433a-929a-ddd281ad92f8"))
		(pad "2" thru_hole circle (at 2.54 0) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 24 "L2") (pinfunction "K/A") (uuid "04a8d88d-2f66-401a-892a-8f084f55fa3e"))
		(pad "3" thru_hole circle (at 2.54 7.62) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 14 "GND") (pinfunction "E") (uuid "ac532822-2cbf-4937-acc2-c65732cf70c6"))
		(pad "4" thru_hole circle (at 0 7.62) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 10 "DOOR_N") (pinfunction "C") (uuid "548790b2-1401-4517-9986-9a3dbb0a4472"))
	)
	(footprint "MOCR:RLY_5A_SPST"
		(layer "F.Cu")
		(uuid "7f336227-35a3-4890-a31f-9cc8226d4018")
		(at 129 104)
		(property "Reference" "K3"
			(at 2.55 -21.7 0)
			(layer "F.SilkS")
			(uuid "5fb4ebc8-ff0b-4e34-a19a-32f65dd07805")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "RB05-12"
			(at 2.55 3.3 0)
			(layer "F.Fab")
			(uuid "d7d7ca0a-022e-47e8-9683-fa54450825da")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "26dab3e7-6e50-488f-97b4-d0db149374ae"))
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "0c8acc5c-4773-4b41-887c-abfff3e72b15"))
		(fp_circle (center -1.5 -1.4) (end -1.3 -1.4) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "b5ee428c-b080-407a-a60d-7139dbb1f6e2"))
		(fp_rect (start -2.45 -20.85) (end 7.55 2.45) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "f0f47708-df5e-49f4-86cb-2d6e12d2b624"))
		(pad "1" thru_hole rect (at 0 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 36 "P12V") (pinfunction "COIL+") (uuid "6986be88-f211-4476-b98e-75d79cbe991a"))
		(pad "2" thru_hole circle (at 5.08 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 19 "K3_COIL") (pinfunction "COIL-") (uuid "d238fc53-b3e2-47ae-af57-c168b86a4681"))
		(pad "3" thru_hole circle (at 0 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 22 "L1") (pinfunction "COM") (uuid "ef920f8f-2784-4a92-aa61-c9437c40963b"))
		(pad "4" thru_hole circle (at 5.08 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 35 "OUT3") (pinfunction "NO") (uuid "180f6cbb-39f1-48a3-baeb-b267ccf3a5b8"))
	)
	(footprint "MOCR:RLY_5A_SPST"
		(layer "F.Cu")
		(uuid "5a657c96-4357-4abb-b67d-72c2ac31e761")
		(at 147 104)
		(property "Reference" "K2"
			(at 2.55 -21.7 0)
			(layer "F.SilkS")
			(uuid "3ad2abc6-60ce-4c67-882d-90b46275d594")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "RB05-12"
			(at 2.55 3.3 0)
			(layer "F.Fab")
			(uuid "2685123c-7177-48dc-bd29-e9b632fa17ec")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "2d729d06-581e-42e8-a7b8-79409132a858"))
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "4e0e8c5e-57c3-45f9-911e-4fe67802b620"))
		(fp_circle (center -1.5 -1.4) (end -1.3 -1.4) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "4d5cf742-6d32-4b2f-8e15-521d2fa507f7"))
		(fp_rect (start -2.45 -20.85) (end 7.55 2.45) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "0beae8f5-a641-47eb-b94d-20c1aa865b76"))
		(pad "1" thru_hole rect (at 0 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 36 "P12V") (pinfunction "COIL+") (uuid "e54421e1-f2da-4d74-b60c-519aaca40896"))
		(pad "2" thru_hole circle (at 5.08 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 17 "K2_COIL") (pinfunction "COIL-") (uuid "883a48af-b0ea-4fbb-9d72-aa76a713079f"))
		(pad "3" thru_hole circle (at 0 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 22 "L1") (pinfunction "COM") (uuid "1c4a5b53-2c19-4a74-aaf7-6aada443597e"))
		(pad "4" thru_hole circle (at 5.08 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 34 "OUT2") (pinfunction "NO") (uuid "e2484bfe-e15d-4f43-9bef-d783571bdf05"))
	)
	(footprint "MOCR:RLY_5A_SPST"
		(layer "F.Cu")
		(uuid "3c2852e9-018d-44a5-9db2-bac032231e31")
		(at 165 104)
		(property "Reference" "K1"
			(at 2.55 -21.7 0)
			(layer "F.SilkS")
			(uuid "21fda68f-5077-493a-9df2-449c48552c42")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "RB05-12"
			(at 2.55 3.3 0)
			(layer "F.Fab")
			(uuid "b88411c0-666b-4c02-92ed-1a00237b5f6f")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr through_hole)
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "a8cd07ec-414a-4f9e-890c-fb8aa754b922"))
		(fp_rect (start -2.2 -20.6) (end 7.3 2.2) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "c812375a-fd05-4f3b-96d6-39e0cb583804"))
		(fp_circle (center -1.5 -1.4) (end -1.3 -1.4) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "a1a7cb28-aa45-4474-876d-004ff5a55323"))
		(fp_rect (start -2.45 -20.85) (end 7.55 2.45) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "11d860a1-2fb7-4405-98d1-27206a00ebe3"))
		(pad "1" thru_hole rect (at 0 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 36 "P12V") (pinfunction "COIL+") (uuid "24c953a7-ef82-4d08-b005-1d09b6522534"))
		(pad "2" thru_hole circle (at 5.08 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 15 "K1_COIL") (pinfunction "COIL-") (uuid "916a302c-d669-4974-8394-bcf64a52341f"))
		(pad "3" thru_hole circle (at 0 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 22 "L1") (pinfunction "COM") (uuid "349ea5fb-572c-41e8-8d61-58b2f76c8418"))

… (the rest is in the original file)
```

## OB-440\_revC\_layout\_test\_record.pdf

[Open the file](inputs/OB-440_revC_layout_test_record.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OB-440 Rev C layout test record
Page 1
Layout Test Record
Meramec Oven Control Rebuilders, LLC
Board
OB-440 deck oven controller
Revision
C
Customer
Tower Grove Baking Company
Date
March 16, 2021
Layout file
OB-440_revC.kicad_pcb (converted from KiCad 5 in April
2024, no change to copper)
Tested by
D. Phillips
Pollution degree
2. The board is fitted in the gasketed rear compartment, which stays closed in service. Occasional
condensation only.
Rule values and measured results
Rule
Required, mm
Least measured, mm
Where
Mains to low voltage, plan view
5.0
5.25
L1 bus at y = 41.75 to edge of ground
plane
Mains to low voltage at OK1
5.0
6.02
OK1 pins 2 and 3
Mains to other mains net
2.0
2.00
L2 track beside R1-2
Mains to earthed metal
2.5
5.6
J3-1 to screw head at H1
Low voltage
0.2
0.20
J5 pins
Coordinates are from the top left corner of the board, y downward, in millimetres.
Load conductors
1 oz finished copper, top layer, 1.5 mm. Adequate for the present loads.
Connection
Compared with the engineer’s netlist of March 9, 2021. No opens, no shorts.
U1 pin table
1
PD3
BUZZ
17
PB5
SCK
2
PD4
LED_RUN
18
AVCC
P5V
3
GND
GND
19
ADC6
not used
4
VCC
P5V
20
AREF
AREF
5
GND
GND
21
GND
GND
6
VCC
P5V
22
ADC7
not used
7
PB6/XTAL1
XTAL1
23
PC0
SETPOT
8
PB7/XTAL2
XTAL2
24
PC1
KEY_A
9
PD5
K2_DRV
25
PC2
DISP_DC
10
PD6
K3_DRV
26
PC3
LED_FAULT
11
PD7
K1_DRV
27
PC4
EE_SDA

--- page 2 of 2 ---
OB-440 Rev C layout test record
Page 2
12
PB0
TC1_CS
28
PC5
EE_SCL
13
PB1
DISP_BL
29
PC6/RESET
RESET_N
14
PB2
DISP_CS
30
PD0
SVC_RX
15
PB3
MOSI
31
PD1
SVC_TX
16
PB4
MISO
32
PD2
DOOR_N
Matters for engineering
None. Released for the first lot of eleven.
```

## OB-440\_revD\_BOM.xlsx

[Open the file](inputs/OB-440_revD_BOM.xlsx) · Excel workbook, 8 KB

**Sheet: OB-440 Rev D**

| Meramec Oven Control Rebuilders, LLC |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bill of material  OB-440  Rev D (pre-release) |   |   |   |   | ECO-2631 | D. Stone  2026-11-11 |
| Item | Ref | Part no. | Description | Value | Land pattern | Change from Rev C |
| 1 | BZ1 | BZ12-12V | Buzzer 12 mm, 12 V, self-oscillating, 30 mA | 12V BUZZER | BUZ\_12\_P7.6 |   |
| 2 | C1 | ECA-25V101 | Electrolytic 100 uF 25 V 105 C | 100u 25V | C\_RAD\_D8\_P3.5 |   |
| 3 | C2 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 4 | C3 | CC0805-10u | Capacitor 0805 X7R | 10u | 0805 |   |
| 5 | C4 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 6 | C5 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 7 | C6 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 8 | C7 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 9 | C8 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 10 | C9 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 11 | C10 | CC0805-22p | Capacitor 0805 C0G | 22p | 0805 |   |
| 12 | C11 | CC0805-22p | Capacitor 0805 C0G | 22p | 0805 |   |
| 13 | C12 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 |   |
| 14 | C13 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 | ADDED |
| 15 | C14 | CC0805-100n | Capacitor 0805 X7R | 100n | 0805 | ADDED |
| 16 | D1 | LED0805-GREEN | LED 0805 | GREEN PWR | LED\_0805 |   |
| 17 | D2 | LED0805-GREEN | LED 0805 | GREEN RUN | LED\_0805 |   |
| 18 | F1 | TR5-T500 | Fuse TR5 time-lag 500 mA 250 V | T500mA | FUSE\_TR5\_P5.08 |   |
| 19 | J1 | TB10-762-2 | Terminal block 7.62 mm, 2-way, 10 A 300 V | LINE IN | TB\_7.62\_2P |   |
| 20 | J2 | TB20-762-4 | Terminal block 7.62 mm, 4-way, 20 A 300 V | LOADS | TB\_7.62\_4P | was TB10-762-4. Pattern unchanged: TB20-762 is made 2- to 12-way on the TB10-762 pattern |
| 21 | J3 | TB10-762-2 | Terminal block 7.62 mm, 2-way, 10 A 300 V | DOOR SW 240V | TB\_7.62\_2P |   |
| 22 | J4 | TB-508-2 | Terminal block 5.08 mm, 2-way | TC1 DECK | TB\_5.08\_2P |   |
| 23 | J5 | FPC05-11B | FPC connector 0.5 mm pitch, 11-way, bottom contact | DISPLAY FPC | FPC\_0.5\_11P |   |
| 24 | J6 | HDR-2X3 | Pin header 2x3 2.54 mm | ISP | HDR\_2x3\_P2.54 |   |
| 25 | J7 | TB-508-2 | Terminal block 5.08 mm, 2-way | TC2 CORE PROBE | TB\_5.08\_2P | ADDED |
| 26 | J8 | TB-350-3 | Terminal block 3.50 mm, 3-way | HUMIDITY | TB\_3.50\_3P | ADDED |
| 27 | J9 | TB-350-3 | Terminal block 3.50 mm, 3-way | VENT | TB\_3.50\_3P | ADDED |
| 28 | J10 | TB-350-3 | Terminal block 3.50 mm, 3-way | SERVICE | TB\_3.50\_3P |   |
| 29 | K1 | RB05-12 | Relay SPST-NO 5 A 250 VAC, 12 V 200 mW coil | RB05-12 | RLY\_5A\_SPST |   |
| 30 | K2 | RB05-12 | Relay SPST-NO 5 A 250 VAC, 12 V 200 mW coil | RB05-12 | RLY\_5A\_SPST |   |
| 31 | K3 | RT16-12 | Relay SPST-NO 16 A 250 VAC at 85 C, 12 V 400 mW coil | RT16-12 | RLY\_16A\_TWIN | was RB05-12 |
| 32 | OK1 | PC814 type | Optocoupler AC input, DIP-4, 5 kV isolation, 7.62 mm row | PC814 TYPE | DIP-4\_W7.62 |   |
| 33 | PS1 | PSM10-12 | AC/DC module 85-264 VAC in, 12 V 0.85 A out, 4 kV isolation | PSM10-12 | PSM10\_45.7x25.4 |   |
| 34 | Q1 | 2N7002 | N-MOSFET 60 V 300 mA SOT-23 | 2N7002 | SOT-23 | ADDED |
| 35 | Q2 | 2N7002 | N-MOSFET 60 V 300 mA SOT-23 | 2N7002 | SOT-23 |   |
| 36 | R1 | MOR1-473J | Resistor 47k 1 W metal oxide 500 V | 47k 1W | R\_AXIAL\_P10.16 |   |
| 37 | R2 | MOR1-473J | Resistor 47k 1 W metal oxide 500 V | 47k 1W | R\_AXIAL\_P10.16 |   |
| 38 | R3 | RC0805-10k | Resistor 0805 1% | 10k | 0805 |   |
| 39 | R4 | RC0805-10k | Resistor 0805 1% | 10k | 0805 |   |
| 40 | R5 | RC0805-4k7 | Resistor 0805 1% | 4k7 | 0805 |   |
| 41 | R6 | RC0805-4k7 | Resistor 0805 1% | 4k7 | 0805 |   |
| 42 | R7 | RC0805-1k | Resistor 0805 1% | 1k | 0805 |   |
| 43 | R8 | RC0805-2k2 | Resistor 0805 1% | 2k2 | 0805 |   |
| 44 | R10 | RC0805-100 | Resistor 0805 1% | 100 | 0805 |   |
| 45 | R12 | RC0805-0R | Resistor 0805 1% | 0R | 0805 |   |
| 46 | R13 | RC0805-0R | Resistor 0805 1% | 0R | 0805 | ADDED |
| 47 | R14 | RC0805-1k | Resistor 0805 1% | 1k | 0805 | ADDED |
| 48 | R15 | RC0805-100 | Resistor 0805 1% | 100 | 0805 | ADDED |
| 49 | R16 | RC0805-10k | Resistor 0805 1% | 10k | 0805 | ADDED |
| 50 | RV1 | 10D431K | Varistor 10 mm 275 VAC | 10D431K | MOV\_10D\_P7.50 |   |
| 51 | U1 | ATMEGA328P-AU | Microcontroller 8-bit, TQFP-32, 5 V, 16 MHz | ATMEGA328P-AU | TQFP-32\_7x7\_P0.8 |   |
| 52 | U2 | AMS1117-5.0 | LDO regulator 5 V SOT-223 | AMS1117-5.0 | SOT-223 |   |
| 53 | U3 | ULN2003ADR | Darlington array 7-ch SOIC-16 | ULN2003A | SOIC-16 |   |
| 54 | U4 | MAX6675ISA | Thermocouple converter type K SOIC-8 | MAX6675ISA | SOIC-8 |   |
| 55 | U5 | MAX6675ISA | Thermocouple converter type K SOIC-8 | MAX6675ISA | SOIC-8 | ADDED |
| 56 | U6 | AT24C02D-SSHM | EEPROM 2 kbit I2C SOIC-8 | 24C02 | SOIC-8 |   |
| 57 | Y1 | HC49S-16.000 | Crystal 16 MHz 18 pF HC-49/S | 16 MHz | HC49\_P4.88 |   |

… (3 more rows in the original file)

## OB-440\_revD\_netlist.csv

[Open the file](inputs/OB-440_revD_netlist.csv) · CSV table, 3 KB

| net | ref | pin | pin\_name | status |
|---|---|---|---|---|
| AREF | C7 | 1 |   |   |
| AREF | U1 | 20 | AREF |   |
| BL\_G | Q2 | 1 | G |   |
| BL\_G | R10 | 1 |   |   |
| BUZZ | U1 | 1 | PD3 |   |
| BUZZ | U3 | 4 | 4B |   |
| BUZZ\_N | BZ1 | 2 |   |   |
| BUZZ\_N | U3 | 13 | 4C |   |
| DISP\_BL | R10 | 2 |   |   |
| DISP\_BL | U1 | 13 | PB1 |   |
| DISP\_BLN | J5 | 7 |   |   |
| DISP\_BLN | Q2 | 3 | D |   |
| DISP\_CS | J5 | 5 |   |   |
| DISP\_CS | U1 | 14 | PB2 |   |
| DISP\_DC | J5 | 6 |   |   |
| DISP\_DC | U1 | 25 | PC2 |   |
| DOOR | J3 | 1 |   |   |
| DOOR | R1 | 1 |   |   |
| DOOR\_N | C12 | 1 |   |   |
| DOOR\_N | OK1 | 4 | C |   |
| DOOR\_N | R3 | 1 |   |   |
| DOOR\_N | U1 | 32 | PD2 |   |
| DOOR\_R | R1 | 2 |   |   |
| DOOR\_R | R2 | 1 |   |   |
| EE\_SCL | R6 | 1 |   |   |
| EE\_SCL | U1 | 28 | PC5 |   |
| EE\_SCL | U6 | 6 | SCL |   |
| EE\_SDA | R5 | 1 |   |   |
| EE\_SDA | U1 | 27 | PC4 |   |
| EE\_SDA | U6 | 5 | SDA |   |
| GND | C1 | 2 |   |   |
| GND | C2 | 2 |   |   |
| GND | C3 | 2 |   |   |
| GND | C4 | 1 |   |   |
| GND | C5 | 2 |   |   |
| GND | C6 | 2 |   |   |
| GND | C7 | 2 |   |   |
| GND | C8 | 2 |   |   |
| GND | C9 | 2 |   |   |
| GND | C10 | 2 |   |   |
| GND | C11 | 2 |   |   |
| GND | C12 | 2 |   |   |
| GND | C13 | 2 |   | REV D |
| GND | C14 | 2 |   | REV D |
| GND | D1 | 1 |   |   |
| GND | D2 | 1 |   |   |
| GND | J5 | 1 |   |   |
| GND | J5 | 11 |   |   |
| GND | J5 | MP |   |   |
| GND | J6 | 6 |   |   |
| GND | J8 | 3 |   | REV D |
| GND | J9 | 3 |   | REV D |
| GND | J10 | 1 |   |   |
| GND | OK1 | 3 | E |   |
| GND | PS1 | 3 | -VO |   |
| GND | Q1 | 2 | S | REV D |
| GND | Q2 | 2 | S |   |
| GND | R12 | 1 |   |   |
| GND | R13 | 1 |   | REV D |

… (147 more rows in the original file)

## RT16-12\_land\_pattern.kicad\_mod

[Open the file](inputs/RT16-12_land_pattern.kicad_mod) · KICAD_MOD file, 1 KB

```
(footprint "RLY_16A_TWIN"
	(version 20240108)
	(generator "pcbnew")
	(layer "F.Cu")
	(descr "RT16-12 power relay, SPST-NO, 16 A contact, 12 V coil. Pins 1,8 coil; 3,6 COM; 4,5 NO. Top view.")
	(property "Reference" "REF**" (at 3.75 -28.4 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
	(property "Value" "RT16-12" (at 3.75 3.4 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
	(attr through_hole)
	(fp_rect (start -2.6 -27.1) (end 10.1 2.1) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))
	(fp_rect (start -2.6 -27.1) (end 10.1 2.1) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab"))
	(fp_rect (start -2.85 -27.35) (end 10.35 2.35) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd"))
	(pad "1" thru_hole rect (at 0 0) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask"))
	(pad "8" thru_hole circle (at 7.5 0) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask"))
	(pad "3" thru_hole circle (at 0 -20) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask"))
	(pad "6" thru_hole circle (at 7.5 -20) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask"))
	(pad "4" thru_hole circle (at 0 -25) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask"))
	(pad "5" thru_hole circle (at 7.5 -25) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask"))
)
```

## SK-440-D\_mechanical.dxf

[Open the file](inputs/SK-440-D_mechanical.dxf) · CAD drawing (DXF), 74 KB

```
Drawing with 186 objects on the layers 0, Defpoints, OUTLINE, HOLES, SCREWHEAD, CONNECTORS, DIM, TEXT, TITLE, CENTER
Text in the drawing:
H1
H2
H3
H4
H5
J3
J1
J2
J4
J7
J8
J5
J9
J10
CONNECTOR AND FIXING TABLE (mm, origin lower left corner, component side)
REF
PIN 1 X
PIN 1 Y
WAYS
PITCH
STATUS
J3
16
92
2
7.62
AS REV C
J1
44
92
2
7.62
AS REV C
J2
74
92
4
7.62
AS REV C
J4
13
6
2
5.08
AS REV C
J7
28
6
2
5.08
NEW
J8
46
6
3
3.5
NEW
J5
72.5
6.6
11
0.5
AS REV C
J9
104
6
3
3.5
NEW
J10
127
6
3
3.5
AS REV C
H1
5
95


AS REV C
H2
145
95


AS REV C
H3
5
5


AS REV C
H4
145
5


AS REV C
H5
64
76


NEW
NOTES
1. ALL CONNECTORS AND FIXINGS ARE FIXED BY THE CONSOLE PANEL. DO NOT MOVE.
2. J5 IS THE CENTRE LINE OF THE CONTACT ROW. CABLE LEAVES TOWARD THE LOWER EDGE.
3. PS1 STAYS AS REV C. ITS HEAT SPREADER IS CLAMPED TO THE PANEL.
4. FIXINGS H1 TO H5: 4.3 DIA HOLE, M4 STEEL PAN HEAD SCREW 8.0 DIA ON THE COMPONENT SIDE,
    STEEL HEX STANDOFF 7.0 A/F ON THE SOLDER SIDE, SCREWED TO THE EARTHED CONSOLE CHASSIS.
5. PINS RUN LEFT TO RIGHT FROM PIN 1 AS DRAWN.
6. LEAST BEND RADIUS AND CABLE DETAILS ON SK-441.
MERAMEC OVEN CONTROL REBUILDERS, LLC   ST. LOUIS, MO
SK-440-D   OB-440 REV D, CONSOLE MOUNTING
DRAWN M. DEAN   2026-11-06   SCALE 1:1   mm   TOL +/-0.1
```

## Tower\_Grove\_letter\_2026-10-19.docx

[Open the file](inputs/Tower_Grove_letter_2026-10-19.docx) · Word document, 37 KB

**TOWER GROVE BAKING COMPANY  
4118 Shenandoah Avenue, St. Louis, Missouri**

October 19, 2026  
  
Ms. Judy Begay  
Meramec Oven Control Rebuilders, LLC  
  
Re: Control boards for eleven deck ovens, purchase order TG-20877

Dear Ms. Begay:

Thank you for your visit to the plant on October 14. As you asked, I am setting down how the ovens will be arranged so that your staff can prepare the new boards.

The controls have been in the gasketed steel compartment at the rear of each oven since we bought them from you in 2021. That compartment is being given up to the new steam generator. The controls will move to the side console, beside the loading door at working height. The console has louvers on its lower panel for cooling, and it sits directly over the generator’s vent. My maintenance staff tell me to warn you that everything in that part of the bakery carries a film of flour within a week, and that the inside of the console panel is wet to the touch on most mornings when the steam comes up.

The bakers will use the new core probe by hand, pushing it into a loaf on every batch, while the oven is powered. The keypad is also handled constantly, usually with damp hands.

On the steam setting the deck elements, the convection fan and the steam generator all run together, for up to forty minutes at a time.

We ask that the boards be supplied without any varnish or coating. Our own electricians change relays and terminal blocks on the bench here, and the coated boards we had from a previous supplier could not be repaired cleanly.

The display and its ribbon cable will be re-used from the present ovens, as will the plugs on the load wiring, so please keep those connections as they are.

We would like the first two boards on site before the end of January, when the number 3 and number 7 ovens come out of service.

Yours truly,  
  
  
Brenda Kaplan  
Director of Maintenance

## U1\_signal\_list\_firmware.xlsx

[Open the file](inputs/U1_signal_list_firmware.xlsx) · Excel workbook, 7 KB

**Sheet: U1 pins**

| OB-440 controller, U1 ATmega328P-AU (TQFP-32): signal list for layout |   |   |   |   |
|---|---|---|---|---|
| Firmware 4.2 (Rev C board) in service; firmware 5.0 follows the Rev D board |   |   |   | S. Park  2026-11-12 |
| Rev C pin | Port | Signal | What the firmware needs from the pin | May move on Rev D? |
| 1 | PD3 | BUZZ | digital output, on/off | yes |
| 2 | PD4 | LED\_RUN | digital output, on/off | yes |
| 3 | GND | GND | supply | no |
| 4 | VCC | P5V | supply | no |
| 5 | GND | GND | supply | no |
| 6 | VCC | P5V | supply | no |
| 7 | PB6/XTAL1 | XTAL1 | crystal | no |
| 8 | PB7/XTAL2 | XTAL2 | crystal | no |
| 9 | PD5 | K2\_DRV | digital output, relay K2 | no |
| 10 | PD6 | K3\_DRV | digital output, relay K3 | no |
| 11 | PD7 | K1\_DRV | digital output, relay K1 | no |
| 12 | PB0 | TC1\_CS | digital output, idles high | yes |
| 13 | PB1 | DISP\_BL | hardware PWM output, 500 Hz or above | yes |
| 14 | PB2 | DISP\_CS | digital output, idles high | yes |
| 15 | PB3 | MOSI | SPI | no |
| 16 | PB4 | MISO | SPI | no |
| 17 | PB5 | SCK | SPI | no |
| 18 | AVCC | P5V | supply | no |
| 19 | ADC6 | not used |   |   |
| 20 | AREF | AREF | reference, 100n to GND | no |
| 21 | GND | GND | supply | no |
| 22 | ADC7 | not used |   |   |
| 23 | PC0 | SETPOT | analog input, 0 to 5 V | yes |
| 24 | PC1 | KEY\_A | analog input, resistor ladder on keypad, 0 to 5 V | yes |
| 25 | PC2 | DISP\_DC | digital output | yes |
| 26 | PC3 | LED\_FAULT | signal removed by ECO-2631 | - |
| 27 | PC4 | EE\_SDA | I2C | no |
| 28 | PC5 | EE\_SCL | I2C | no |
| 29 | PC6/RESET | RESET\_N | reset | no |
| 30 | PD0 | SVC\_RX | serial port | no |
| 31 | PD1 | SVC\_TX | serial port | no |
| 32 | PD2 | DOOR\_N | external interrupt INT0 | no |
| New on Rev D |   | VENT\_PWM | hardware PWM output, 500 Hz or above | pin from layout |
| New on Rev D |   | HUM\_AIN | analog input, 0 to 5 V | pin from layout |
| New on Rev D |   | TC2\_CS | digital output, idles high | pin from layout |
| Notes |   |   |   |   |
| 1. Relay drive pins stay where they are. Their start-up state was proved on the bench with Mr. Dean and I do not wish to repeat that work. |   |   |   |   |
| 2. VENT\_PWM and DISP\_BL must be generated by the timer hardware. The processor is busy during thermocouple conversions and software timing is not steady enough. |   |   |   |   |
| 3. Please move as few signals as possible. Each one moved is a change in firmware 5.0 and a line in the service manual. |   |   |   |   |
| 4. I will code firmware 5.0 directly from the pin table in the layout test record. Please give every pin, not only the ones that changed. |   |   |   |   |
