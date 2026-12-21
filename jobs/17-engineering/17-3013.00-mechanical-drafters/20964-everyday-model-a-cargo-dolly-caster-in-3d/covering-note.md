The DC8 release is ready: `DC8-00_D.zip` holds the 12 part files, the assembly file and the review PDF. The interference check is clean, and the caster weighs **29.9 lb**. I reopened every file from the zip to check it. All of them are closed solids in inches (STEP AP214).

**Victoria**
- **Fork:** it is released as DC8-01 Rev D with both ECN-0417 changes: the four slots and the two 5/16-18 scraper holes. Everything else is at the revision on its sheet.
- **Interference:** I found six overlaps, all of kinds the standard accepts: two bearing press fits and four screws in tapped holes. Page 8 of the review PDF says it is clean and lists them.
- **Drawing fits:** the model matches the drawing, with .005 from spacer to leg on each side and .120 from tread to scraper (.12 REF).

**Brian**
- **Origin:** the assembly origin is the axle centerline, midway between the legs, not the mounting face. The mounting face is at Z = +5.500.
- **Direction:** the scraper end is +X and the keeper side is -Y. Slot centers are at X ±3.125, Y ±2.625.
- **Scraper screws:** they stop .016 below the mounting face, so they don't reach your frame at basic sizes.

**Mary**
- **Quote files:** send `DC8-01_D.step` for the fork and `DC8-02_B.step` for the wheel. The fork is five separate solids and the wheel is two (core and tread), as the standard requires. The fork file has no weld beads and its tapped holes are plain, so tell the shop about:
  - the 1/4 fillet welds, all around the legs and gussets
  - the 3/8-16 and 5/16-18 threads
- **Fork drawing:** the only fork drawing is still Rev C, so any drawing you send needs ECN-0417 with it.
- **Tare weight:** 29.9 lb (29.87 before rounding) follows the standard, which leaves out weld metal. I estimate the welds add about 0.3 lb, so a real caster should weigh about 30.2 lb. Please agree with Victoria which number goes on the tare sheet.

**My choices:** the standard doesn't cover two small points. I added the side to the leg and gusset names (for example, LEG KEEPER SIDE), and I turned the screw head flats to match the side view.
