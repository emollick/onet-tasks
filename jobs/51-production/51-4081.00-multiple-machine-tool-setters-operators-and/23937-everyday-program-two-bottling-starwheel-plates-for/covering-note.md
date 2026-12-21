Silvia, both programs are done and follow Agnieszka's sequence, speeds and feeds.

- **O04471.nc**: SW-4417-U Rev B, upper
- **O04472.nc**: SW-4417-L Rev B, lower

**Check before Ngozi loads the upper: the H06 length on the counterbore.** The tool list doesn't say where it was touched off. I programmed the depth from the cutting edge, not the tip of the .50 pilot, and the header says so.
- If H06 was set at the pilot tip, the tool stops above the part and cuts no counterbore. Nothing gets damaged.
- To fix it, reset H06 to the cutting edge and restart at N500. No program edit is needed.

**What I checked:** I ran both files through a separate toolpath check against Deepa's DXFs, using the D values on Agnieszka's sheet.
- The profile, bore and slots came out to size with no gouges.
- The toolpaths stay clear of the corner clamps and the center clamp.
- The programs have not been on a control, so please have Ngozi run graphics on each before the first piece.

**Choices I made:**
- **Tolerances:** I aimed at mid-tolerance on two features with one-sided tolerances. The bore is programmed at 2.501 (print 2.500 +.002/-.000) and the counterbore at .317 deep (print .312 +.010/-.000).
- **Slots:** One pass down the middle leaves too much for finishing, about .125 per side on the upper. I added a roughing pass along the walls using D29 on the upper and D28 on the lower.
- **Finish passes:** The bore and slots finish at full depth in one pass, the same way Agnieszka calls out the profile. The depth-of-cut limits are held on all roughing.
- **Profile start and stop:** The cutter enters and leaves on a tooth tip, so there is no witness mark in the pockets.
- **Counterbore clearance:** That tool stays at Z.6 between holes instead of the standard .1, so the pilot clears the part.
- **Header:** The programmer line reads JF 02/11/26, from the ticket. Jesse should change it if he wants it different.
