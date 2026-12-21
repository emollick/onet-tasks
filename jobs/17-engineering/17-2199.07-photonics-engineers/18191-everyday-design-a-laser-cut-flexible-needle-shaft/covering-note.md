Nadia,

The LC-2268 rev A flat pattern and drawing are ready. At nominal geometry, every zone meets SK-0417 rev B. One tolerance question below needs an answer before you sign.

**Design:** 110° cut and 40° bridge through the whole field, with stiffness set by pitch.

| Zone | Pitch (mm) | Turns | EI (N·mm²) | Tensile yield (N) | Torque yield (N·mm) | Bend radius (mm) |
|---|---|---|---|---|---|---|
| Z1 | 0.44 | 135.4 | 895 | 61.4 | 16.7 | 17 |
| Z2 | 0.96 | 51.9 | 1703 | 65.6 | 17.9 | 29 |
| Z3 | 2.16 | 18.4 | 2897 | 75.5 | 20.4 | 52 |
| Z4 | 4.68 | 6.3 | 4198 | 87.4 | 23.3 | 73 |

- **Why this pattern:** LCT-014 allows one cut and bridge angle for the whole field.
  - 120/30 falls short of your 50 N and 12 N·mm in Z1, and its stiffest coupons don't reach Z4.
  - 100/50 is too stiff for Z1 even at the tightest pitch tested.
- **Position:** The zone breaks stay at 72, 122 and 162. The first hole edge is at 12.25 and the last at 190.74. Both stay inside your limits with our ±0.25 mm axial tolerance.
- **For Joe's pricing, per part:** 509 pierces and 548.9 mm of helical cut. The length runs between relief hole centers and leaves out the hole circumferences, which is how I read LCT-014 6.3.

**Question before you sign**
- Do you want a stiffness check on the first batch? The ±2° angle tolerance is our standard, but stiffness is sensitive to it. I estimated the effect by interpolating between the three coupon patterns:
  - A 108° cut with a 42° bridge would put Z1 near 1030 (limit 990) and Z2 near 1910 (limit 1870).
  - A 112° cut with a 38° bridge would leave Z1 at about 812, just above the 810 minimum.
  - The March coupons at each pitch stayed within about 4% of their mean, so I don't expect this in practice.
  - I suggest bend-testing constant-pitch coupons at 0.44 and 0.96 with the first batch. That check is not on the drawing or in the cut totals.

**Before release**
- The Checked box is blank and needs a Kelsey Creek signature.
- I entered E. Carter as drawn by and dated the sheet May 14. Your name and Ronald's are in the approval block, with signatures and dates open.
- I checked the DXF geometry against the design and LCT-014, but it has not been loaded on the laser controller. Kevin should do that before cutting.

Emma

Files are in output/:
- LC-2268-A_FP.dxf
- LC-2268-A_DWG.pdf
