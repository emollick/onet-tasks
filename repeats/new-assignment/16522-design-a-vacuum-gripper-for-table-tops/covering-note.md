The ET-0417 Rev A package is done: a five-sheet drawing set, one DXF per sheet, and the calculation workbook. All checks pass on all six tops. Every BOM item is active and in stock on Layla's 02/09 list, so there is nothing to buy.

**The design**
- It uses eight Ø80 HNBR cups on spring levelers in two zones of four, each with its own normally open VE-15-NO ejector.
- The tool weighs 13.4 kg and measures 936 x 376 mm.
- It has no hand adjustment between part numbers.

| Part number | Zones on | Racking edge to flange axis | C/L to flange axis |
|---|---|---|---|
| TT-2026-S, TT-2436-G | A only | 305 | 0 |
| TT-2460-G, TT-2460-P, TT-3060-TZ | A + B | 305 | 0 |
| TT-3072-P | A + B | 375 | 0 |

**Tightest margins, for Arthur**

| Check | Actual | Limit |
|---|---|---|
| Holding factor S, TT-3072-P with the top vertical | 2.15 | 2.0 min |
| J4/J5 moment, TT-3072-P | 209 N·m | 232 max |
| Part end beyond nearest active cup, TT-3072-P | 489.5 mm | 500 max |
| Cup centroid to center of gravity, TT-2026-S | 51 mm | 60 max |
| Comb clearance (five tops) | 117 mm | 115 min |
| Frame deflection at outermost cup | 0.73 mm | 1.0 max |

The deflection figure uses my own estimate of the rail's torsional stiffness, because the crib list gives none. The cross rails sit at X ±390 to stop the main rails twisting.

**What each person needs to know**
- **Luis:** Sheet 4 is a second made part, two small manifold brackets. They need a little mill time beyond the plate booked for 02/23. ET-STD-011 does not give the ejector's vacuum port height, so slots in the brackets let the distributor line up with it at assembly.
- **Luis:** The plate comes from the 25.4 blank because 18 plus the 4 mm pilot will not clean up from the 19.
- **Kayla:** With no signal, suction is on. Zone B must be switched off before picking TT-2026-S or TT-2436-G. The load data is on sheet 2.
- **Layla:** Non-silicone thread sealant and cable ties are not on the crib list, so they are not on the BOM.

**To confirm before install on 03/09**
1. How long does anodizing take? The plate has to be back in time, and none of the documents gives a turnaround.
2. What current do the two ejectors draw? The crib list does not say, and the connector allows 2 A in total.
3. Does the robot's Ø10 air tube reach the tool? I assumed it pushes straight into the Y fitting, so there is no Ø10 tube on the BOM.

I assumed the nipple and filter lengths, which affect only the fitted position. I dated DESIGNED 02/19/26, the due date. CHECKED, TOOLROOM and APPROVED are blank.

Files are in output/:
- ET-0417_revA_drawing_set.pdf
- ET-0417_sh1_revA.dxf
- ET-0417_sh2_revA.dxf
- ET-0417_sh3_revA.dxf
- ET-0417_sh4_revA.dxf
- ET-0417_sh5_revA.dxf
- ET-0417_calc_sheet_revA.xlsx
