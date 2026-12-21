# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LCN-200\_D.kicad\_dru

[Open the file](output/LCN-200_D.kicad_dru) · KICAD_DRU file, 1 KB

```
(version 1)

# ERL DS-107 sec 5: line voltage to SELV, reinforced, 277 V
(rule "mains_to_selv"
  (constraint clearance (min 8.0mm))
  (condition "A.NetClass == 'MAINS' && B.NetClass != 'MAINS'"))
```

## LCN-200\_D.kicad\_pcb

[Open the file](output/LCN-200_D.kicad_pcb) · KICAD_PCB file, 221 KB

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
		(date "2026-03-13")
		(rev "D")
		(company "Elden Ridge Lighting Manufacturing, Inc.")
		(comment 1 "DWG NO. 41-0220-PCB")
		(comment 2 "DRAWN: N. KHOURY   CHECKED:")
		(comment 3 "ECO 26-014")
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
		(pcbplotparams
			(layerselection 0x00010fc_ffffffff)
			(plot_on_all_layers_selection 0x0000000_00000000)
			(disableapertmacros no)
			(usegerberextensions no)
			(usegerberattributes yes)
			(usegerberadvancedattributes yes)
			(creategerberjobfile yes)
			(dashed_line_dash_ratio 12.000000)
			(dashed_line_gap_ratio 3.000000)
			(svgprecision 4)
			(plotframeref no)
			(viasonmask no)
			(mode 1)
			(useauxorigin no)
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
			(plotvalue yes)
			(plotfptext yes)
			(plotinvisibletext no)
			(sketchpadsonfab no)
			(subtractmaskfromsilk no)
			(outputformat 1)
			(mirror no)
			(drillshape 1)
			(scaleselection 1)
			(outputdirectory "")
		)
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
	(footprint "Capacitor_SMD:C_1206_3216Metric"
		(layer "F.Cu")
		(uuid "01ef7bdb-5107-4a87-892a-47ffa8b3d6ed")
		(at 132 123)
		(property "Reference" "C3"
			(at 0 -2 0)
			(layer "F.SilkS")
			(uuid "e9f7f982-9826-4b13-8653-90d8b539576e")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "10uF 16V"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "bb0fc400-a9ba-41c1-8aaf-017b9df67493")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Capacitor_SMD:C_1206_3216Metric"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "373a9e10-76bf-4546-84d0-274ab3c88295")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "07673962-fa77-4d34-8ee0-e70514526f12")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "e058262b-989a-4baf-9d63-ee396a7d6a44")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/85e298af-a7e6-451c-9163-3db0e90e48b8")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr smd)
		(fp_line
			(start -0.71 -0.91)
			(end 0.71 -0.91)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "1e5214d8-55d7-4498-a77c-56b5389659d9")
		)
		(fp_line
			(start -0.71 0.91)
			(end 0.71 0.91)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "ce87b25d-fe59-4bc2-b9fb-e2ea31724b64")
		)
		(fp_line
			(start -2.3 -1.15)
			(end 2.3 -1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "fbaae6e3-58d7-487d-b196-fb7312b72080")
		)
		(fp_line
			(start -2.3 1.15)
			(end -2.3 -1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "61a5749e-249a-47ef-a7c4-2632314839f0")
		)
		(fp_line
			(start 2.3 -1.15)
			(end 2.3 1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "960839a7-c192-4774-890a-6f36963e058a")
		)
		(fp_line
			(start 2.3 1.15)
			(end -2.3 1.15)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "29f44f8c-f1e9-4480-a797-3ba63cc95bda")
		)
		(fp_line
			(start -1.6 -0.8)
			(end 1.6 -0.8)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "44a02d39-be66-4ef7-a8d3-a6db9d36fa29")
		)
		(fp_line
			(start -1.6 0.8)
			(end -1.6 -0.8)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "12ff11db-d7ac-461d-bc67-88942f442ea4")
		)
		(fp_line
			(start 1.6 -0.8)
			(end 1.6 0.8)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "b82b615e-6114-4d1c-bde5-7388c365c01d")
		)
		(fp_line
			(start 1.6 0.8)
			(end -1.6 0.8)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "41b2f4ab-cff1-423d-b4c0-204ce20d3e2f")
		)
		(pad "1" smd roundrect
			(at -1.475 0)
			(size 1.15 1.8)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.217)
			(net 3 "+5V")
			(uuid "f8cc013f-05bd-429c-8e70-b96f9eab1ba9")
		)
		(pad "2" smd roundrect
			(at 1.475 0)
			(size 1.15 1.8)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.217)
			(net 9 "GND")
			(uuid "493f0556-e9b8-4466-b2dd-77d55565e21d")
		)
	)
	(footprint "Resistor_SMD:R_0603_1608Metric"
		(layer "F.Cu")
		(uuid "06865e50-f0cb-4645-b117-d1e67f5a0657")
		(at 145 90 90)
		(property "Reference" "R10"
			(at 0 -1.5 90)
			(layer "F.SilkS")
			(uuid "0c193683-6eea-40cc-a9b1-41714b1eb570")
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
			(uuid "28c49fa4-2b01-45e2-a26a-cd70bfd9ddba")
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
			(uuid "36dd15a7-6ada-4796-b3f1-368bf7a21d69")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "f7d5b25d-3047-4852-adf4-45131625a3cd")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "fd7933e1-1f96-469f-9136-96cec92b5099")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/9aa597b2-cebd-4944-87c8-adc50e3a9c1b")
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
			(uuid "6ceb5442-00a6-4bdf-8103-3af122e7b6e9")
		)
		(fp_line
			(start -0.24 0.52)
			(end 0.24 0.52)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "4f5f783f-dd5d-4aa7-b8ad-2136a52caf05")
		)
		(fp_line
			(start 1.48 -0.73)
			(end 1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "e6ba1488-5f70-49cb-8a99-af984a371a8f")
		)
		(fp_line
			(start -1.48 -0.73)
			(end 1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "72c7b9b1-6a48-455b-96f6-e0d2463d3276")
		)
		(fp_line
			(start 1.48 0.73)
			(end -1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "c998d55d-58ca-40b3-aa19-45a7b1450087")
		)
		(fp_line
			(start -1.48 0.73)
			(end -1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "77a17200-c53c-412b-a239-4ae37f291df5")
		)
		(fp_line
			(start 0.8 -0.41)
			(end 0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "f63d1708-6a20-478b-a880-bee978580bee")
		)
		(fp_line
			(start -0.8 -0.41)
			(end 0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "a9f4a053-540a-4b01-afce-d97fca6fa549")
		)
		(fp_line
			(start 0.8 0.41)
			(end -0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "995ad4e8-3e26-4317-952c-06b115bc4343")
		)
		(fp_line
			(start -0.8 0.41)
			(end -0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "3468c954-5c5e-4820-b897-408ab936a801")
		)
		(pad "1" smd roundrect
			(at -0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 10 "LED_A")
			(uuid "4d54dc80-176c-43ab-a8d1-ab6250323733")
		)
		(pad "2" smd roundrect
			(at 0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 11 "LED_ST")
			(uuid "77e1a8aa-399d-48e5-bfe3-4ddc81444bae")
		)
	)
	(footprint "TestPoint:TestPoint_Pad_D1.5mm"
		(layer "F.Cu")
		(uuid "0a9a47f5-7b01-4850-b900-23f555b11509")
		(at 132 129.5)
		(property "Reference" "TP2"
			(at 2.5 0 0)
			(layer "F.SilkS")
			(uuid "6508d5d5-c3dc-4b84-b4fa-bd0a04fa9515")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "+5V"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "0a135461-0d4b-4586-81ad-7fc97cc15707")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "TestPoint:TestPoint_Pad_D1.5mm"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "cab05680-236c-4c4b-9141-5bcb105619a4")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "2d2832aa-d47c-4afa-b9c0-4077ed418ebd")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "ff9ddcc7-cae0-43f4-b39a-4bb3f42df366")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/fb870e5e-3146-4f11-b4d1-d1ce6aaf770c")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr exclude_from_pos_files exclude_from_bom)
		(fp_circle
			(center 0 0)
			(end 0.95 0)
			(stroke
				(width 0.12)
				(type solid)
			)
			(fill none)
			(layer "F.SilkS")
			(uuid "64555472-0266-4ef7-85e8-cbc84133c856")
		)
		(fp_line
			(start -1.25 -1.25)
			(end 1.25 -1.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "de1db942-03a5-4f4e-93b3-985202b65ac9")
		)
		(fp_line
			(start -1.25 1.25)
			(end -1.25 -1.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "9e60e92f-4ea1-4112-9311-97582ee970ae")
		)
		(fp_line
			(start 1.25 -1.25)
			(end 1.25 1.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "07dbcb27-8189-4f6b-bb91-ce6259faa855")
		)
		(fp_line
			(start 1.25 1.25)
			(end -1.25 1.25)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "4d5b0ffd-34ef-4302-b270-5e6585f7a037")
		)
		(pad "1" smd circle
			(at 0 0)
			(size 1.5 1.5)
			(layers "F.Cu" "F.Mask")
			(net 3 "+5V")
			(uuid "d0e39c34-e317-4c83-afdc-73703a66014f")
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
		(property "Datasheet" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "6b196ce8-05c3-4962-a213-c7066e11619f")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "b418d2fd-dc34-4733-9ccb-a5f26d807116")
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
	(footprint "MountingHole:MountingHole_3.2mm_M3"
		(layer "F.Cu")
		(uuid "17c58a4a-fae3-4527-8f59-a514338514d9")
		(at 185.5 74.5)
		(property "Reference" "H2"
			(at 0 -4.1 0)
			(layer "F.SilkS")
			(hide yes)
			(uuid "875c0fe5-3ec5-427f-b27f-c3255b74b2dd")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "M3"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "19c8acc0-dbc3-45d7-a1a8-8570553912c0")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "MountingHole:MountingHole_3.2mm_M3"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "8f296d46-22f4-4f9a-865a-669d93620c65")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "8640ace4-dc5a-4801-a80a-00da93686d5b")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "c577d4e4-2eec-4032-bd99-438956ddc43f")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/96e29b70-a475-451d-9935-94c8559da865")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr exclude_from_pos_files exclude_from_bom)
		(fp_circle
			(center 0 0)
			(end 3.45 0)
			(stroke
				(width 0.05)
				(type solid)
			)
			(fill none)
			(layer "F.CrtYd")
			(uuid "8862d36e-3bb5-49dc-b2b9-9d65aea078a6")
		)
		(pad "" np_thru_hole circle
			(at 0 0)
			(size 3.2 3.2)
			(drill 3.2)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(uuid "88f948eb-981a-40e5-a0a7-343b1538a5d3")
		)
	)
	(footprint "Capacitor_SMD:C_0603_1608Metric"
		(layer "F.Cu")
		(uuid "23fdf322-5b9d-4536-9bab-639be39239eb")
		(at 155 98)
		(property "Reference" "C8"
			(at 0 1.3 0)
			(layer "F.SilkS")
			(uuid "5fc87561-2555-4432-ad3c-d28920d18048")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "100nF 16V"
			(at 0 0 180)
			(layer "F.Fab")
			(uuid "0d379c7c-8ded-4207-a084-85856a6e6f9c")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Capacitor_SMD:C_0603_1608Metric"
			(at 0 0 180)
			(layer "F.Fab")
			(hide yes)
			(uuid "118e4031-f939-4796-807e-bf0c23be60dd")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "dab2acfa-018c-4641-81d0-60e72d0d16c8")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "cf9fd3a8-1adb-470d-8354-962686c640a0")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(attr smd)
		(fp_line
			(start -0.14 -0.51)
			(end 0.14 -0.51)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "535a7e70-f8d0-40a1-bb33-71d5a9a53fe5")
		)
		(fp_line
			(start -0.14 0.51)
			(end 0.14 0.51)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "a1d1dc8b-a167-4fcf-815d-85f4aba7a7bc")
		)
		(fp_line
			(start -1.48 -0.73)
			(end 1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "74bd7388-91dd-4774-b1d0-21636e7d40e9")
		)
		(fp_line
			(start -1.48 0.73)
			(end -1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "3b086233-8c3b-4a17-9a67-bfcb0510a649")
		)
		(fp_line
			(start 1.48 -0.73)
			(end 1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "8d9d4033-276e-4782-b7f1-ad44f4b9cb35")
		)
		(fp_line
			(start 1.48 0.73)
			(end -1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "4dea55b8-30b8-41b2-bd90-39418f5696d3")
		)
		(fp_line
			(start -0.8 -0.4)
			(end 0.8 -0.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "f65c6bf9-c61e-438c-bac7-a7de702f11f5")
		)
		(fp_line
			(start -0.8 0.4)
			(end -0.8 -0.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "2144e7f5-6b7c-4102-bf55-a89aa3e3a233")
		)
		(fp_line
			(start 0.8 -0.4)
			(end 0.8 0.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "b8423104-7a18-421f-a723-6e7ecab4bd6d")
		)
		(fp_line
			(start 0.8 0.4)
			(end -0.8 0.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "7064177e-cefb-4f1f-81c4-5386d24e58d2")
		)
		(pad "1" smd roundrect
			(at -0.775 0)
			(size 0.9 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 9 "GND")
			(uuid "e801249b-79b5-4aa2-9d88-50480ce9dcb0")
		)
		(pad "2" smd roundrect
			(at 0.775 0)
			(size 0.9 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 14 "OCC_IN")
			(uuid "e6a8f5e2-ba50-4efa-9e73-b76b527b8bb1")
		)
	)
	(footprint "Connector_JST:JST_XH_B6B-XH-A_1x06_P2.50mm_Vertical"
		(layer "F.Cu")
		(uuid "2e09eaa7-ea71-4a55-be62-cd8de8c95505")
		(at 185 87 -90)
		(descr "JST XH, 6 position, 2.50 mm, vertical")
		(property "Reference" "J3"
			(at -3.7 0 0)
			(layer "F.SilkS")
			(uuid "0647761d-a5ff-4f1e-9fbc-ba5d30fb0254")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "SENSOR"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "cb29d5f2-dcd0-411d-8e31-b73c690f7223")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Connector_JST:JST_XH_B6B-XH-A_1x06_P2.50mm_Vertical"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "88d50b36-44ff-4670-b561-19563eeb1c05")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 -90)
			(layer "F.Fab")
			(hide yes)
			(uuid "372b6f82-e317-47cf-aad7-5e0d4ee1c652")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 -90)
			(layer "F.Fab")
			(hide yes)
			(uuid "dde4d702-e251-4e87-96a7-ae7671fed236")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/137bb924-ce67-465b-a535-a78bb3453fbc")
		(sheetname "Root")
		(sheetfile "LCN-200.kicad_sch")
		(attr through_hole)
		(fp_line
			(start -2.56 3.51)
			(end -2.56 -2.46)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "a6667ab2-51b8-4f5e-b9ec-5e1ae2644e4e")
		)
		(fp_line
			(start 15.06 3.51)
			(end -2.56 3.51)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "e4d228bc-9945-4d51-8908-7d9292d007b8")
		)
		(fp_line
			(start -2.56 -2.46)
			(end 15.06 -2.46)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "18d1285b-b84d-4be0-b49f-a96b3194177c")
		)
		(fp_line
			(start 15.06 -2.46)
			(end 15.06 3.51)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "7b3ca318-7a90-47f6-a64b-1a45ebfe680f")
		)
		(fp_line
			(start -2.85 -2.75)
			(end -2.85 -1.5)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "d74434f7-cfda-4330-a5fb-3310bc61cf0f")
		)
		(fp_line
			(start -2.85 -2.75)
			(end -1.6 -2.75)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "4470496d-fce2-45e3-b765-f317ab688d4e")
		)
		(fp_line
			(start -2.95 3.9)
			(end -2.95 -2.85)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1423edb0-5ad0-4c75-9824-cdf5037b4614")
		)
		(fp_line
			(start 15.45 3.9)
			(end -2.95 3.9)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "32d44b3c-366f-4672-ae57-f171e6e5cd2b")
		)
		(fp_line
			(start -2.95 -2.85)
			(end 15.45 -2.85)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "cdccf5df-b0fb-4624-b13b-d2c092c20970")
		)
		(fp_line
			(start 15.45 -2.85)
			(end 15.45 3.9)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "caccf57b-0609-47d4-a1b1-400eac9c3782")
		)
		(fp_line
			(start -2.45 3.4)
			(end -2.45 -2.35)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "e4c56964-bedc-4935-84dc-f1ccb36bc6ed")
		)
		(fp_line
			(start 14.95 3.4)
			(end -2.45 3.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "74865737-c773-44ca-98a6-766713b6c5b9")
		)
		(fp_line
			(start -2.45 -2.35)
			(end 14.95 -2.35)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "eb4ee0e5-19e3-4fd6-80f5-2bc82d516588")
		)
		(fp_line
			(start 14.95 -2.35)
			(end 14.95 3.4)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "67cdc438-1bc3-4378-9d47-4e82d5535a26")
		)
		(pad "1" thru_hole roundrect
			(at 0 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(roundrect_rratio 0.147)
			(net 1 "+12V")
			(uuid "f8802179-6dec-48ba-96eb-1fb26b00880f")
		)
		(pad "2" thru_hole oval
			(at 2.5 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 9 "GND")
			(uuid "c12cb8d0-0b93-4e5e-bef4-2548ee89d244")
		)
		(pad "3" thru_hole oval
			(at 5 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 15 "OCC_SIG")
			(uuid "47e74ac5-e6a9-404d-b08f-db543658ea07")
		)
		(pad "4" thru_hole oval
			(at 7.5 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 3 "+5V")
			(uuid "012d52d4-2057-445c-a4f8-be133fa3cbb9")
		)
		(pad "5" thru_hole oval
			(at 10 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 18 "PHOTO_SIG")
			(uuid "8d429011-f4c0-4cdc-9a3d-c37a8334db2f")
		)
		(pad "6" thru_hole oval
			(at 12.5 0 270)
			(size 1.7 1.95)
			(drill 0.95)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 9 "GND")
			(uuid "31f87ea0-cb43-4a93-9f50-6ca865f3d387")
		)
	)
	(footprint "Resistor_SMD:R_0603_1608Metric"
		(layer "F.Cu")
		(uuid "2e1d2ade-93e5-4094-8b34-836ca3a69d87")
		(at 177.5 102 90)
		(property "Reference" "R8"
			(at -2.2 0 0)
			(layer "F.SilkS")
			(uuid "678f49b2-e71f-486b-9b37-75f7709362ba")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "10k"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "3eb69d6a-4af7-4079-b539-4db248b71d22")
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
			(uuid "335d7521-1337-4cf8-bd5f-64de2dcb2d5c")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "0af4326d-6a5b-44bf-9bce-e5d2cf90f82a")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 90)
			(layer "F.Fab")
			(hide yes)
			(uuid "ace26191-79fd-48d6-a99e-3f215fdccd86")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/14232349-90ab-4373-8ddf-f69daacc31e1")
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
			(uuid "2ff596e0-6882-41b5-94a0-a5f1c1479559")
		)
		(fp_line
			(start -0.24 0.52)
			(end 0.24 0.52)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "183302b1-8e42-42df-89b1-9dc4ca9970ba")
		)
		(fp_line
			(start 1.48 -0.73)
			(end 1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "926aca27-e97b-45b9-bcd7-93d23d2d66c7")
		)
		(fp_line
			(start -1.48 -0.73)
			(end 1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "72955c5a-c126-4b36-b471-37587eaa78e9")
		)
		(fp_line
			(start 1.48 0.73)
			(end -1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "aa1e4c91-d563-4911-8c72-07d3c9e28f72")
		)
		(fp_line
			(start -1.48 0.73)
			(end -1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "0d416d27-e67f-4864-8fcf-cd968006113b")
		)
		(fp_line
			(start 0.8 -0.41)
			(end 0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "e7462ecb-e0d1-4953-9834-0873a7a9142d")
		)
		(fp_line
			(start -0.8 -0.41)
			(end 0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "b0e6f111-6c50-4a8d-a557-c4f8e3119ea0")
		)
		(fp_line
			(start 0.8 0.41)
			(end -0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "9639be35-59b7-4d28-8454-0e929bc75621")
		)
		(fp_line
			(start -0.8 0.41)
			(end -0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "305bb548-f4de-4d19-b5f2-19ba8a1f70ab")
		)
		(pad "1" smd roundrect
			(at -0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 9 "GND")
			(uuid "f23608ad-8b1e-4e77-a796-126780d81fcb")
		)
		(pad "2" smd roundrect
			(at 0.825 0 90)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 18 "PHOTO_SIG")
			(uuid "f182b1a9-9552-4806-989a-0acb68584c0e")
		)
	)
	(footprint "ERL_Connectors:TB_1x02_P7.62mm_Horizontal"
		(layer "F.Cu")
		(uuid "2ee4c538-2eed-4e22-8a5c-bfee6d1d30ff")
		(at 99 97.2 -90)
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
		(property "Datasheet" ""
			(at 0 0 -90)
			(layer "F.Fab")
			(hide yes)
			(uuid "c16f7672-807e-42d8-87ac-f4681772f688")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 -90)
			(layer "F.Fab")
			(hide yes)
			(uuid "2f3b28f8-9fea-45ca-af32-669ffd34f10f")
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
			(start -4.31 5.5)
			(end -4.31 -4.5)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "86a09d76-939d-412c-a5d6-e1559c10c03b")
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
		(pad "1" thru_hole rect
			(at 0 0 270)
			(size 3 3)
			(drill 1.5)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 12 "L_IN")
			(uuid "a96e030a-8be1-4eab-8bee-b02e138b7d01")
		)
		(pad "2" thru_hole circle
			(at 7.62 0 270)
			(size 3 3)
			(drill 1.5)
			(layers "*.Cu" "*.Mask" "In1.Cu" "In2.Cu" "In3.Cu" "In4.Cu" "In5.Cu" "In6.Cu"
				"In7.Cu" "In8.Cu" "In9.Cu" "In10.Cu" "In11.Cu" "In12.Cu" "In13.Cu" "In14.Cu"
				"In15.Cu" "In16.Cu" "In17.Cu" "In18.Cu" "In19.Cu" "In20.Cu" "In21.Cu"
				"In22.Cu" "In23.Cu" "In24.Cu" "In25.Cu" "In26.Cu" "In27.Cu" "In28.Cu"
				"In29.Cu" "In30.Cu"
			)
			(remove_unused_layers no)
			(net 13 "L_SW")
			(uuid "b0a52a49-c661-4000-9e6d-73444660ac57")
		)
	)
	(footprint "Resistor_SMD:R_0603_1608Metric"
		(layer "F.Cu")
		(uuid "2f81c4ab-2de5-42ef-8d42-b9c748f5b3ac")
		(at 157 106)
		(property "Reference" "R3"
			(at 0 -1.3 0)
			(layer "F.SilkS")
			(uuid "e21a7cdb-c527-47be-824f-a6096a3f21eb")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "10k"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "0333b0f0-4f61-43ed-a1f6-9c9acf03d801")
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
			(uuid "e15a5927-6522-4464-a922-34e8d3696dca")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "39ca8db8-64d3-4ac4-bc03-686a3099a3eb")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Description" ""
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "fd205ab6-ed7a-4837-a37f-ef97642be649")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(path "/b1461547-e477-4f43-a1a3-bf7e5f4356f0")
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
			(uuid "5f3bfec7-5402-4f3a-95aa-ddf9ee5b4a25")
		)
		(fp_line
			(start -0.24 0.52)
			(end 0.24 0.52)
			(stroke
				(width 0.12)
				(type solid)
			)
			(layer "F.SilkS")
			(uuid "74928ad1-b182-4b9a-a85b-d6d4b0ee77fb")
		)
		(fp_line
			(start -1.48 -0.73)
			(end 1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "1e996419-7e8f-4f7a-a264-f152fbe2f8e7")
		)
		(fp_line
			(start -1.48 0.73)
			(end -1.48 -0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "66699c97-201d-4a7b-9db6-d40eb0bba523")
		)
		(fp_line
			(start 1.48 -0.73)
			(end 1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "cb6556b3-f4fb-483b-a0e3-80bcca29d250")
		)
		(fp_line
			(start 1.48 0.73)
			(end -1.48 0.73)
			(stroke
				(width 0.05)
				(type solid)
			)
			(layer "F.CrtYd")
			(uuid "6698068c-3325-41f8-ad69-0b4eef303575")
		)
		(fp_line
			(start -0.8 -0.41)
			(end 0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "eb177ea7-6aaa-4aeb-b922-39f962a2a845")
		)
		(fp_line
			(start -0.8 0.41)
			(end -0.8 -0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "23e32710-e6c6-482b-b040-2b899b1aea15")
		)
		(fp_line
			(start 0.8 -0.41)
			(end 0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "f5633c1e-4ac7-4685-bda5-4a83628ee93b")
		)
		(fp_line
			(start 0.8 0.41)
			(end -0.8 0.41)
			(stroke
				(width 0.1)
				(type solid)
			)
			(layer "F.Fab")
			(uuid "0d2960c9-1ab0-4c89-9f7a-1e3f8e74eee2")
		)
		(pad "1" smd roundrect
			(at -0.825 0)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 8 "DIM_PWM")
			(uuid "693b91e1-4658-4990-9909-ed5fe2091082")
		)
		(pad "2" smd roundrect
			(at 0.825 0)
			(size 0.8 0.95)
			(layers "F.Cu" "F.Paste" "F.Mask")
			(roundrect_rratio 0.25)
			(net 6 "DIM_FLT")
			(uuid "ddaceeab-db2d-412d-a868-a3411046866a")
		)
	)
	(footprint "Package_TO_SOT_SMD:SOT-223-3_TabPin2"
		(layer "F.Cu")
		(uuid "40dc1fc7-5a56-440a-8778-8bc0ed322922")
		(at 135 116 180)
		(property "Reference" "U1"
			(at 0 4.3 0)
			(layer "F.SilkS")
			(uuid "4e87146a-b704-4b6b-b968-25c13a4b382a")
			(effects
				(font
					(size 0.8 0.8)
					(thickness 0.12)
				)
			)
		)
		(property "Value" "AMS1117-5.0"
			(at 0 0 0)
			(layer "F.Fab")
			(uuid "a29db6d5-95e6-4b95-ae38-6653ad258786")
			(effects
				(font
					(size 0.5 0.5)
					(thickness 0.08)
				)
			)
		)
		(property "Footprint" "Package_TO_SOT_SMD:SOT-223-3_TabPin2"
			(at 0 0 0)
			(layer "F.Fab")
			(hide yes)
			(uuid "25b27215-5786-4637-ba6d-8904612d9635")
			(effects
				(font
					(size 1.27 1.27)
					(thickness 0.15)
				)
			)
		)
		(property "Datasheet" ""
			(at 0 0 180)
			(layer "F.Fab")
			(hide yes)
			(uuid "5fb155ba-0079-44c7-9114-6344d4c82e96")
			(effects

… (the rest is in the original file)
```

## LCN-200\_D.kicad\_pro

[Open the file](output/LCN-200_D.kicad_pro) · KICAD_PRO file, 6 KB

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
        "min_copper_edge_clearance": 0.5,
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
        "min_via_annular_width": 0.15,
        "min_via_diameter": 0.5,
        "solder_mask_to_copper_clearance": 0.0,
        "use_height_for_length_calcs": true
      },
      "track_widths": [
        0.0,
        0.25,
        0.5,
        0.8,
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
    "filename": "LCN-200_D.kicad_pro",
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
        "track_width": 0.8,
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
      "netlist": "LCN-200_D.net",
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

## LCN-200\_D\_check\_report.pdf

[Open the file](output/LCN-200_D_check_report.pdf) · PDF, 31 KB

```
--- page 1 of 3 ---
LCN-200 Rev D check report   ECO 26-014   03/13/2026
Page 1 of 3
LCN-200 Rev D check report
Elden Ridge Lighting Manufacturing, Inc. | 41-0220-PCB | ECO 26-014 | per DS-107 Rev F section 9 | dimensions in mm
Board file
LCN-200_D.kicad_pcb, Rev D, with LCN-200_D.kicad_pro and LCN-200_D.kicad_dru
Date
03/13/2026
Compared to
LCN-200_D.net, Rev D, released 03/10/2026
Tools
KiCad 8.0.9 design rule check, all severities reported, plane refilled first. A separate geometry and netlist check, reading the
board and netlist files directly, covers what KiCad does not test.
File check
SHA-256 of the board file checked: 2a58544f377626b833aa02244de1219f
f98336113d3ada865219b07dbdec93b3
Engineering review
Name / date:
Result
Check
Result
Design rule check (9.1)
0 errors, 0 warnings, 0 unconnected, 0 footprint errors
Netlist comparison (9.2)
0 differences. 39 parts, 95 pins, 28 nets
Smallest line-to-SELV distance
8.50 mm against 8.0 required. L_SW track at K1 (F.Cu) to the GND plane edge (B.Cu), measured in plan with
board thickness ignored. Nearest SELV track or pad is 9.00 mm, the +5V track at x = 130.25.
Smallest line-to-line distance
3.75 mm against 3.0 required, L_IN to L_SW tracks. At the K1 contact pads, 4.70 mm.
Warnings left standing
None
Rule values used, with the smallest value found on the board
DS-107 Rev F rule
Project key / source
Value
Found
Where
Minimum clearance
min_clearance
0.20
0.218
C5.2 to GND via at C5.1, as Rev C
Minimum track width
min_track_width
0.20
0.25
Default class
Via annular ring
min_via_annular_width
0.15
0.15
All vias are 0.60 / 0.30
Via diameter
min_via_diameter
0.50
0.60
Drilled hole
min_through_hole_diameter
0.30
0.30
Vias
Copper to board edge
min_copper_edge_clearance
0.50
0.50
GND plane. Next nearest is TP2 at 1.75
Copper to hole
min_hole_clearance
0.25
0.25
GND plane at mounting holes H2, H4
Hole to hole
min_hole_to_hole
0.25
1.38
DIM_PWM via to RLY_CTL via
Line to SELV
mains_to_selv, .kicad_dru
8.00
8.50
See above
Line to line
MAINS class clearance
3.00
3.75
Net class
Width required
Width found
Tracks
Clearance
Via
Default
0.25
0.25, all
152
0.20
0.60 / 0.30
PWR_5V
0.50
0.50, all
33
0.20
0.80 / 0.40, none used
PWR_12V
0.80
0.80, all
39
0.20
0.80 / 0.40, none used
MAINS
3.00
3.00, all
7
3.00
No vias, none found

--- page 2 of 3 ---
LCN-200 Rev D check report   ECO 26-014   03/13/2026
Page 2 of 3
Counts by check
KiCad check
Count
KiCad check
Count
Clearance, including mains_to_selv
0
Shorts
0
Tracks crossing
0
Unconnected items
0
Track width (minimum)
0
Annular ring
0
Drill size
0
Copper to hole
0
Copper to board edge (tracks, pads, vias)
0
Courtyard overlap
0
Solder mask bridge
0
Starved thermal
0
Zones intersect
0
Isolated copper
0
Dangling track
0
Dangling via
0
Legend on exposed pad
0
Legend overlap
0
Legend to board edge
0
Text height
0
Separate check, not tested by KiCad
Count
Separate check, not tested by KiCad
Count
Track width equal to class width
0
Via size equal to class size
0
GND plane to board edge, 0.50
0
GND plane in one piece
0
Own via at each surface-mount GND pad (18 of 18)
0
SELV copper on the line side of the dashed line
0
C8 within 5 mm of U2 pin 7 (far pad at 2.55)
0
Shorts and opens, rebuilt from copper shapes
0
KiCad's clean result alone does not show that Rev F is met: the unchanged Rev C layout also passes KiCad with the Rev F values entered. KiCad does not
compare track width with the class width, and it does not test the filled plane against the board edge. The separate check fails Rev C on both (33 tracks in the
12 V class at 0.50, plane at 0.30) and passes Rev D. Five faults were also put into scratch copies (SELV track at 7.9 mm from line, 0.13 annular ring, 0.40 to
board edge, a cut net, a swapped U2 pin net) and KiCad flagged each one.
Switched off in the project file since Rev C and left that way: footprint_type_mismatch, lib_footprint_issues, lib_footprint_mismatch, missing_courtyard,
npth_inside_courtyard, pth_inside_courtyard.
Netlist comparison
Every reference, value, footprint and pin net on the board was compared with LCN-200_D.net in both directions. No differences. The pins and parts changed
from Rev C are:
Item
Rev C
Rev D board
Netlist
J3 pin 1
+5V
+12V
+12V
J3 pin 2
OCC_SIG
GND
GND
J3 pin 3
GND
OCC_SIG
OCC_SIG
U2 pin 4 (PA6)
PHOTO_AIN
DIM_PWM
DIM_PWM
U2 pin 8 (PB1)
DIM_PWM
PHOTO_AIN
PHOTO_AIN
R11, 10k, R_0603
not fitted
1: OCC_SIG, 2: +5V
same
C8, 100nF 16V, C_0603
not fitted
1: GND, 2: OCC_IN
same
Notes for engineering review
1. U2 pin 4 has no timer output. Resolve before Gerbers. ECO 26-014 section 1b puts the dimming PWM on "the 12-bit timer output on PA6". Microchip's
ATtiny1614 data sheet (DS40002204A, table 5-1) lists only ADC, comparator, touch and DAC functions on PA6, and no TCA0, TCB or TCD0 output. The
12-bit timer, TCD0, comes out on PA4 (pin 2, now RLY_CTL) and PA5 (pin 3, now LED_ST). The board follows the released ECO and netlist. If DIM_PWM
has to move to pin 2 or 3, the netlist and this layout both change.
2. LINE and SELV legends moved down 6 mm. On Rev C the LINE legend prints through the word NODE in "LCN-200 CONTROL NODE". KiCad 8.0.9
gives a legend overlap warning on the Rev C file; the 06/18/2025 report shows none. Legend only, not called out in the ECO.
3. R11 and C8 are not yet linked to the schematic symbols. Their symbol IDs are not in the netlist. At the next Update PCB from Schematic, tick "Re-link
footprints to schematic symbols based on their reference designators".

--- page 3 of 3 ---
LCN-200 Rev D check report   ECO 26-014   03/13/2026
Page 3 of 3
What changed from Rev C
C3
R10
TP2
R1
C8
J3
R8
J1
R3
U1
J2
R2
D1
U2
C2
R9
J4
C4
R6
TP3
R11
TP1
U3
LED1
K1
R4
R7
R5
C6
TP4
C1
C5
Q1
D2
C7
New or rerouted in Rev D
Widened 0.50 to 0.80 in place
Removed (Rev C)
Unchanged
Dashed: B.Cu. Grey dots and blocks are pads and vias.
Item
Change
Why
+12V, +12V_IN
All 39 tracks at 0.80. Rerouted where 0.80 would not clear on the old path: Q1, R4/C5, the DIM_DRV
vias, U3. Also moved 0.25 at C1, where it would have sat exactly on the 0.20 limit. No necking.
DS-107 sec 3
J3 pin 1, +12V
New 0.80 track from C2 (+12V, after D2), around the right side of J3. 2.1 mm from the board edge.
ECO sec 2
J3 pin 4, +5V
Same column as Rev C. It now bypasses pin 1 and feeds R11.
ECO sec 2
J3 pins 2, 3
GND to the plane. OCC_SIG leaves pin 3 on B.Cu for 2.75 mm under the +5V track, then runs by R11
to R7.
ECO sec 2
DIM_PWM, PHOTO_AIN
U2 pins 4 and 8 swapped. One 3.75 mm B.Cu crossing replaces the old 3.2 mm one. R9, C7 and TP4
not moved.
ECO sec 2
R11, C8
R11 between R7 and J3. C8 below U2 pin 7, 2.25 mm center to center, with its own GND via.
ECO sec 3
GND plane
Outline pulled back from 0.30 to 0.50 at the board edge, then refilled.
DS-107 sec 4
Legends, title block
J3 pins 1 to 3, REV D on both sides, LINE and SELV moved (note 2). Title block to Rev D, ECO 26-014,
CHECKED left blank.
ECO sec 5
Not changed
L_IN and L_SW copper, board outline, mounting holes, all 37 existing part positions, .kicad_dru rule.
ECO sec 6
```

## LCN-200\_D\_checkplot.pdf

[Open the file](output/LCN-200_D_checkplot.pdf) · PDF, 149 KB

```
--- page 1 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV D
DRN NK  CHK ____  03/13/26
ECO 26-014   SCALE 2:1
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
DWG 41-0220-PCB   REV D
DRN NK  CHK ____  03/13/26
ECO 26-014   SCALE 2:1
SHEET 2 OF 4
B.CU  BOTTOM COPPER
Viewed through board from top side.
Plated holes shown open.
GND plane filled. Pullback to board edge 0.50.

--- page 3 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV D
DRN NK  CHK ____  03/13/26
ECO 26-014   SCALE 2:1
SHEET 3 OF 4
F.SILKS + PAD OPENINGS
Board 100.00 x 62.00 mm, 1.6 mm FR-4.
Drill/place origin: lower left corner.
B.SilkS text shown mirrored along bottom edge.
Legends plotted in the board's own stroke font.
C3
R10
TP2
R1
C8
J3
R8
J1
R3
U1
J2
R2
D1
U2
C2
R9
J4
C4
R6
TP3
R11
TP1
U3
LED1
K1
R4
R7
R5
C6
TP4
C1
C5
Q1
D2
C7
LCN-200 REV D  B.CU
PHOTO
ELDEN RIDGE LIGHTING
PN 41-0220  REV D
LOAD 3A MAX
LINE
DIM+
+5V
DANGER: LINE VOLTAGE
GND
GND
+12V
+12V
OCC
UPDI
SW
LINE
GND
LCN-200 CONTROL NODE
5V
GND
SELV
DIM-
120-277V~

--- page 4 of 4 ---
ELDEN RIDGE LIGHTING MANUFACTURING, INC.   FLAGSTAFF, AZ
LCN-200 LUMINAIRE CONTROL NODE - PCB
DWG 41-0220-PCB   REV D
DRN NK  CHK ____  03/13/26
ECO 26-014   SCALE 2:1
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
R11 10k
C8 100nF 16V
```
