GAR SLOUGH INUNDATION, 2026 (6 Sentinel-2 scenes, Jan 15 to Aug 13)

METHOD (same on all six dates)
Wet = MNDWI above -0.30 AND B11 reflectance below 0.14.
MNDWI = (B03-B11)/(B03+B11). Reflectance = (DN-1000)/10000, applied first.
The usual MNDWI cutoff of 0 found only 13 of 30 wet checks in emergent plants;
this rule finds 29. The B11 limit keeps out the road and shop yard; the MNDWI
limit keeps out the W-8 burn and most leafed-out canopy.

FIELD CHECKS (W-7 and cloud-covered points excluded)
  Feb 19  30 of 31   (miss: 0219-03, W-1, wet, mapped dry)
  May 5   31 of 31
  Jun 24  28 of 28   (under cloud: 0624-14, -30, -31)
  All     89 of 90 = 98.9%   (target 90%)
Cutoffs were set with these same points. Jan, Apr and Aug have no checks.
Moving either cutoff (MNDWI by 0.05, B11 by 0.02) changes a cell by under
3 ac, except W-7 (up to about 10 ac, Apr).

SCENES AND CELLS
- Blank (NO_OBS): Apr 10 W-1, W-2, W-5 (70.5% clear); Jun 24 W-4 (64.1%),
  W-9 (37.7%). Masks still show the clear part; do not total it.
- PARTIAL, not scaled up: Apr 10 W-3 (96.9% clear), Aug 13 W-6 (85.9%).
- W-7: lower bound only. The fall from 27.8 ac (Feb) to 2.5 (Apr) and 0.5
  (May) tracks leaf-out, not proven drawdown. Only 1 of 6 wet checks there was
  seen. Aug 0.0 does not mean dry.
- W-8, Feb 19: north part burned. It maps dry, matching the one check there (-27).
- Rice field: maps wet Apr, May and Jun. June is under a full crop and has no
  field check, so treat it as less certain.
- Roadside ditch: 1 to 2 pixels wide, with gaps. Use for wet/dry, not area.
- B11 is 20 m, so wetted edges are good to about one 20 m pixel.
