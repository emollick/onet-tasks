Lauren, the TH-310 Rev A package is done: the drawing set, both DXFs, the hole list and the release note to Marvin. The DXFs match the hole list hole for hole, 124 in each plate. Before Noah cuts, Marvin needs to sign "checked by" and the shop needs to gage a drill coupon (below).

**Nets you're not getting**

The head probes 102 of your 104 nets, including all 73 class A. The two it misses are both class B:
- **FAN_TACH:** its only bottom pad is .045 from the OC_TRIP pad, and the smallest probe needs .050. OC_TRIP is class A and has no other usable point, so it gets the probe. I'd read the tach through the processor if your firmware can report it. Keep TP44, on top, for hand probing failures.
- **LED_STAT:** the only pad is on top and the via is tented, so use your optical check.

The release note has the changes to send Keoni for Rev E.

**What to know before Monday**
- **Drills:** three of the four catalog-suggested drills don't work for the probe plate. #51 finishes too small, #61 is too short for the plate, and #54 barely clears it. I used 1.75, 1.00 and 1.40 mm instead, all on Luz's list.
- **Coupon first:** Noah's log has no data for 1.75 mm, 1.40 mm or the .1870 reamer. I asked for a G-10 coupon, gaged after 24 hours. If that can't happen before Monday, he can cut the guide plate Monday and the probe plate Tuesday.
- **Power nets:** VIN24 and GND_PWR run at exactly the 4 A per probe limit, with every pad used. If the 16 A goes up, this head can't carry it.
- **Lid force:** the probes push back with about 60 lb when pressed. Nothing I had gives the kit lid's rating, so I asked Marvin to confirm it before assembly.

**What I assumed**
- Hole location is ±.002 and pins are ±.001, because FSTD-07 doesn't give a tolerance.
- Pockets are drawn for a 1/8 end mill, which isn't on the crib list.
- Everything is dated Feb 13, the day you needed it.

Files are in output/:
- TH-310_RevA_release_note.docx
- TH-310_RevA_drawing_set.pdf
- TH-310-01_RevA_probe_plate.dxf
- TH-310-02_RevA_guide_plate.dxf
- TH-310_RevA_hole_list.xlsx
