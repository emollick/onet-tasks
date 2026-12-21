Tunde,

The end plate drawings, the two DXFs and the clamp-up workbook are done. Joe can cut Thursday, and everything comes off our shelves. All four load cases and the cabinet limits pass.

**End plates**
- Both plates are 1 in stock finished to 24.40 mm, 210 x 174. One piece of PL-1000 makes the pair.
- The 3/4 in plate bends 0.13 to 0.17 mm against the 0.070 limit. The 1 in plate bends 0.051 at the dry end. At the wet end it bends 0.068, with the port holes counted pessimistically.
- Rods are at X ±30 and ±80, Y ±70.
- **The rod holes differ.** They are 8.5 mm in the wet end, so the sleeve stops there, and 12.5 mm in the dry end, so it passes through.

**What Doris sets (first sheet of the workbook)**

| Item | Value |
|---|---|
| Springs per rod | 10 of DS-25-12.2-1.5, single, alternating (80 of the 100 on hand) |
| Spring stack height, discs only | 17.50 ± 0.05 mm |
| Nut torque, cross-check | 2.8 N·m |
| Clamp load | 2,142 N per rod, 17,135 N total |
| Rod cut length | 268 mm, against 285 allowed |
| Sleeve cut length | 210.2 mm |

**GDL pressure by case**

| Case | GDL pressure, MPa | Limit, MPa |
|---|---|---|
| A. As assembled | 1.20 | 1.20 |
| B. Proof test | 1.03 | 1.00 or more |
| C. Hot, shut down | 1.34 | 1.50 or less |
| D. End of life, cold | 1.05 | 1.00 or more |

**Two things to watch**
1. **The proof test is the tight case.** It passes with only 1.8 % of the clamp load to spare, and the spring height comes from the maker's curve. From memory, the DIN tolerance on disc load is about +15/-7.5 %, which could use that up. Please have Doris press one 10-disc stack to 2,142 N before the build. If it doesn't read 17.55, she types her reading into Inputs and the set height and cut lengths follow.
2. **The dowel holes could bind.** The insulator drawing holds them only to our general ±0.1, which is loose for two pins. I put ±0.02 on the end plates. If the insulators are already cut, the drawing tells Joe to measure them first and match.

**My assumptions**
- I used 12 x 10⁻⁶ per °C for the spring steel, which barely changes the result.
- I added M6 washers under the feet screws because the rails are slotted. Rail plus washer needs to be at least 4 mm thick, or the screws bottom out.
- The title blocks read drawn by S. Tanaka, 2026-11-16, rev A. Please change them if you want something else.

Files are in output/:
- 26-041-131_132_end_plates_revA.pdf
- 26-041-131_end_plate_wet_revA.dxf
- 26-041-132_end_plate_dry_revA.dxf
- 26-041_clamp-up_and_hardware.xlsx
