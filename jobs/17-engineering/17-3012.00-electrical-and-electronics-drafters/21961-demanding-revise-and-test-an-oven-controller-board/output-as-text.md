# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OB-440\_revD.kicad\_dru

[Open the file](output/OB-440_revD.kicad_dru) · KICAD_DRU file, 7 KB

```
(version 1)
# OB-440 Rev D custom rules    M.O.C.R.  ECO-2631   KiCad 8: Board Setup > Custom Rules
# LS-07 Issue 5 table 1, POLLUTION DEGREE 3, over 125 to 250 V (240 V working). Replaces the degree 2 values of Rev C.
#   mains to a different mains net (functional) 3.2   mains to earthed metal (basic) 4.0   mains to low voltage (reinforced) 8.0
# Later rules take priority over earlier ones.
# KiCad applies a clearance rule layer by layer. LS-07 para 4.2 also needs the 8.0 mm in plan view across the two layers:
# that, the path round the OK1 slot (4.4), the 4 mm limit of 4.5 and the load-conductor sizes (5.1) are tested by script and
# reported in OB-440_revD_layout_test_record.pdf.

# --- low voltage, LS-07 para 5.3
(rule "lv_minimum"
   (constraint clearance (min 0.2mm))
   (constraint track_width (min 0.2mm)))

# 5 V and 12 V supplies, LS-07 para 5.3
(rule "supply_track"
   (condition "A.NetName == 'P5V' || A.NetName == 'P12V'")
   (constraint track_width (min 0.5mm)))

# J5 only: 0.3 mm contacts at 0.5 mm pitch are too small to take a 0.5 mm track (LS-07 para 5.3, within 4 mm of the pin)
(rule "supply_track_at_J5"
   (condition "A.NetName == 'P5V' && A.intersectsCourtyard('J5')")
   (constraint track_width (min 0.2mm)))

# --- mains, LS-07 para 5.2
(rule "mains_track"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A')")
   (constraint track_width (min 0.8mm)))

# --- mains net to a different mains net, functional, degree 3
(rule "mains_to_mains"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 3.2mm)))

# --- mains to low-voltage group, reinforced, degree 3
(rule "mains_to_low_voltage"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && !(B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 8.0mm)))

# --- mains to earthed metal, basic, degree 3: 4.0 mm from the TRUE outline of the fixing (LS-07 para 4.3)
# H1 to H5: 4.3 mm hole (radius 2.15). Largest outline is the 7.0 A/F hex standoff across corners, radius 4.04 (screw head 4.00).
# Measured from the hole edge this is 4.0 + 4.04 - 2.15 = 5.89, entered as 5.9 mm.
(rule "mains_to_earthed_metal"
   (condition "(A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.intersectsCourtyard('H1') || B.intersectsCourtyard('H2') || B.intersectsCourtyard('H3') || B.intersectsCourtyard('H4') || B.intersectsCourtyard('H5')) && B.Type == 'Pad'")
   (constraint hole_clearance (min 5.9mm)))

# --- component exceptions, functional spacing only, LS-07 paras 4.5 and 7.2
# K1, K2 (RB05-12): contact pins 3 and 4 are on 5.08 mm pitch, 2.88 mm between pads. Pads only, tracks keep 3.2 mm.
(rule "K1_contact_pins"
   (condition "A.Type == 'Pad' && B.Type == 'Pad' && A.intersectsCourtyard('K1') && B.intersectsCourtyard('K1') && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 2.8mm)))
(rule "K2_contact_pins"
   (condition "A.Type == 'Pad' && B.Type == 'Pad' && A.intersectsCourtyard('K2') && B.intersectsCourtyard('K2') && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 2.8mm)))
# K3 (RT16-12): COM 3,6 and NO 4,5 are 5.0 mm apart, 2.50 mm between pads. Pads only, tracks keep 3.2 mm.
(rule "K3_contact_pins"
   (condition "A.Type == 'Pad' && B.Type == 'Pad' && A.intersectsCourtyard('K3') && B.intersectsCourtyard('K3') && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 2.5mm)))
# OK1 (PC814 type): input pins 1 and 2 are on 2.54 mm pitch, 0.94 mm between pads. The tracks that serve them end inside
# the OK1 courtyard, all of which is within 4 mm of the pins.
(rule "OK1_input_pins"
   (condition "A.intersectsCourtyard('OK1') && B.intersectsCourtyard('OK1') && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && (B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 0.9mm)))

# --- OK1 reinforced spacing is NOT relaxed. Its pin rows are 7.62 mm apart, 6.02 mm between pads in a straight line, so a
# 2.0 x 10.5 mm slot is routed between the rows (LS-07 para 4.4) and the surface path round it is over 8.0 mm, see the record.
# KiCad 8 measures only the straight line, so for pads and tracks at OK1 that line is held at 6.0 mm. Pours are not excused.
(rule "OK1_across_slot"
   (condition "A.intersectsCourtyard('OK1') && B.intersectsCourtyard('OK1') && A.Type != 'Zone' && B.Type != 'Zone' && (A.NetName == 'L1' || A.NetName == 'L2' || A.NetName == 'L1_F' || A.NetName == 'OUT1' || A.NetName == 'OUT2' || A.NetName == 'OUT3' || A.NetName == 'DOOR' || A.NetName == 'DOOR_R' || A.NetName == 'OPTO_A') && !(B.NetName == 'L1' || B.NetName == 'L2' || B.NetName == 'L1_F' || B.NetName == 'OUT1' || B.NetName == 'OUT2' || B.NetName == 'OUT3' || B.NetName == 'DOOR' || B.NetName == 'DOOR_R' || B.NetName == 'OPTO_A')")
   (constraint clearance (min 6.0mm)))

# --- board edge and slot, LS-07 para 5.4
(rule "edge_and_slot"
   (constraint edge_clearance (min 0.5mm)))

# --- Mississippi Valley Circuits sheet PC-2, 1 oz (35 um) finished copper
(rule "MVC_via"
   (condition "A.Type == 'Via'")
   (constraint annular_width (min 0.13mm))
   (constraint hole_size (min 0.25mm)))
```

## OB-440\_revD.kicad\_pcb

