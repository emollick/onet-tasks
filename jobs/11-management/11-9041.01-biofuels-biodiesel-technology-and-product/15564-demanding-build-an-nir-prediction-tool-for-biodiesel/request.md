**From:** Hector Contreras, Process Development Lead, Huron Ester Works, River Rouge, MI
**To:** Yasmin Yazzie, Manager, Biofuels Technology Development, Delray Fuels Laboratory, Detroit, MI (y.yazzie@delrayfuels.com)
**Date:** Tuesday, December 8, 2026
**Subject:** NIR prediction tool for the PX-5 at our pilot plant

Yasmin,

This is the job we discussed under PO 26-1187. We need a program that turns PX-5 scans into total glycerin, free glycerin, methanol and water, so our pilot runs stop waiting on GC.

Attached are your bench library and its GC results, everything we have scanned on the PX-5 since August, the sample log, the instrument log and specifications, our sampling and release guide, and Norcross's feasibility report. Norcross got an R² above 0.9 on all four properties, so I am expecting all four.

Please send me three things by Thursday, December 17:

1. **The tool, in Python.** It takes a PX-5 scan CSV and the sample log, and writes a results workbook in the layout of our template. Operators will run it with one command on the analyzer PC, which is described in the release guide. Save the fitted models with it so it does not refit each time. Include the script that built the models and a short README.

2. **Results for the 50 samples from November 30 to December 4 (.xlsx, our template).** None of these has been to GC. The vials are in our refrigerator. Give me values, the 95 % uncertainty on each, and one disposition code per sample with the reason. Theresa Romero will pull vials for the courier straight from your list.

3. **A method note (.docx, four pages at most).** Tell me how the tool works, how far off it can be, and how you know. Say which GC tests we can stop running and which we have to keep.

I have told our plant manager we should be able to cut GC by about two-thirds. The note goes to him and to Tammy Weaver in QA, so please give the share you can support and what it rests on.

You can assume next month's runs will look like the last three weeks: the same feeds, and both run sequences.

Regards,
Hector Contreras
