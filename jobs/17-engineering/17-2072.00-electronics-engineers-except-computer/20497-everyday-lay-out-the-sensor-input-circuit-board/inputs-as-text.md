# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BOM-0417\_revA.xlsx

[Open the file](inputs/BOM-0417_revA.xlsx) · Excel workbook, 7 KB

**Sheet: BOM-0417**

| BOM-0417 Rev A    4-Channel Isolated Sensor Input |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Poso Creek Sorting Equipment, Inc.    Schematic SCH-0417 Rev A    Prepared E. Murray 07/08/2026    Qty per board |   |   |   |   |   |   |   |   |   |
| Item | Qty | Ref Des | Value | Description | Manufacturer | Mfr Part No. | Footprint | Mount | Stock No. |
| 1 | 1 | C1 | 10uF 50V | Cap, ceramic X7R, 10 uF 50 V, 1210 | Murata | GRM32ER71H106KA12L | C\_1210\_3225Metric | SMT | 20-12341 |
| 2 | 1 | C2 | 100nF 100V | Cap, ceramic X7R, 100 nF 100 V, 0805 | Murata | GRM21BR72A104KAC4L | C\_0805\_2012Metric | SMT | 20-12980 |
| 3 | 4 | C3, C4, C5, C6 | 10nF 50V | Cap, ceramic X7R, 10 nF 50 V, 0805 | KEMET | C0805C103K5RACTU | C\_0805\_2012Metric | SMT | 20-12164 |
| 4 | 1 | C7 | 100nF 50V | Cap, ceramic X7R, 100 nF 50 V, 0805 | KEMET | C0805C104K5RACTU | C\_0805\_2012Metric | SMT | 20-12414 |
| 5 | 1 | C8 | 10uF 16V | Cap, ceramic X5R, 10 uF 16 V, 0805 | Murata | GRM21BR61C106KE15L | C\_0805\_2012Metric | SMT | 20-12676 |
| 6 | 1 | D1 | SMBJ28A | TVS, 28 V standoff, unidirectional, SMB | Diodes Inc | SMBJ28A-13-F | D\_SMB | SMT | 20-31059 |
| 7 | 1 | D2 | B260A | Schottky, 60 V 2 A, SMA | Diodes Inc | B260A-13-F | D\_SMA | SMT | 20-31084 |
| 8 | 4 | D3, D4, D5, D6 | 1N4148W | Switching diode, SOD-123 | Diodes Inc | 1N4148W-7-F | D\_SOD-123 | SMT | 20-31850 |
| 9 | 1 | F1 | 1A | Fuse, 1 A, 125 V, fast, NANO2 SMD | Littelfuse | 0451001.MRL | Fuse\_2410\_NANO2 | SMT | 20-40558 |
| 10 | 1 | J1 | TB 2-POS | Terminal block, 2-pos, 5.08 mm, MKDS 1,5/2-5,08 | Phoenix Contact | 1715721 | TerminalBlock\_5.08mm\_1x02 | TH | 20-52106 |
| 11 | 4 | J2, J3, J4, J5 | TB 3-POS | Terminal block, 3-pos, 5.08 mm, MKDS 1,5/3-5,08 | Phoenix Contact | 1715734 | TerminalBlock\_5.08mm\_1x03 | TH | 20-52384 |
| 12 | 1 | J6 | HDR 2x5 | Box header, 2x5, 2.54 mm, vertical | Wurth Elektronik | 61201021621 | IDC-Header\_2x05\_P2.54mm\_Vertical | TH | 20-52606 |
| 13 | 5 | LED1, LED2, LED3, LED4, LED5 | GREEN | LED, green, 0805 | Lite-On | LTST-C171GKT | LED\_0805\_2012Metric | SMT | 20-35069 |
| 14 | 4 | R1, R2, R3, R4 | 3.3k | Res, 3.3 k, 1%, 1/4 W, 1206 | Yageo | RC1206FR-073K3L | R\_1206\_3216Metric | SMT | 20-11941 |
| 15 | 8 | R5, R6, R7, R8, R9, R10, R11, R12 | 4.7k | Res, 4.7 k, 1%, 1/8 W, 0805 | Yageo | RC0805FR-074K7L | R\_0805\_2012Metric | SMT | 20-11529 |
| 16 | 4 | R13, R14, R15, R16 | 100R | Res, 100 ohm, 1%, 1/8 W, 0805 | Yageo | RC0805FR-07100RL | R\_0805\_2012Metric | SMT | 20-11229 |
| 17 | 1 | R17 | 10k | Res, 10 k, 1%, 1/4 W, 1206 | Yageo | RC1206FR-0710KL | R\_1206\_3216Metric | SMT | 20-11048 |
| 18 | 1 | U1 | LTV-847 | Optocoupler, quad, transistor output, DIP-16 | Lite-On | LTV-847 | DIP-16\_W7.62mm | TH | 20-61098 |
| 19 | 1 | U2 | SN74HC14D | Hex Schmitt inverter, SOIC-14 | Texas Instruments | SN74HC14DR | SOIC-14\_3.9x8.7mm\_P1.27mm | SMT | 20-61454 |
|   | 45 | Total placements |   |   |   |   |   |   |   |
|   |   | H1-H4 are mounting holes, no part. |   |   |   |   |   |   |   |

## ED-012\_revD\_PCB\_layout\_standard.pdf