[Open the file](output/OB-440_revD.kicad_pcb) · KICAD_PCB file, 415 KB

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
		(date "2026-11-16")
		(rev "D")
		(company "Meramec Oven Control Rebuilders, LLC")
		(comment 1 "Replacement for OEM board 7114-302, bakery deck oven")
		(comment 2 "ECO-2631, console mounting SK-440-D")
		(comment 3 "1 oz (35 um) finished copper both layers. Rules: OB-440_revD.kicad_dru")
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
	(net 15 "HUM_AIN")
	(net 16 "HUM_IN")
	(net 17 "K1_COIL")
	(net 18 "K1_DRV")
	(net 19 "K2_COIL")
	(net 20 "K2_DRV")
	(net 21 "K3_COIL")
	(net 22 "K3_DRV")
	(net 23 "KEY_A")
	(net 24 "L1")
	(net 25 "L1_F")
	(net 26 "L2")
	(net 27 "LEDP_A")
	(net 28 "LEDR_A")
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
	(net 46 "TC2N")
	(net 47 "TC2P")
	(net 48 "TC2_CS")
	(net 49 "VENT_G")
	(net 50 "VENT_OC")
	(net 51 "VENT_PWM")
	(net 52 "XTAL1")
	(net 53 "XTAL2")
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
		(pad "2" thru_hole circle (at 7.62 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 25 "L1_F") (uuid "70bc12cc-9741-4886-8f05-9cf7fa242106"))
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
		(pad "1" thru_hole rect (at 0 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 24 "L1") (uuid "e407dfab-1e08-4b52-b2f7-69679c8def65"))
		(pad "2" thru_hole circle (at 7.62 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 26 "L2") (uuid "8c8ac849-c681-4950-bcf5-6f4070c9717c"))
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
		(pad "1" thru_hole rect (at 0 0) (size 3 3) (drill 1.5) (layers "*.Cu" "*.Mask") (net 26 "L2") (uuid "54dfb324-9146-4a54-b1e8-3ede3f1966da"))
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
		(pad "1" thru_hole circle (at 0 0) (size 1.8 1.8) (drill 1) (layers "*.Cu" "*.Mask") (net 24 "L1") (uuid "21433ff2-cb4d-41db-a3ac-65a4f577d49f"))
		(pad "2" thru_hole circle (at -5.08 0) (size 1.8 1.8) (drill 1) (layers "*.Cu" "*.Mask") (net 25 "L1_F") (uuid "4b1953cd-a0e7-49e8-ad8d-5c7240227543"))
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
		(pad "1" thru_hole circle (at 0 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 25 "L1_F") (uuid "a4a65fd4-b2ad-4b97-aaf7-e2deff801df6"))
		(pad "2" thru_hole circle (at 7.5 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 26 "L2") (uuid "5b5e0eb3-949d-4dfc-b6bf-70b3bacc35ed"))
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
		(pad "1" thru_hole rect (at 0 0) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 25 "L1_F") (pinfunction "AC/L") (uuid "a4213d06-fa0c-4d86-8f47-2dee48156d9b"))
		(pad "2" thru_hole circle (at -8 0) (size 2.2 2.2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 26 "L2") (pinfunction "AC/N") (uuid "d4ddec7d-dda4-4f77-9570-f57ed6a61743"))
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
		(pad "2" thru_hole circle (at 2.54 0) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 26 "L2") (pinfunction "K/A") (uuid "04a8d88d-2f66-401a-892a-8f084f55fa3e"))
		(pad "3" thru_hole circle (at 2.54 7.62) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 14 "GND") (pinfunction "E") (uuid "ac532822-2cbf-4937-acc2-c65732cf70c6"))
		(pad "4" thru_hole circle (at 0 7.62) (size 1.6 1.6) (drill 0.8) (layers "*.Cu" "*.Mask") (net 10 "DOOR_N") (pinfunction "C") (uuid "548790b2-1401-4517-9986-9a3dbb0a4472"))
	)
	(footprint "MOCR:RLY_16A_TWIN"
		(layer "F.Cu")
		(uuid "b1b0ab40-0ab8-5e66-9715-527f3fd0df8e")
		(at 129 104)
		(descr "RT16-12 power relay, SPST-NO, 16 A contact, 12 V coil. Pins 1,8 coil; 3,6 COM; 4,5 NO. Top view.")
		(property "Reference" "K3"
			(at 3.75 -28.4 0)
			(layer "F.SilkS")
			(uuid "1a498495-7d5f-52e8-8d51-0201d52a7986")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "RT16-12"
			(at 3.75 3.4 0)
			(layer "F.Fab")
			(uuid "a77d4c8e-fc08-5938-b8bb-676ddc3d58cd")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(attr through_hole)
		(fp_rect (start -2.6 -27.1) (end 10.1 2.1) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "46f140d8-7dc0-5582-a6cb-872ab47e4f05"))
		(fp_rect (start -2.6 -27.1) (end 10.1 2.1) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "daa0832c-fd6d-5d8d-be35-12a7a9becfe4"))
		(fp_rect (start -2.85 -27.35) (end 10.35 2.35) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "33e116be-2839-5e3f-9ed5-8c1b529770fb"))
		(pad "1" thru_hole rect (at 0 0) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 36 "P12V") (pinfunction "COIL+") (uuid "47f44c47-3d52-5446-879f-be6f75cb967e"))
		(pad "8" thru_hole circle (at 7.5 0) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 21 "K3_COIL") (pinfunction "COIL-") (uuid "1459d37e-31d2-5a43-bcb3-8bb41e95a47f"))
		(pad "3" thru_hole circle (at 0 -20) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask") (net 24 "L1") (pinfunction "COM") (uuid "ade00648-ae4a-5db5-badd-47139f0de36c"))
		(pad "6" thru_hole circle (at 7.5 -20) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask") (net 24 "L1") (pinfunction "COM") (uuid "ce3c997b-1f49-52c7-a3be-cfd6c535669e"))
		(pad "4" thru_hole circle (at 0 -25) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask") (net 35 "OUT3") (pinfunction "NO") (uuid "8eb37481-b4dd-52df-aa7e-d2eabfa57d8f"))
		(pad "5" thru_hole circle (at 7.5 -25) (size 2.5 2.5) (drill 1.4) (layers "*.Cu" "*.Mask") (net 35 "OUT3") (pinfunction "NO") (uuid "4e159edb-1562-5262-80e9-b660073d4ee0"))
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
		(pad "2" thru_hole circle (at 5.08 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 19 "K2_COIL") (pinfunction "COIL-") (uuid "883a48af-b0ea-4fbb-9d72-aa76a713079f"))
		(pad "3" thru_hole circle (at 0 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 24 "L1") (pinfunction "COM") (uuid "1c4a5b53-2c19-4a74-aaf7-6aada443597e"))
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
		(pad "2" thru_hole circle (at 5.08 0) (size 2 2) (drill 1.1) (layers "*.Cu" "*.Mask") (net 17 "K1_COIL") (pinfunction "COIL-") (uuid "916a302c-d669-4974-8394-bcf64a52341f"))
		(pad "3" thru_hole circle (at 0 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 24 "L1") (pinfunction "COM") (uuid "349ea5fb-572c-41e8-8d61-58b2f76c8418"))
		(pad "4" thru_hole circle (at 5.08 -17.78) (size 2.2 2.2) (drill 1.2) (layers "*.Cu" "*.Mask") (net 33 "OUT1") (pinfunction "NO") (uuid "da8b0e29-89a0-42d0-a95e-11d851981182"))
	)
	(footprint "MOCR:TQFP-32_7x7_P0.8"
		(layer "F.Cu")
		(uuid "523716f3-e283-4296-b436-0e23d105ee82")
		(at 126 126)
		(property "Reference" "U1"
			(at 0 -4.6 0)
			(layer "F.SilkS")
			(uuid "decbe4a7-bb2c-406a-9d2a-4f0e28d07da6")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "ATMEGA328P-AU"
			(at 0 4.6 0)
			(layer "F.Fab")
			(uuid "b6c03614-49f2-44ce-b96a-2729530cad96")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr smd)
		(fp_rect (start -3.5 -3.5) (end 3.5 3.5) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "4e64f426-97d2-48e2-96c9-c94abc1d06f1"))
		(fp_rect (start -3.5 -3.5) (end 3.5 3.5) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "16eaea6e-dd07-4ca2-aac7-26fca3dc191c"))
		(fp_circle (center -5.55 -3.475) (end -5.35 -3.475) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "5477a527-3328-452b-a73b-6845454c6c83"))
		(fp_rect (start -5.3 -5.3) (end 5.3 5.3) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "316b488c-6d15-4c3e-a727-62ce5f363574"))
		(pad "1" smd roundrect (at -4.25 -2.8) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 51 "VENT_PWM") (pinfunction "PD3") (uuid "64738f32-2d3a-46dd-a9b9-e9df2c77e4d4"))
		(pad "2" smd roundrect (at -4.25 -2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 29 "LED_RUN") (pinfunction "PD4") (uuid "3909c3c8-d68f-4af8-ad2d-1a38f97a8024"))
		(pad "3" smd roundrect (at -4.25 -1.2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "78f74698-9043-4487-879f-2713860f91e4"))
		(pad "4" smd roundrect (at -4.25 -0.4) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "VCC") (uuid "44ed05e0-bde0-432d-a3c4-8c1e0c1e9ac0"))
		(pad "5" smd roundrect (at -4.25 0.4) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "fe6fd718-9fd5-46f9-b0a5-b04f11c330b4"))
		(pad "6" smd roundrect (at -4.25 1.2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "VCC") (uuid "4b9d6abf-01ae-4b19-a8dc-0a71a904d5c3"))
		(pad "7" smd roundrect (at -4.25 2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 52 "XTAL1") (pinfunction "PB6/XTAL1") (uuid "bb9477f4-81d1-4505-aa6f-d5adc28c5830"))
		(pad "8" smd roundrect (at -4.25 2.8) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 53 "XTAL2") (pinfunction "PB7/XTAL2") (uuid "1b4a1ebc-82c8-4ac3-98c6-e64f8a17dee9"))
		(pad "9" smd roundrect (at -2.8 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 20 "K2_DRV") (pinfunction "PD5") (uuid "940e4bd1-2edb-48cf-b909-c998171383a9"))
		(pad "10" smd roundrect (at -2 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 22 "K3_DRV") (pinfunction "PD6") (uuid "d1fab4a8-c570-4218-b6f0-8252acfa7c8f"))
		(pad "11" smd roundrect (at -1.2 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 18 "K1_DRV") (pinfunction "PD7") (uuid "b8287ff8-2a6c-41d1-8d13-0d97f8c022e2"))
		(pad "12" smd roundrect (at -0.4 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 45 "TC1_CS") (pinfunction "PB0") (uuid "42f87af5-8cec-4226-9d8a-7fe89d943819"))
		(pad "13" smd roundrect (at 0.4 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 5 "DISP_BL") (pinfunction "PB1") (uuid "e01a5ae6-7cc5-42be-b25b-ca4a36d0b344"))
		(pad "14" smd roundrect (at 1.2 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 7 "DISP_CS") (pinfunction "PB2") (uuid "590c328f-0efd-4206-8037-3b6103f2a51c"))
		(pad "15" smd roundrect (at 2 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 31 "MOSI") (pinfunction "PB3") (uuid "d169ec6c-dba5-4b69-9f4b-e9c7a9f1bcd1"))
		(pad "16" smd roundrect (at 2.8 4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 30 "MISO") (pinfunction "PB4") (uuid "70f23320-6fe9-4d4a-ba3b-a6cf221a5419"))
		(pad "17" smd roundrect (at 4.25 2.8) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 39 "SCK") (pinfunction "PB5") (uuid "965560a2-2065-43f6-9738-ae636b88cfaf"))
		(pad "18" smd roundrect (at 4.25 2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "AVCC") (uuid "e731657d-2cbd-4111-becb-a629957acf25"))
		(pad "19" smd roundrect (at 4.25 1.2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 15 "HUM_AIN") (pinfunction "ADC6") (uuid "6abd05bc-4908-4d93-afed-d719cc2814cc"))
		(pad "20" smd roundrect (at 4.25 0.4) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 1 "AREF") (pinfunction "AREF") (uuid "4f8143b7-5c46-4d05-bdf5-a067a1f485a7"))
		(pad "21" smd roundrect (at 4.25 -0.4) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "7139960b-0b17-4a8b-a7b3-ad6d126e526b"))
		(pad "22" smd roundrect (at 4.25 -1.2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 40 "SETPOT") (pinfunction "ADC7") (uuid "6de20dd1-5bd9-4732-8005-abc3c8cc3132"))
		(pad "23" smd roundrect (at 4.25 -2) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 3 "BUZZ") (pinfunction "PC0") (uuid "eb31c6d2-2f8a-490e-be34-9034d31b9600"))
		(pad "24" smd roundrect (at 4.25 -2.8) (size 1.6 0.55) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 23 "KEY_A") (pinfunction "PC1") (uuid "664cd8eb-1f6a-4e6a-aba7-c8e7ac0df035"))
		(pad "25" smd roundrect (at 2.8 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 8 "DISP_DC") (pinfunction "PC2") (uuid "78f70ef8-24a1-457f-bcee-cffc95b452a2"))
		(pad "26" smd roundrect (at 2 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 48 "TC2_CS") (pinfunction "PC3") (uuid "bb1839ea-3532-44de-abcb-53482604a580"))
		(pad "27" smd roundrect (at 1.2 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 13 "EE_SDA") (pinfunction "PC4") (uuid "06e49073-17ea-4388-8f32-78553561b47a"))
		(pad "28" smd roundrect (at 0.4 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 12 "EE_SCL") (pinfunction "PC5") (uuid "9176c535-1714-4c99-a9b2-674ea0346b06"))
		(pad "29" smd roundrect (at -0.4 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 38 "RESET_N") (pinfunction "PC6/RESET") (uuid "f2b43e29-3009-4fd4-bc79-2d5046aa0ec6"))
		(pad "30" smd roundrect (at -1.2 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 41 "SVC_RX") (pinfunction "PD0") (uuid "5464b3be-4b45-4b5c-8c8a-c750e02a76cb"))
		(pad "31" smd roundrect (at -2 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 42 "SVC_TX") (pinfunction "PD1") (uuid "ced765c9-4e62-409b-b8fe-b48d84bcd2dd"))
		(pad "32" smd roundrect (at -2.8 -4.25) (size 0.55 1.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 10 "DOOR_N") (pinfunction "PD2") (uuid "bf016d1a-a093-4055-b908-81b5ab5b6381"))
	)
	(footprint "MOCR:SOIC-16"
		(layer "F.Cu")
		(uuid "d6323ce1-4e76-43e2-983f-db3fcaa58d9d")
		(at 154 115)
		(property "Reference" "U3"
			(at 0 -6.33 0)
			(layer "F.SilkS")
			(uuid "961e3835-ca8f-4c24-a326-abd503ef8f4e")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "ULN2003A"
			(at 0 6.33 0)
			(layer "F.Fab")
			(uuid "43508272-bc4c-419e-bbe4-30c1197cfa0f")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr smd)
		(fp_rect (start -1.95 -5.23) (end 1.95 5.23) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "e3fa90bf-3086-481c-b007-6a84546b07c9"))
		(fp_rect (start -1.95 -5.23) (end 1.95 5.23) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "1d14b4ae-e514-47ad-a392-3ef9e06b5640"))
		(fp_circle (center -3.95 -5.145) (end -3.75 -5.145) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "ab1a1d5e-fa0d-4c2a-a176-c6c7ac69afbf"))
		(fp_rect (start -3.7 -5.48) (end 3.7 5.48) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "082ad467-bffa-4557-9501-b5576f72140f"))
		(pad "1" smd roundrect (at -2.475 -4.445) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 18 "K1_DRV") (pinfunction "1B") (uuid "d9e0de5f-acc3-42e3-83b2-b20abc1c2d2b"))
		(pad "2" smd roundrect (at -2.475 -3.175) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 20 "K2_DRV") (pinfunction "2B") (uuid "267727cf-c289-4179-ad7c-e8e94f8c7ef1"))
		(pad "3" smd roundrect (at -2.475 -1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 22 "K3_DRV") (pinfunction "3B") (uuid "6731fc65-9f5b-48c8-96e0-5ba2d8580ee7"))
		(pad "4" smd roundrect (at -2.475 -0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 3 "BUZZ") (pinfunction "4B") (uuid "3dcdc67c-3287-4fe4-a88b-7605c4d5e77f"))
		(pad "5" smd roundrect (at -2.475 0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "5B") (uuid "f10af050-010d-4cbd-aa66-9cc4625c0541"))
		(pad "6" smd roundrect (at -2.475 1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "6B") (uuid "e2d802e0-1afb-468c-a59f-d104db615565"))
		(pad "7" smd roundrect (at -2.475 3.175) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "7B") (uuid "3b9a3b63-e26f-48f7-a658-70d6881a664d"))
		(pad "8" smd roundrect (at -2.475 4.445) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "E") (uuid "ab400015-5a20-4ad9-9d60-804573dd807b"))
		(pad "9" smd roundrect (at 2.475 4.445) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 36 "P12V") (pinfunction "COM") (uuid "6e1ada56-fa66-40f6-b2c1-c55176d2d33b"))
		(pad "10" smd roundrect (at 2.475 3.175) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (pinfunction "7C") (uuid "88afec75-6446-4e44-8d34-8df8cc9a2a23"))
		(pad "11" smd roundrect (at 2.475 1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (pinfunction "6C") (uuid "8d354c2d-1638-4bc1-8c69-8fb15f260a66"))
		(pad "12" smd roundrect (at 2.475 0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (pinfunction "5C") (uuid "47595aeb-27e7-4fed-99bc-ae0e243648f7"))
		(pad "13" smd roundrect (at 2.475 -0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 4 "BUZZ_N") (pinfunction "4C") (uuid "0e8919c9-1c0c-474c-bf9f-3be83125bf4e"))
		(pad "14" smd roundrect (at 2.475 -1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 21 "K3_COIL") (pinfunction "3C") (uuid "4d675d45-6232-4a2e-88ec-947b0dccfcdb"))
		(pad "15" smd roundrect (at 2.475 -3.175) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 19 "K2_COIL") (pinfunction "2C") (uuid "4a07192d-3cd3-44a8-a8fe-fc9090e94ff7"))
		(pad "16" smd roundrect (at 2.475 -4.445) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 17 "K1_COIL") (pinfunction "1C") (uuid "77397d79-dccc-4f37-99bc-19811b61f776"))
	)
	(footprint "MOCR:SOT-223"
		(layer "F.Cu")
		(uuid "88205c08-7261-4f21-a2dd-7124d767d54c")
		(at 91 116)
		(property "Reference" "U2"
			(at 0 -4.35 0)
			(layer "F.SilkS")
			(uuid "5cb34f5b-a49c-45c3-a5c2-9dde26d594b2")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "AMS1117-5.0"
			(at 0 4.35 0)
			(layer "F.Fab")
			(uuid "6cc84a32-709e-4e03-bc5a-f3ff4f871d8a")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr smd)
		(fp_rect (start -1.75 -3.25) (end 1.75 3.25) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "1c9173a3-c61f-45b1-9614-44600c69d254"))
		(fp_rect (start -1.75 -3.25) (end 1.75 3.25) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "f8df3989-3ad0-4262-89e5-bcc1fec3bb53"))
		(fp_circle (center -4.65 -3.45) (end -4.45 -3.45) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "d2a2b16a-a5fa-4bbc-a74e-13954a90a03a"))
		(fp_rect (start -4.4 -3.5) (end 4.4 3.5) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "95bd99e2-9d7f-4c75-b012-cea212f6958c"))
		(pad "1" smd roundrect (at -3.15 -2.3) (size 2 1.5) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "100b583a-6f51-4f92-b8be-0d6aa0f2b72f"))
		(pad "2" smd roundrect (at -3.15 0) (size 2 1.5) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "OUT") (uuid "74a1314f-627c-4031-afd0-907f1a1476b1"))
		(pad "3" smd roundrect (at -3.15 2.3) (size 2 1.5) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 36 "P12V") (pinfunction "IN") (uuid "ec267370-f0e2-4450-9c03-9ddf1fed51f9"))
		(pad "4" smd roundrect (at 3.15 0) (size 2 3.8) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "OUT") (uuid "d0282f41-39c8-49ff-83fb-d7e72bf02ba7"))
	)
	(footprint "MOCR:SOIC-8"
		(layer "F.Cu")
		(uuid "dcd0a2a9-62ee-407b-a4a3-6028f1fe0c0a")
		(at 65 134 90)
		(property "Reference" "U4"
			(at 0 -3.79 90)
			(layer "F.SilkS")
			(uuid "ce5cb2ec-aded-4e60-a4a6-fb2082b15dac")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "MAX6675ISA"
			(at 0 3.79 90)
			(layer "F.Fab")
			(uuid "7128cc5c-b5a8-4540-b2e6-74531c484905")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr smd)
		(fp_rect (start -1.95 -2.69) (end 1.95 2.69) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "53ea1715-c1c1-480f-8846-30b724a220bd"))
		(fp_rect (start -1.95 -2.69) (end 1.95 2.69) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "900d3448-7e31-4969-be5b-ec552f288102"))
		(fp_circle (center -3.95 -2.605) (end -3.75 -2.605) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "058eaf47-98df-454f-9e43-bb2f20697a55"))
		(fp_rect (start -3.7 -2.94) (end 3.7 2.94) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "9efea698-cbda-4aa3-bbd0-81f1bea51c27"))
		(pad "1" smd roundrect (at -2.475 -1.905 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "11360da9-6a9f-49a2-b262-d62a56fa3e80"))
		(pad "2" smd roundrect (at -2.475 -0.635 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 43 "TC1N") (pinfunction "T-") (uuid "fa049591-face-43be-b189-f72573d1a7aa"))
		(pad "3" smd roundrect (at -2.475 0.635 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 44 "TC1P") (pinfunction "T+") (uuid "ed79e8bc-bc2a-4450-a078-ee770fa97e63"))
		(pad "4" smd roundrect (at -2.475 1.905 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "VCC") (uuid "0777f691-a7dd-4e23-979e-19484d58b83b"))
		(pad "5" smd roundrect (at 2.475 1.905 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 39 "SCK") (pinfunction "SCK") (uuid "275ffeab-dad2-49a4-bfba-81b400b63dc4"))
		(pad "6" smd roundrect (at 2.475 0.635 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 45 "TC1_CS") (pinfunction "CS") (uuid "3ed4afa0-4b5f-4325-a78e-dfbc47a5d3e4"))
		(pad "7" smd roundrect (at 2.475 -0.635 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 30 "MISO") (pinfunction "SO") (uuid "cba35c5e-4f23-4616-98c9-cebf6c7f54f0"))
		(pad "8" smd roundrect (at 2.475 -1.905 90) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (pinfunction "NC") (uuid "b668b47d-e17b-4524-a6a6-a086b69a2e97"))
	)
	(footprint "MOCR:SOIC-8"
		(layer "F.Cu")
		(uuid "58930c9a-9ded-4e7b-8473-205418f28c32")
		(at 171 130)
		(property "Reference" "U6"
			(at 0 -3.79 0)
			(layer "F.SilkS")
			(uuid "a3f5db13-7448-43bc-81d9-b458ef655c2b")
			(effects (font (size 1 1) (thickness 0.15)))
		)
		(property "Value" "24C02"
			(at 0 3.79 0)
			(layer "F.Fab")
			(uuid "474b5dc8-9768-4a95-80b3-ce0df2a9ec74")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(attr smd)
		(fp_rect (start -1.95 -2.69) (end 1.95 2.69) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS") (uuid "7085974c-0a1f-46f3-9c02-87519ef2d733"))
		(fp_rect (start -1.95 -2.69) (end 1.95 2.69) (stroke (width 0.1) (type solid)) (fill none) (layer "F.Fab") (uuid "f58ed97b-c92e-4f4a-8f3c-33c7b9f49294"))
		(fp_circle (center -3.95 -2.605) (end -3.75 -2.605) (stroke (width 0.15) (type solid)) (fill solid) (layer "F.SilkS") (uuid "d1e865ee-2e01-439f-89f8-fa1c15ec3c60"))
		(fp_rect (start -3.7 -2.94) (end 3.7 2.94) (stroke (width 0.05) (type solid)) (fill none) (layer "F.CrtYd") (uuid "b2543d20-3ddf-4f2f-9cce-b07da026f170"))
		(pad "1" smd roundrect (at -2.475 -1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "A0") (uuid "774468eb-3764-422b-a094-fea61fc241bf"))
		(pad "2" smd roundrect (at -2.475 -0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "A1") (uuid "91af7e21-68cc-4e7c-88ad-f4c8cba18cdd"))
		(pad "3" smd roundrect (at -2.475 0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "A2") (uuid "a6958278-c08a-40bb-be3e-209ce18cf5a9"))
		(pad "4" smd roundrect (at -2.475 1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "GND") (uuid "883bc1b8-79f3-4d32-a5d5-a792c4a9ad5f"))
		(pad "5" smd roundrect (at 2.475 1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 13 "EE_SDA") (pinfunction "SDA") (uuid "8a06e656-b67d-4cbb-abdb-7f75f63033bb"))
		(pad "6" smd roundrect (at 2.475 0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 12 "EE_SCL") (pinfunction "SCL") (uuid "503a20d4-878b-4c12-b1f1-87ab45f6a53f"))
		(pad "7" smd roundrect (at 2.475 -0.635) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 14 "GND") (pinfunction "WP") (uuid "352d30d8-b211-4269-8eba-0700f84de751"))
		(pad "8" smd roundrect (at 2.475 -1.905) (size 1.95 0.6) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.15) (net 37 "P5V") (pinfunction "VCC") (uuid "479f302a-cdbf-4a68-aead-b071026c5567"))
	)
	(footprint "MOCR:SOT-23"
		(layer "F.Cu")
		(uuid "7f727298-8b3a-47c8-b9ff-3550a2222c64")
		(at 111 138)
		(property "Reference" "Q2"
			(at 0 -2.6 0)
			(layer "F.SilkS")
			(uuid "a10c76a9-8c76-4b5b-8a32-5b52980660e9")
			(effects (font (size 0.8 0.8) (thickness 0.12)))
		)
		(property "Value" "2N7002"
			(at 0 2.6 0)

… (the rest is in the original file)
```

## OB-440\_revD\_layout\_test\_record.pdf

[Open the file](output/OB-440_revD_layout_test_record.pdf) · PDF, 1.1 MB

```
--- page 1 of 9 ---
Layout Test Record
Meramec Oven Control Rebuilders, LLC. Made to LS-07 Issue 5, section 8.
Board
OB-440 deck oven controller
Revision
D (ECO-2631)
Customer
Tower Grove Baking Company, TG-20877
Tested by / date
______________________________
Layout file
OB-440_revD.kicad_pcb
SHA-256 begins 662734ed8809fa1d
Rules file
OB-440_revD.kicad_dru
SHA-256 begins 3d7263535140d16d
1. Result
The layout is complete and passes. Spacing and width: no violations under the rules file. Connection: no opens and no shorts
against the engineer’s netlist of 53 nets. The LS-07 requirements that KiCad does not check were measured by script and also
pass.
Before release, engineering must act on four points. Numbers refer to section 11.
Point
What
Needed before
11.1
KiCad was not available for this test. The issued files were tested by script against the rules file. Open
the board in KiCad 8, refill the pour and run the design rule check once.
Files go to Mississippi Valley
Circuits
11.2
The bill of material still calls for 2 oz copper. This board must be ordered in 1 oz. The board house will
not accept it in 2 oz.
Bare-board order
11.3
Line terminal J1 is rated 10 A and will carry 14.5 A. Change it to TB20-762-2. The land pattern is the
same, so the bare board is not affected.
Parts order
11.4
The re-used plugs on the load wiring must be confirmed for 14.4 A and 12.0 A.
Installation
2. Pollution degree
Degree 3. Rev C was degree 2 because the board sat in a closed, gasketed compartment. Ms. Kaplan’s letter of October 19,
2026 moves it to the side console, which has louvers on its lower panel and stands over the steam generator’s vent. Flour film
settles there within a week, and the inside of the panel is wet on most mornings. That is dry pollution made conductive by
condensation that is to be expected (LS-07 para 3.1). The customer asks for no coating, so the one-degree credit of para 3.2 is
not available.
Working voltage is 240 V, so the “over 125 to 250 V, degree 3” row of Table 1 applies. The core probe, keypad and all other
low-voltage circuits count as touchable (para 2.2), so the full reinforced spacing is held to all of them.
3. Rule values and measured results
All figures in mm. Coordinates are from the top left corner of the board, y downward, as in the Rev C record.
Rule (name in the rules file)
Rev C
Required
Least
measured
Where
Mains to low voltage, reinforced, plan view,
both layers, everywhere except across the
OK1 slot (mains_to_low_voltage)
5.0
8.0
8.10
L1 bus (top), lower edge y = 42.10, to edge of ground pour
(bottom), y = 50.20, at x = 86 to 115
Mains to low voltage at OK1, surface path
round the slot (OK1_across_slot, plus script)
5.0
8.0
9.31
OK1 pin 1 to pin 4, round the left end of the slot. Pin 2 to pin
3 is 9.58 round the right end. See section 4
Mains to earthed metal, basic, from true
outline (mains_to_earthed_metal)
2.5
4.0
5.46
H5 standoff corner to L1 at (64.0, 33.5). H1: 5.58 to J3-1.
H2: 24.30. H3, H4: over 50
Mains net to a different mains net, functional
(mains_to_mains)
2.0
3.2
3.23
K2-4 to the L1 track at K2-3, (99.4, 36.2). Same figure at K1
K1, K2 contact pins, pads only (K1_,
K2_contact_pins)
-
2.8 *
2.88
Pins 3 and 4, 5.08 pitch
K3 contact pins, pads only (K3_contact_pins)
-
2.5 *
2.50
Pins 3 to 4 and 6 to 5, 5.0 pitch
OK1 input pins and the tracks serving them
(OK1_input_pins)
0.9
0.9 *
0.94
Pins 1 and 2, 2.54 pitch
Low voltage gap (lv_minimum)
0.2
0.2
0.20
J5 pins, as Rev C
Low voltage track (lv_minimum)
0.2
0.2
0.25
General signal width
OB-440 Rev D layout test record
Page 1 of 9

--- page 2 of 9 ---
Rule (name in the rules file)
Rev C
Required
Least
measured
Where
5 V and 12 V track (supply_track)
-
0.5
0.50
U5 supply, (36.9, 85.3). At J5-2 it is 0.25, within 4 mm of the
0.3 mm contact (para 5.3)
Mains track width (mains_track)
0.8
0.8
1.00
Fuse, door-sense and PS1 tracks
Copper to board edge and slot
(edge_and_slot)
-
0.5
1.00
Ground pour at the board edge. Slot to nearest copper is
2.01, OK1 pads
Via ring / hole (MVC_via)
-
0.13 / 0.25
0.175 / 0.35
All vias 0.7 / 0.35
* Component exception, functional spacing only (LS-07 paras 4.5 and 7.2). Each rule names its component and reason. Every conductor using it
was measured to lie within 4 mm of the centre of the pin it serves (furthest point 3.48 mm, at OK1). No exception is made to the basic or reinforced
spacing.
4. Isolation slot at OK1
The two pin rows of OK1 are 6.02 mm apart between pads. That met the 5.0 mm of Rev C but not the 8.0 mm now required,
and para 4.5 gives no allowance. A slot 2.0 mm wide and 10.5 mm long is routed under OK1, centred at (36.25, 47.81),
running from x = 31.0 to 41.5. It is drawn as a closed outline on Edge.Cuts. The shortest surface path is then 9.31 mm.
At degree 3, the usual practice counts a groove only if it is at least 1.5 mm wide. This slot is 2.0 mm, which also meets the
board house’s 1.0 mm minimum. All 20 mains to low-voltage pairs at OK1 that are under 8.0 mm in a straight line were
measured round the slot and pass. KiCad 8 measures only the straight line, so the rules file holds that line at 6.0 mm for OK1’s
own pads and tracks. The ground pour is not excused: it is set back to 8.15 mm.
5. Load conductors and copper weight
Sized by IPC-2221 for outer layers, I = 0.048 x dT0.44 x A0.725, at 20 °C rise and 1 oz (35 µm) finished copper. L1 carries all
three loads plus PS1 and door sensing: 12.0 + 2.0 + 0.4 + 0.1 = 14.5 A.
Conductor
Current, A
Required width, mm
Actual width, mm
Calculated rise, °C
Layer
L1, J1-1 to K3-3 and K3-6
14.5
7.89
8.50
18
Top
L2 common, J2-1 to J1-2
14.4
7.81
8.50 on each layer
17 if one layer
carried it all
Top and
bottom in
parallel
OUT3 steam, K3-4 and K3-5 to J2-2
12.0
6.07
6.50 on each layer
18 if one layer
carried it all
Top and
bottom in
parallel
OUT2 fan, K2-4 to J2-3
2.0
0.51 (0.8 by para 5.2)
1.50
3
Top
L1 bus, K3 to K2-3
2.4
0.66 (0.8)
1.50
5
Top
OUT1 deck, K1-4 to J2-4; L1 bus to K1-3
0.4
0.06 (0.8)
1.50
under 1
Top
L1 to F1; L1_F; L2 to RV1, PS1 and OK1
under 0.1
0.01 (0.8)
1.00
under 1
Top / bottom
The actual width is the narrowest section outside the 3 mm zone at the pads (para 5.1). L2 and OUT3 each meet the limit on
one layer alone. L1 is on the top only, because the Rev C L2 branch to RV1 crosses under it on the bottom at y = 21.
Copper weight: 1 oz. 2 oz cannot be used on this board. At 2 oz the board house needs a 0.25 mm gap, and the J5 contacts
are 0.20 mm apart. The J5 pattern is fixed by the display cable. 2 oz would also fail on the mask web between the J5 pads
(0.10 against 0.15) and on the via ring (0.175 against 0.20). Different weights on one board are not offered. With 1 oz the
conductors above carry the load, and Mr. Stone’s order accepts 1 oz on that condition.
6. Connection
Compared with OB-440_revD_netlist.csv: 206 connections, 53 nets. No opens, no shorts. Every pad is on its netlist net. The
only differences are the five U1 lines settled or moved by layout in section 7. Parts and land patterns agree with the Rev D bill
of material. D3 and R9 are gone. A second, separately written raster check gave the same result.
OB-440 Rev D layout test record
Page 2 of 9

--- page 3 of 9 ---
7. U1 pin table (ATmega328P-AU, TQFP-32)
For firmware 5.0. Two signals moved and three were added. All other pins are as Rev C. Changed pins are shaded.
Pin
Port
Signal
Change
Pin
Port
Signal
Change
1
PD3
VENT_PWM
New. OC2B, hardware
PWM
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
HUM_AIN
New. Analog input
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
SETPOT
Moved from pin 23
7
PB6/XTAL1
XTAL1
23
PC0
BUZZ
Moved from pin 1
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
TC2_CS
New. Digital output
11
PD7
K1_DRV
27
PC4
EE_SDA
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
Why the pins could not simply be filled in. The order offers pins 19, 22 and 26 for the three new signals. Pins 19 and 22
(ADC6, ADC7) are analog inputs only and cannot drive an output, and none of the three has a PWM output. HUM_AIN can use
one of the analog pins. VENT_PWM needs a timer pin. TC2_CS needs a digital pin.
Pins 9, 10 (relay drives), 13 (DISP_BL) and 15 (MOSI) may not or need not move, so the PWM pin must come from pin 1
(BUZZ) or pin 14 (DISP_CS). The signal displaced and TC2_CS both need digital pins, but only pin 26 is free. One analog
signal therefore has to go to an analog-only pin. Two moves is the least possible. BUZZ was chosen over DISP_CS because
it is a plain on/off output, and because pin 1 is on Timer2, so the vent and back-light frequencies can be set separately.
SETPOT was chosen over KEY_A because its new pin is next to its old one.
Notes for Ms. Park. (a) VENT_PWM is OC2B, Timer2. DISP_BL stays on OC1A, Timer1. A Timer2 prescaler of 64 gives
977 Hz in fast PWM at 16 MHz. (b) Q1 is an open-drain output and inverts: VENT_PWM high pulls J9-2 low. R16 holds Q1 off
during reset. (c) SETPOT is read on ADC channel 7 and HUM_AIN on channel 6. (d) TC2_CS has no pull-up, as TC1_CS.
Drive both high before the first SPI transfer. (e) BUZZ is still high for on.
8. Choices made by layout
Choice
Reason
K3 stands with coil pin 1 on the Rev C position
The 12 V feed stays in place, and 17.6 mm is kept between its coil and contact pads. Both COM
pins and both NO pins are connected.
L2 runs straight from J1 to J2, above H5
The Rev C L2 track passed 1.2 mm from the new screw head. The least distance from L2 to H5 is
now 7.71 mm.
The slot, rather than moving OK1 pins
The bill of material and pattern fix OK1 at 7.62 mm row spacing. A slot is free of charge at the
board house.
No-copper areas of 4.5 mm radius at H1 to H5,
both layers
Keeps copper out from under screw heads and standoffs even if the pour is refilled (para 4.3). The
7.0 A/F hex standoff is 8.08 mm across corners, wider than the screw head, so it sets the true
outline.
U5 circuit at J7, R14 and C14 at J8, Q1, R15
and R16 at J9
Each group is beside its terminal. The TC2 pair runs side by side on the top layer without vias.
C13 is 1.3 mm from U5 pin 4.
OB-440 Rev D layout test record
Page 3 of 9

--- page 4 of 9 ---
9. What moved from Rev C
451 of 498 track segments and 110 of 112 vias are where they were. The outline, all Rev C connectors, H1 to H4 and PS1
have not moved. All 32 connector pins and 5 holes match SK-440-D to within 0.001 mm. The following changed besides the
ECO items:
Item
Change
Rule that required it
D1, R8
Moved 2.8 mm down, to y = 51.4
Reinforced 8.0
Ground pour
Upper edge from y = 47.0 to 50.2, set back further at OK1. Islands with no
ground connection are now removed
Reinforced 8.0
12 V track to K3 and K2
Moved down, clear of the L1 conductor and of K3 pin 8
Reinforced 8.0
L2 branch to OK1
From x = 38.3 to 39.6. It was 2.0 mm from R1 and R2
Functional 3.2
L1 bus to K2 and K1
From y = 41.0 to 41.35. It was 2.93 mm from K2 pin 4
Functional 3.2
Text
Company name moved and board number made smaller, to clear J9.
Board text and title block now read Rev D, title block dated November 16,
2026
New connector
10. Other LS-07 checks by script
Para
Check
Result
4.3
No copper under a screw head or
standoff
Pass. Nearest copper to the standoff outline is the ground pour at H3 and H4, 0.46 mm
6.1
100 nF within 6 mm of a supply pin
Pass, pad to pad: U1 2.6 (C6) and 4.2 (C4), U2 2.3 (C2), U4 3.8 (C8), U5 1.3 (C13), U6 1.1
(C9). U3 is a transistor array with no supply pin
6.2
Thermocouple pairs
Pass. TC1 and TC2 on the top layer only, no vias, over 39 mm from any mains conductor
6.3
Ground plane
One unbroken piece, 6586 mm2. All ground pins reach it. New low-voltage tracks use the bottom
layer only for short crossings
PC-2
Board house limits at 1 oz
Pass. Gap 0.20 (0.15), track 0.25 (0.15), mask web 0.10 (0.10), via ring 0.175 (0.13), hole 0.35
(0.25), slot 2.0 (1.0)
11. Matters for engineering
None of these is layout’s to change. The circuit, bill of material, mounting drawing and netlist have been left as issued.
No.
Finding
Recommended
Owner
11.1
The test was made by script on the issued files,
because KiCad was not available. The script reads
the rules file and applies it, but it is not KiCad.
Open the board in KiCad 8 with the rules file beside it, press B
to refill, and run the check. Expect no clearance, width or
connection errors. Expect one courtyard notice for J3 and F1,
unchanged from Rev C, and footprint-library notices on any
computer without the MOCR library.
Mr. Stone
11.2
BOM item 58 calls for 2 oz copper. The board
house will not accept this board at 2 oz (section 5).
Change item 58 to 1 oz finished, and order to 1 oz. This also
saves $6.45 a board ($161.25 on 25) and 4 working days.
Mr. Stone
11.3
BOM item 19: J1 is TB10-762-2, rated 10 A. All
load current enters here, 14.5 A for up to forty
minutes.
Change J1 to TB20-762-2, 20 A. The BOM note at J2 says the
TB20-762 is made 2- to 12-way on the same pattern.
Mr. Stone
11.4
The customer wishes to re-use the plugs on the
load wiring. At Rev C those wires carried 3.6 A at
most. J2-1 will now carry 14.4 A and J2-2 12.0 A.
Confirm the rating of the plugs and the wire size, or supply new
20 A plugs and wiring for J1, J2-1 and J2-2.
Mr. Stone, Ms.
Kaplan
11.5
The slot lengthens the path on the board, not on
the body of OK1. The papers do not give the
surface distance over the body of OK1 (or of PS1
and the relays). Parts of 7.62 mm row spacing
often have less than 8 mm.
Obtain the maker’s figure and approval for reinforced insulation
at 240 V, degree 3. If OK1 falls short, use a wide-lead type,
which needs a new pattern. Confirm also the contact-pin
approvals relied on in section 3 (K1, K2, K3, OK1).
Mr. Stone
11.6
SK-440-D does not give the standoff height. Mains
leads project from the solder side toward the
earthed chassis.
Keep at least 4.0 mm between the longest trimmed lead and the
chassis, or fit an insulating sheet.
Mr. Dean
OB-440 Rev D layout test record
Page 4 of 9

--- page 5 of 9 ---
No.
Finding
Recommended
Owner
11.7
The PS1 heat spreader is clamped to the panel
(drawing note 3), so it is earthed metal. Its outline
is not in the papers and its distance to PS1 pins 1
and 2 could not be measured.
Confirm from the module data that the spreader is insulated for
this use, or is 4.0 mm or more from the mains pins.
Mr. Stone, Mr.
Dean
11.8
The steam circuit has no fuse on the board, and
the supply is a 30 A branch. The conductors are
sized for 14.5 A. At a steady 30 A the L1 conductor
would rise about 92 °C by the same formula.
Consider a 20 A branch breaker or fuse at the console, subject
to the local electrical code.
Mr. Stone
11.9
The netlist and ECO text do not match the final
pins.
Enter in the netlist: VENT_PWM U1-1, HUM_AIN U1-19,
TC2_CS U1-26, SETPOT U1-22 (was 23), BUZZ U1-23 (was
1). Correct the “Controller pins” paragraph of the order.
Mr. Stone
11.10
Rev C boards are spaced for degree 2.
Do not fit Rev C boards or spares in the side console.
Ms. Begay
12. How the test was made
The issued board file, rules file, netlist, bill of material and DXF were read by script. Each copper shape was rebuilt to full size,
and 1,814 pairs on the same layer were compared with the rule that applies to them, later rules first, as KiCad does. The 8.0
mm was then measured in plan across both layers. The pour was filled by the same script to the settings in the file (0.3 mm
clearance, 0.25 mm least width, 0.6 mm spokes). Run on the Rev C board, the script returned the figures in the 2021 record
(5.25, 6.02 and 2.00 mm).
Check plots follow: A component side, B top copper, C bottom copper, D details of OK1 and K3.
OB-440 Rev D layout test record
Page 5 of 9

--- page 6 of 9 ---
0
10
20
30
40
50
60
70
80
90
100
110
120
130
140
150
0
10
20
30
40
50
60
70
80
90
100
J3
J1
J2
F1
RV1
PS1
R1
R2
OK1
K3
K2
K1
U1
U3
U2
U4
U6
Q2
J4
J5
J6
J10
BZ1
Y1
C10
C11
C1
C2
C3
C4
C5
C6
C7
C8
C9
C12
R3
R4
R5
R6
R7
D2
R8
D1
R10
R12
H1
H2
H3
H4
J7
J8
J9
U5
C13
C14
R13
R14
R15
R16
Q1
H5
OB-440  REV D
MERAMEC OVEN CONTROL  ST LOUIS MO
240V~ LINE AREA
Plot A. Component side
Silkscreen, pads, edge, OK1 slot. True outline of the fixings (8.0 mm screw head) dashed. Scale 1.6:1.
Plotted from OB-440_revD.kicad_pcb as issued. Origin top left corner of board, y downward, mm. Check plot only, not for manufacture.
OB-440 Rev D layout test record
Page 6 of 9

--- page 7 of 9 ---
0
10
20
30
40
50
60
70
80
90
100
110
120
130
140
150
0
10
20
30
40
50
60
70
80
90
100
L1
8.5 wide
L1  8.5 wide, 14.5 A
L2  8.5 wide, 14.4 A
OUT3
6.5 wide
12.0 A
L1 1.5 wide, 2.4 A
OUT2
OUT1
H1
H2
H3
H4
H5
Plot B. Top copper (F.Cu), seen from the component side
Mains group orange, low-voltage group blue. Screw-head outlines dashed. Scale 1.6:1.
Plotted from OB-440_revD.kicad_pcb as issued. Origin top left corner of board, y downward, mm. Check plot only, not for manufacture.
OB-440 Rev D layout test record
Page 7 of 9

--- page 8 of 9 ---
0
10
20
30
40
50
60
70
80
90
100
110
120
130
140
150
0
10
20
30
40
50
60
70
80
90
100
L2  8.5 wide (parallel)
OUT3
6.5 wide
(parallel)
L2
DOOR
GND pour
GND pour edge at y = 50.2
H1
H2
H3
H4
H5
Plot C. Bottom copper (B.Cu), seen through the board from the component side
Mains group orange, low-voltage tracks blue, ground pour pale blue as filled. Standoff outlines dashed. Scale 1.6:1.
Plotted from OB-440_revD.kicad_pcb as issued. Origin top left corner of board, y downward, mm. Check plot only, not for manufacture.
OB-440 Rev D layout test record
Page 8 of 9

--- page 9 of 9 ---
27.5
30.0
32.5
35.0
37.5
40.0
42.5
45.0
40.0
42.5
45.0
47.5
50.0
52.5
55.0
57.5
60.0
OK1 slot, scale about 6:1
9.31 mm
9.58 mm
slot 2.0 x 10.5
pin 1
pin 2
pin 3
pin 4
6.02 direct
60
65
70
75
80
85
90
95
20
25
30
35
40
45
50
55
60
K3, H5 and the low-voltage boundary, scale about 3:1
L1 8.5
OUT3 6.5
K3-3
K3-6
K3-4
K3-5
H5
8.20
5.46
Plot D. Details: OK1 isolation slot, and steam relay K3
Both copper layers overlaid, seen from the component side. Mains orange, low voltage blue, ground pour pale blue.
Plotted from OB-440_revD.kicad_pcb as issued. Origin top left corner of board, y downward, mm. Check plot only, not for manufacture.
OB-440 Rev D layout test record
Page 9 of 9
```
