Mr. Wells,

The drawings 2140-F, 2140-H and 2140-A are ready at Revision A, with the one-page memorandum. Four points need Ms. Martin's or Ms. Lynch's attention before you sign.

**Before signature**
1. **U9 insulation (Ms. Martin).** The regulator's tab is its +5 V output, and the bar is grounded. The bill of materials insulates only Q1–Q8, so the 5 V supply would be shorted. I have drawn U9 with a pad and shoulder washer as well.
2. **R1–R32 (Ms. Martin).** They are drawn at 2.2 kΩ, as the change order directs. Near the measured 21.8 V, each would dissipate about .18 W when its LED is lit, and the part is rated 1/8 W. She should confirm the part or change it.
3. **What 2140-02 leaves off (Ms. Martin).** I worked this out from the netlist. TB4 stays, because its terminal 10 is the common for chest outputs 17–24. U4 stays, to keep thirty-two bits in the chain.
4. **C1 and C2 (Ms. Lynch).** Requisition 4471 must change from part A to part B, C-2235B. Part A is 1.299 high, and the tray leaves only 1.182 above the board. Part B takes three weeks, so it should be ordered by 18 December.

**What I chose where the release left it open**
- **Device holes:** .680 above the lower edge of the bar.
- **Edge holes:** .148 from the device face, which is off center, so that the leads stand straight.
- **Screws:** 4-40 x 3/8 throughout. The old 1/2 inch length would touch the tray wall at the devices.

The reasons are in the memorandum.

**Please also note**
- I had no current index of specifications here, so the numbers cited should be checked before issue. The one to check first is MIL-PRF-8625 on the bar drawing.
- 2140-F must go to Merrimack together with artwork 2140C and the CAD data files.
- The drawings are dated 17 November and show DRAFTING under "drawn by". Checked and approved are left open.

The PDF has seven sheets: one for 2140-F, one for 2140-H and five for 2140-A. All are D size except 2140-H, which is C.

Files are in output/:
- 2140_drawings.pdf
- 2140-F.dxf
- 2140-H.dxf
- 2140-A.dxf
- 2140_memorandum.docx
