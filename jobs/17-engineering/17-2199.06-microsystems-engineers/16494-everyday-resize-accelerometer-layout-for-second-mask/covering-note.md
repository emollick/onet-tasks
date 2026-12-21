Reggie,

The rev B layout and CD sheet are ready for your Thursday review. The layout passes every drawn rule in guide 4.2, and nothing on the fixed list moved. It should come out at about 1,499 Hz, with 87.5 µg moving mass and 1.52 pF per side.

| Feature | Rev A drawn (µm) | Rev B drawn (µm) | Should finish (µm) |
|---|---|---|---|
| Flexure leg | 4.20 | 4.75 | 3.93 |
| Rotor and stator fingers | 4.20 | 4.46 | 4.00 |
| Sense gap | 2.30 | 2.13 | 2.50 |
| Back gap | 7.30 | 6.95 | 7.50 |
| Shock stop gap | 1.80 | 1.80 | **2.14** (nominal 2.00) |
| Release hole | 9.80 | 9.40 | 10.00 |

- **Shock stop misses nominal.** It would have to be drawn at about 1.67 µm, and S1 stops at 1.80. At 2.14 it is in tolerance and still hits 0.36 µm before the fingers touch. Only 0.06 µm is left to the 2.20 upper limit, so a slightly heavier etch would use that up. Latoya should know before this goes.
- **Bias depends on the trench beside each edge.** Our lot lost 0.17 µm per edge in the narrowest gap and 0.41 beside the flexures, so I biased each edge separately. I left out the one SEM shot Leilani rejected.
- **The leg width is set from the probe data.** The f0 formula reads 1.6% high against rev A, so I corrected for that. Without the correction, rev B would land near 1,477 Hz.
- **Hole pitch is 26 µm, 69 × 34 holes.** The farthest point from an etch edge is 11.74 µm against the 12 µm limit. A 25 µm pitch gives more release margin, but mass could drop to about 84.1 µg in the worst case, against the 84 minimum. At 26 the worst case is 85.5.
- **The arms needed new holes too.** Each now has four instead of three. The trusses clear as they are.

The end finger in each row has one side facing open space, so it should finish near 3.87 µm. That is in tolerance, so I left those eight alone.

I dated both files 16 November. If you want the release date instead, change it in the DXF notes, the sheet header and the rev log.

Files are in output/:
- HL20_DEV_revB.dxf
- HL20_CD_sheet_revB.xlsx
