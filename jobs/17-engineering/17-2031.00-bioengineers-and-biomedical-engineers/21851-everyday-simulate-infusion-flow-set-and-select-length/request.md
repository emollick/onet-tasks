**From:** Heather Jenkins <h.jenkins@ahtanuminfusion.com>
**To:** Aisha Rose <a.rose@ahtanuminfusion.com>
**Cc:** Patrick Webb; Lori Perkins
**Date:** Tuesday, January 13, 2026, 8:12 AM
**Subject:** FS-26D flow model, need it for Thursday

Aisha,

We need to lock the tube cut length on the FS-26D so Patrick can place the tubing order Friday. Please build the Monte Carlo flow model and tell us which length to release.

Design inputs are in DIS-114 Rev B: requirements, the five candidate lengths, and where each input comes from. The data is all in. Force tests, needle set flow tests and bench runs are Peter's, the tubing log is Leticia's, and the IgG viscosity runs are Roger's.

Do the bench check in section 5 first. Then run all five lengths. For each one I want the peak flow and the 50 mL infusion time (median and the tails that matter), and the percent of infusions that meet DI-07 and DI-08.

For the length you pick, also rank what drives the spread. Lori keeps asking whether we should be spending money on the springs or on tighter tubing, and I'd like to answer her with numbers.

Send me two files:

1. The model as a script, Python or R, reading the data files as they are. Fix the seed so Roger can rerun it and get your numbers. Comment it enough that he can follow it.
2. An Excel workbook with the results: the fitted inputs, the bench check, the five-length comparison, the drivers, and charts of the flow and time distributions. Put the answer on the first sheet, one screen, because I'm putting it up at the design review Thursday at 10.

No separate report. I'll write up the DHF entry from your workbook.

Thanks,
Heather

Heather Jenkins
Director of Engineering, Ahtanum Infusion Systems, Yakima, WA
