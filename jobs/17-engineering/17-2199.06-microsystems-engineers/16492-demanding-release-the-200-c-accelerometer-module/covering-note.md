Beverly,

The bill of material, the specification (MS-4426 Rev 01) and the one-page note for Pedro are ready. I recommend releasing the 200 C module at state L (Limited), Rev 01, for 40 units at most. The numbers are 610-4410-03 (module), 610-4450-04 (CCA) and 610-4420-03 (hybrid).

**Scott should kit 40, not 60.** DCP-012 caps an L release at 40. State R needs 12 units from 2 lots, tested as documented, and no build has had this exact set of parts. We also hold only 45 of the package this needs, with no spare once the test samples are taken. Please order 100 more now; they take 10 weeks.

**Pedro needs to accept five changes to the minutes:**
- **Package (D4):** I used 330-0402 with thin gold. Aluminum bonds lifted from the thick gold of 330-0401 in Build 2.
- **Lid (D5):** I kept the seam-sealed lid. The gold-tin lid seal melts at 280 C, and the board's CCA solder reflows at 335 C.
- **Die attach (D6):** I used non-conductive adhesive under the MEMS dies. Their backs sit at +15 V, and silver adhesive would short them to the package floor.
- **Capacitors (D10):** I changed these to C0G. The present ones are rated to 150 C and fall below the ASIC minimum at 200 C.
- **CCA finishes (D11):** I removed all tin-lead finishes. Build 3 joints began to melt at 179 C.

**The board did not cover these, so I decided them:**
- No getter, no helium in the cavity and no ultrasonic cleaning.
- 200 C coating, staking, threadlocker and label, and a softer shipping pack.
- Several process limits are my own judgment. The note lists them.

**These must close before work starts:**
- **Before the build:** Caleb's drawing, AD-4410 sheet 5, must match these documents, not the minutes. It must also give the screw torque, which is not in the folder. I listed the drawing as Rev G.
- **Before sealing:** Scott must confirm his leak tester can read the limit in MS-4426.
- **At release:** Evelyn must assign the ECN and enter three part revisions, shown as TBC on the bill of material.

The wire pull and coating limits come from MIL-STD-883 and J-STD-001. Neither standard was in the folder, so please check them against our copies. The test owners in the note are my proposals, and none has agreed yet.

I added a third sheet to the workbook with a stock check for the 40 units and the open test items.

Files are in output/:
- 610-4410-03_BOM_Rev01.xlsx
- MS-4426_Rev01_material_package_spec.docx
- Cover_note_200C_module_release.docx
