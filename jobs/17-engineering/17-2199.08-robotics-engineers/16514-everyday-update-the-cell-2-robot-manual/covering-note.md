Randy,

Rev D is done in the same Word document, dated November 20, with the signature and date boxes empty. It covers change log lines C2-035 to C2-055, and the values follow Jacob's November 12 printouts.

**Before you and Silvia sign**

1. **The pad drawer's green lamp may light while the gripper is still in DCS zone 3.** PAD_TOP turns on "clear of pads" (DO[109]) at its position above the magazine. I work that out to about X -157, Y -956, Z 515 in world coordinates, and zone 3 goes up to Z 700.
   - On alarm 7 the robot stops right there. A packer who opens the drawer on a green lamp to load pads can also get SRVO-402 (No.3).
   - Zone 3 still does its job, and shutting the drawer, RESET and START should clear both alarms. Section 8.5 tells the packers this.
   - SCR-26-07 says the lamp means the robot is clear, so Silvia and Jacob should check this at the cell.
2. **The cup change position doesn't look like it points at the gate.** PR[8] has J1 at 62°. On the layout that points northeast, and the gate is on the west side. The manual has the printed angles and says "at the gate", as Jacob and the change log do. Please have him confirm it.

**For Betty and Karen**
- All existing section, table and figure numbers are unchanged.
- The new sections are 2.5 Top pads, 2.6 Padded covers, 3.4 Pad drawer, 5.9 Top pad program, 7.6 to 7.8 (loading pads, changing pad size, running without pads), 8.4 Carton flap in the way and 8.5 No pad picked. Table 2-4 is also new.
- 7.4 Short last carton keeps its number and now says it no longer applies.

**What I added that wasn't in your files**
- 9.2: check that nobody is in the cell before running MNT_POS.
- 3.4: the pad drawer is not a way into the cell.
- 7.8: turn Pads back On once pads are in. Nothing I had says whether OP-2 does that by itself.

I made the layout picture slightly smaller and tightened the contents page so each fits. I checked the pages in LibreOffice, not Word. Before Karen makes the PDF, she should right-click the contents list and choose Update Field, in case the page numbers shift.

Files are in /work/output:
- ENG-RB02-01_Cell2_robot_manual_RevD.docx