[Open the file](inputs/ED-012_revD_PCB_layout_standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ED-012  PCB Layout and Release Standard
Rev D   02/17/2026
Poso Creek Sorting Equipment, Inc.   Electronics Engineering   Owner: K. Cunningham
Page 1
ED-012 Rev D
1. Scope
Applies to all in-house two-layer control and interface boards. The limits are set by our own assembly bench and by the
standard (no-extra-charge) process at Cal-Mesa Circuits, our usual board supplier.
2. Geometry limits
Item
Minimum
Notes
Track width, signal
0.20 mm
0.25 mm or wider preferred
Clearance, same side of barrier
0.20 mm
0.25 mm on 24 V nets
Pour to other nets
0.30 mm
Via, pad / finished hole
0.60 / 0.30 mm
One via size per board. Tented both sides.
Copper to board edge
0.50 mm
Pours included
Hole edge to hole edge
0.25 mm
Screw head / standoff area
per mechanical drawing
No copper, no parts, both sides
3. Power and ground
3.1  24 V supply runs between the input connector, fuse, series diode and sensor connectors: 1.5 mm or wider, or a pour.
The 0 V return is a pour.
3.2  Branches to a TVS or bulk capacitor: 1.0 mm or wider, or a pour. Branches to small bypass capacitors, indicators
and bleed resistors: 0.3 mm or wider. Necking down at a pad is fine.
3.3  3.3 V: 0.5 mm or wider. Narrow to the pad width at IC pins.
3.4  Use a ground pour on the bottom on each side of the barrier, with each pour on its own net. Top pours are optional.
Thermal relief on through-hole pads; solid connection at vias. No unconnected copper islands.
3.5  Logic IC bypass capacitor within 3 mm of the supply pin, pad to pad, on the same side as the IC, with its own ground
via.
4. Isolation (24 V field to logic)
4.1  5.0 mm minimum between any field-side copper and any logic-side copper, on both layers and through the board:
pads, tracks, vias and pours. Only the isolating part may sit across the gap.
4.2  Mark the gap on the top silkscreen with a line and the words FIELD and LOGIC on the proper sides.
5. Placement
5.1  All parts on the top side. No courtyard overlaps. Parts marked locked in the board file stay where they are.
5.2  Keep repeated channels in the same arrangement and the same order as their connectors where space allows. It
makes bench troubleshooting much quicker.
6. Silkscreen and mask
6.1  Text 1.0 mm high, 0.15 mm stroke, minimum. Nothing printed on pads or over holes. Every reference designator
readable with the parts fitted, except where a part is too close to its neighbor to allow it.
6.2  Pin 1 on every IC and connector, cathode on every diode and LED.
6.3  Every field terminal labeled with its function, and every indicator labeled.
6.4  Board number, revision and company name on the top side.
6.5  Mask opening 0.05 mm per side larger than the pad.

--- page 2 of 2 ---
ED-012  PCB Layout and Release Standard
Rev D   02/17/2026
Poso Creek Sorting Equipment, Inc.   Electronics Engineering   Owner: K. Cunningham
Page 2
ED-012 Rev D
7. Standard fabrication callout
Item
Callout
Material
FR-4, Tg 150 C minimum, UL 94V-0
Layers / finished thickness
2 / 1.6 mm +/-10%
Copper
1 oz (35 um) finished, both sides
Finish
Lead-free HASL
Mask / legend
Green LPI both sides / white, top side only
Hole tolerance
Plated +/-0.08 mm, non-plated +/-0.05 mm. Sizes are finished sizes.
Acceptance
IPC-A-600 Class 2, 100% electrical test
8. Release package
8.1  Three items: the finished board file, one fabrication ZIP and one PDF of prints. nnnn is the board number and R the
revision.
File
Contents
PCB-nnnn.kicad_pcb
Routed board, pours filled
PCB-nnnn-R_fab.zip
Gerber RS-274X, metric: -F_Cu.gtl, -B_Cu.gbl, -F_Mask.gts, -B_Mask.gbs, -F_Paste.gtp,
-F_Silkscreen.gto, -Edge_Cuts.gm1
Excellon drill, metric: -PTH.drl, -NPTH.drl
All files start PCB-nnnn and share one origin, the lower left corner of the board.
PCB-nnnn-R_prints.pdf
Sheet 1: fabrication drawing with outline dimensions, drill table with counts and the section
7 callout.
Sheet 2: top assembly with reference designators, pin 1 and cathode marks.
Sheet 3: top copper. Sheet 4: bottom copper, viewed from the top.
8.2  Run the design rule check and the netlist check on the final file before plotting. Zero unrouted nets.
```

## MECH-2291\_revB.dxf

[Open the file](inputs/MECH-2291_revB.dxf) · CAD drawing (DXF), 87 KB

```
Drawing with 161 objects on the layers 0, Defpoints, OUTLINE, HOLES, CONNECTORS, CENTER, WINDOW, DIM, TEXT, BORDER
Text in the drawing:
H1
H2
H3
H4
J1
J2
J3
J4
J5
J6
LID WINDOW  (LED1 THRU LED5)
POSITION TABLE (FROM LOWER LEFT CORNER, TOP VIEW, MM)
ITEM
X
Y
NOTE
H1
5.00
70.00
3.2 DIA NPTH, M3
H2
105.00
70.00
3.2 DIA NPTH, M3
H3
5.00
5.00
3.2 DIA NPTH, M3
H4
105.00
5.00
3.2 DIA NPTH, M3
J1 PIN 1
14.00
6.00
WIRE ENTRY TO LOWER EDGE, PIN 1 LEFT
J2 PIN 1
28.00
6.00
WIRE ENTRY TO LOWER EDGE, PIN 1 LEFT
J3 PIN 1
46.00
6.00
WIRE ENTRY TO LOWER EDGE, PIN 1 LEFT
J4 PIN 1
64.00
6.00
WIRE ENTRY TO LOWER EDGE, PIN 1 LEFT
J5 PIN 1
82.00
6.00
WIRE ENTRY TO LOWER EDGE, PIN 1 LEFT
J6 PIN 1
54.92
65.46
PIN 2 ABOVE PIN 1, ODD ROW INBOARD
WINDOW
17.00 TO 91.00
26.00 TO 32.00
LID OPENING
NOTES
1. BOARD IS VIEWED FROM THE COMPONENT SIDE. DIMENSIONS IN MM.
2. OUTLINE, HOLES AND J1-J6 ARE FIXED BY THE ENCLOSURE.
3. OUTLINE +/-0.15, HOLES AND CONNECTORS +/-0.10.
4. DASHED CIRCLES AT H1-H4 ARE THE 7.0 DIA SCREW HEAD AND STANDOFF AREA,
    BOTH SIDES. KEEP CLEAR OF PARTS AND COPPER.
5. ALL FIVE LEDS SHOW THROUGH THE WINDOW, LEFT TO RIGHT: PWR, IN1, IN2, IN3, IN4.
6. LID CLEARANCE OVER BOARD 18 MM. NO PARTS ON THE BOTTOM SIDE.
POSO CREEK SORTING EQUIPMENT, INC.   BAKERSFIELD, CA
BOARD MECHANICAL, 4-CH SENSOR INPUT
MECH-2291
DRAWN A. ELLIS  06/24/2026   SCALE 1:1
REV B
```

## PCB-0417.kicad\_pcb

[Open the file](inputs/PCB-0417.kicad_pcb) · KICAD_PCB file, 185 KB

```
(kicad_pcb
	(version 20240108)
	(generator "pcbnew")
	(generator_version "8.0")
	(general
		(thickness 1.6)
		(legacy_teardrops no)
	)
	(paper "A3")
	(title_block
		(title "4-CH ISOLATED SENSOR INPUT")
		(date "2026-07-13")
		(rev "A")
		(company "Poso Creek Sorting Equipment, Inc.")
		(comment 1 "PCB-0417")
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
		(aux_axis_origin 100 135)
		(grid_origin 100 135)
		(pcbplotparams
			(layerselection 0x00010fc_ffffffff)
			(plot_on_all_layers_selection 0x0000000_00000000)
			(disableapertmacros no)
			(usegerberextensions yes)
			(usegerberattributes yes)
			(usegerberadvancedattributes yes)
			(creategerberjobfile no)
			(svgprecision 4)
			(plotframeref no)
			(viasonmask no)
			(mode 1)
			(useauxorigin yes)
			(hpglpennumber 1)
			(hpglpenspeed 20)
			(hpglpendiameter 15.000000)
			(pdf_front_fp_property_popups yes)
			(pdf_back_fp_property_popups yes)
			(dxfpolygonmode yes)
			(dxfimperialunits yes)
			(dxfusepcbnewfont yes)
			(psnegative no)
			(psa4output no)
			(plotreference yes)
			(plotvalue no)
			(plotfptext yes)
			(plotinvisibletext no)
			(sketchpadsonfab no)
			(subtractmaskfromsilk yes)
			(outputformat 1)
			(mirror no)
			(drillshape 0)
			(scaleselection 1)
			(outputdirectory "")
		)
	)
	(net 0 "")
	(net 1 "+24V_IN")
	(net 2 "+24V_FUSED")
	(net 3 "+24V_S")
	(net 4 "0V_F")
	(net 5 "PWR_LED")
	(net 6 "+3V3")
	(net 7 "GND")
	(net 8 "DI1")
	(net 9 "DI2")
	(net 10 "DI3")
	(net 11 "DI4")
	(net 12 "INA1")
	(net 13 "INA2")
	(net 14 "INA3")
	(net 15 "INA4")
	(net 16 "OC1")
	(net 17 "OC2")
	(net 18 "OC3")
	(net 19 "OC4")
	(net 20 "OPTO1")
	(net 21 "OPTO2")
	(net 22 "OPTO3")
	(net 23 "OPTO4")
	(net 24 "SIG1")
	(net 25 "SIG2")
	(net 26 "SIG3")
	(net 27 "SIG4")
	(net 28 "Y1")
	(net 29 "Y2")
	(net 30 "Y3")
	(net 31 "Y4")
	(net 32 "unconnected-(U2-5Y-Pad10)")
	(net 33 "unconnected-(U2-6Y-Pad12)")
	(footprint "PCS:C_1210_3225Metric"
		(layer "F.Cu")
		(uuid "cf9f194a-cd22-45df-98f5-f88eee58ad6a")
		(at 255 64)
		(descr "Cap, ceramic X7R, 10 uF 50 V, 1210")
		(property "Reference" "C1"
			(at 0 -2.5 0)
			(layer "F.SilkS")
			(uuid "be8f29a2-0a3f-47b8-9477-f374b9194bd4")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10uF 50V"
			(at 0 2.5 0)
			(layer "F.Fab")
			(uuid "e7419dac-a9a3-412f-8934-8b2e634e0331")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_1210_3225Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "a73d4546-01a1-44f1-9980-426d0bba88bf")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "6340eb31-c4ba-478c-8015-29f976528f05")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 10 uF 50 V, 1210"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "62eaf842-5169-4eea-87ef-d163141e4d7d")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "GRM32ER71H106KA12L"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "5a41b583-14f1-49ff-8344-47e70154e793")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.65 -1.36)
			(end 0.65 -1.36)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "6b3b0695-5517-4a17-82c6-dedb41259f33")
		)
		(fp_line
			(start -0.65 1.36)
			(end 0.65 1.36)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "7ed30cbb-7852-4a2a-9b5d-441fe7c9b42c")
		)
		(fp_line
			(start -2.3 -1.6)
			(end 2.3 -1.6)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "6895a843-9412-4317-9b51-23cf06c24052")
		)
		(fp_line
			(start 2.3 -1.6)
			(end 2.3 1.6)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "d151de6b-1c6d-44c1-ba82-8245b3df0c35")
		)
		(fp_line
			(start 2.3 1.6)
			(end -2.3 1.6)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "4043d83a-6ee9-4596-9240-67ff832487b9")
		)
		(fp_line
			(start -2.3 1.6)
			(end -2.3 -1.6)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "204a08e3-25d3-4402-9da2-73f5b75c20d9")
		)
		(fp_line
			(start -1.6 -1.25)
			(end 1.6 -1.25)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "6c53f831-8609-4cae-bac9-1b7d6ae744ab")
		)
		(fp_line
			(start 1.6 -1.25)
			(end 1.6 1.25)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "a7de88ba-4780-47e2-9a92-8fbaebbfe715")
		)
		(fp_line
			(start 1.6 1.25)
			(end -1.6 1.25)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "5399f89f-d523-452c-a255-f38f5b5d926a")
		)
		(fp_line
			(start -1.6 1.25)
			(end -1.6 -1.25)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "57eabc1d-fd40-4b92-a8dd-cdda48f5bd06")
		)
		(pad "1" smd roundrect
			(at -1.475 0)
			(size 1.15 2.7)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.2174)
			(net 3 "+24V_S")
			(pintype "passive")
			(uuid "99bdc0d1-d43d-42a9-97ee-56f6312880d0")
		)
		(pad "2" smd roundrect
			(at 1.475 0)
			(size 1.15 2.7)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.2174)
			(net 4 "0V_F")
			(pintype "passive")
			(uuid "847652d0-d0e0-493b-a76b-60cf07e93917")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "663e0ef5-8240-4092-9fe8-26d5bcf69e7b")
		(at 266 64)
		(descr "Cap, ceramic X7R, 100 nF 100 V, 0805")
		(property "Reference" "C2"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "7f9c552e-073e-4df3-ab1f-3d8343fef2dc")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "100nF 100V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "a8c1adf1-ae3b-44c6-b739-ca6e5f7acb3a")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "454ace4b-55e7-4b5c-96fa-fa9735a75a08")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "f6435984-fc3a-4753-ae25-56c6e2767432")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 100 nF 100 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "ba2fef05-e44b-4e2e-be6a-2b61b03cdc2b")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "GRM21BR72A104KAC4L"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "08485bc8-5032-40e1-bbbc-fc26be8259a2")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "9c983eb1-adc9-4a94-85d0-a34319ebe0ec")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "63d77f7e-fa27-4c52-bbd0-1a694ca98a6e")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "34295665-0ceb-4a29-9dd2-02d468527867")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "a288b7f9-75b2-489a-9e32-6300afa00e18")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "a1ffb910-12e8-4a32-ab22-140ae0198d18")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "76835e31-565d-467d-9496-352f448c2707")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "88bee7fc-3a8d-48cb-b287-1449664a2b4b")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "eadf2f9e-2e79-4f59-bba0-7bff2be8aa11")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ce6f1046-136c-40e7-8bd3-81739b672276")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "9c230b5c-120c-4d4d-a356-52286a27522b")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 3 "+24V_S")
			(pintype "passive")
			(uuid "b6d9a461-463f-46b4-bd73-376536dd8a9f")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 4 "0V_F")
			(pintype "passive")
			(uuid "7fa793f5-6016-427b-b50b-7be0739a2a36")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "7606c261-5fae-4165-88a5-a437eedc27a3")
		(at 277 71)
		(descr "Cap, ceramic X7R, 10 nF 50 V, 0805")
		(property "Reference" "C3"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "c5618481-c4ef-4692-8615-95618541b7a3")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10nF 50V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "23a00e69-7f56-4029-9a89-3598810641d2")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "ef55ca86-8f81-491d-95c9-1ef6dbfa37d7")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "97619452-6b4e-46b0-b839-7f080b0b1738")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 10 nF 50 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "5f199f80-0b92-4069-8b98-7b7f53976d3f")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "C0805C103K5RACTU"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "430e3b50-a48c-4ed5-8e6b-7ee196c28f8c")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "1317e163-718b-4429-b0cc-113d3562301f")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "f9817eac-3e75-4e44-9d35-a2800e7c8fad")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "439e841b-a64b-4592-b5e2-6da3896ed8b7")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1e09baf2-1827-4d0e-aa50-64e8c6d522a7")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "666ca750-6090-455b-a7c9-da6636caa9cd")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "f14268ff-4870-4084-9390-e55918e4e59a")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "bf9a42a8-1d10-486b-968a-79c12aa9a816")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "c92fbaa0-01e5-4d3e-8eb3-dfe5ded47694")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ef353f36-c300-4a8a-a49b-a8ac5dbbd3b7")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "5a7c6fe7-e823-4739-8e37-8f7bf097a273")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 16 "OC1")
			(pintype "passive")
			(uuid "ebc10589-e94a-4bc4-9584-6f4a38fec8ae")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "f2f60d56-350d-4685-aeaa-bc54b5ce98a8")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "b3ee6789-46cb-443b-a27e-484e64b47102")
		(at 277 78)
		(descr "Cap, ceramic X7R, 10 nF 50 V, 0805")
		(property "Reference" "C4"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "289dfd09-0fb7-4742-8918-a24295b56e47")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10nF 50V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "7da98a53-46ca-4369-a3ee-5853ee86644d")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "0a104262-1f23-42f3-be4a-ae2b9714b65d")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "64b11127-b627-47f2-9feb-c6dbb5e572cb")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 10 nF 50 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "5fd3fe80-80e5-46bf-9c06-05e101ac77ef")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "C0805C103K5RACTU"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "7071c283-9c8f-419f-a5ab-6c4870e0df8f")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "cee5c5fb-9c4e-4fbc-a84d-8e78e021240b")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "53b44fd1-b1f1-491d-ae29-d74129c1d1da")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "9fc06cda-d140-405c-87fe-4bd90f93d72e")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "281a1bbe-b4b2-40ff-b0d7-669950a3fd14")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "039fc210-146b-48f0-900b-dfd39af34769")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "bbbe7517-83e3-41b6-a854-d2dec292ab1d")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "42a92845-e384-4537-b100-220d05605629")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "45cbc062-0c6b-4e31-ab6f-58a81c734d31")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "de0b199f-ed02-4f5a-b2f3-80b8d78fecb4")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "461a09a9-1b5a-42f5-b542-512be710b13e")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 17 "OC2")
			(pintype "passive")
			(uuid "cf16f091-7877-48aa-85bb-df1aebb43665")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "115912f4-dfc9-4465-9f9c-f6ffda2d5455")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "3c162293-43a8-4565-9a06-08ab42e8fbba")
		(at 277 85)
		(descr "Cap, ceramic X7R, 10 nF 50 V, 0805")
		(property "Reference" "C5"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "1954e990-7e0c-48ab-a0ff-7010d3cc62bc")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10nF 50V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "aa0217b1-57f5-4877-a532-4f20efd5ece2")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "af78563b-5dc1-4356-b0ae-5659f5406847")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "7b552729-2709-4962-a40d-20142f1de320")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 10 nF 50 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "0ea3578c-6e34-49ec-9377-dd5f33acdeb6")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "C0805C103K5RACTU"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "75c40266-3280-411e-ac4d-a525814eb069")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "bf221e14-cab0-40b2-b27b-122777770cb9")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "f280e74a-13f5-486d-990b-4ffac2b886b4")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "e0fc5580-b1b4-41d6-916a-523e00a2483d")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "8fca390f-35d8-4940-a922-cbc5de255c86")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "aa31de61-2c1b-4c67-a719-672acb320b0b")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "343e882b-bd6b-484c-95b0-9a83c3259cce")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "aacbdcfa-f2bb-47a1-bb95-f9c71e5a6fe8")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "0e1e6125-1370-47bc-8c7b-24975de2c856")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "11dcbfee-6a7f-4d54-bdd8-dbeddf4174ce")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "a335dccb-871e-4d02-8b80-d49bb210728e")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 18 "OC3")
			(pintype "passive")
			(uuid "77bd5041-2d2b-4a64-b06b-4f9e7c5bbcb5")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "4493b328-0661-46b0-a873-ae7dfb60aa3d")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "31b51674-a05b-4cb1-8ead-7b6202527129")
		(at 277 92)
		(descr "Cap, ceramic X7R, 10 nF 50 V, 0805")
		(property "Reference" "C6"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "2b8faf60-e9ad-4536-a3d3-7bb6624436cd")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10nF 50V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "e3b79640-0108-49ca-a136-df73465370a9")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "6900214b-ebe3-41fe-b9d7-9db268612bd6")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "ab1c5c06-a170-4a03-81a9-5d2ed23ee6fd")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 10 nF 50 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "81008dd6-eef5-47b9-b08d-a4f3bf8479b8")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "C0805C103K5RACTU"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "5aafe1ac-d3b9-4d68-ac56-d4e8a00b249f")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "832e30a9-26f7-4a7b-bd1e-b7aef0dc9ad2")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "f08baff2-9ffb-41f6-8c45-8108a83e52f2")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "09542fad-847c-40e9-be1c-f0926c1f4a43")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "30c13dbf-9dcc-4f17-a909-0905da9478fa")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "91f3c0ff-541b-4555-b28b-f6a6de73e9e9")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "ddb2af82-c85c-4e01-937a-a3817d6602dc")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ff82d759-da05-480e-98ba-193d27628af8")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "8ab0e155-4ce5-4197-a769-5b6d94995cc3")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "bf9d6ca6-68d4-49ff-819a-a0748316f946")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "a90bf7d7-049d-4435-8bb3-9fb76dbd72ca")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 19 "OC4")
			(pintype "passive")
			(uuid "06c4f728-d2b6-48f1-8ca2-195237ecb7f2")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "0f459a14-777b-47e6-bc18-8d1cae3f8312")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "6d9775ab-4c29-47c3-8d07-0a53ae95822c")
		(at 222 99)
		(descr "Cap, ceramic X7R, 100 nF 50 V, 0805")
		(property "Reference" "C7"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "0a65eca7-5bd5-4b98-9c60-2d3651d8685a")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "100nF 50V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "4bfe7098-ca08-47c5-9f76-d64d51941358")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "88bc38ac-2d98-4438-b8e1-1d9d3f4780c5")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "9563d543-4628-459f-9b32-0ab9166c04ab")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X7R, 100 nF 50 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "209a5717-b3c4-4379-a40e-550a27538d8d")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "C0805C104K5RACTU"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "9bd65bbb-1d61-4e23-8a71-ceccf5b4c644")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "8e99fe26-9a48-4c32-b877-7fc42ba4a58a")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "336c72bb-c69e-4ae6-9200-20cd9248bc40")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "3fea7e91-0371-40fd-b9e4-4d02cab954fd")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "bd6a8eda-db5c-4265-a4b4-71399be007c8")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "62392c18-a356-43e0-adab-64744f7ab0d4")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "6b0c4813-4691-4bd1-b5f4-44b97651c9a4")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ea2b5c46-c1f3-4cc9-866a-e973487317b9")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "35c4e88e-9fea-4d02-bd08-023b941d0d42")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "72d61a43-a79f-4fa8-a08e-a33a0458ba76")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "cd7c1270-8fd0-41f7-891b-ea34f16a0ceb")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 6 "+3V3")
			(pintype "passive")
			(uuid "126caf3e-0f9a-4ab9-babd-967ca2c0b1b9")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "e7a04efd-4be9-4683-ab9c-5cf9f5b50c0d")
		)
	)
	(footprint "PCS:C_0805_2012Metric"
		(layer "F.Cu")
		(uuid "b408db64-7426-4cad-9ec0-b2554f92e5a5")
		(at 233 99)
		(descr "Cap, ceramic X5R, 10 uF 16 V, 0805")
		(property "Reference" "C8"
			(at 0 -1.88 0)
			(layer "F.SilkS")
			(uuid "b6b6403c-9bcc-4294-8f55-ef4e9cdabda1")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "10uF 16V"
			(at 0 1.88 0)
			(layer "F.Fab")
			(uuid "73e869f1-731c-4a07-a390-7a21162ee40f")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:C_0805_2012Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "81c867b1-93a7-41d0-8a67-4add48047cba")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "4b77d882-84fd-4b70-a166-7541643a0823")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Cap, ceramic X5R, 10 uF 16 V, 0805"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "41bb80f2-a726-4662-b080-8734baf6077c")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "GRM21BR61C106KE15L"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "b8bc2233-adc8-4cd5-a958-2a8b25f04c89")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.2 -0.735)
			(end 0.2 -0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "43de7cbe-8d1d-4369-a3be-daef3642a6b7")
		)
		(fp_line
			(start -0.2 0.735)
			(end 0.2 0.735)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "9db473b0-7712-4ea1-82f4-ca7a7fc1a01c")
		)
		(fp_line
			(start -1.7 -0.98)
			(end 1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "a699879d-5fd2-471c-a4ea-a9177d75d697")
		)
		(fp_line
			(start 1.7 -0.98)
			(end 1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "e7af1a99-02f9-4253-b2a2-27ebabb30897")
		)
		(fp_line
			(start 1.7 0.98)
			(end -1.7 0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "41f03675-8a98-4b64-b8cf-6fb7392d2815")
		)
		(fp_line
			(start -1.7 0.98)
			(end -1.7 -0.98)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "98e65020-2f30-4657-9731-8efd513d4632")
		)
		(fp_line
			(start -1 -0.625)
			(end 1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ee8a5759-0f72-40aa-8caf-1167ff15527b")
		)
		(fp_line
			(start 1 -0.625)
			(end 1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "201f3212-2db3-4f71-aca0-f77e2e3d6ea7")
		)
		(fp_line
			(start 1 0.625)
			(end -1 0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "b0da3f8c-86fd-4154-be21-53a2cc00a427")
		)
		(fp_line
			(start -1 0.625)
			(end -1 -0.625)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "928dd82f-4eb3-4b82-bfb1-f0dc485797b0")
		)
		(pad "1" smd roundrect
			(at -0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 6 "+3V3")
			(pintype "passive")
			(uuid "db86070e-93b5-4c6d-9acd-70ad183cb69b")
		)
		(pad "2" smd roundrect
			(at 0.95 0)
			(size 1 1.45)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 7 "GND")
			(pintype "passive")
			(uuid "c2efc77f-369e-47d7-a565-e5010fb89b97")
		)
	)
	(footprint "PCS:D_SMB"
		(layer "F.Cu")
		(uuid "93233573-b430-4bc3-8475-1db91a0aa3e6")
		(at 244 64)
		(descr "TVS, 28 V standoff, unidirectional, SMB")
		(property "Reference" "D1"
			(at 0 -3.15 0)
			(layer "F.SilkS")
			(uuid "1eae2229-1fc4-41c3-803a-3853d98b9774")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "SMBJ28A"
			(at 0 3.15 0)
			(layer "F.Fab")
			(uuid "fbf8999e-2c74-4f5d-9f7c-57005d3b27bd")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:D_SMB"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "2807ae0d-ddfc-406e-8eea-a027105613bf")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "b1fb7927-ebe7-4567-8d1c-d7931b85983c")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "TVS, 28 V standoff, unidirectional, SMB"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "45c1bdd5-e748-424d-ba80-d8b6be1e6423")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "SMBJ28A-13-F"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "f8bfe9a2-42b5-4ddd-aab3-4749a4bef2a3")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -3.6 -2.2)
			(end -3.6 2.2)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "290ceaff-2115-4b6a-a733-c406b84048f6")
		)
		(fp_line
			(start -3.6 -2.2)
			(end 2.15 -2.2)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "0359bc66-cfac-44c2-91e9-a4ea797055bb")
		)
		(fp_line
			(start -3.6 2.2)
			(end 2.15 2.2)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "ab7766e1-6fad-4a6f-8f71-563bef6f3882")
		)
		(fp_line
			(start -3.65 -2.25)
			(end 3.65 -2.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "e918aa47-a395-4c23-94de-13f2d169b44f")
		)
		(fp_line
			(start 3.65 -2.25)
			(end 3.65 2.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1c4a7cb1-6ab0-44c2-b0d9-82057a12b335")
		)
		(fp_line
			(start 3.65 2.25)
			(end -3.65 2.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1eebdceb-110a-44eb-8b3f-540f40fc0604")
		)
		(fp_line
			(start -3.65 2.25)
			(end -3.65 -2.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "8a86fba5-4ea1-4ba2-ac4f-471c2646f0cf")
		)
		(fp_line
			(start -2.3 -2)
			(end 2.3 -2)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "e7a8efd1-94e8-4b55-b497-72e6f53cfd83")
		)
		(fp_line
			(start 2.3 -2)
			(end 2.3 2)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "c1581ef4-1d46-4885-91bb-d1b245fbe11b")
		)
		(fp_line
			(start 2.3 2)
			(end -2.3 2)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "82493112-cd15-47a1-b583-3b49eedf91e2")
		)
		(fp_line
			(start -2.3 2)
			(end -2.3 -2)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "76262769-1a4c-48d8-933e-924c8e38179a")
		)
		(pad "1" smd roundrect
			(at -2.15 0)
			(size 2.5 2.3)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.1087)
			(net 3 "+24V_S")
			(pinfunction "K")
			(pintype "passive")
			(uuid "bfa19c36-ae13-43a7-80e3-5981a1215e14")
		)
		(pad "2" smd roundrect
			(at 2.15 0)
			(size 2.5 2.3)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.1087)
			(net 4 "0V_F")
			(pinfunction "A")
			(pintype "passive")
			(uuid "764b0faa-567d-412d-a419-24fd315b9c49")
		)
	)
	(footprint "PCS:D_SMA"
		(layer "F.Cu")
		(uuid "995643a5-8053-4319-a305-2f4d0e806671")
		(at 233 64)
		(descr "Schottky, 60 V 2 A, SMA")
		(property "Reference" "D2"
			(at 0 -2.65 0)
			(layer "F.SilkS")
			(uuid "3a980484-f3f2-450d-a1f8-ea23f008a554")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "B260A"
			(at 0 2.65 0)
			(layer "F.Fab")
			(uuid "c161ed02-02a1-47c4-9a3d-fad996441ab7")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:D_SMA"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "0f4cde5b-4eb0-448a-bfe7-b6242d976e47")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "3f1576d7-2ef9-44e2-9373-9d0332089229")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Schottky, 60 V 2 A, SMA"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "f6689440-9d29-4ced-8c79-5088477ab317")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "B260A-13-F"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "f4808a65-300d-4f06-9a9f-0f1c6f37b889")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -3.45 -1.7)
			(end -3.45 1.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "4d9e0426-f84f-4230-a004-822ef659c6bc")
		)
		(fp_line
			(start -3.45 -1.7)
			(end 2 -1.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "1a711c2d-7aa3-4bcd-b446-76e7b5a29de7")
		)
		(fp_line
			(start -3.45 1.7)
			(end 2 1.7)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "9f4a5213-7dbf-43cb-a6ec-ce3fbd7a2e6e")
		)
		(fp_line
			(start -3.5 -1.75)
			(end 3.5 -1.75)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "47b18d37-2185-40b5-97c3-1fb6b33e2f0a")
		)
		(fp_line
			(start 3.5 -1.75)
			(end 3.5 1.75)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "f8963679-5c88-43be-a96e-e58317ae8668")
		)
		(fp_line
			(start 3.5 1.75)
			(end -3.5 1.75)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "0d6e90af-0a74-4026-82cf-f106ee3389b5")
		)
		(fp_line
			(start -3.5 1.75)
			(end -3.5 -1.75)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "5b3132a3-4afe-4c2d-a971-5296452ffa3d")
		)
		(fp_line
			(start -2.3 -1.5)
			(end 2.3 -1.5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "982d04a8-5cd8-40b7-807e-fc5daeedaf43")
		)
		(fp_line
			(start 2.3 -1.5)
			(end 2.3 1.5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "28d64b59-9081-4087-848e-5a550d90d393")
		)
		(fp_line
			(start 2.3 1.5)
			(end -2.3 1.5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "9f968b79-3fe7-4275-82ec-42d0b24c2034")
		)
		(fp_line
			(start -2.3 1.5)
			(end -2.3 -1.5)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "ba57860a-2057-4dd4-bc1b-ad95789ec23b")
		)
		(pad "1" smd roundrect
			(at -2 0)
			(size 2.5 1.8)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.1389)
			(net 3 "+24V_S")
			(pinfunction "K")
			(pintype "passive")
			(uuid "ab233c8e-890d-45c2-9922-bdbbc57ff1f0")
		)
		(pad "2" smd roundrect
			(at 2 0)
			(size 2.5 1.8)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.1389)
			(net 2 "+24V_FUSED")
			(pinfunction "A")
			(pintype "passive")
			(uuid "87f79ea4-c1b7-4b9f-afb1-92ec8149fcf7")
		)
	)
	(footprint "PCS:D_SOD-123"
		(layer "F.Cu")
		(uuid "5de283e2-41c3-4450-9c58-5bc27728021a")
		(at 244 71)
		(descr "Switching diode, SOD-123")
		(property "Reference" "D3"
			(at 0 -2.05 0)
			(layer "F.SilkS")
			(uuid "c1532a73-4723-404c-88e4-daf6e89524f9")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Value" "1N4148W"
			(at 0 2.05 0)
			(layer "F.Fab")
			(uuid "88850910-dcf6-4a92-9b7c-6b1e8951b1c3")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Footprint" "PCS:D_SOD-123"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "ce8f025f-7898-455f-875e-40a1320ca9ac")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "2a27c97a-b94c-414f-8343-20c08d58d696")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "Description" "Switching diode, SOD-123"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "39279291-d518-4566-be55-3accb2f6f736")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(property "MPN" "1N4148W-7-F"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "75501cf3-7954-42cd-acf0-93e1eeb9086a")
			(effects
				(font
					(size 1 1)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line

… (the rest is in the original file)
```

## PCB-0417.kicad\_pro

[Open the file](inputs/PCB-0417.kicad_pro) · KICAD_PRO file, 4 KB

```
{
  "board": {
    "design_settings": {
      "defaults": {
        "board_outline_line_width": 0.1,
        "copper_line_width": 0.2,
        "silk_line_width": 0.15,
        "silk_text_size_h": 1.0,
        "silk_text_size_v": 1.0,
        "silk_text_thickness": 0.15,
        "zones": {
          "min_clearance": 0.3
        }
      },
      "meta": {
        "version": 2
      },
      "rules": {
        "min_clearance": 0.2,
        "min_copper_edge_clearance": 0.5,
        "min_hole_clearance": 0.25,
        "min_hole_to_hole": 0.25,
        "min_resolved_spokes": 2,
        "min_silk_clearance": 0.0,
        "min_text_height": 1.0,
        "min_text_thickness": 0.15,
        "min_through_hole_diameter": 0.3,
        "min_track_width": 0.2,
        "min_via_annular_width": 0.15,
        "min_via_diameter": 0.6,
        "solder_mask_to_copper_clearance": 0.0,
        "use_height_for_length_calcs": true
      },
      "track_widths": [
        0.0,
        0.25,
        0.3,
        0.5,
        1.5
      ],
      "via_dimensions": [
        {
          "diameter": 0.0,
          "drill": 0.0
        },
        {
          "diameter": 0.6,
          "drill": 0.3
        }
      ]
    },
    "layer_presets": [],
    "viewports": []
  },
  "boards": [],
  "cvpcb": {
    "equivalence_files": []
  },
  "libraries": {
    "pinned_footprint_libs": [
      "PCS"
    ],
    "pinned_symbol_libs": [
      "PCS"
    ]
  },
  "meta": {
    "filename": "PCB-0417.kicad_pro",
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
        "clearance": 0.25,
        "diff_pair_gap": 0.25,
        "diff_pair_via_gap": 0.25,
        "diff_pair_width": 0.2,
        "line_style": 0,
        "microvia_diameter": 0.3,
        "microvia_drill": 0.1,
        "name": "POWER_24V",
        "pcb_color": "rgba(0, 0, 0, 0.000)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 1.5,
        "via_diameter": 0.6,
        "via_drill": 0.3,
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
        "name": "LOGIC_PWR",
        "pcb_color": "rgba(0, 0, 0, 0.000)",
        "schematic_color": "rgba(0, 0, 0, 0.000)",
        "track_width": 0.5,
        "via_diameter": 0.6,
        "via_drill": 0.3,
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
        "netclass": "POWER_24V",
        "pattern": "+24V_IN"
      },
      {
        "netclass": "POWER_24V",
        "pattern": "+24V_FUSED"
      },
      {
        "netclass": "POWER_24V",
        "pattern": "+24V_S"
      },
      {
        "netclass": "POWER_24V",
        "pattern": "0V_F"
      },
      {
        "netclass": "LOGIC_PWR",
        "pattern": "+3V3"
      },
      {
        "netclass": "LOGIC_PWR",
        "pattern": "GND"
      }
    ]
  },
  "pcbnew": {
    "last_paths": {
      "gencad": "",
      "idf": "",
      "netlist": "PCB-0417.net",
      "plot": "",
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

## PCB-0417.net

[Open the file](inputs/PCB-0417.net) · NET file, 19 KB

```
(export (version "E")
  (design
    (source "PCB-0417.kicad_sch")
    (date "2026-07-13T15:42:08-0700")
    (tool "Eeschema 8.0.4"))
  (components
    (comp (ref "C1")
      (value "10uF 50V")
      (footprint "PCS:C_1210_3225Metric")
      (description "Cap, ceramic X7R, 10 uF 50 V, 1210")
      (fields
        (field (name "MPN") "GRM32ER71H106KA12L")))
    (comp (ref "C2")
      (value "100nF 100V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 100 nF 100 V, 0805")
      (fields
        (field (name "MPN") "GRM21BR72A104KAC4L")))
    (comp (ref "C3")
      (value "10nF 50V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 10 nF 50 V, 0805")
      (fields
        (field (name "MPN") "C0805C103K5RACTU")))
    (comp (ref "C4")
      (value "10nF 50V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 10 nF 50 V, 0805")
      (fields
        (field (name "MPN") "C0805C103K5RACTU")))
    (comp (ref "C5")
      (value "10nF 50V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 10 nF 50 V, 0805")
      (fields
        (field (name "MPN") "C0805C103K5RACTU")))
    (comp (ref "C6")
      (value "10nF 50V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 10 nF 50 V, 0805")
      (fields
        (field (name "MPN") "C0805C103K5RACTU")))
    (comp (ref "C7")
      (value "100nF 50V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X7R, 100 nF 50 V, 0805")
      (fields
        (field (name "MPN") "C0805C104K5RACTU")))
    (comp (ref "C8")
      (value "10uF 16V")
      (footprint "PCS:C_0805_2012Metric")
      (description "Cap, ceramic X5R, 10 uF 16 V, 0805")
      (fields
        (field (name "MPN") "GRM21BR61C106KE15L")))
    (comp (ref "D1")
      (value "SMBJ28A")
      (footprint "PCS:D_SMB")
      (description "TVS, 28 V standoff, unidirectional, SMB")
      (fields
        (field (name "MPN") "SMBJ28A-13-F")))
    (comp (ref "D2")
      (value "B260A")
      (footprint "PCS:D_SMA")
      (description "Schottky, 60 V 2 A, SMA")
      (fields
        (field (name "MPN") "B260A-13-F")))
    (comp (ref "D3")
      (value "1N4148W")
      (footprint "PCS:D_SOD-123")
      (description "Switching diode, SOD-123")
      (fields
        (field (name "MPN") "1N4148W-7-F")))
    (comp (ref "D4")
      (value "1N4148W")
      (footprint "PCS:D_SOD-123")
      (description "Switching diode, SOD-123")
      (fields
        (field (name "MPN") "1N4148W-7-F")))
    (comp (ref "D5")
      (value "1N4148W")
      (footprint "PCS:D_SOD-123")
      (description "Switching diode, SOD-123")
      (fields
        (field (name "MPN") "1N4148W-7-F")))
    (comp (ref "D6")
      (value "1N4148W")
      (footprint "PCS:D_SOD-123")
      (description "Switching diode, SOD-123")
      (fields
        (field (name "MPN") "1N4148W-7-F")))
    (comp (ref "F1")
      (value "1A")
      (footprint "PCS:Fuse_2410_NANO2")
      (description "Fuse, 1 A, 125 V, fast, NANO2 SMD")
      (fields
        (field (name "MPN") "0451001.MRL")))
    (comp (ref "H1")
      (value "M3")
      (footprint "PCS:MountingHole_3.2mm_M3")
      (description "Mounting hole, 3.2 mm, non-plated")
      (fields
        (field (name "MPN") "")))
    (comp (ref "H2")
      (value "M3")
      (footprint "PCS:MountingHole_3.2mm_M3")
      (description "Mounting hole, 3.2 mm, non-plated")
      (fields
        (field (name "MPN") "")))
    (comp (ref "H3")
      (value "M3")
      (footprint "PCS:MountingHole_3.2mm_M3")
      (description "Mounting hole, 3.2 mm, non-plated")
      (fields
        (field (name "MPN") "")))
    (comp (ref "H4")
      (value "M3")
      (footprint "PCS:MountingHole_3.2mm_M3")
      (description "Mounting hole, 3.2 mm, non-plated")
      (fields
        (field (name "MPN") "")))
    (comp (ref "J1")
      (value "24V IN")
      (footprint "PCS:TerminalBlock_5.08mm_1x02")
      (description "Terminal block, 2-pos, 5.08 mm, MKDS 1,5/2-5,08")
      (fields
        (field (name "MPN") "1715721")))
    (comp (ref "J2")
      (value "SENSOR 1")
      (footprint "PCS:TerminalBlock_5.08mm_1x03")
      (description "Terminal block, 3-pos, 5.08 mm, MKDS 1,5/3-5,08")
      (fields
        (field (name "MPN") "1715734")))
    (comp (ref "J3")
      (value "SENSOR 2")
      (footprint "PCS:TerminalBlock_5.08mm_1x03")
      (description "Terminal block, 3-pos, 5.08 mm, MKDS 1,5/3-5,08")
      (fields
        (field (name "MPN") "1715734")))
    (comp (ref "J4")
      (value "SENSOR 3")
      (footprint "PCS:TerminalBlock_5.08mm_1x03")
      (description "Terminal block, 3-pos, 5.08 mm, MKDS 1,5/3-5,08")
      (fields
        (field (name "MPN") "1715734")))
    (comp (ref "J5")
      (value "SENSOR 4")
      (footprint "PCS:TerminalBlock_5.08mm_1x03")
      (description "Terminal block, 3-pos, 5.08 mm, MKDS 1,5/3-5,08")
      (fields
        (field (name "MPN") "1715734")))
    (comp (ref "J6")
      (value "TO CONTROLLER")
      (footprint "PCS:IDC-Header_2x05_P2.54mm_Vertical")
      (description "Box header, 2x5, 2.54 mm, vertical")
      (fields
        (field (name "MPN") "61201021621")))
    (comp (ref "LED1")
      (value "GREEN")
      (footprint "PCS:LED_0805_2012Metric")
      (description "LED, green, 0805")
      (fields
        (field (name "MPN") "LTST-C171GKT")))
    (comp (ref "LED2")
      (value "GREEN")
      (footprint "PCS:LED_0805_2012Metric")
      (description "LED, green, 0805")
      (fields
        (field (name "MPN") "LTST-C171GKT")))
    (comp (ref "LED3")
      (value "GREEN")
      (footprint "PCS:LED_0805_2012Metric")
      (description "LED, green, 0805")
      (fields
        (field (name "MPN") "LTST-C171GKT")))
    (comp (ref "LED4")
      (value "GREEN")
      (footprint "PCS:LED_0805_2012Metric")
      (description "LED, green, 0805")
      (fields
        (field (name "MPN") "LTST-C171GKT")))
    (comp (ref "LED5")
      (value "GREEN")
      (footprint "PCS:LED_0805_2012Metric")
      (description "LED, green, 0805")
      (fields
        (field (name "MPN") "LTST-C171GKT")))
    (comp (ref "R1")
      (value "3.3k")
      (footprint "PCS:R_1206_3216Metric")
      (description "Res, 3.3 k, 1%, 1/4 W, 1206")
      (fields
        (field (name "MPN") "RC1206FR-073K3L")))
    (comp (ref "R2")
      (value "3.3k")
      (footprint "PCS:R_1206_3216Metric")
      (description "Res, 3.3 k, 1%, 1/4 W, 1206")
      (fields
        (field (name "MPN") "RC1206FR-073K3L")))
    (comp (ref "R3")
      (value "3.3k")
      (footprint "PCS:R_1206_3216Metric")
      (description "Res, 3.3 k, 1%, 1/4 W, 1206")
      (fields
        (field (name "MPN") "RC1206FR-073K3L")))
    (comp (ref "R4")
      (value "3.3k")
      (footprint "PCS:R_1206_3216Metric")
      (description "Res, 3.3 k, 1%, 1/4 W, 1206")
      (fields
        (field (name "MPN") "RC1206FR-073K3L")))
    (comp (ref "R5")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R6")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R7")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R8")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R9")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R10")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R11")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R12")
      (value "4.7k")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 4.7 k, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-074K7L")))
    (comp (ref "R13")
      (value "100R")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 100 ohm, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-07100RL")))
    (comp (ref "R14")
      (value "100R")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 100 ohm, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-07100RL")))
    (comp (ref "R15")
      (value "100R")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 100 ohm, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-07100RL")))
    (comp (ref "R16")
      (value "100R")
      (footprint "PCS:R_0805_2012Metric")
      (description "Res, 100 ohm, 1%, 1/8 W, 0805")
      (fields
        (field (name "MPN") "RC0805FR-07100RL")))
    (comp (ref "R17")
      (value "10k")
      (footprint "PCS:R_1206_3216Metric")
      (description "Res, 10 k, 1%, 1/4 W, 1206")
      (fields
        (field (name "MPN") "RC1206FR-0710KL")))
    (comp (ref "U1")
      (value "LTV-847")
      (footprint "PCS:DIP-16_W7.62mm")
      (description "Optocoupler, quad, transistor output, DIP-16")
      (fields
        (field (name "MPN") "LTV-847")))
    (comp (ref "U2")
      (value "SN74HC14D")
      (footprint "PCS:SOIC-14_3.9x8.7mm_P1.27mm")
      (description "Hex Schmitt inverter, SOIC-14")
      (fields
        (field (name "MPN") "SN74HC14DR"))))
  (nets
    (net (code "1") (name "+24V_IN")
      (node (ref "F1") (pin "1") (pintype "passive"))
      (node (ref "J1") (pin "1") (pintype "passive")))
    (net (code "2") (name "+24V_FUSED")
      (node (ref "D2") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "F1") (pin "2") (pintype "passive")))
    (net (code "3") (name "+24V_S")
      (node (ref "C1") (pin "1") (pintype "passive"))
      (node (ref "C2") (pin "1") (pintype "passive"))
      (node (ref "D1") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "D2") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "J2") (pin "1") (pintype "passive"))
      (node (ref "J3") (pin "1") (pintype "passive"))
      (node (ref "J4") (pin "1") (pintype "passive"))
      (node (ref "J5") (pin "1") (pintype "passive"))
      (node (ref "R17") (pin "1") (pintype "passive")))
    (net (code "4") (name "0V_F")
      (node (ref "C1") (pin "2") (pintype "passive"))
      (node (ref "C2") (pin "2") (pintype "passive"))
      (node (ref "D1") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "D3") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "D4") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "D5") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "D6") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "J1") (pin "2") (pintype "passive"))
      (node (ref "J2") (pin "3") (pintype "passive"))
      (node (ref "J3") (pin "3") (pintype "passive"))
      (node (ref "J4") (pin "3") (pintype "passive"))
      (node (ref "J5") (pin "3") (pintype "passive"))
      (node (ref "LED5") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "R5") (pin "2") (pintype "passive"))
      (node (ref "R6") (pin "2") (pintype "passive"))
      (node (ref "R7") (pin "2") (pintype "passive"))
      (node (ref "R8") (pin "2") (pintype "passive"))
      (node (ref "U1") (pin "2") (pinfunction "K1") (pintype "passive"))
      (node (ref "U1") (pin "4") (pinfunction "K2") (pintype "passive"))
      (node (ref "U1") (pin "6") (pinfunction "K3") (pintype "passive"))
      (node (ref "U1") (pin "8") (pinfunction "K4") (pintype "passive")))
    (net (code "5") (name "PWR_LED")
      (node (ref "LED5") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "R17") (pin "2") (pintype "passive")))
    (net (code "6") (name "+3V3")
      (node (ref "C7") (pin "1") (pintype "passive"))
      (node (ref "C8") (pin "1") (pintype "passive"))
      (node (ref "J6") (pin "1") (pintype "passive"))
      (node (ref "J6") (pin "2") (pintype "passive"))
      (node (ref "R9") (pin "1") (pintype "passive"))
      (node (ref "R10") (pin "1") (pintype "passive"))
      (node (ref "R11") (pin "1") (pintype "passive"))
      (node (ref "R12") (pin "1") (pintype "passive"))
      (node (ref "U2") (pin "14") (pinfunction "VCC") (pintype "passive")))
    (net (code "7") (name "GND")
      (node (ref "C3") (pin "2") (pintype "passive"))
      (node (ref "C4") (pin "2") (pintype "passive"))
      (node (ref "C5") (pin "2") (pintype "passive"))
      (node (ref "C6") (pin "2") (pintype "passive"))
      (node (ref "C7") (pin "2") (pintype "passive"))
      (node (ref "C8") (pin "2") (pintype "passive"))
      (node (ref "J6") (pin "4") (pintype "passive"))
      (node (ref "J6") (pin "6") (pintype "passive"))
      (node (ref "J6") (pin "8") (pintype "passive"))
      (node (ref "J6") (pin "10") (pintype "passive"))
      (node (ref "U1") (pin "15") (pinfunction "E1") (pintype "passive"))
      (node (ref "U1") (pin "13") (pinfunction "E2") (pintype "passive"))
      (node (ref "U1") (pin "11") (pinfunction "E3") (pintype "passive"))
      (node (ref "U1") (pin "9") (pinfunction "E4") (pintype "passive"))
      (node (ref "U2") (pin "7") (pinfunction "GND") (pintype "passive"))
      (node (ref "U2") (pin "11") (pinfunction "5A") (pintype "passive"))
      (node (ref "U2") (pin "13") (pinfunction "6A") (pintype "passive")))
    (net (code "8") (name "DI1")
      (node (ref "J6") (pin "3") (pintype "passive"))
      (node (ref "R13") (pin "2") (pintype "passive")))
    (net (code "9") (name "DI2")
      (node (ref "J6") (pin "5") (pintype "passive"))
      (node (ref "R14") (pin "2") (pintype "passive")))
    (net (code "10") (name "DI3")
      (node (ref "J6") (pin "7") (pintype "passive"))
      (node (ref "R15") (pin "2") (pintype "passive")))
    (net (code "11") (name "DI4")
      (node (ref "J6") (pin "9") (pintype "passive"))
      (node (ref "R16") (pin "2") (pintype "passive")))
    (net (code "12") (name "INA1")
      (node (ref "D3") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "LED1") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "R1") (pin "2") (pintype "passive"))
      (node (ref "R5") (pin "1") (pintype "passive")))
    (net (code "13") (name "INA2")
      (node (ref "D4") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "LED2") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "R2") (pin "2") (pintype "passive"))
      (node (ref "R6") (pin "1") (pintype "passive")))
    (net (code "14") (name "INA3")
      (node (ref "D5") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "LED3") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "R3") (pin "2") (pintype "passive"))
      (node (ref "R7") (pin "1") (pintype "passive")))
    (net (code "15") (name "INA4")
      (node (ref "D6") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "LED4") (pin "2") (pinfunction "A") (pintype "passive"))
      (node (ref "R4") (pin "2") (pintype "passive"))
      (node (ref "R8") (pin "1") (pintype "passive")))
    (net (code "16") (name "OC1")
      (node (ref "C3") (pin "1") (pintype "passive"))
      (node (ref "R9") (pin "2") (pintype "passive"))
      (node (ref "U1") (pin "16") (pinfunction "C1") (pintype "passive"))
      (node (ref "U2") (pin "1") (pinfunction "1A") (pintype "passive")))
    (net (code "17") (name "OC2")
      (node (ref "C4") (pin "1") (pintype "passive"))
      (node (ref "R10") (pin "2") (pintype "passive"))
      (node (ref "U1") (pin "14") (pinfunction "C2") (pintype "passive"))
      (node (ref "U2") (pin "3") (pinfunction "2A") (pintype "passive")))
    (net (code "18") (name "OC3")
      (node (ref "C5") (pin "1") (pintype "passive"))
      (node (ref "R11") (pin "2") (pintype "passive"))
      (node (ref "U1") (pin "12") (pinfunction "C3") (pintype "passive"))
      (node (ref "U2") (pin "5") (pinfunction "3A") (pintype "passive")))
    (net (code "19") (name "OC4")
      (node (ref "C6") (pin "1") (pintype "passive"))
      (node (ref "R12") (pin "2") (pintype "passive"))
      (node (ref "U1") (pin "10") (pinfunction "C4") (pintype "passive"))
      (node (ref "U2") (pin "9") (pinfunction "4A") (pintype "passive")))
    (net (code "20") (name "OPTO1")
      (node (ref "LED1") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "U1") (pin "1") (pinfunction "A1") (pintype "passive")))
    (net (code "21") (name "OPTO2")
      (node (ref "LED2") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "U1") (pin "3") (pinfunction "A2") (pintype "passive")))
    (net (code "22") (name "OPTO3")
      (node (ref "LED3") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "U1") (pin "5") (pinfunction "A3") (pintype "passive")))
    (net (code "23") (name "OPTO4")
      (node (ref "LED4") (pin "1") (pinfunction "K") (pintype "passive"))
      (node (ref "U1") (pin "7") (pinfunction "A4") (pintype "passive")))
    (net (code "24") (name "SIG1")
      (node (ref "J2") (pin "2") (pintype "passive"))
      (node (ref "R1") (pin "1") (pintype "passive")))
    (net (code "25") (name "SIG2")
      (node (ref "J3") (pin "2") (pintype "passive"))
      (node (ref "R2") (pin "1") (pintype "passive")))
    (net (code "26") (name "SIG3")
      (node (ref "J4") (pin "2") (pintype "passive"))
      (node (ref "R3") (pin "1") (pintype "passive")))
    (net (code "27") (name "SIG4")
      (node (ref "J5") (pin "2") (pintype "passive"))
      (node (ref "R4") (pin "1") (pintype "passive")))
    (net (code "28") (name "Y1")
      (node (ref "R13") (pin "1") (pintype "passive"))
      (node (ref "U2") (pin "2") (pinfunction "1Y") (pintype "passive")))
    (net (code "29") (name "Y2")
      (node (ref "R14") (pin "1") (pintype "passive"))
      (node (ref "U2") (pin "4") (pinfunction "2Y") (pintype "passive")))
    (net (code "30") (name "Y3")
      (node (ref "R15") (pin "1") (pintype "passive"))
      (node (ref "U2") (pin "6") (pinfunction "3Y") (pintype "passive")))
    (net (code "31") (name "Y4")
      (node (ref "R16") (pin "1") (pintype "passive"))
      (node (ref "U2") (pin "8") (pinfunction "4Y") (pintype "passive")))
    (net (code "32") (name "unconnected-(U2-5Y-Pad10)")
      (node (ref "U2") (pin "10") (pinfunction "5Y") (pintype "no_connect")))
    (net (code "33") (name "unconnected-(U2-6Y-Pad12)")
      (node (ref "U2") (pin "12") (pinfunction "6Y") (pintype "no_connect")))))
```

## SCH-0417\_revA.pdf

[Open the file](inputs/SCH-0417_revA.pdf) · PDF, 23 KB

```
--- page 1 of 2 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
POSO CREEK SORTING EQUIPMENT, INC.
Bakersfield, CA    Electronics Engineering
TITLE
4-CH ISOLATED SENSOR INPUT: POWER, HEADER
DWG NO.
SCH-0417
DRAWN
E. Murray   06/29/2026
CHECKED
K. Cunningham   07/08/2026
REV
A
SHEET
1 OF 2
FIELD 24 V SUPPLY
J1
24V IN
1
2
+24V_IN
F1  1A FAST
1
2
+24V_FUSED
D2  B260A
A
K
+24V_S
+24V_S
D1
SMBJ28A
K
A
0V_F
C1
10uF 50V
1210
1
2
0V_F
C2
100nF 100V
0805
1
2
0V_F
R17
10k
1206
1
2
PWR_LED
LED5
GREEN
A
K
0V_F
POWER
0V_F
TO CONTROLLER (FLAT RIBBON)
J6
CONTROLLER
1
2
3
4
5
6
7
8
9
10
+3V3
+3V3
DI1
FROM SH 2
GND
DI2
FROM SH 2
GND
DI3
FROM SH 2
GND
DI4
FROM SH 2
GND
+3V3
GND
+3V3
C8
10uF 16V
0805
1
2
GND
+3V3
C7
100nF 50V
0805
1
2
GND
C7 AT U2 PIN 14
C8 AT J6
U2 POWER AND UNUSED GATES
U2G
SN74HC14D
14
VCC
+3V3
7
GND
GND
11
10
U2E
SN74HC14D
GND
13
12
U2F
SN74HC14D
GND
MECHANICAL
H1
M3 NPTH
H2
M3 NPTH
H3
M3 NPTH
H4
M3 NPTH
NOTES
1.  UNLESS NOTED: RESISTORS 1%, CAPACITORS 10%. PACKAGE SIZES AS SHOWN; FULL PART NUMBERS ON BOM-0417 REV A.
2.  FIELD SUPPLY 24 VDC NOMINAL, 20 TO 28 VDC. SENSORS ARE 3-WIRE PNP (SOURCING), 35 mA MAX EACH.
3.  FIELD SIDE NETS: +24V_IN, +24V_FUSED, +24V_S, 0V_F, PWR_LED, SIGn, INAn, OPTOn.
     LOGIC SIDE NETS: +3V3, GND, OCn, Yn, DIn.  0V_F AND GND ARE NOT CONNECTED ANYWHERE ON THIS BOARD.
4.  U1 (LTV-847) IS THE ONLY PART THAT BRIDGES THE ISOLATION BARRIER. SPACING PER ED-012 SECTION 4.
5.  SENSOR ON = LEDn LIT = DIn HIGH.
6.  MOUNTING HOLES ARE NOT CONNECTED TO ANY NET.

--- page 2 of 2 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
POSO CREEK SORTING EQUIPMENT, INC.
Bakersfield, CA    Electronics Engineering
TITLE
4-CH ISOLATED SENSOR INPUT: CHANNELS 1-4
DWG NO.
SCH-0417
DRAWN
E. Murray   06/29/2026
CHECKED
K. Cunningham   07/08/2026
REV
A
SHEET
2 OF 2
FIELD SIDE
LOGIC SIDE
ISOLATION BARRIER
J2
SENSOR 1
1
2
3
+24V_S
0V_F
SIG1
R1  3.3k  1206
1
2
INA1
R5
4.7k
0805
1
2
0V_F
D3
1N4148W
K
A
0V_F
LED1  GREEN
A
K
OPTO1
U1A
LTV-847
1
2
16
15
0V_F
GND
OC1
R9
4.7k
0805
1
2
+3V3
C3
10nF 50V
0805
1
2
GND
1
2
U2A
SN74HC14D
Y1
R13  100R  0805
1
2
DI1
TO J6-3  (SH 1)
J3
SENSOR 2
1
2
3
+24V_S
0V_F
SIG2
R2  3.3k  1206
1
2
INA2
R6
4.7k
0805
1
2
0V_F
D4
1N4148W
K
A
0V_F
LED2  GREEN
A
K
OPTO2
U1B
LTV-847
3
4
14
13
0V_F
GND
OC2
R10
4.7k
0805
1
2
+3V3
C4
10nF 50V
0805
1
2
GND
3
4
U2B
SN74HC14D
Y2
R14  100R  0805
1
2
DI2
TO J6-5  (SH 1)
J4
SENSOR 3
1
2
3
+24V_S
0V_F
SIG3
R3  3.3k  1206
1
2
INA3
R7
4.7k
0805
1
2
0V_F
D5
1N4148W
K
A
0V_F
LED3  GREEN
A
K
OPTO3
U1C
LTV-847
5
6
12
11
0V_F
GND
OC3
R11
4.7k
0805
1
2
+3V3
C5
10nF 50V
0805
1
2
GND
5
6
U2C
SN74HC14D
Y3
R15  100R  0805
1
2
DI3
TO J6-7  (SH 1)
J5
SENSOR 4
1
2
3
+24V_S
0V_F
SIG4
R4  3.3k  1206
1
2
INA4
R8
4.7k
0805
1
2
0V_F
D6
1N4148W
K
A
0V_F
LED4  GREEN
A
K
OPTO4
U1D
LTV-847
7
8
10
9
0V_F
GND
OC4
R12
4.7k
0805
1
2
+3V3
C6
10nF 50V
0805
1
2
GND
9
8
U2D
SN74HC14D
Y4
R16  100R  0805
1
2
DI4
TO J6-9  (SH 1)
```
