Tunde,

Sheets 4 and 5 of TOL-E-2140 are attached, Rev A, "ISSUED FOR PANEL BUILD". Checked and approved are blank for you. I read the hole positions and sizes back out of the finished DXF. All 12 subpanel holes and 12 door cutouts match the schedules.

**Arrangement**
- **480 V:** CB1 is top right under the feed, with its line side up. The 480 V devices are in the upper part and TB1 is bottom right by the motor conduits.
- **24 V:** The 24 V devices are below, and TB2 and TB3 are bottom left by the sensor conduits.
- **Ducts:** 480 V and 24 V have separate ducts, with no shared runs. The contactors have 480 V and coil terminals at the same end, so their coil wires come from a 24 V duct beside them (sheet 4, note 5).
- **Yolanda's E-stop:** It is low on the right by itself, 44 in. above the floor.
- **Other door heights:** The screen is at 60 in., the buttons at 52 in. and the handle at 68.76 in.
- **Spare space:** 28% of the 24 V device rail is open. The duct and rail cuts fit the BOM quantities, and all 14 end anchors are used.

**Please confirm before Monday**
1. Does 44 in. match the E-stops on OB12 and OB13? I had no drawing of those panels, so I picked a height inside the standard's 40 to 50 in. A quick tape measure before the door is punched would settle it.
2. Is condensed lettering OK on the master nameplate? "CP-OB14 CONVEYOR CONTROL PANEL" at 0.25 in. doesn't fit a 6 in. plate at normal width, so I drew it at 80% width.

**For Katherine**
- Both views share one DXF model. The subpanel zero is at 0,0 and the door zero is at X = 100, so subtract 100 from door X values. This is in the sheet 5 notes.
- The punch layer, E-PNL-HOLE, has only the holes she makes. The four factory stud holes are on the outline layer so they don't get punched again.
- The handle has to land on the CB1 shaft within 0.12 in. Check that before punching the door.

**Your blank DXF:** I fixed two things in this file that your master still needs. The dimension style used a comma for the decimal point, and the HIDDEN linetype was missing.

I checked the DXF with software, but I didn't have AutoCAD here. Please open both tabs once before you release it.

Files are in output/:
- TOL-E-2140_sht4-5_revA.dxf
- TOL-E-2140_sht4-5_revA.pdf
