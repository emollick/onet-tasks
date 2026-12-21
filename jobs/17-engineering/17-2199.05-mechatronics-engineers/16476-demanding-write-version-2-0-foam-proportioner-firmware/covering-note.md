Glenda,

FP-6 firmware 2.0 is ready for Emeka to build on the 23rd. It runs all five scenarios in his simulator and meets the spec, apart from the conflicts below. It has never run on a real board, so keep it out of the field until the bench checks in section 5 of the design note have passed.

**Could stop March 2**
1. **Displays.** 2.0 talks only to the new CD-2 display. The field trucks use the old one, and without a CD-2 there is no FOAM key. Nicole needs five, and nothing in the folder says we have them.
2. **Rev B boards.** Two of her trucks, units 012 and 031, have rev B boards, and the spec covers only rev C. Samuel has to clear them first.
3. **Totals.** Billy's programming batch file wipes the stored totals unless one fuse is changed first. The steps are in section 4.

**Before the dealer meeting**
- **Nicole's life water:** the figure is junk on 012, 031 and 044. It is 5 to 7 percent low on 118 and 119.
- **Trip water:** 1.8 reads low at small flows, 36 percent low at 3 gpm. After the upgrade the same mop-up job will show more water and use more concentrate.
- **Tickets:** 2.0 fixes 12 of the 13 open FW tickets. The other one, unit 087 running rich, is a wrong crank disc. Unit 131 was fitted with the same disc.

**Questions for you**
1. Can MET-4 be reworded to "no more than 5 gal of bare water between doses"? At 0.1 percent above 60 gpm, a dose every 5 gal breaks the pump maker's limit of 12 starts a minute. I held to 12, and bare water stays under 4 gal in the simulator.
2. Can foam come back on by itself if a hard engine start resets the board? I assumed yes. After a key-off or a pulled cable it stays off.
3. Should the star beside the life totals show on all 34 units whose old figures are in doubt, or only the 8 worst? I assumed all 34. Tell Emeka before the 23rd if you want 8.
4. Should one press of FOAM restart the pump after a fault? I assumed two: the first clears the fault, the second starts it.

I had no AVR compiler, so I built the board code with a different one and ran it on a chip simulator I wrote. It matched Emeka's simulator closely, but his build is the first real test.

Everything is in `output/fp6_v2`:
- `FP6_v2_design_note.pdf` (five pages)
- `src` (all the code, with `hal.h` and `hostsim.c` unchanged)
- `traces` (your five, plus ten extra runs; their scenario text is in `src/scenarios_extra.txt`)
