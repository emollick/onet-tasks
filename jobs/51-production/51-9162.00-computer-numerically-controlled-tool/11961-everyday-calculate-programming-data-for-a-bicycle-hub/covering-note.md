Theresa, the F-07 for WO 26114 is filled in for both parts. It is one Excel file with four tabs, and every balloon and every lathe and mill tool has a line. Every tool comes from Saturday's crib count, so there is nothing to buy. "Checked by" is blank for you. I put S. Wells under "Prepared by" because the traveler assigns the F-07 there.

**Look at these tonight**
- **Bearing seats (shell items 8 and 18):** cut 1.1805 to 1.1811, program 1.1808. Anodize closes each bore by .0003 to .0005, which fits the two prototype shells scrapped with small bores.
- **Axle journals (item 4):** the window is only .0003, so program .6689.
- **Axle item 2:** the window is .0015. Set Z in op 20 from the first shoulder, not the end face.
- **Spoke holes:** use the #37 drill. The 2.6 mm drill bought for Rev A finishes undersize after anodize. The box shows the drill size, .1040; the middle of the window is .1047.
- **M5 holes:** I chose the D4 cut tap. The form tap would likely bulge the 1.5 mm wall to the Ø52 boss.

**My assumptions, please confirm**
- **M5 thread limits:** the print gives only "6H", so I used the standard ISO limits.
- **M5 depths:** I assumed a 2.5-thread lead on the tap. That puts the tap tip .437 deep and the drill .450 to full diameter, against a .4527 maximum. Measure the lead on the tap before the first hole.
- **Turning tool overhang:** this shows "—" because MS-03 has no overhang rule for the 3/4 square turning holders.

**Vernon**
- Where a spindle or holding limit sets the rpm, the note says so. On small diameters the G50 limit takes over; leave it.
- The scallop feed, 29.5 ipm, is already the tool-center feed. Don't correct it again.
- Shell item 15 has an extra op 10 line, 2.6142. It is not a print dimension; it locates the inboard flange face for the groove tool.
- The limits, rpm and ipm boxes are formulas, so type or paste the values only.

The file is `output/F-07_WO26114.xlsx`.
