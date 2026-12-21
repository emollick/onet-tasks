Svetlana,

The 71-20418 Rev A assembly drawing is done and ready for Igor. It took two C-size sheets.

- **Sheet 1:** near side and edge view at 2:1, notes 1 to 14, and a small key to the polarity marks, since Temescal may not have DS-014.
- **Sheet 2:** far side at 2:1, U1/HS1 Detail A at 3:1, and the 43-line parts list.

For the enclosure group, heights are 38.1 MAX above the near side, 12.0 MAX below the far side and 51.7 MAX overall.

The placement file, board export, package dimensions and BOM agree on every part, quantity and no-load. Two polarities look wrong at a glance but are right per both the export and the placement file:
- C2 plus is on the right, opposite to C1.
- D10 cathode is at the top; D9 cathode is at the bottom.

**For Arjun, before Friday**
1. **HS1 screw clearance.** The export shows a heatsink fin directly behind U1's screw. By my estimate the M3x8 tip comes about 1 mm past the 4.0 base. Please confirm on 62-01180 that the hole is clear there.
2. **SW1.** Note 12 says all six switches OFF, but nothing in the job folder shows which way OFF is. Inspectors will have to go by the marking on the switch.
3. **51.7 overall.** This adds the nominal 1.6 board thickness. If the new cover is tight, board thickness tolerance needs to be added.

**What I assumed or changed**
- I read "8 mm circle" for the coating keep-out as 8 mm diameter, and drew it that way on the far side.
- DRAWN and BY show E. SOTO, dated 14-Jul-2026. All other signature boxes are blank.
- The company name on the sheet 1 format ran past its box and the border, so I narrowed that text to fit. The master format needs the same fix.
- In Detail A, the screw head, washers and U1 lead bends are drawn to look right. They are not from part drawings.

I plotted the PDF from the DXF and checked both sheets at plot size. I have not opened the DXF in AutoCAD, so give it a quick look there before it goes out.

Files are in output/:
- 71-20418_A.dxf
- 71-20418_A.pdf
