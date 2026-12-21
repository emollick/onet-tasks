Hi Rosa,

The G1 attachment model is done, with everything in section 7. The lightest configuration that meets +0.10 adds **1.61 lb** and needs no fourth rod:

| | Drawing Rev D | Selected |
|---|---|---|
| Aft fitting row | STA 333 | STA 337 |
| R1 and R2 | TL4400-08 | TL4400-12 |
| R3 | TL4400-06 | TL4400-08 |
| R4 | Not fitted | Not fitted |
| Lowest margin | −0.405 (R1, 9 g forward) | +0.124 (R1, 9 g forward) |

- **You and Russell were right about the forward case.** R1 and R2 buckle at 9 g, with margins of −0.41 and −0.38.
- **R3 is short too.** It comes out at −0.06 in the 3 g side-right case, which Russell's email doesn't mention. All six floor fittings pass in both configurations.
- **Bigger rods alone don't fix it.** They move the limit to the overhead hardpoint, as Russell suspected, and the best they reach is +0.053. Moving the rail aft as well gets it over the line.

I ran all 1,008 combinations section 6 allows. They stay live in the workbook, so after a weight change the first sheet shows whether our pick still passes and is still the lightest.

**For Russell to decide:** the pick has room for only about 28 lb of growth, spread evenly over the galley, before it drops below +0.10. If the next update repeats the 55 lb gained since PDR, item for item, it falls to +0.06. STA 339 with the same rods adds another 0.22 lb, raises the room to about 75 lb, and would just pass that repeat. Section 6 selects on weight alone, so I kept STA 337.

**For Natalie:**
- The results match a separate calculation I ran outside the workbook, including with changed weights and load factors.
- I recalculated it in LibreOffice, not Excel, so please open it in Excel and confirm the Checks sheet still reads OK.
- The weight statement has no line for the tie rods, so their weight isn't in the loads. Including it lowers the margin to about +0.118, and the pick still passes.
- The aft rail's own strength at the new station was not checked.
- "Prepared by", "Checked by" and the date are blank on the first sheet.

The coffee is noted.

Kyle

Files are in /work/output:
- VCS-G1-0100_G1_attachment_load_model.xlsx
