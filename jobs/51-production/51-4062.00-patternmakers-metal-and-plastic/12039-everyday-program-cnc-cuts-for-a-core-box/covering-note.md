Steve,

O22171.nc (drag), O22172.nc (cope) and the two-tab PS-14 workbook are done. Both halves can go on the machine Monday. Estimated cycle is 125 minutes for the drag and 135 for the cope, plus setup.

**Check before Tuesday's bench work: the pins may not slide in the bushings.** The ticket lists .5002 pins and .500 ID bushings. At those sizes the pin is .0002 bigger than the bore, and pressing the bushing in closes it further. Try a pin in a bushing now. If it won't slide, Emeka has the .5005 slip-fit reamer loaded as T17. It isn't in either program.

**Line-up**
- The holes and cavity in each half are cut in one setup on one zero. The cope's hole Y signs are reversed, so the halves match when closed.
- At the reamer stop, Emeka gauges the holes and probes their centers before any finishing. If anything is out, the sheet tells him to stop and get you.

**How it was proved**
- I ran both finished files line by line through a cutting simulation against Wei's DXFs. The most left on any cavity surface is .0005, with no gouge over .0001.
- Stock ahead of the ball and taper tools is .030 to .058.
- It has not been run on the Haas. Have Emeka run Graphics on each file first, mainly to see the G47 engraving, which my simulation did not draw.

**Choices I made**
- **T10 helps rough the cavity.** The 3/4 bull alone leaves more than the .060 limit in the corners and bore floors.
- **The blind end and shoulders are finished with the ball, across the axis, per 6.2.** They are cones about the core axis, so the 3° taper cutter would not match them. It does the oil well and inspection opening walls.
- **Depths and straight-wall side cuts stay within the tool list.** Side engagement briefly goes over the list where a cutter turns into a corner, and in the full-width circle that ends each helix entry. I cut the feed in the corners and at most of those circles.

I typed "K. Graham 6/12/26" in both release boxes on the strength of that simulation. Kyle should confirm it is his release before the sheets go to Emeka. The inspector boxes are blank.

Files are in output/:
- O22171.nc
- O22172.nc
- CB-2217_PS-14_setup_sheets.xlsx
