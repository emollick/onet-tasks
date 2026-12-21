The NR-30 die is designed and the release package is ready for Monday's review. I used **84 wells with 8 fingers per well**, which gives a calculated nominal of **30.0 µg/day**. All DG-0147 Rev E rules are met with no waivers.

**Sizing**
- **Hindrance factor:** K is 0.699, the mean of the seven valid NR-10 die, each at its own measured film thickness and channel length. I left out C-111 (void, seal leak) and the 60 nm film split, because K changes with film thickness. The spread in K moves the nominal by about ±1%.
- **Why not triple the fingers on NR-10:** 52 wells with 12 fingers gives only 26.3 µg/day. The wells themselves take a growing share of the resistance as fingers are added.
- **Why 84 × 8:** 60 × 12 also lands in range, but at 9.5% slot open area against the 10% burst limit. This design is at 6.3%.
- **Tightest rule:** total well opening is 7.56% of the die against the 8% limit. It stays under (7.9%) even if every well is at its upper tolerance.

The finger, alignment marks, die outline, seal land and 320 µm pitch are unchanged from NR-10.

**Before Monday**
1. **Open the STEP file once in your CAD system.** I had no CAD package here. I checked that the four solids are closed, have the right volumes and match the mask. The file is in micrometres.
2. **Ask Vikram for the reservoir volume (DI-2).** At nominal, 5.4 mg of the 6.5 mg fill is released in 180 days. The rest keeps the reservoir saturated only if it holds less than about 0.39 mL, or about 0.10 mL at the +15% release limit. The volume isn't in the documents I have. It doesn't change the die, but DI-2 stays open until it's confirmed.

**Drawing sign-off:** Checked, approved and the rev A date are blank. Drawn reads J. Meyer 12/11/26, following NR-10, so correct it if that's wrong.

I added one file you didn't ask for: a workbook with the K calculation, the options compared and a rule-by-rule check. It's backup for the review, not part of the release.

Files are in output/:
- 40-2217_NR-30_cell_revA.step
- 40-2217_NR-30_mask_revA.dxf
- 40-2217_NR-30_drawing_revA.pdf
- 40-2217_NR-30_sizing_check_revA.xlsx
