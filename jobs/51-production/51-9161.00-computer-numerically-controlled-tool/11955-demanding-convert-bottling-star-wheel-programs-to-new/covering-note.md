Angela,

The SR-235 programs, setup sheets and one-page note are done. I checked the toolpaths by computer against the drawings, crib limits and hold-down washers. Nothing has been on the control, so Liam should run graphics and a dry run on the first one.

**Keoni's offset idea: no.** The pocket comes out right at 3.555, but the offset moves every edge, not just the pocket.
- **Body star:** the OD drops to 10.905 against a low limit of 11.490, and the tip radii go sharp.
- **Body guide:** the nose and corner radii go sharp.
- **Z depths:** these don't change with the offset. On the 1.250 plate the old hub program would crash the spot drill on the first hole.

**Calls I made**
- **New tool for the body parts:** T4 is too short for a 1.250 plate. I used the .488 regrind 1/2 XL from the crib as T17. H17 and D17 read zero now, so Liam has to set both.
- **Body star hold-downs:** use 2.50 screws and Ø1.00 washers. The cutters hit the old Ø1.50 washers, and the chamfer tool hits a Ø1.25. He goes back to the old screws and washers for the neck stars.
- **Body guide blank:** it is 8.00 x 6.95 now, .30 shorter on the filler side.
- **Neck star hub sub:** it still calls O08012, which is already in memory, so it isn't in the new file. All the SR-210 programs are untouched for Vincent's spares.

Each setup sheet has a shaded "Different from Bordeaux" block for Liam. I left the "by" line blank for you to fill in.

**Need from you before the 21st**
1. Do we have 1.250 acetal for two Ø11.75 rounds and the body guide? Nothing I was given shows stock.
2. Can someone mic T17 and set it up early? Check that it cuts to center and that there is a spare ER32 holder. It is the only one in the building, and -01 and -03 can't be finished without it.
3. Who can Liam call that night? His sheet says to call you if T17 or the pilot bore is out.

Files are in output/:
- SR-235_programs.nc
- SR-235_setup_sheets.xlsx
- SR-235_changeover_note.docx
