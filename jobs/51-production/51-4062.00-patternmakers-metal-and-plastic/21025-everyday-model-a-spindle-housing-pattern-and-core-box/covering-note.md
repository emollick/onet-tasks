Ms. Jackson,

The four models and the check print for P2207C are finished and ready for Mr. Sorensen to check. The models are STEP files in inches at pattern size, one closed solid each. They share one origin, so they open in place.

I read the finished files back and checked them against separate arithmetic. Outside the fillets, every surface agrees within .0005, and neither the patterns nor the box cavities have undercuts. The casting works out to 35.0 lb rough, against 35 lb estimated on the methods sheet.

| Item | Volume at pattern size |
|---|---|
| Cope pattern half | 140.50 cu in |
| Drag pattern half | 139.40 cu in |
| Core | 137.08 cu in |

**For Mr. Sorensen**
- **RH bore:** it is not cored to its own size. After finish, the step is only .022 per side, so PS-114 6.3 applies and the 3.25 bore carries through. The RH print is sized to match, and Tractor Works will turn the RH shoulder from solid.
- **Core prints:** the cope prints are .020 larger on the radius than the drag prints. The small step at the parting is the standard's clearance, not an error.

**For Mr. White**
- **Sharp corners on the pattern:** ribs, boss and ID pad are left sharp where they meet the body, as 7.2 allows. This is noted on the print.
- **Core box corners:** the LH shoulder corner is R.12 and needs a ball cutter .24 diameter or smaller. The closed-end corner is modeled sharp; a small radius left there by the cutter will still clear the print.

**My choices where the papers left room**
- The LH bore is worked from its low limit, 3.9370, as drawn in the DXF.
- The pattern dowels are at X -1.000 and X 9.000.
- On the two ribs at the parting, the outer edge carries the 1 degree draft.

The "modeled by" and "checked by" blocks are blank for signature. The print is D size, two sheets; please plot it full size, as the lettering is small at B size. I could not delete my working folder, `tmp`, beside `output`. It is not part of the job and can be discarded.

Files are in output/:
- P2207C-1.stp
- P2207C-2.stp
- P2207C-3.stp
- P2207C-4.stp
- P2207C_Check_Print.pdf
