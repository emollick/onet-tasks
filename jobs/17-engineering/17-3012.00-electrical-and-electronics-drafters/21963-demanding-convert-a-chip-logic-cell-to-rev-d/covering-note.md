Astrid,

The Rev D library, comparison workbook, placement CSV and one-page note are done. The AOI221 meets Jennifer's drive limit and fits all 64 channels. No existing pin moved, and nothing but filler and the AOIs changed in the placement.

**Three of the four "unchanged" cells didn't match their sheets. All three are fixed:**

| Cell | What was wrong in the Rev C layout |
|---|---|
| NAND2X1 | The two N devices were in the wrong order, with A at ground and B at the output. |
| NOR2X1 | The P devices were 6.6 wide; the sheet says 7.2. |
| LATQX1 | The keeper gates were 0.6 long; the sheet says 2.4. |

INVX4 was already right.

**AOI221 sizes:**
- **P side:** A to D are 7.8/0.6 and E is 24.3/0.6. The path from Y to VDD is 4.177 kilohm against a limit of 4.186.
- **N side:** E is 1.95/0.6. The path from Y to ground is 3.485 kilohm, exactly at the limit.

**It needed three layouts of the same circuit.** One cell covers 61 channels. XCH21 and XCH42 have no filler on the side where the others grow. XCH37 has only two tracks on each side, and two tracks on one side miss the drive limit by 3.4%. On those three channels, pin E sits on the other side of pin A.

**Questions for Jennifer**
1. Is the extra load acceptable? The gate load on each of A to D goes up about 10%, so the row time needs a rerun.
2. Did her latch timing come from the sheet or from the Rev C layout? The corrected keeper is 4.6 times weaker and loads its node more. If it came from the layout, that needs a rerun too.
3. Are three layouts acceptable in place of the one she preferred? If so, sheet 5 needs the sizes above.

**Question for Dmitri**
- Can he wire E on the other side of pin A at XCH21, XCH37 and XCH42? The "E pins" sheet in the workbook gives the E track for every channel, and all 64 are clear of his metal 2. His CSV columns are unchanged; only the first comment line at the top was reworded.

I checked the cells and the assembled block with my own scripts for design rules and connections, and both came out clean. That doesn't replace your sign-off DRC and LVS, which still need to run before the 20th.

Files are in output/:
- crane2_stdlib_revD.dxf
- BI-CR2-LIB-210_revD_layout_check.xlsx
- rowctl_placement_revD.csv
- ECN-2231_layout_note.pdf
